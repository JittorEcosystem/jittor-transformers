from types import FunctionType, SimpleNamespace as NS
import sys

import numpy as np
import pytest
from jittor_transformers_cuda import _decode as d


class Tensor:
    device=NS(type="cuda")
    requires_grad=False
    dtype="fp32"
    def __init__(self,*dims):
        self.shape=dims
        self.ndim=len(dims)
    def numel(self):
        return int(np.prod(self.shape))


torch=NS(nn=NS(),float32="fp32")


def function(template):
    return FunctionType(template.__code__,dict(torch=torch,nn=torch.nn,repeat_kv=d._repeat),
                        "renamed",template.__defaults__)


@pytest.mark.parametrize("template",[d._standard,d._capped])
def test_dispatch(template,monkeypatch):
    class Unseen:
        num_key_value_groups=3
        training=False
    instance=Unseen()
    instance.modules=lambda:[instance]
    ns=sys.modules[__name__]
    orig=function(template)
    assert d._supported(orig,torch)
    monkeypatch.setattr(ns,"eager_attention_forward",orig,raising=False)
    monkeypatch.setattr(d,"grouped",lambda *a,**kw:"selected")
    with d._scope(instance,torch,NS(Var=Tensor)) as stats:
        args=[instance,Tensor(3,12,1,33),Tensor(3,4,65,33),Tensor(3,4,65,33),Tensor(3,1,1,65)]
        assert ns.eager_attention_forward(*args,scaling=.125)=="selected"
        assert stats==dict(grouped=1,formulas=1,fallback=0)
    assert ns.eager_attention_forward is orig
    orig.__globals__["repeat_kv"]=lambda x,g:x
    assert not d._supported(orig,torch)


@pytest.mark.parametrize("mask",[None,(17,),(1,17),(3,1,1,17),(1,6,1,1),(3,6,1,17)])
def test_broadcast(mask):
    q,k=Tensor(3,6,1,32),Tensor(3,2,17,32)
    assert d.eligible(q,k,k,None if mask is None else Tensor(*mask),.5,3,torch)


@pytest.mark.parametrize("change",["query_length","gradient","dtype","mask","mask_type","mask_grad",
                                    "groups","key_heads","empty","value_width","scale","device"])
def test_fallback(change):
    q,k,v,m,g,s=Tensor(1,6,1,16),Tensor(1,2,8,16),Tensor(1,2,8,16),Tensor(1,1,1,8),3,.125
    if change=="query_length": q=Tensor(1,6,2,16)
    if change=="gradient": q.requires_grad=True
    if change=="dtype": v.dtype="bf16"
    if change=="mask": m=Tensor(2,1,1,8)
    if change=="mask_type": m.dtype="bool"
    if change=="mask_grad": m.requires_grad=True
    if change=="groups": g=4
    if change=="key_heads": k=Tensor(1,3,8,16)
    if change=="empty": q=Tensor(0,6,1,16)
    if change=="value_width": v=Tensor(1,2,8,32)
    if change=="scale": s=float('inf')
    if change=="device": q.device=NS(type="cpu")
    assert not d.eligible(q,k,v,m,s,g,torch)


@pytest.mark.parametrize("b,h,g,n,w",[(1,2,2,31,17),(3,12,3,63,32),(5,8,4,257,65)])
def test_grouped_without_expansion(b,h,g,n,w):
    class Array(np.ndarray):
        def contiguous(self):
            return np.ascontiguousarray(self).view(Array)
    def softmax(x,dim,dtype):
        unnormalized=np.exp(x-x.max(axis=dim,keepdims=True))
        return unnormalized/unnormalized.sum(axis=dim,keepdims=True)
    rng=np.random.default_rng(0)
    q,k,v,mask=[rng.standard_normal(s,dtype="f").view(Array) for s in
                [(b,h,1,w),(b,h//g,n,w),(b,h//g,n,w),(b,1,1,n)]]
    api=NS(float32="fp32",nn=NS(functional=NS(softmax=softmax)))
    jt=NS(nn=NS(bmm_transpose=lambda a,z:a@z.swapaxes(-1,-2),bmm=np.matmul))
    output,prob=d.grouped(q,k,v,mask,.125,api,jt=jt)
    ref=softmax((q@k.repeat(g,axis=1).swapaxes(-1,-2))*.125+mask,-1,None)
    np.testing.assert_allclose(prob,ref,atol=1e-5,rtol=1e-4)
    np.testing.assert_allclose(output,(ref@v.repeat(g,axis=1)).swapaxes(1,2),atol=1e-5,rtol=1e-4)
