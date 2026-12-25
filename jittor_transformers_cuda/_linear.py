"""Explicit transformer projection alternatives. No benchmark tables."""
from contextlib import contextmanager
from functools import wraps
from ._readout import operation, batch_view, project_batch, project_rows


def _plain(layer,torch):
    return (type(layer) is torch.nn.Linear and "forward" not in vars(layer)
            and layer.bias is None and not layer.weight.requires_grad
            and layer.weight.ndim==2 and layer.weight.dtype==torch.float32
            and layer.weight.device.type=="cuda" and layer.weight.is_contiguous())


def _expansions(parent,torch):
    # Two parallel expansion candidates with a matching return projection.
    # The transformation is a standalone linear map, independent of which
    # activation or merge the caller uses. Never change execution order.
    layers=[m for m in parent.children() if _plain(m,torch)]
    if len(layers)!=3:
        return ()
    pair=[m for m in layers if m.weight.shape[0]>m.weight.shape[1]]
    if len(pair)!=2 or tuple(pair[0].weight.shape)!=tuple(pair[1].weight.shape):
        return ()
    reverse=tuple(reversed(pair[0].weight.shape))
    return tuple(pair) if any(tuple(m.weight.shape)==reverse for m in layers) else ()


def _single(parent,torch,head):
    # Standalone maps have their own telemetry.
    maps=[m for m in parent.children() if isinstance(m,torch.nn.Linear)]
    if len(maps)!=1 or maps[0] is head or not _plain(maps[0],torch):
        return ()
    out_dim,in_dim=maps[0].weight.shape
    return tuple(maps) if out_dim>in_dim else ()


def _wide(layer,torch,head):
    return (layer is not head and _plain(layer,torch)
            and layer.weight.shape[0]>layer.weight.shape[1])


def _wrap(layer,mode,torch,jt,counts):
    cached=None
    old=layer.forward
    weight=layer.weight
    grouped=operation(torch,lambda x,w:project_batch(x,w,jt),grouped_counts=counts,grouped_bmm=jt.nn.bmm) if mode=="readout" else None
    @wraps(old)
    def forward(*args,**kw):
        nonlocal cached
        def fallback():
            counts["fallback"]+=1
            return old(*args,**kw)
        if len(args)!=1 or kw:
            return fallback()
        x=args[0]
        if (not isinstance(x,jt.Var) or x.ndim!=3 or min(x.shape)<=0 or x.dtype!=torch.float32
                or layer.weight is not weight or layer.bias is not None or weight.requires_grad
                or weight.ndim!=2 or weight.dtype!=x.dtype or x.device.type!="cuda"
                or x.device!=weight.device or not weight.is_contiguous()
                or x.shape[-1]!=weight.shape[-1] or max(x.numel(),weight.numel())>=2**31
                or x.shape[0]*x.shape[1]*weight.shape[0]>=2**31
                or (x.requires_grad and mode!="readout")):
            return fallback()
        counts[mode]+=1
        b,n,d=x.shape
        if mode=="readout" and batch_view(x,weight):
            counts["batch_view"]=counts.get("batch_view",0)+1
            x=x.contiguous()
            x.sync()
            if x.requires_grad:
                return grouped(x,weight)
            return project_batch(x,weight,jt)
        x=x.contiguous()
        if mode=="readout":
            counts["packed_rows"]=counts.get("packed_rows",0)+1
            x.sync()
            # A packed product already has the required input gradient.
            # A second autograd boundary keeps full vocabulary buffers live.
            if x.requires_grad:
                counts["packed_autograd"]=counts.get("packed_autograd",0)+1
            return project_rows(x,weight,jt)
        version=getattr(weight,"_version",None)
        if type(version) is int:
            key=(version,tuple(weight.shape),weight.device)
            if cached is None or cached[0]!=key:
                cached=(key,weight.unsqueeze(0))
                counts["view_builds"]=counts.get("view_builds",0)+1
            else:
                counts["view_reuse"]=counts.get("view_reuse",0)+1
            matrix=cached[1]
        else:
            cached=None
            matrix=weight.unsqueeze(0)
        rows=x if b==1 else x.reshape(1,b*n,d)
        out=jt.nn.bmm_transpose(rows,matrix)
        return out if b==1 else out.reshape(b,n,-1)
    return forward


