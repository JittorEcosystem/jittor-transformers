"""Explicit no-grad scopes for parameter-closed Transformer blocks."""
from contextlib import contextmanager
from functools import wraps, lru_cache
from types import CodeType, FunctionType
from pathlib import Path
from hashlib import sha256
import sys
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


@lru_cache(maxsize=1)
def _recorder_code(owner, factory_code):
    # Transformers 5.9.0. The verified observer only appends tensor references.
    source = Path(owner.__file__).read_bytes()
    if sha256(source).hexdigest() != (
            "65fa93bcfd2314d2a680c08c3699773f2ffea44340e85cd0e6392698b83b37bb"):
        return None
    module = compile(source, factory_code.co_filename, "exec", dont_inherit=True)
    if not any(type(c) is CodeType and c == factory_code for c in module.co_consts):
        return None
    codes = [c for c in factory_code.co_consts
             if type(c) is CodeType and c.co_name == "output_capturing_hook"]
    return codes[0] if len(codes) == 1 else None


def _passive(hooks):
    if not hooks:
        return True
    try:
        owner = sys.modules.get("transformers.utils.output_capturing")
        factory = owner.install_output_capuring_hook
        if type(factory) is not FunctionType or factory.__globals__ is not vars(owner):
            return False
        code = _recorder_code(owner, factory.__code__)
        if code is None:
            return False
        collector = owner._active_collector
        if type(collector) is not owner.CompileableContextVar:
            return False
        active = collector.get()
        if active is not None and (type(active) is not dict or any(
                type(k) is not str or type(v) is not list for k, v in active.items())):
            return False
        for hook in hooks.values():
            if (type(hook) is not FunctionType or hook.__globals__ is not vars(owner)
                    or hook.__code__ is not code):
                return False
            flag, index, key = (c.cell_contents for c in hook.__closure__)
            if type(flag) is not bool or type(index) is not int or type(key) is not str:
                return False
    except (AttributeError, OSError, TypeError, ValueError, RuntimeError):
        return False
    return True


def _closed(block, base):
    """Inspect registered tensors and observers in one live traversal.

    Only the standard Jittor registries use the combined scan. Include plain
    variables conservatively. Never retain tensors or assume a fixed tree.
    """
    roles = getattr(base, "_var_roles", None)
    combined = (roles is not None and all(
        getattr(getattr(block, name), "__func__", None) is getattr(base, name, None)
        for name in ("modules", "parameters", "buffers")))
    for module in block.modules():
        if (getattr(module, "_forward_pre_hooks", None)
                or not _passive(getattr(module, "_forward_hooks", None))
                or getattr(module, "_backward_hooks", None)
                or getattr(module, "_backward_pre_hooks", None)
                or getattr(module, "_input_backward_hooks", None)
                or getattr(module, "_output_backward_hooks", None)
                or getattr(module, "_full_backward_hooks", None)):
            return False
        if combined:
            reader = getattr(module, "_var_roles", None)
            if getattr(reader, "__func__", None) is not roles:
                combined = False
            elif any(t.requires_grad for _, t, _ in reader()):
                return False
    return combined or not (any(t.requires_grad for t in block.parameters())
                            or any(t.requires_grad for t in block.buffers()))


def _guard(block, torch, counters):
    fn = block.forward

    @wraps(fn)
    def run(*args, **kwargs):
        if not torch.is_grad_enabled():
            counters["already_disabled"] += 1
            return fn(*args, **kwargs)
        if (not _constant(args,torch) or not _constant(kwargs,torch)
                or not _closed(block, getattr(getattr(torch, "nn", None), "Module", None))):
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
    Only verified passive Transformers output recorders may be present.
    Unknown inputs, other hooks and trainable parameters keep the ordinary path.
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
