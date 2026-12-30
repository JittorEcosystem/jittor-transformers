from types import SimpleNamespace as NS
from functools import partial
from jittor_transformers_cuda._gate import _install,_kind
import pytest


class Module:
    def __call__(self,x):
        return self.forward(x)


class Map(Module):
    bias=None
    weight=NS(requires_grad=False,ndim=2,dtype="f",device=NS(type="cuda"),is_contiguous=lambda:True)
    def forward(self,x):
        return x


nn=NS(Module=Module,Linear=Map,functional=NS(silu=lambda x:x,gelu=lambda x,approximate:x))
torch=NS(nn=nn,float32="f")


class Independent(Module):
    def forward(self,data):
        return nn.functional.silu(data)


class Other(Module):
    def forward(self,data):
        return self.act(data)


class Block(Module):
    def __init__(self):
        self.gate_proj=Map()
        self.up_proj=Map()
        self.down_proj=Map()
        self.act_fn=Independent()

    def forward(self,data):
        y=self.down_proj(self.act_fn(self.gate_proj(data))*self.up_proj(data))
        return y


def test_activation_guard():
    a=Other()
    a.act=partial(nn.functional.gelu,approximate="tanh")
    assert _kind(a,torch)=="gelu"
    a.act.keywords["approximate"]="none"
    assert _kind(a,torch) is None
    assert _kind(Independent(),torch)=="silu"


def test_gate_semantics_and_fallback():
    class Wrong(Block):
        def forward(self,x):
            return self.down_proj(self.act_fn(self.gate_proj(x))+self.up_proj(x))
    class T(float):
        device=NS(type="cuda")
        dtype="f"
        ndim=3
        shape=(2,3,5)
        requires_grad=False
        def numel(self):return 30
        def contiguous(self):return self
    jt=NS(Var=T,code=lambda shape,dtype,args,**kw:NS(detach=lambda:args[0]*args[1]))
    stats=dict(silu=0,fallback=0)
    assert _install(Wrong(),torch,jt,stats) is None
    m=Block()
    run=_install(m,torch,jt,stats)
    x=T(3)
    assert run(x)==9 and stats["silu"]==1
    x.requires_grad=True
    assert run(x)==9
    x.requires_grad=False
    m.act_fn._forward_hooks={0:True}
    assert run(x)==9
    assert _install(m,torch,jt,stats) is None
    m.act_fn._forward_hooks={}
    m.act_fn.forward=lambda x:x+1
    assert run(x)==12 and stats["fallback"]==3


def test_packed_pair_reuses_rows_and_preserves_observers():
    import numpy as np
    class X(np.ndarray):
        _version=0
        requires_grad=False
        device=NS(type="cuda")
        def contiguous(self):return self
        def numel(self):return self.size
        def unsqueeze(self,i):return np.expand_dims(self,i)
        def is_contiguous(self):return self.flags.c_contiguous
        def detach(self):return self
    def data(shape):
        return np.arange(np.prod(shape),dtype='float32').reshape(shape).view(X)
    m=Block()
    for layer in (m.gate_proj,m.up_proj):layer.weight=data((7,3))
    m.down_proj.weight=data((3,7))
    t=NS(nn=nn,float32=np.dtype("float32"))
    seen=[]
    def mul(x,w):
        seen.append(x)
        return x@w.swapaxes(-1,-2)
    jt=NS(Var=X,nn=NS(bmm_transpose=mul),code=lambda shape,dtype,args,**kw:(args[0]*args[1]).reshape(shape))
    stats=dict(silu=0,fallback=0,packed_pairs=0)
    run=_install(m,t,jt,stats,packed=True)
    x=data((2,5,3))
    np.testing.assert_array_equal(run(x),(x@m.gate_proj.weight.T)**2)
    assert len(seen)==2 and seen[0] is seen[1]
    m.up_proj._forward_hooks={0:True}
    np.testing.assert_array_equal(run(x),x*x)
    m.up_proj._forward_hooks={}
    x.requires_grad=True
    np.testing.assert_array_equal(run(x),x*x)
    x.requires_grad=False
    m.gate_proj.weight._version+=1
    np.testing.assert_array_equal(run(x),x*x)
    m.gate_proj.weight=data((7,3))
    np.testing.assert_array_equal(run(x),x*x)
    assert stats==dict(silu=1,fallback=4,packed_pairs=1)
    assert len(seen)==2
