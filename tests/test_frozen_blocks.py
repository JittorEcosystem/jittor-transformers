from contextlib import contextmanager
from types import SimpleNamespace as NS
import pytest
from jittor_transformers_cuda._blocks import _guard


class T:
    def __init__(self, train=False):
        self.requires_grad=train


class Block:
    def __init__(self):
        self.params=[T()]
        self.state=[T()]
        self.enabled=True

    def parameters(self): return self.params
    def buffers(self): return self.state
    def modules(self): return [self]
    def forward(self,*a,**kw): return self.enabled

    @contextmanager
    def no_grad(self):
        self.enabled=False
        try:
            yield
        finally:
            self.enabled=True


@pytest.mark.parametrize("change",["unfreeze","adapter","input","buffer","hook","unknown"])
def test_guard_rechecks_state_on_each_forward(change):
    block=Block()
    torch=NS(Tensor=T,is_grad_enabled=lambda:block.enabled,no_grad=block.no_grad)
    counts=dict(frozen=0,fallback=0,already_disabled=0)
    f=_guard(block,torch,counts)
    data={"mask":(T(),None)}
    assert not f(T(),meta=data)
    assert block.enabled
    if change=="input": data["mask"][0].requires_grad=True
    if change=="unfreeze": block.params[0].requires_grad=True
    if change=="adapter": block.params.append(T(True))
    if change=="buffer": block.state[0].requires_grad=True
    if change=="hook": block._forward_hooks={0:object()}
    if change=="unknown": data["cache"]=object()
    assert f(T(),meta=data)
    with block.no_grad():
        assert not f(T(),meta=data)
    assert counts==dict(frozen=1,fallback=1,already_disabled=1)


@pytest.mark.parametrize("case", ["frozen", "weight", "buffer", "plain", "hook", "pre", "override", "custom"])
def test_closed_state_scan(case):
    from jittor_transformers_cuda._blocks import _closed

    class Standard:
        def __init__(self):
            self.nodes = [self]
            self.extra = T()
            self.role = "parameter"

        def modules(self):
            return self.nodes

        def parameters(self):
            return [self.extra]

        def buffers(self):
            return []

        def _var_roles(self):
            return [("extra", self.extra, self.role)]

    block, child = Standard(), Standard()
    assert _closed(block, Standard)
    block.nodes.append(child)
    if case in ("weight", "buffer", "plain"):
        child.role = "parameter" if case == "weight" else case
        child.extra.requires_grad = True
    if case == "hook":
        child._full_backward_hooks = {1: object()}
    if case == "pre":
        child._backward_pre_hooks = {1: object()}
    if case == "override":
        block.buffers = lambda: [T(True)]
    if case == "custom":
        child._var_roles = lambda: []
        block.extra.requires_grad = True
    assert _closed(block, Standard) is (case == "frozen")
