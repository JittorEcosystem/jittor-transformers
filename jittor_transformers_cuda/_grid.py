"""FP32 fractional patch grids. No global torch or model class changes."""
from contextlib import contextmanager
from functools import wraps


# Formula template for _same, never executed. This mirrors the Transformers
# 5.9.0 fractional vision patch embedding (Hugging Face, Apache-2.0).
def _fractional(self, pixel_values, patch_attention_mask):
    batch, _, h, w = pixel_values.shape
    patches = self.patch_embedding(pixel_values)
    embeddings = patches.flatten(2).transpose(1, 2)
    rows, cols = h // self.patch_size, w // self.patch_size
    edges = torch.arange(1 / self.num_patches_per_side, 1.0, 1 / self.num_patches_per_side, device=pixel_values.device)
    ids = torch.full(size=(batch, rows * cols), fill_value=0, device=pixel_values.device)
    nh = patch_attention_mask[:, :, 0].sum(dim=1)
    nw = patch_attention_mask[:, 0, :].sum(dim=1)
    sh = 1.0 / nh
    sw = 1.0 / nw
    mh = patch_attention_mask.size(1)
    mw = patch_attention_mask.size(2)
    ih = torch.arange(mh, device=ids.device, dtype=torch.float32)
    iw = torch.arange(mw, device=ids.device, dtype=torch.float32)
    y = ih[None, :] * sh[:, None]
    x = iw[None, :] * sw[:, None]
    y = torch.clamp(y, max=(1.0 - 1e-6))
    x = torch.clamp(x, max=(1.0 - 1e-6))
    y = y.to(pixel_values.dtype)
    x = x.to(pixel_values.dtype)
    by = torch.bucketize(y, edges, right=True)
    bx = torch.bucketize(x, edges, right=True)
    pos = by[:, :, None] * self.num_patches_per_side + bx[:, None, :]
    pos = pos.reshape(batch, -1)
    ids[patch_attention_mask.view(batch, -1)] = pos[patch_attention_mask.view(batch, -1)]
    embeddings = embeddings + self.position_embedding(ids)
    return embeddings


def _positions(mask, side, torch):
    # A possible endpoint at 1.0 cannot affect clamped coordinates.
    edges=torch.arange(1,side,device=mask.device,dtype=torch.float32)*(1.0/side)
    def axis(n,length):
        i=torch.arange(n,device=mask.device,dtype=torch.float32)
        coords=i[None,:]*(1.0/length)[:,None]
        return torch.bucketize(torch.clamp(coords,max=1.0-1e-6),edges,right=True)
    batch,h,w=mask.shape
    rows=axis(h,mask[:,:,0].sum(dim=1))
    cols=axis(w,mask[:,0,:].sum(dim=1))
    ids=rows[:,:,None]*side+cols[:,None,:]
    return torch.where(mask,ids,torch.zeros_like(ids)).reshape(batch,-1)


def _wrap(module,torch,stats):
    original=module.forward
    @wraps(original)
    def run(pixel_values,patch_attention_mask):
        x,m=pixel_values,patch_attention_mask
        p,n=module.patch_size,module.num_patches_per_side
        if (type(p) is not int or p<=0 or type(n) is not int or not 1<n<2**16
                or x.device.type!="cuda" or x.dtype!=torch.float32 or m.dtype!=torch.bool
                or x.device!=m.device or len(x.shape)!=4 or min(x.shape)<1
                or tuple(m.shape)!=(x.shape[0],x.shape[2]//p,x.shape[3]//p)
                or min(m.shape)<1 or not m[:,0,0].all().item()):
            stats["fallback"]+=1
            return original(x,m)
        patches=module.patch_embedding(x).flatten(2).transpose(1,2)
        stats["grid"]+=1
        return patches+module.position_embedding(_positions(m,n,torch))
    return run


@contextmanager
def fractional_grids(model):
    """Scope corrected FP32 positions to matching CUDA vision embeddings."""
    import torch
    from . import _same
    installed=[]
    stats=dict(grid=0,fallback=0)
    try:
        for m in model.modules():
            if ("forward" not in vars(m) and _same(getattr(m,"forward",None),_fractional,torch)
                    and m.forward.__code__.co_varnames[1:3]==("pixel_values","patch_attention_mask")):
                run=_wrap(m,torch,stats)
                setattr(m,"forward",run)
                installed.append((m,run))
        yield stats
    finally:
        changed=False
        for m,run in reversed(installed):
            if vars(m).get("forward") is run:
                delattr(m,"forward")
            else:
                changed=True
        if changed:
            raise RuntimeError("Patch embedding forward owner changed")
