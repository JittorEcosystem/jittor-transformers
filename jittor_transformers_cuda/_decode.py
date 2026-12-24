"""Opt-in grouped-query decoding for the ordinary eager attention equation."""
import math
import sys
from contextlib import ExitStack, contextmanager
from functools import wraps
from . import _short
from types import FunctionType
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import torch
    from torch import nn

repeat_kv = None


# Executable shape of the arithmetic used for matching only. No model imports.
def _repeat(x, copies):
    """Repeat adjacent K/V heads."""
    b, h, t, d = x.shape
    if copies == 1:
        return x
    x = x[:, :, None, :, :].expand(b, h, copies, t, d)
    return x.reshape(b, h * copies, t, d)


def _standard(module, query, key, value, attention_mask, scaling, dropout=0., **kwargs):
    keys = repeat_kv(key, module.num_key_value_groups)
    values = repeat_kv(value, module.num_key_value_groups)
    scores = torch.matmul(query, keys.transpose(2, 3)) * scaling
    if attention_mask is not None:
        scores = scores + attention_mask
    scores = nn.functional.softmax(scores, dim=-1, dtype=torch.float32).to(query.dtype)
    scores = nn.functional.dropout(scores, p=dropout, training=module.training)
    output = torch.matmul(scores, values)
    output = output.transpose(1, 2).contiguous()
    return output, scores


def _capped(module, query, key, value, attention_mask, dropout=0., scaling=None, softcap=None, **kwargs):
    if scaling is None:
        scaling = module.head_dim**-0.5
    keys = repeat_kv(key, module.num_key_value_groups)
    values = repeat_kv(value, module.num_key_value_groups)
    scores = torch.matmul(query, keys.transpose(2, 3)) * scaling
    if softcap is not None:
        scores = scores / softcap
        scores = torch.tanh(scores)
        scores = scores * softcap
    if attention_mask is not None:
        scores = scores + attention_mask
    scores = nn.functional.softmax(scores, dim=-1, dtype=torch.float32).to(query.dtype)
    scores = nn.functional.dropout(scores, p=dropout, training=module.training)
    output = torch.matmul(scores, values)
    output = output.transpose(1, 2).contiguous()
    return output, scores


def _matches(fn, template):
    if type(fn) is not FunctionType or fn.__closure__ or hasattr(fn, "__wrapped__"):
        return False
    a, b = fn.__code__, template.__code__
    return (a.co_code == b.co_code and a.co_names == b.co_names
            and a.co_consts[1:] == b.co_consts[1:] and a.co_argcount == b.co_argcount
            and a.co_posonlyargcount == a.co_kwonlyargcount == 0
            and a.co_varnames[5:a.co_argcount] == b.co_varnames[5:b.co_argcount]
            and a.co_flags & 12 == b.co_flags & 12
            and fn.__defaults__ == template.__defaults__)


def _supported(fn, torch):
    if not (_matches(fn, _standard) or _matches(fn, _capped)):
        return False
    env = fn.__globals__
    return (env.get("torch") is torch and env.get("nn") is torch.nn
            and _matches(env.get("repeat_kv"), _repeat))