@contextmanager
def _projections(model, *, expansions=False, nonexpanding=False, readout=False, claimed=()):
    """Single-owner, first-order FP32 opt-in. Frozen weights only."""
    import torch
    import jittor as jt
    from jittor.compat.torch.publication import namespace_owner
    if namespace_owner(torch) is not jt:
        raise RuntimeError("Requires the Jittor torch namespace")
    counts=dict(wide=0,single=0,expansion=0,readout=0,fallback=0)
    plan={}
    if type(nonexpanding) is not bool:
        raise TypeError("nonexpanding must be boolean")
    if expansions or readout or nonexpanding:
        get_head=getattr(model,"get_output_embeddings",None)
        head=get_head() if callable(get_head) else None
    if expansions:
        for parent in model.modules():
            for m in _expansions(parent,torch):
                if m is not head:
                    plan[id(m)]=(m,"expansion")
            for m in _single(parent,torch,head):
                plan[id(m)]=(m,"single")
        # The same linear map is valid regardless of sibling structure.
        # Use structural groups above only to attribute calls.
        for m in model.modules():
            if id(m) not in plan and _wide(m,torch,head):
                plan[id(m)]=(m,"wide")
    if nonexpanding:
        counts.update(square=0, contract=0)
        for m in model.modules():
            if m is head or not _plain(m,torch):
                continue
            n,d = m.weight.shape
            if 0 < n <= d:
                plan[id(m)] = (m,"square" if n == d else "contract")
    if readout:
        if _plain(head,torch):
            plan[id(head)]=(head,"readout")
    installed=[]
    try:
        for layer,mode in plan.values():
            if id(layer) in claimed:
                continue
            fn=_wrap(layer,mode,torch,jt,counts)
            layer.forward=fn
            installed.append((layer,fn))
        yield counts
    finally:
        changed=False
        for layer,fn in reversed(installed):
            if vars(layer).get("forward") is fn:
                delattr(layer,"forward")
            else:
                changed=True
        if changed:
            raise RuntimeError("Projection owner changed")

@contextmanager
def linear_projections(model, *, expansions=False, nonexpanding=False, readout=False):
    """Single-owner, first-order FP32 opt-in. Frozen weights only."""
    with _projections(model, expansions=expansions, nonexpanding=nonexpanding, readout=readout) as counts:
        yield counts


@contextmanager
def projection_microbatches(backbone, rows, *, independent=False):
    """Keep plain frozen linear calls at their original leading batch size.

    Opt in only for a pure, batch-independent text backbone. A caller must
    still check the combined forward against the original microbatch.
    """
    import torch
    if independent is not True or type(rows) is not int or rows < 1:
        raise ValueError("Declare independent rows and a positive microbatch size")
    if torch.is_grad_enabled():
        raise ValueError("Projection microbatches require no_grad")
    installed = []
    stats = dict(split=0, ordinary=0)

    def wrap(layer, fn):
        weight = layer.weight
        @wraps(fn)
        def run(x, *args, **kw):
            if (args or kw or torch.is_grad_enabled() or not isinstance(x, torch.Tensor)
                    or x.ndim != 3 or x.shape[0] <= rows or x.shape[0] % rows
                    or x.requires_grad or layer.weight is not weight
                    or weight.requires_grad or layer.bias is not None):
                stats["ordinary"] += 1
                return fn(x, *args, **kw)
            stats["split"] += 1
            return torch.cat([fn(x[i:i+rows].contiguous())
                              for i in range(0, x.shape[0], rows)], dim=0)
        return run

    try:
        for layer in backbone.modules():
            if (type(layer) is torch.nn.Linear and layer.bias is None
                    and not layer.weight.requires_grad):
                old = vars(layer).get("forward")
                fn = wrap(layer, layer.forward)
                installed.append((layer, old, fn))
                layer.forward = fn
        yield stats
    finally:
        changed = False
        for layer, old, fn in reversed(installed):
            if vars(layer).get("forward") is not fn:
                changed = True
            elif old is None:
                delattr(layer, "forward")
            else:
                layer.forward = old
        if changed:
            raise RuntimeError("Microbatch projection owner changed")
