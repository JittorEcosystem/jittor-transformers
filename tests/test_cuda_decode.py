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


@pytest.mark.parametrize("b,h,g,n,width,ok",[(1,8,4,31,64,True),(3,12,3,63,96,True),
    (5,6,1,64,512,True),(1,8,2,65,32,False),(3,12,3,17,65,False),(1,3,2,17,64,False)])
def test_short_guards(b,h,g,n,width,ok):
    q,k=Tensor(b,h,n,width),Tensor(b,h//g,n,width)
    assert d._short.eligible(q,k,k,g,.1,Tensor(b,1,1,n),torch)==ok
    assert not d._short.eligible(q,k,k,g,.1,Tensor(b,1,n+1,n),torch)
    q.requires_grad=True
    assert not d._short.eligible(q,k,k,g,.1,None,torch)


def test_short_no_dropout_even_during_training(monkeypatch):
    class Alternative:
        num_key_value_groups=2
        training=True
    m=Alternative()
    m.modules=lambda:[m]
    ns=sys.modules[__name__]
    monkeypatch.setattr(ns,"eager_attention_forward",function(d._standard),raising=False)
    monkeypatch.setattr(d._short,"short_attention",lambda *args:"short")
    q,k=Tensor(3,4,31,32),Tensor(3,2,31,32)
    with d._scope(m,torch,NS(Var=Tensor),short=True) as stats:
        assert ns.eager_attention_forward(m,q,k,k,None,scaling=.1,dropout=0.)=="short"
        with pytest.raises((TypeError,AttributeError)):
            ns.eager_attention_forward(m,q,k,k,None,scaling=.1,dropout=.2)
        assert stats["short"]==stats["fallback"]==1


@pytest.mark.parametrize("batch,kv,groups,tokens,width", [(1,3,1,5,16),(3,2,3,7,20),(2,1,8,9,256)])
def test_value_product_preserves_head_axis(batch,kv,groups,tokens,width):
    rng=np.random.default_rng(17)
    weights=rng.normal(size=(batch,kv*groups,tokens,tokens)).astype('f')
    v=rng.normal(size=(batch,kv,tokens,width)).astype('f')
    class Input:
        def __init__(self, data):
            self.data, self.shape = data, data.shape

        def contiguous(self):
            return self.data

    class Stub:
        @staticmethod
        def code(shape, dtype, inputs, backend, cuda_src):
            assert shape == (batch, tokens, kv * groups, width)
            assert backend == "cuda" and dtype == "float32"
            assert inputs[0] is weights and inputs[1] is v
            assert "values_by_head" in cuda_src
            return NS(detach=lambda: shape)

    assert d._short._grouped_values(Input(weights), Input(v), Stub) == (
        batch, tokens, kv * groups, width
    )


def test_value_indexing_host_replay(tmp_path):
    """Compile the actual scalar indexing body on CPU, without a CUDA runtime."""
    import ctypes
    import inspect
    import shutil
    import subprocess

    compiler = shutil.which("g++")
    if not compiler:
        pytest.skip("host replay requires g++")
    source = inspect.getsource(d._short._grouped_values)
    kernel = source.split("__global__ void ")[1].split("int h=in0")[0]
    code = """
#include <cmath>
#define __fmaf_rn std::fma
#define __fadd_rn(a,b) ((a)+(b))
struct Index { int x; };
static Index blockIdx{0}, blockDim{128}, threadIdx{0};
extern "C" void """ + kernel + """
extern "C" void replay(float *p,float *v,float *out,int total,int h,int n,int d,int groups){
 for(int i=0;i<total+127;++i){
  blockIdx.x=i/128;
  threadIdx.x=i%128;
  values_by_head(p,v,out,total,h,n,d,groups);
 }
}
"""
    lib = tmp_path / "values.so"
    subprocess.run([compiler, "-std=c++11", "-x", "c++", "-", "-shared", "-fPIC",
                    "-o", str(lib)], input=code, text=True, check=True)
    replay = ctypes.CDLL(str(lib)).replay
    replay.argtypes = [np.ctypeslib.ndpointer(dtype=np.float32, flags="C_CONTIGUOUS")]*3 + [ctypes.c_int]*5
    replay.restype = None
    rng = np.random.default_rng(43)
    for b, kv, g, n, width in [(1,3,1,1,4),(3,2,3,7,20),(2,1,8,9,256),
                                (2,2,2,16,60),(1,2,3,17,64),(1,1,2,64,512)]:
        w = rng.random((b,kv*g,n,n)).astype("f")
        w /= w.sum(-1,keepdims=True)
        v = rng.normal(size=(b,kv,n,width)).astype("f")
        expected = (w.astype("d") @ np.repeat(v.astype("d"),g,axis=1)).swapaxes(1,2)
        buf = np.full(expected.size+127,np.nan,dtype="f")
        replay(w,v,buf,expected.size,kv*g,n,width,g)
        assert np.isnan(buf[expected.size:]).all()
        np.testing.assert_allclose(buf[:expected.size].reshape(expected.shape),expected,
                                   atol=1e-5,rtol=1e-4)
