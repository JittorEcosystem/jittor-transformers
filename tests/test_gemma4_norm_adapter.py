"""Gemma 4 RMSNorm route, ownership and rollback contracts; not device acceptance."""
import hashlib
import inspect
import sys
import types

import pytest

from jittor_transformers import transformers_gemma4 as adapter
from jittor_transformers._common import UnsupportedAdapterVersion


@pytest.fixture
def fixture(monkeypatch):
    class Norm:
        with_scale = True
        weight = types.SimpleNamespace(dtype="float32", shape=(64,))
        eps = 1e-6

        def _norm(self, hidden_states):
            return ("norm", hidden_states)

        def forward(self, hidden_states):
            return ("original", hidden_states)

    original = Norm.forward
    original_norm = Norm._norm
    calls, changes = [], []

    def functional(*args):
        calls.append(args)
        return "functional"

    torch = types.SimpleNamespace(
        float32="float32",
        nn=types.SimpleNamespace(functional=types.SimpleNamespace(rms_norm=functional)),
    )
    module = types.SimpleNamespace(Gemma4RMSNorm=Norm, torch=torch)
    monkeypatch.setitem(sys.modules, "transformers", types.SimpleNamespace(__version__="5.9.0"))
    monkeypatch.setattr(adapter, "SOURCE_SHA256", {
        "forward": hashlib.sha256(inspect.getsource(original).encode()).hexdigest(),
        "_norm": hashlib.sha256(inspect.getsource(original_norm).encode()).hexdigest(),
    })

    def replace(owner, name, value, expected):
        assert getattr(owner, name) is expected
        changes.append((owner, name, expected))
        setattr(owner, name, value)

    monkeypatch.setattr(adapter, "replace", replace)
    return module, original, original_norm, calls, changes


def tensor(dtype="float32", shape=(2, 64)):
    return types.SimpleNamespace(dtype=dtype, shape=shape)


def test_training_route_is_idempotent_and_strictly_scoped(fixture):
    module, original, original_norm, calls, changes = fixture
    assert adapter.patch_gemma4(module)
    assert not adapter.patch_gemma4(module)
    norm = module.Gemma4RMSNorm()
    value = tensor()
    assert norm.forward(value) == "functional"
    assert calls == [(value, (64,), norm.weight, 1e-6)]

    norm.weight = tensor("bfloat16", (64,))
    assert norm.forward(value)[0] == "original"
    norm.weight = tensor("float32", (64,))
    assert norm.forward(tensor("bfloat16"))[0] == "original"
    norm.with_scale = False
    assert norm.forward(value) == "functional"
    assert calls[-1] == (value, (64,), None, 1e-6)

    class Subclass(module.Gemma4RMSNorm):
        pass

    assert Subclass().forward(value)[0] == "original"
    module.Gemma4RMSNorm._norm = lambda self, hidden_states: hidden_states
    assert norm.forward(value)[0] == "original"
    module.Gemma4RMSNorm._norm = original_norm
    for owner, name, previous in reversed(changes):
        setattr(owner, name, previous)
    assert module.Gemma4RMSNorm.forward is original


def test_foreign_owner_and_version_are_rejected(fixture, monkeypatch):
    module, _, _, _, changes = fixture

    def foreign(self, hidden_states):
        return None

    module.Gemma4RMSNorm.forward = foreign
    with pytest.raises(UnsupportedAdapterVersion, match="source changed"):
        adapter.patch_gemma4(module)
    assert not changes
    module.Gemma4RMSNorm.forward = fixture[1]
    monkeypatch.setattr(sys.modules["transformers"], "__version__", "5.13.0")
    with pytest.raises(UnsupportedAdapterVersion, match="supports"):
        adapter.patch_gemma4(module)
    assert not changes
