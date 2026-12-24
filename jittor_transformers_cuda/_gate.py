"""Opt-in pointwise gate for frozen, deterministic dense feed-forward layers."""
from contextlib import contextmanager
from functools import partial, wraps


def _formula(self, x):
    y = self.down_proj(self.act_fn(self.gate_proj(x)) * self.up_proj(x))
    return y


def _inline(self, x):
    return self.down_proj(self.act_fn(self.gate_proj(x)) * self.up_proj(x))


def _silu(self, x):
    return nn.functional.silu(x)


def _call_act(self, x):
    return self.act(x)


def _kind(layer, torch):
    from . import _same
    if "forward" in vars(layer) or getattr(layer, "use_kernels", False):
        return None
    if _same(layer.forward, _silu, torch) and layer.forward.__func__.__globals__.get("nn") is torch.nn:
        return "silu"
    act = getattr(layer, "act", None)
    if (_same(layer.forward, _call_act, torch) and type(act) is partial
            and act.func is torch.nn.functional.gelu and not act.args
            and act.keywords == {"approximate": "tanh"}):
        return "gelu"
    return None


def _observed(layer):
    return any(getattr(layer, key, None) for key in (
        "_forward_pre_hooks", "_forward_hooks", "_backward_pre_hooks",
        "_backward_hooks", "_input_backward_hooks", "_output_backward_hooks"))


_KERNEL = r"""
__global__ void fused_product(const float *a,const float *b,float *out,int n){
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=n)return;
    float x=a[i];
    float h=ACT;
    out[i]=__fmul_rn(h,b[i]);
}
fused_product<<<(in0->num+255)/256,256>>>(in0_p,in1_p,out0_p,in0->num);
CHECK(cudaGetLastError()==0);
"""
_SOURCES = {
    "silu": _KERNEL.replace("ACT", "__fdiv_rn(x,__fadd_rn(1.0f,expf(-x)))"),
    "gelu": _KERNEL.replace("ACT", "__fmul_rn(0.5f*x,1.0f+tanhf(__fmul_rn(0.7978845608028654f,__fmaf_rn(0.044715f,__fmul_rn(x*x,x),x))))"),
}


def _install(m, torch, jt, stats, *, packed=False):
    from . import _same
    from ._linear import _plain
    if ("forward" in vars(m) or not any(_same(m.forward, f, torch) for f in (_formula, _inline))):
        return None
    act = getattr(m, "act_fn", None)
    if not isinstance(act, torch.nn.Module):
        return None
    kind = _kind(act, torch)
    if not kind or _observed(act) or type(act).__call__ is not torch.nn.Module.__call__:
        return None
    gate, up, down = (getattr(m,k,None) for k in ("gate_proj","up_proj","down_proj"))
    if not all(_plain(layer, torch) for layer in (gate,up,down)):
        return None
    if packed:
        if (gate.weight.shape != up.weight.shape
                or tuple(reversed(gate.weight.shape)) != tuple(down.weight.shape)
                or max(gate.weight.numel(), up.weight.numel()) >= 2**31
                or gate.weight.device != up.weight.device
                or gate.weight.device != down.weight.device):
            return None
        weights = (gate.weight, up.weight)
        versions = tuple(getattr(w, "_version", None) for w in weights)
        if any(type(v) is not int for v in versions):
            return None
        views = tuple(w.unsqueeze(0) for w in weights)
    old = m.forward
    fn = act.forward.__func__
    initial = getattr(act,"act",None)

    @wraps(old)
    def run(*args, **kw):
        def fallback():
            stats["fallback"] += 1
            return old(*args, **kw)
        if len(args)!=1 or kw:
            return fallback()
        x=args[0]
        if (not isinstance(x,jt.Var) or x.requires_grad or x.device.type!="cuda"
                or x.dtype!=torch.float32 or x.ndim!=3 or min(x.shape)<1
                or m.act_fn is not act or getattr(act.forward,"__func__",None) is not fn
                or "forward" in vars(act) or getattr(act,"use_kernels",False)
                or getattr(act,"act",None) is not initial
                or (kind=="gelu" and initial.keywords!={"approximate":"tanh"})
                or m.gate_proj is not gate or m.up_proj is not up or m.down_proj is not down
                or _observed(act) or _observed(gate) or _observed(up)
                or gate.weight.requires_grad or up.weight.requires_grad or down.weight.requires_grad):
            return fallback()
        if packed:
            batch, length, width = x.shape
            if (gate.weight is not weights[0] or up.weight is not weights[1]
                    or weights[0]._version != versions[0] or weights[1]._version != versions[1]
                    or not _plain(gate,torch) or not _plain(up,torch)
                    or gate.weight.device != x.device or up.weight.device != x.device
                    or gate.weight.shape != up.weight.shape or width != gate.weight.shape[1]
                    or x.numel() >= 2**31
                    or not 0 < batch*length*gate.weight.shape[0] < 2**31-256):
                return fallback()
            rows=x.contiguous().reshape(1,batch*length,width)
            a=jt.nn.bmm_transpose(rows,views[0])
            b=jt.nn.bmm_transpose(rows,views[1])
            stats["packed_pairs"]+=1
        else:
            a=gate(x)
            b=up(x)
        if (a.requires_grad or b.requires_grad or a.dtype!=torch.float32 or b.dtype!=a.dtype
                or a.device!=x.device or b.device!=x.device or tuple(a.shape)!=tuple(b.shape)
                or not 0<a.numel()<2**31-256):
            stats["fallback"]+=1
            if packed:
                return old(*args, **kw)
            return down(act(a)*b)
        stats[kind]+=1
        shape=(batch,length,a.shape[-1]) if packed else a.shape
        product=jt.code(shape,"float32",[a.contiguous(),b.contiguous()],
                            backend="cuda",cuda_src=_SOURCES[kind]).detach()
        return down(product)
    return run


@contextmanager
def _gates(model, *, packed=False, claimed=None):
    """For immutable, uninstrumented module trees, without autocast or global hooks."""
    import torch
    import jittor as jt
    from jittor.compat.torch.publication import namespace_owner
    if namespace_owner(torch) is not jt:
        raise RuntimeError("Requires Jittor torch")
    stats=dict(silu=0,gelu=0,fallback=0,installed=0)
    if packed:stats["packed_pairs"]=0
    installed=[]
    try:
        for m in model.modules():
            fn=_install(m,torch,jt,stats,packed=packed)
            if fn is not None:
                m.forward=fn
                installed.append((m,fn))
                if claimed is not None:
                    claimed.update((id(m.gate_proj), id(m.up_proj)))
        stats["installed"]=len(installed)
        yield stats
    finally:
        conflict=False
        for m,fn in reversed(installed):
            if vars(m).get("forward") is fn:
                delattr(m,"forward")
            else:
                conflict=True
        if conflict:
            raise RuntimeError("Gate owner changed")

@contextmanager
def frozen_gates(model, *, packed=False):
    """Frozen gate optimization for immutable uninstrumented module trees."""
    with _gates(model, packed=packed) as counts:
        yield counts


@contextmanager
def packed_expansions(model, *, readout=False):
    """Pack recognized gates, then cover other eligible projections once.

    Only the gate and up maps of a successfully installed gate are reserved.
    Keep ordinary fallback for any aliased use of these two linear modules.
    Requires an immutable, single-owner tree without autocast or global hooks.
    """
    from ._linear import _projections
    claimed = set()
    with _gates(model, packed=True, claimed=claimed) as gates:
        with _projections(model, expansions=True, readout=readout, claimed=claimed) as projections:
            yield gates, projections
