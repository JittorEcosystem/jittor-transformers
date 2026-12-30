"""Trainer FLOP telemetry cache, ownership and rollback contracts."""
import hashlib
import inspect
import sys
import types

import pytest

from jittor_transformers import transformers_trainer as adapter
from jittor_transformers._common import UnsupportedAdapterVersion


@pytest.fixture
def fixture(monkeypatch):
    class Trainer:
        def floating_point_ops(self, inputs):
            if (main_input := getattr(self.model, "main_input_name", "input_ids")) in inputs and hasattr(
                self.model, "num_parameters"
            ):
                return 6 * inputs[main_input].numel() * self.model.num_parameters(exclude_embeddings=True)
            return 0

    original = Trainer.floating_point_ops
    changes = []
    module = types.SimpleNamespace(Trainer=Trainer)
    monkeypatch.setitem(sys.modules, "transformers", types.SimpleNamespace(__version__="5.9.0"))
    monkeypatch.setattr(
        adapter,
        "SOURCE_SHA256",
        hashlib.sha256(inspect.getsource(original).encode("utf-8")).hexdigest(),
    )

    def replace(owner, name, value, expected):
        assert getattr(owner, name) is expected
        changes.append((owner, name, expected))
        setattr(owner, name, value)

    monkeypatch.setattr(adapter, "replace", replace)
    return module, original, changes


class Model:
    main_input_name = "tokens"

    def __init__(self, parameters):
        self.parameters = parameters
        self.calls = 0

    def num_parameters(self, *, exclude_embeddings):
        assert exclude_embeddings is True
        self.calls += 1
        return self.parameters


class Tensor:
    def __init__(self, elements):
        self.elements = elements

    def numel(self):
        return self.elements


def test_count_is_cached_and_model_replacement_invalidates(fixture):
    module, original, changes = fixture
    assert adapter.patch_trainer(module)
    assert not adapter.patch_trainer(module)
    trainer = module.Trainer()
    trainer.model = Model(10)

    assert trainer.floating_point_ops({"tokens": Tensor(3)}) == 180
    assert trainer.floating_point_ops({"tokens": Tensor(5)}) == 300
    assert trainer.model.calls == 1

    previous = trainer.model
    trainer.model = Model(7)
    assert trainer.floating_point_ops({"tokens": Tensor(2)}) == 84
    assert previous.calls == 1
    assert trainer.model.calls == 1
    assert trainer.floating_point_ops({"labels": Tensor(2)}) == 0
    assert trainer.model.calls == 1

    for owner, name, value in reversed(changes):
        setattr(owner, name, value)
    assert module.Trainer.floating_point_ops is original


def test_foreign_owner_and_version_are_rejected(fixture, monkeypatch):
    module, original, changes = fixture

    def foreign(self, inputs):
        return 0

    module.Trainer.floating_point_ops = foreign
    with pytest.raises(UnsupportedAdapterVersion, match="source changed"):
        adapter.patch_trainer(module)
    assert not changes
    module.Trainer.floating_point_ops = original
    monkeypatch.setattr(sys.modules["transformers"], "__version__", "5.13.0")
    with pytest.raises(UnsupportedAdapterVersion, match="supports"):
        adapter.patch_trainer(module)
    assert not changes
