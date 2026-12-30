"""Optional layout handling for an exact functional L2 normalization formula."""
import asyncio
from contextlib import contextmanager
from functools import wraps
from inspect import signature
from math import isfinite
from threading import Lock, get_ident
from types import FunctionType, ModuleType

from . import _ops


def _formula(x, dim=-1, eps=1e-6):
    inv_norm = torch.rsqrt((x * x).sum(dim=dim, keepdim=True) + eps)
    return x * inv_norm


def _matches(fn, namespace, api):
    if (type(fn) is not FunctionType or fn.__globals__ is not namespace
            or fn.__closure__ or fn.__kwdefaults__ or vars(fn)
            or namespace.get("torch") is not api):
        return False
    a, b = fn.__code__, _formula.__code__
    defaults = fn.__defaults__
    return (a.co_argcount == 3 and a.co_kwonlyargcount == a.co_posonlyargcount == 0
            and not a.co_flags & 0x0c
            and (a.co_code == b.co_code or tuple(_ops(a)) == tuple(_ops(b)))
            and a.co_names == b.co_names
            and repr(a.co_consts[1:]) == repr(b.co_consts[1:])
            and getattr(a, "co_exceptiontable", b"") == getattr(b, "co_exceptiontable", b"")
            and defaults is not None and len(defaults) == 2
            and type(defaults[0]) is int and defaults[0] == -1
            and type(defaults[1]) is float and isfinite(defaults[1]) and defaults[1] > 0)


def _task():
    try:
        return asyncio.current_task()
    except RuntimeError:
        return None


def _eligible(x, axis, epsilon, api, tensor):
    return (isinstance(x, tensor) and type(axis) is int and axis == -1
            and type(epsilon) is float and isfinite(epsilon) and epsilon > 0
            and x.dtype == api.float32 and x.device.type == "cuda"
            and not x.requires_grad and not api.is_autocast_enabled()
            and x.ndim >= 2 and 1 < x.shape[-1] <= 128
            and 0 < x.numel() <= 2147483647
            and not x.is_contiguous() and x.stride(-1) > 1)


def _wrap(fn, api, tensor, counts, live):
    owner, task = get_ident(), _task()
    sig = signature(fn)
    code, defaults = fn.__code__, fn.__defaults__

    @wraps(fn)
    def call(*args, **kwargs):
        if not live or get_ident() != owner or _task() is not task:
            return fn(*args, **kwargs)
        if (fn.__code__ is not code or fn.__defaults__ is not defaults
                or fn.__globals__.get("torch") is not api):
            raise RuntimeError("Functional normalization definition changed")
        bound = sig.bind(*args, **kwargs)
        bound.apply_defaults()
        x, axis, epsilon = bound.arguments.values()
        if not _eligible(x, axis, epsilon, api, tensor):
            counts["fallback"] += 1
            return fn(*args, **kwargs)
        squared = (x * x).contiguous()
        inverse = api.rsqrt(squared.sum(dim=axis, keepdim=True) + epsilon)
        counts["packed"] += 1
        return x * inverse

    return call


_lock = Lock()


@contextmanager
def _scope(module, api, tensor):
    if not isinstance(module, ModuleType):
        raise TypeError("Expected a Python modeling module")
    if not _lock.acquire(blocking=False):
        raise RuntimeError("Functional normalization scope already active")
    counts = dict(installed=0, packed=0, fallback=0)
    namespace = vars(module)
    installed, live = [], [True]
    try:
        for name, fn in tuple(namespace.items()):
            if _matches(fn, namespace, api):
                replacement = _wrap(fn, api, tensor, counts, live)
                if namespace.get(name) is not fn:
                    raise RuntimeError("Functional normalization binding changed")
                installed.append((name, fn, replacement))
                namespace[name] = replacement
        counts["installed"] = len(installed)
        yield counts
    finally:
        live.clear()
        changed = False
        for name, fn, replacement in reversed(installed):
            if namespace.get(name) is replacement:
                namespace[name] = fn
            else:
                changed = True
        _lock.release()
        if changed:
            raise RuntimeError("Functional normalization owner changed")


@contextmanager
def functional_l2_norms(module):
    """Opt in for one modeling module on the calling thread and asyncio task.

    All calls through matching module bindings in this scope are included.
    Run outside concurrent mutation of the module. Existing direct references
    and calls from other execution owners continue to use the original helper.
    """
    import torch
    import jittor as jt
    from jittor.compat.torch.publication import namespace_owner
    if namespace_owner(torch) is not jt:
        raise RuntimeError("Requires the Jittor torch namespace")
    with _scope(module, torch, jt.Var) as counts:
        yield counts

