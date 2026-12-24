"""In-batch reuse for a caller-declared deterministic, row-independent vision encoder."""
from contextlib import contextmanager
from functools import wraps


def _eligible(encoder,x,mask,options,torch,packed_positions=False):
    config=getattr(encoder,"config",None)
    if (options.get("return_dict",getattr(config,"return_dict",None)) is not True or
            any(options.get(k,getattr(config,k,False)) is not False
                for k in ("output_hidden_states","output_attentions")) or
            any(k!="return_dict" and (k not in ("output_hidden_states","output_attentions")
                or v is not False) for k,v in options.items())
            or not isinstance(x,torch.Tensor) or not isinstance(mask,torch.Tensor)
            or x.device.type!="cuda" or mask.device!=x.device or x.dtype!=torch.float32
            or x.requires_grad or mask.requires_grad
            or x.ndim!=(3 if packed_positions else 4) or mask.ndim!=3 or min(x.shape)<=0 or min(mask.shape)<=0
            or x.shape[0]!=mask.shape[0] or x.shape[0]%2):
        return False
    if packed_positions:
        if mask.dtype!=torch.int64 or mask.shape[1]!=x.shape[1] or mask.shape[2]!=2:
            return False
    elif mask.dtype!=torch.bool:
        return False
    if any(t.requires_grad for t in encoder.parameters()) or any(t.requires_grad for t in encoder.buffers()):
        return False
    for m in encoder.modules():
        if (any(getattr(m,key,None) for key in ("_forward_hooks","_forward_pre_hooks","_backward_hooks",
                                                "_input_backward_hooks","_output_backward_hooks"))
                or (m.training and (getattr(m,"p",0) or getattr(m,"track_running_stats",False)
                   or getattr(m,"dropout_p",0) or getattr(m,"attention_dropout",0)
                   or getattr(getattr(m,"config",None),"attention_dropout",0)))):
            return False
    half=x.shape[0]//2
    return bool(((x[:half]==x[half:]).all() & (mask[:half]==mask[half:]).all()).item())


def _grid_prefix(rows, side):
    """Return the shared prefix covering complete, row-major pooling blocks."""
    import numpy as np
    if (type(side) is not int or side < 2 or rows.ndim != 3 or rows.shape[2] != 2
            or rows.dtype != np.int64 or not rows.shape[0] or rows.shape[1] % (side*side)):
        return None
    limit=0
    for xy in rows:
        count=int((xy[:,0]>=0).sum())
        if not count or count % (side*side) or (xy[count:]!=-1).any():
            return None
        width=int(xy[:count,0].max())+1
        if width<=0 or width>count or width%side or count%(side*width):
            return None
        offsets=np.arange(count)
        if not (np.array_equal(xy[:count,0],offsets%width)
                and np.array_equal(xy[:count,1],offsets//width)):
            return None
        limit=max(limit,count)
    return limit


def _wrap(encoder,torch,stats,*,packed_positions=False,trim_padding=False):
    key="pixel_position_ids" if packed_positions else "patch_attention_mask"
    original=encoder.forward
    @wraps(original)
    def run(*args,**kwargs):
        def fallback():
            stats["fallback"]+=1
            return original(*args,**kwargs)
        if args or not {"pixel_values",key}<=kwargs.keys():
            return fallback()
        options=dict(kwargs)
        x=options.pop("pixel_values")
        mask=options.pop(key)
        if not _eligible(encoder,x,mask,options,torch,packed_positions=packed_positions):
            return fallback()
        n=x.shape[0]//2
        with torch.no_grad():
            images,positions=x[:n],mask[:n]
            if trim_padding:
                side=getattr(getattr(encoder,"config",None),"pooling_kernel_size",None)
                limit=_grid_prefix(positions.detach().cpu().numpy(),side)
                if limit is not None and limit<x.shape[1]:
                    images=images[:,:limit].contiguous()
                    positions=positions[:,:limit].contiguous()
                    stats["trimmed_patches"]+=n*(x.shape[1]-limit)
                else:
                    stats["untrimmed"]+=1
            output=original(pixel_values=images,**{key:positions},**options)
            if (not hasattr(output,"keys") or tuple(output.keys())!=("last_hidden_state",)
                    or not hasattr(output,"last_hidden_state")):
                raise ValueError("Expected only a batched last_hidden_state")
            states=output.last_hidden_state
            if packed_positions:
                if states.ndim!=2 or min(states.shape)<=0:
                    raise ValueError("Expected concatenated image tokens")
            elif states.shape[0]!=n:
                raise ValueError("Expected batched image states")
            output.last_hidden_state=torch.cat((states,states),dim=0)
            if output["last_hidden_state"] is not output.last_hidden_state:
                output["last_hidden_state"]=output.last_hidden_state
        stats["calls"]+=1
        stats["images_saved"]+=n
        return output
    return run


@contextmanager
def paired_vision(encoder,*,packed_positions=False,trim_padding=False):
    """For deterministic frozen encoders returning only last_hidden_state.

    Requires no row interactions, random operations, state mutation, external
    trainable captures or grad-mode dependence. No reuse between calls.
    packed_positions requires independent variable-length token sequences
    concatenated along axis zero in input order, with no cross-row padding.
    trim_padding additionally requires invariance to trailing (-1,-1) patches
    and square pooling specified by config.pooling_kernel_size.
    """
    if type(trim_padding) is not bool or (trim_padding and not packed_positions):
        raise ValueError("Trimming requires packed positions")
    if type(packed_positions) is not bool:
        raise TypeError("packed_positions must be boolean")
    import torch
    import jittor as jt
    from jittor.compat.torch.publication import namespace_owner
    if namespace_owner(torch) is not jt or "forward" in vars(encoder):
        raise ValueError("Requires an unmodified encoder and Jittor torch")
    stats=dict(calls=0,fallback=0,images_saved=0)
    if trim_padding:
        stats.update(trimmed_patches=0,untrimmed=0)
    fn=_wrap(encoder,torch,stats,packed_positions=packed_positions,trim_padding=trim_padding)
    encoder.forward=fn
    try:
        yield stats
    finally:
        if vars(encoder).get("forward") is not fn:
            raise RuntimeError("Vision encoder ownership changed")
        delattr(encoder,"forward")
