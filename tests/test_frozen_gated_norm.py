from contextlib import contextmanager
from types import SimpleNamespace as NS

import jittor_transformers_cuda as cuda


class Tensor:
    device = NS(type="cuda")
    dtype = "fp32"
    ndim = 3
    shape = (3, 7, 13)
    requires_grad = False

    def numel(self):
        return 273

    def to(self, dtype):
        return self

    def mean(self, *args, **kwargs):
        return self

    pow = __add__ = __mul__ = to


states = []


@contextmanager
def no_grad():
    states.append(False)
    try:
        yield
    finally:
        states.pop()


F = NS(silu=lambda x: x)
torch = NS(float32="fp32", no_grad=no_grad, nn=NS(functional=F),
           rsqrt=lambda x: seen.append(bool(states)) or x)
seen = []


class UnrelatedName:
    variance_epsilon = 1e-5

    def forward(self, v, gate=None):
        old = v.dtype
        v = v.to(torch.float32)
        stat = v.pow(2).mean(-1, keepdim=True)
        v = v * torch.rsqrt(stat + self.variance_epsilon)
        v = self.weight * v.to(old)
        v = v * F.silu(gate.to(torch.float32))
        return v.to(old)


class Wrong(UnrelatedName):
    def forward(self, v, gate=None):
        old = v.dtype
        v = v.to(torch.float32)
        stat = v.pow(2).mean(0, keepdim=True)
        v = v * torch.rsqrt(stat + self.variance_epsilon)
        v = self.weight * v.to(old)
        v = v * F.silu(gate.to(torch.float32))
        return v.to(old)


def test_gated_frozen_and_live_inputs(monkeypatch):
    seen.clear()
    mod = UnrelatedName()
    assert cuda._formula(mod, torch) == "gated"
    assert cuda._formula(Wrong(), torch) is None
    mod.weight = Tensor()
    mod.weight.shape = (13,)
    hits = dict(gated=0, fallback=0)
    call = cuda._wrap(mod, "gated", hits, torch, NS(Var=Tensor), False)
    x, gate = Tensor(), Tensor()
    call(x, gate)
    call(x, gate=gate)
    for t in (x, gate, mod.weight):
        t.requires_grad = True
        call(x, gate)
        t.requires_grad = False
    gate.dtype = "fp16"
    call(x, gate)
    gate.dtype = "fp32"
    gate.shape = (1, 7, 13)
    call(x, gate)
    gate.shape = x.shape
    monkeypatch.setattr(torch.nn, "functional", NS())
    call(x, gate)
    assert seen == [True, True] + [False] * 6
    assert not states
    assert hits == dict(gated=2, fallback=6)
