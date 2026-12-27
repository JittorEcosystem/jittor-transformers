"""Optional model-scoped frozen RMSNorm dispatch. Importing this module has no side effects."""
from contextlib import contextmanager
import dis
from functools import wraps
from math import isfinite
from types import FunctionType, MethodType

from ._decode import grouped_decode, short_attention
from ._linear import linear_projections
from ._blocks import frozen_blocks
from ._kernel import frozen_rms, _launch_rms


# Reference functions are inspected, never executed. Match the running Python
# interpreter's own compilation, independent of source paths and local names.
def _scaled(self, x):
    dtype = x.dtype
    x = x.to(torch.float32)
    variance = x.pow(2).mean(-1, keepdim=True)
    x = x * torch.rsqrt(variance + self.variance_epsilon)
    return self.weight * x.to(dtype)


def _gated(self, x, gate=None):
    dtype = x.dtype
    x = x.to(torch.float32)
    variance = x.pow(2).mean(-1, keepdim=True)
    x = x * torch.rsqrt(variance + self.variance_epsilon)
    x = self.weight * x.to(dtype)
    x = x * F.silu(gate.to(torch.float32))
    return x.to(dtype)


def _unit(self, x):
    return x * torch.rsqrt(x.pow(2).mean(-1, keepdim=True) + self.eps)


def _offset(self, x):
    out = self._norm(x.float())
    out = out * (1.0 + self.weight.float())
    return out.type_as(x)


def _pow(self, x):
    mean = x.pow(2).mean(-1, keepdim=True) + self.eps
    return x * torch.pow(mean, -0.5)


def _optional(self, x):
    out = self._norm(x.float())
    if self.with_scale:
        out = out * self.weight.float()
    return out.type_as(x)


def _ops(code):
    # CPython can emit either LOAD_GLOBAL(NULL + torch), LOAD_ATTR
    # or LOAD_GLOBAL(torch), LOAD_METHOD for the same module call.
    instructions = list(dis.get_instructions(code))
    i = 0
    while i < len(instructions):
        op = instructions[i]
        if op.opname == "LOAD_GLOBAL" and op.argval in ("torch", "F") and i + 1 < len(instructions):
            attr = instructions[i+1]
            allowed = ("silu",) if op.argval == "F" else ("pow", "rsqrt", "arange", "full", "clamp", "bucketize")
            if (attr.argval in allowed and
                    ((attr.opname == "LOAD_ATTR" and op.argrepr.startswith("NULL + ")) or
                     (attr.opname == "LOAD_METHOD" and op.argrepr == op.argval))):
                yield (op.argval, attr.argval)
                i += 2
                continue
        yield (op.opname, op.arg)
        i += 1


def _same(method, template, torch):
    if type(method) is not MethodType or type(method.__func__) is not FunctionType:
        return False
    fn = method.__func__
    a, b = fn.__code__, template.__code__
    if template is _gated:
        if not fn.__defaults__ or len(fn.__defaults__) != 1 or fn.__defaults__[0] is not None:
            return False
    elif fn.__defaults__:
        return False
    return (not fn.__closure__ and not fn.__kwdefaults__
            and not hasattr(fn, "__wrapped__") and a.co_argcount == b.co_argcount
            and a.co_kwonlyargcount == a.co_posonlyargcount == 0
            and a.co_flags & 0x0c == 0
            and a.co_names == b.co_names and repr(a.co_consts[1:]) == repr(b.co_consts[1:])
            and getattr(a, "co_exceptiontable", b"") == getattr(b, "co_exceptiontable", b"")
            and ("torch" not in a.co_names or fn.__globals__.get("torch") is torch)
            and (a.co_code == b.co_code or tuple(_ops(a)) == tuple(_ops(b))))


def _formula(module, torch):
    if "forward" in vars(module) or getattr(module, "use_kernels", False):
        return None
    if (_same(module.forward, _gated, torch)
            and module.forward.__func__.__globals__.get("F") is torch.nn.functional):
        return "gated"
    if _same(module.forward, _scaled, torch):
        return "scaled"
    if "_norm" in vars(module):
        return None
    inner = getattr(module, "_norm", None)
    if _same(module.forward, _offset, torch) and _same(inner, _unit, torch):
        return "offset"
    from jittor_transformers._common import _norm_origin
    if _same(_norm_origin(module, module.forward), _optional, torch) and _same(inner, _pow, torch):
        return "power"
    return None


def _strict_scale_math(torch):
    return (torch.backends.cuda.matmul.allow_tf32 is False
            and not torch.is_autocast_enabled())


def _scale(value, weight, torch, calls, *, weight_first=False):
    """Reduce the gradient of a trainable scale over frozen FP32 rows."""
    def multiply(x, w):
        return w * x if weight_first else x * w

    if (not torch.is_grad_enabled() or value.requires_grad
            or value.dtype != torch.float32 or not _strict_scale_math(torch)):
        return multiply(value, weight)

    class FrozenScale(torch.autograd.Function):
        @staticmethod
        def forward(ctx, x, w):
            ctx.save_for_backward(x)
            return multiply(x, w)

        @staticmethod
        def backward(ctx, dy):
            x, = ctx.saved_tensors
            width = x.shape[-1]
            rows = (x * dy).reshape(-1, width)
            if dy.dtype != torch.float32 or not _strict_scale_math(torch):
                calls["scale_sum"] += 1
                return None, rows.sum(dim=0)
            # Avoid the parallel broadcast reduction for the scale parameter.
            # The column sum is a row of ones times the matrix of products.
            ones = torch.ones((1, rows.shape[0]), device=rows.device, dtype=rows.dtype)
            result = (ones @ rows).reshape(width)
            calls["scale_dot"] += 1
            return None, result

    return FrozenScale.apply(value, weight)


