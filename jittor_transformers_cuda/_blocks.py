"""Explicit no-grad scopes for parameter-closed Transformer blocks."""
from contextlib import contextmanager
from functools import wraps
from collections import UserDict


def _constant(x, torch, depth=0):
    if depth>32:
        return False
    if x is None or type(x) in (bool, int, float, str):
        return True
    if isinstance(x, torch.Tensor):
        return not x.requires_grad
    if type(x) is UserDict:
        if type(x.data) is not dict or set(vars(x))!={"data"}:
            return False
        x=x.data
    if type(x) in (tuple,list):
        return all(_constant(item,torch,depth+1) for item in x)
    if type(x) is dict:
        return all(type(k) is str and _constant(v,torch,depth+1) for k,v in x.items())
    return False


def _guard(block, torch, counters):
    fn = block.forward

    @wraps(fn)
    def run(*args, **kwargs):
        if not torch.is_grad_enabled():
            counters["already_disabled"] += 1
            return fn(*args, **kwargs)
        if (not _constant(args,torch) or not _constant(kwargs,torch)
                or any(p.requires_grad for p in block.parameters())
                or any(p.requires_grad for p in block.buffers())
                or any(getattr(m, "_forward_pre_hooks", None) or getattr(m, "_forward_hooks", None)
                       or getattr(m, "_backward_hooks", None) or getattr(m, "_input_backward_hooks", None)
                       or getattr(m, "_output_backward_hooks", None) for m in block.modules())):
            counters["fallback"] += 1
            return fn(*args, **kwargs)
        counters["frozen"] += 1
        with torch.no_grad():
            return fn(*args, **kwargs)
    return run


@contextmanager
def frozen_blocks(model):
    """Opt in only for blocks using registered state, no external trainable captures.

    Requires a single owner and a model whose forward does not depend on grad mode.
    Unrecognized inputs, hooks and trainable parameters retain the ordinary path.
    """
    import torch
    import jittor
    from jittor.compat.torch.publication import namespace_owner
    from transformers.modeling_layers import GradientCheckpointingLayer
    if namespace_owner(torch) is not jittor:
        raise RuntimeError("Requires Jittor torch")
    stats = {"frozen":0, "already_disabled":0, "fallback":0}
    installed = []
    try:
        for layer in model.modules():
            if not isinstance(layer, GradientCheckpointingLayer) or "forward" in vars(layer):
                continue
            wrapper = _guard(layer, torch, stats)
            setattr(layer, "forward", wrapper)
            installed.append((layer,wrapper))
        yield stats
    finally:
        changed = False
        for layer,wrapper in reversed(installed):
            if vars(layer).get("forward") is wrapper:
                delattr(layer,"forward")
            else:
                changed = True
        if changed:
            raise RuntimeError("Frozen block ownership changed")
