from types import SimpleNamespace as NS
import sys
import pytest


@pytest.mark.parametrize("install", [True, False])
def test_only_accepted_gate_inputs_reserved(monkeypatch, install):
    from jittor_transformers_cuda import _gate, _linear
    jt = object()
    monkeypatch.setitem(sys.modules, "torch", NS())
    monkeypatch.setitem(sys.modules, "jittor", jt)
    monkeypatch.setitem(sys.modules, "jittor.compat.torch.publication", NS(namespace_owner=lambda torch: jt))
    a, b, wide, head = (NS() for _ in range(4))
    block = NS(gate_proj=a, up_proj=b)
    model = NS(modules=lambda: [block, wide, a, b, a, head], get_output_embeddings=lambda:head)
    monkeypatch.setattr(_gate, "_install", lambda m,*args,**kw: object() if m is block and install else None)
    monkeypatch.setattr(_linear, "_expansions", lambda m,t: (a,b) if m is block else ())
    monkeypatch.setattr(_linear, "_single", lambda *a: ())
    monkeypatch.setattr(_linear, "_wide", lambda m,t,h: m is wide)
    monkeypatch.setattr(_linear, "_plain", lambda m,t: m is head)
    monkeypatch.setattr(_linear, "_wrap", lambda m,mode,*a:mode)
    with pytest.raises(RuntimeError, match="abort"):
        with _gate.packed_expansions(model,readout=True) as (gates,projections):
            assert gates["installed"] == int(install)
            assert ("forward" in vars(block)) == install
            assert all(("forward" not in vars(m)) == install for m in (a,b))
            assert wide.forward == "wide" and head.forward == "readout"
            raise RuntimeError("abort")
    assert all("forward" not in vars(m) for m in model.modules())
