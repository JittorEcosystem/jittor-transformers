from collections import UserDict
from types import SimpleNamespace as NS
from jittor_transformers_cuda._blocks import _constant
import pytest


@pytest.mark.parametrize("mapping",[dict,UserDict])
def test_live_shared_state(mapping):
    class Tensor:
        requires_grad=False
    torch=NS(Tensor=Tensor)
    k,v=Tensor(),Tensor()
    state=mapping({"shared":(k,v)})
    assert _constant(dict(state=state),torch)
    v.requires_grad=True
    assert not _constant(dict(state=state),torch)
    v.requires_grad=False
    state["child"]=state
    assert not _constant(state,torch)


def test_no_unknown_state():
    class Other(UserDict):pass
    torch=NS(Tensor=bytes)
    x=UserDict()
    x.hidden=object()
    for obj in (Other(),x,UserDict({1:"value"}),UserDict(key=object())):
        assert not _constant(obj,torch)
