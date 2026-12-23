import sys
from types import SimpleNamespace
import pytest
import numpy as np
from jittor_transformers_cuda._grid import _positions, _fractional, fractional_grids


class Mask(np.ndarray):
    device="cuda"


class ArrayOps:
    float32=np.float32
    arange=staticmethod(lambda *a,device,dtype:np.arange(*a,dtype=dtype))
    clamp=staticmethod(lambda x,max:np.minimum(x,max))
    bucketize=staticmethod(lambda x,e,right:np.searchsorted(e,x,side="right" if right else "left"))
    where=staticmethod(np.where)
    zeros_like=staticmethod(np.zeros_like)


@pytest.mark.parametrize("s,h,w",[(27,27,27),(24,24,24),(17,11,9),(31,13,29),(16,16,8)])
def test_positions(s,h,w):
    class Tensor(Mask):
        def sum(self,dim):
            return np.asarray(self).sum(axis=dim).astype("f")
    mask=np.zeros((3,s,s),bool).view(Tensor)
    mask[0,:h,:w]=True
    mask[1]=True
    mask[2,:1,:1]=True
    ids=_positions(mask,s,ArrayOps).reshape(mask.shape)
    assert np.array_equal(ids[1],np.arange(s*s).reshape(s,s))
    assert np.all(ids[~mask]==0)
    assert ids[2,0,0]==0
    assert np.all(ids[0,:h,:w] < s*s)


def test_scoped_owner_and_different_formula(monkeypatch):
    import jittor_transformers_cuda._grid as grid
    fake=SimpleNamespace()
    monkeypatch.setitem(sys.modules,"torch",fake)
    monkeypatch.setattr(grid,"torch",fake,raising=False)
    class Other:
        forward=_fractional
    class Negative:
        def forward(self,pixel_values,patch_attention_mask):
            return pixel_values
    a,b=Other(),Negative()
    with fractional_grids(SimpleNamespace(modules=lambda:[a,b])) as counts:
        assert "forward" in vars(a) and "forward" not in vars(b)
        assert counts==dict(grid=0,fallback=0)
    assert "forward" not in vars(a)


def test_imported_torch_module_calls(monkeypatch):
    import inspect
    from types import MethodType
    from jittor_transformers_cuda import _same
    fake=SimpleNamespace()
    monkeypatch.setitem(sys.modules,"torch",fake)
    source="import torch\n"+inspect.getsource(_fractional)
    ns={}
    exec(source,ns)
    assert _same(MethodType(ns["_fractional"],object()),_fractional,fake)
    exec(source.replace("right=True","right=False"),ns)
    assert not _same(MethodType(ns["_fractional"],object()),_fractional,fake)