def _wrap(module, kind, calls, torch, jt, train_scale):
    original = module.forward
    helper = getattr(module, "_norm", None)
    argname = original.__func__.__code__.co_varnames[1]

    @wraps(original)
    def run(*args, **kwargs):
        def fallback():
            calls["fallback"] += 1
            return original(*args, **kwargs)
        if kind == "gated":
            if len(args) == 2 and not kwargs:
                x, gate = args
            elif len(args) == 1 and tuple(kwargs) == ("gate",):
                x, gate = args[0], kwargs["gate"]
            else:
                return fallback()
            weight = getattr(module, "weight", None)
            eps = getattr(module, "variance_epsilon", None)
            if (getattr(module, "use_kernels", False)
                    or type(eps) not in (int, float) or not isfinite(eps) or eps <= 0
                    or any(not isinstance(t, jt.Var) or t.requires_grad
                           or t.dtype != torch.float32 or t.device.type != "cuda"
                           for t in (x, gate, weight))
                    or x.device != gate.device or x.device != weight.device
                    or x.ndim < 1 or x.numel() == 0 or tuple(x.shape) != tuple(gate.shape)
                    or tuple(weight.shape) != (x.shape[-1],)
                    or original.__func__.__globals__.get("F") is not torch.nn.functional
                    or original.__func__.__globals__.get("torch") is not torch):
                return fallback()
            # Keep the original arithmetic and gate, including their rounding.
            # Only these three tensors participate in the verified formula.
            with torch.no_grad():
                result = original(*args, **kwargs)
            calls[kind] += 1
            return result
        if len(args) == 1 and not kwargs:
            x = args[0]
        elif not args and len(kwargs) == 1 and argname in kwargs:
            x = kwargs[argname]
        else:
            return fallback()
        if (getattr(module, "use_kernels", False) or not isinstance(x, jt.Var)
                or x.requires_grad or x.dtype != torch.float32 or x.device.type != "cuda"
                or x.ndim < 1):
            return fallback()
        shape = x.shape
        width = shape[-1]
        size = x.numel()
        if not 0 < width <= 16384 or not 0 < size < 2**31 or size % width:
            return fallback()
        if kind != "scaled" and getattr(module, "_norm", None) != helper:
            return fallback()
        eps = getattr(module,"variance_epsilon" if kind=="scaled" else "eps",None)
        if type(eps) not in (int,float) or not isfinite(eps) or not 0 < eps <= 1:
            return fallback()
        if kind=="power" and getattr(module, "with_scale", None) is False:
            calls["power"] += 1
            return frozen_rms(x,None,eps,torch,jt,power=True)
        if kind=="power" and getattr(module, "with_scale", None) is not True:
            return fallback()
        w = getattr(module,"weight",None)
        if (not isinstance(w,jt.Var) or w.device != x.device
                or w.dtype != x.dtype or tuple(w.shape) != (width,)):
            return fallback()
        if w.requires_grad:
            if not train_scale or kind not in ("scaled", "power"):
                return fallback()
            # Keep the actual trainable parameter outside the frozen CUDA kernel.
            if kind == "power":
                value = frozen_rms(x, None, eps, torch, jt, power=True)
                calls["scale_gradient"] += 1
                return _scale(value, w, torch, calls)
            unit = torch.ones_like(w).detach()
            value = frozen_rms(x, unit, eps, torch, jt)
            calls["scale_gradient"] += 1
            return _scale(value, w, torch, calls, weight_first=True)
        calls[kind] += 1
        return _launch_rms(x, w, float(eps), jt, shape, kind == "offset")
    return run


@contextmanager
def frozen_norms(model, *, formulas=("offset",), train_scale=False):
    """Opt in on one model during a single-owner training or inference scope."""
    import torch
    import jittor as jt
    from jittor.compat.torch.publication import namespace_owner
    if namespace_owner(torch) is not jt:
        raise RuntimeError("Requires the Jittor torch namespace")
    calls = dict(scaled=0,offset=0,power=0,fallback=0)
    formulas = frozenset(formulas)
    if "gated" in formulas:
        calls["gated"] = 0
    if not formulas <= {"scaled","offset","power","gated"}:
        raise ValueError("Unknown normalization formula")
    if train_scale:
        if not formulas.intersection(("scaled", "power")):
            raise ValueError("train_scale requires the scaled or power formula")
        calls.update(scale_gradient=0, scale_dot=0, scale_sum=0)
    installed = []
    try:
        for module in model.modules():
            kind = _formula(module,torch)
            if kind in formulas:
                fn = _wrap(module,kind,calls,torch,jt,train_scale)
                setattr(module,"forward",fn)
                installed.append((module,fn))
        yield calls
    finally:
        changed = False
        for module,fn in reversed(installed):
            if vars(module).get("forward") is fn:
                delattr(module,"forward")
            else:
                changed = True
        if changed:
            raise RuntimeError("RMSNorm owner changed during the scope")
from ._grid import fractional_grids
from ._vision import paired_vision

from ._gate import frozen_gates, packed_expansions
from ._linear import projection_microbatches

from ._functional_l2 import functional_l2_norms