def eligible(q, k, v, mask, scale, groups, torch):
    if (type(groups) is not int or groups < 2 or type(scale) not in (int, float)
            or not math.isfinite(scale) or q.ndim != 4 or k.ndim != 4
            or q.device.type != "cuda" or any(t.requires_grad or t.dtype != torch.float32
                                               or t.device != q.device for t in (q, k, v))):
        return False
    b, h, n, d = q.shape
    length = k.shape[2]
    if (n != 1 or min(b, h, d, length) <= 0 or h % groups
            or tuple(k.shape) != (b, h // groups, length, d) or tuple(k.shape) != tuple(v.shape)
            or b * h * max(length, d) >= 2**31 or max(length, d) >= 2**31 or k.numel() >= 2**31):
        return False
    return mask is None or (mask.device == q.device and mask.dtype == q.dtype
                            and not mask.requires_grad and mask.ndim <= 4
                            and all(i in (1, j) for i, j in zip(reversed(mask.shape), (length, 1, h, b))))


def grouped(q, k, v, mask, scale, torch, *, jt=None):
    b, h, _, d = q.shape
    count, length = k.shape[1:3]
    # Pack adjacent query heads into rows, without expanding K/V along the head axis.
    rows = q.reshape(b * count, h // count, d)
    keys = k.reshape(b * count, length, d)
    scores = (jt.nn.bmm_transpose(rows, keys) if jt is not None
              else torch.bmm(rows, keys.transpose(1, 2)))
    scores = scores.reshape(b, h, 1, length) * scale
    if mask is not None:
        scores = scores + mask
    probs = torch.nn.functional.softmax(scores, dim=-1, dtype=torch.float32)
    multiply = jt.nn.bmm if jt is not None else torch.bmm
    out = multiply(probs.reshape(b * count, h // count, length), v.reshape(b * count, length, d))
    return out.reshape(b, 1, h, d).contiguous(), probs


def _wrap(original, owners, torch, stats, jt, short):
    repeat = original.__globals__["repeat_kv"]
    env = original.__globals__

    @wraps(original)
    def apply(*args, **kwargs):
        if len(args) != 5 or id(args[0]) not in owners:
            return original(*args, **kwargs)
        module, q, k, v, mask = args
        scale = kwargs.get("scaling")
        if ((short or not module.training) and type(kwargs.get("dropout",0)) in (float,int)
                and kwargs.get("dropout", 0) == 0
                and kwargs.get("softcap") is None and env.get("repeat_kv") is repeat
                and env.get("torch") is torch and env.get("nn") is torch.nn
                and all(isinstance(x, jt.Var) for x in (q, k, v))
                and (mask is None or isinstance(mask, jt.Var))):
            groups=getattr(module,"num_key_value_groups",None)
            if short:
                if (type(scale) in (int,float) and _short.eligible(q,k,v,groups,scale,mask,torch)):
                    stats["short"] += 1
                    return _short.short_attention(q,k,v,groups,scale,mask,torch,jt,repeat)
            elif eligible(q,k,v,mask,scale,groups,torch):
                stats["grouped"] += 1
                return grouped(q,k,v,mask,scale,torch,jt=jt)
        stats["fallback"] += 1
        return original(*args, **kwargs)
    return apply


@contextmanager
def _scope(model, torch, jt, short=False):
    modules = tuple(model.modules())
    owners = {id(m) for m in modules}
    stats = dict(grouped=0, fallback=0, formulas=0)
    if short:
        stats["short"]=0
    def restore(namespace, original, replacement):
        if namespace.eager_attention_forward is not replacement:
            raise RuntimeError("Attention implementation changed inside scope")
        namespace.eager_attention_forward = original
    with ExitStack() as stack:
        for name in {type(m).__module__ for m in modules}:
            namespace = sys.modules.get(name)
            if namespace is None:
                continue
            original = vars(namespace).get("eager_attention_forward")
            if not _supported(original, torch):
                continue
            replacement = _wrap(original, owners, torch, stats, jt, short)
            stack.callback(restore, namespace, original, replacement)
            namespace.eager_attention_forward = replacement
            stats["formulas"] += 1
        yield stats


@contextmanager
def grouped_decode(model):
    """Single-owner scope for frozen, one-token FP32 eager attention."""
    import torch
    import jittor as jt
    from jittor.compat.torch.publication import namespace_owner
    if namespace_owner(torch) is not jt:
        raise RuntimeError("Requires the Jittor torch namespace")
    with _scope(model, torch, jt) as stats:
        yield stats


@contextmanager
def short_attention(model):
    """Opt-in frozen short self-attention. No dropout, no KV extension."""
    import torch
    import jittor as jt
    from jittor.compat.torch.publication import namespace_owner
    if namespace_owner(torch) is not jt:
        raise RuntimeError("Requires the Jittor torch namespace")
    with _scope(model,torch,jt,short=True) as stats:
        yield stats
