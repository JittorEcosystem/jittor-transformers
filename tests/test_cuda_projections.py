from types import SimpleNamespace as NS
import pytest
from jittor_transformers_cuda._linear import _expansions,_wrap


class T:
    device=NS(type="cuda")
    ndim=2
    dtype="fp32"
    requires_grad=False
    def __init__(self,shape):
        self.shape=shape
        self.ndim=len(shape)
    def is_contiguous(self):return True
    def numel(self):
        import math
        return math.prod(self.shape)


class Linear:
    def __init__(self,n,d):
        self.weight=T((n,d))
        self.bias=None
    def forward(self,*a,**k):return "original"


torch=NS(nn=NS(Linear=Linear),float32="fp32")


@pytest.mark.parametrize("n,d",[(137,41),(512,511),(11776,2048),(6144,1536)])
def test_structure(n,d):
    layers=[Linear(n,d),Linear(d,n),Linear(n,d)]
    parent=NS(children=lambda:iter(layers))
    assert _expansions(parent,torch)==(layers[0],layers[2])
    layers[0].bias=object()
    assert not _expansions(parent,torch)
    layers[0].bias=None
    layers[1].weight.requires_grad=True
    assert not _expansions(parent,torch)


@pytest.mark.parametrize("case",["grad","bias","precision","replace","shape","empty","new_input_grad","size"])
def test_fallback(case):
    layer=Linear(137,41)
    x=T((3,31,41))
    counts=dict(fallback=0,expansion=0)
    fn=_wrap(layer,"expansion",torch,NS(Var=T),counts)
    if case=="grad": layer.weight.requires_grad=True
    if case=="bias": layer.bias=T((137,))
    if case=="precision": x.dtype="fp16"
    if case=="replace": layer.weight=T((137,41))
    if case=="shape": x.shape=(1,2,17)
    if case=="empty": x.shape=(1,0,41)
    if case=="new_input_grad": x.requires_grad=True
    if case=="size": x.shape=(1024,65536,41)
    assert fn(x)=="original" and counts["fallback"]==1


@pytest.mark.parametrize("n,d",[(139,37),(1025,1024)])
def test_standalone(n,d):
    from jittor_transformers_cuda._linear import _single
    layer=Linear(n,d)
    children=[layer,object()]
    parent=NS(children=lambda:iter(children))
    assert _single(parent,torch,None)==(layer,)
    assert not _single(parent,torch,layer)
    children.append(Linear(n,d))
    assert not _single(parent,torch,None)
    children.pop()
    for shape in [(d,n),(n,n)]:
        layer.weight=T(shape)
        assert not _single(parent,torch,None)
    layer.weight=T((n,d))
    layer.weight.requires_grad=True
    assert not _single(parent,torch,None)
    layer.weight.requires_grad=False
    x=T((2,17,d))
    x.requires_grad=True
    fn=_wrap(layer,"single",torch,NS(Var=T),dict(single=0,fallback=0))
    assert fn(x)=="original"


@pytest.mark.parametrize("n,d",[(37,19),(377,376),(901,79)])
def test_wide_map_contract(n,d):
    from jittor_transformers_cuda._linear import _wide
    class Alternate(Linear):
        pass
    layer=Linear(n,d)
    assert _wide(layer,torch,None)
    assert not _wide(layer,torch,layer)
    assert not _wide(Alternate(n,d),torch,None)
    assert not _wide(Linear(d,n),torch,None)
    assert not _wide(Linear(d,d),torch,None)
    layer.bias=T((n,))
    assert not _wide(layer,torch,None)
    layer.bias=None
    layer.weight.requires_grad=True
    assert not _wide(layer,torch,None)
    layer.weight.requires_grad=False
    x=T((3,33,d))
    x.requires_grad=True
    fn=_wrap(layer,"wide",torch,NS(Var=T),dict(wide=0,fallback=0))
    assert fn(x)=="original"


def test_view_refresh_without_caching_inputs():
    layer=Linear(63,29)
    w=layer.weight
    w._version=0
    w.unsqueeze=lambda i:T((1,63,29))
    x=T((1,31,29))
    x.contiguous=lambda:x
    seen=[]
    def bmm(z,v):
        seen.append((z,v))
        return T((1,31,63))
    stats=dict(wide=0,fallback=0)
    fn=_wrap(layer,"wide",torch,NS(Var=T,nn=NS(bmm_transpose=bmm)),stats)
    fn(x)
    y=T((1,37,29))
    y.contiguous=lambda:y
    fn(y)
    assert seen[1][0] is y and seen[0][1] is seen[1][1]
    w._version+=1
    fn(x)
    assert seen[1][1] is not seen[2][1]
    del w._version
    fn(x)
    fn(x)
    assert seen[3][1] is not seen[4][1]
    assert stats["view_reuse"]==1 and stats["view_builds"]==2


def test_nonexpanding_scope(monkeypatch):
    import sys
    from jittor_transformers_cuda._linear import linear_projections
    jt=NS(Var=T)
    for name,module in [("torch",torch),("jittor",jt),("jittor.compat.torch.publication",NS(namespace_owner=lambda _:jt))]:
        monkeypatch.setitem(sys.modules,name,module)
    layers=[Linear(n,37) for n in (37,23,41,31,13,17)]
    layers[3].bias=object()
    layers[4].weight.requires_grad=True
    model=NS(modules=lambda:iter(layers),get_output_embeddings=lambda:layers[-1])
    with linear_projections(model):
        assert not any("forward" in vars(m) for m in layers)
    with linear_projections(model,nonexpanding=True) as counts:
        assert ["forward" in vars(m) for m in layers]==[True,True,False,False,False,False]
        x=T((3,31,37))
        x.requires_grad=True
        assert layers[1].forward(x)=="original"
        assert counts["fallback"]==1
    assert not any("forward" in vars(m) for m in layers)
