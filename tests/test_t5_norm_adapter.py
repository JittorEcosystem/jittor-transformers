"""Guard, ownership and dtype routing contracts; not device acceptance."""
import hashlib
import inspect
import sys
import types

import pytest

from jittor_transformers import transformers_t5 as adapter
from jittor_transformers._common import UnsupportedAdapterVersion


@pytest.fixture
def fixture(monkeypatch):
    class Norm:
        weight = types.SimpleNamespace(dtype="float32", shape=(64,))
        variance_epsilon = 1e-6

        def forward(self, hidden_states):
            return "original"

    original = Norm.forward
    calls, changes = [], []
    def functional(*args):
        calls.append(args)
        return "functional"
    torch = types.SimpleNamespace(float32="float32", is_grad_enabled=lambda: False, nn=types.SimpleNamespace(
        functional=types.SimpleNamespace(rms_norm=functional)))
    module = types.SimpleNamespace(T5LayerNorm=Norm, torch=torch)
    monkeypatch.setitem(sys.modules, "transformers", types.SimpleNamespace(__version__="5.9.0"))
    monkeypatch.setattr(adapter, "SOURCE_SHA256", hashlib.sha256(inspect.getsource(original).encode()).hexdigest())
    def replace(owner, name, value, expected):
        assert getattr(owner, name) is expected
        changes.append((owner, name, expected))
        setattr(owner, name, value)
    monkeypatch.setattr(adapter, "replace", replace)
    return module, original, calls, changes


def test_routing_idempotence_and_rollback(fixture):
    module, original, calls, changes = fixture
    assert adapter.patch_t5(module)
    assert not adapter.patch_t5(module)
    norm = module.T5LayerNorm()
    value = types.SimpleNamespace(dtype="float32")
    assert norm.forward(value) == "functional"
    assert calls == [(value, (64,), norm.weight, 1e-6)]
    module.torch.is_grad_enabled = lambda: True
    assert norm.forward(value) == "original"
    module.torch.is_grad_enabled = lambda: False
    for dtype in ("float16", "bfloat16", "float64"):
        assert norm.forward(types.SimpleNamespace(dtype=dtype)) == "original"
        norm.weight = types.SimpleNamespace(dtype=dtype, shape=(64,))
        assert norm.forward(value) == "original"
    class Subclass(module.T5LayerNorm):
        pass
    assert Subclass().forward(value) == "original"
    for owner, name, previous in reversed(changes):
        setattr(owner, name, previous)
    assert module.T5LayerNorm.forward is original


def test_foreign_owner_is_rejected(fixture):
    module, _, _, changes = fixture
    def foreign(self, hidden_states):
        return None
    module.T5LayerNorm.forward = foreign
    with pytest.raises(UnsupportedAdapterVersion, match="source changed"):
        adapter.patch_t5(module)
    assert not changes
    assert module.T5LayerNorm.forward is foreign


def test_version_and_missing_source_are_rejected(fixture, monkeypatch):
    module, _, _, changes = fixture
    monkeypatch.setattr(sys.modules["transformers"], "__version__", "5.13.0")
    with pytest.raises(UnsupportedAdapterVersion, match="supports"):
        adapter.patch_t5(module)
    monkeypatch.setattr(sys.modules["transformers"], "__version__", "5.9.0")
    def unavailable(function):
        raise OSError("source unavailable")
    monkeypatch.setattr(adapter.inspect, "getsource", unavailable)
    with pytest.raises(UnsupportedAdapterVersion, match="source is required"):
        adapter.patch_t5(module)
    assert not changes
