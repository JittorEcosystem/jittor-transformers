"""Gemma 4 RMSNorm route, ownership and rollback contracts; not device acceptance."""
import hashlib
import inspect
import sys
import types

import pytest

from jittor_transformers import transformers_gemma4 as adapter
from jittor_transformers._common import UnsupportedAdapterVersion


def merge_with_config_defaults(function):
    return function


def can_return_tuple(function):
    return function


def auto_docstring(function):
    return function


class ModelForwardTemplate:
    @merge_with_config_defaults
    @can_return_tuple
    @auto_docstring
    def forward(
        self,
        input_ids,
        inputs_embeds,
        image_mask,
        image_features,
        torch_compilable_check,
    ):
        multimodal_mask = image_mask
        if input_ids is not None:
            llm_input_ids = input_ids.clone()
            llm_input_ids[multimodal_mask] = self.config.text_config.pad_token_id
        if image_features is not None:
            n_image_tokens = image_mask.sum()
            image_mask = image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)
            torch_compilable_check(
                inputs_embeds[image_mask].numel() == image_features.numel(),
                f"Image features and image tokens do not match, tokens: {n_image_tokens}, features:"
                f" {image_features.shape[0]}",
            )
        return image_mask, llm_input_ids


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

    class Model:
        def forward(self, *args, **kwargs):
            return ("model", args, kwargs)

    original_model = Model.forward
    calls, changes = [], []

    def functional(*args):
        calls.append(args)
        return "functional"

    torch = types.SimpleNamespace(
        float32="float32",
        nn=types.SimpleNamespace(functional=types.SimpleNamespace(rms_norm=functional)),
    )
    module = types.SimpleNamespace(Gemma4RMSNorm=Norm, Gemma4Model=Model, torch=torch)
    monkeypatch.setitem(sys.modules, "transformers", types.SimpleNamespace(__version__="5.9.0"))
    monkeypatch.setattr(adapter, "SOURCE_SHA256", {
        "forward": hashlib.sha256(inspect.getsource(original).encode()).hexdigest(),
        "_norm": hashlib.sha256(inspect.getsource(original_norm).encode()).hexdigest(),
    })

    def compile_model_forward(function, module_globals):
        assert function is original_model
        assert module_globals is vars(module)

        def model_forward(self, *args, **kwargs):
            return ("patched-model", args, kwargs)

        model_forward._jittor_transformers_gemma4_static_image_check = True
        model_forward._jittor_original = function
        return model_forward

    monkeypatch.setattr(adapter, "_compile_model_forward", compile_model_forward)

    def replace(owner, name, value, expected):
        assert getattr(owner, name) is expected
        changes.append((owner, name, expected))
        setattr(owner, name, value)

    monkeypatch.setattr(adapter, "replace", replace)
    return module, original, original_norm, original_model, calls, changes


def tensor(dtype="float32", shape=(2, 64)):
    return types.SimpleNamespace(dtype=dtype, shape=shape)


def test_training_route_is_idempotent_and_strictly_scoped(fixture):
    module, original, original_norm, original_model, calls, changes = fixture
    assert adapter.patch_gemma4(module)
    assert not adapter.patch_gemma4(module)
    assert module.Gemma4Model().forward()[0] == "patched-model"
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
    assert module.Gemma4Model.forward is original_model


def test_foreign_owner_and_version_are_rejected(fixture, monkeypatch):
    module, original, _, _, _, changes = fixture

    def foreign(self, hidden_states):
        return None

    module.Gemma4RMSNorm.forward = foreign
    with pytest.raises(UnsupportedAdapterVersion, match="source changed"):
        adapter.patch_gemma4(module)
    assert not changes
    module.Gemma4RMSNorm.forward = original
    monkeypatch.setattr(sys.modules["transformers"], "__version__", "5.13.0")
    with pytest.raises(UnsupportedAdapterVersion, match="supports"):
        adapter.patch_gemma4(module)
    assert not changes


def test_model_forward_rewrites_only_the_shape_check(monkeypatch):
    original = ModelForwardTemplate.forward
    monkeypatch.setitem(
        adapter.SOURCE_SHA256,
        "model_forward",
        hashlib.sha256(inspect.getsource(original).encode()).hexdigest(),
    )
    torch = types.SimpleNamespace(where=lambda condition, pad, values: values)
    globals_with_torch = dict(original.__globals__, torch=torch)
    patched = adapter._compile_model_forward(original, globals_with_torch)

    class Inputs:
        shape = (2, 5, 4)
        device = "cuda"

        def __getitem__(self, _):
            raise AssertionError("the fixed-shape check must not index embeddings")

    class InputIds:
        def clone(self):
            return self

        def __setitem__(self, *_):
            raise AssertionError("the fixed-shape path must not use indexed assignment")

    class Mask:
        def sum(self):
            return 2

        def unsqueeze(self, _):
            return self

        def expand_as(self, _):
            return self

        def to(self, _):
            return self

    image_features = types.SimpleNamespace(numel=lambda: 8, shape=(2, 4))
    checks = []
    mask = Mask()
    input_ids = InputIds()
    result = patched(
        types.SimpleNamespace(config=types.SimpleNamespace(text_config=types.SimpleNamespace(pad_token_id=0))),
        input_ids,
        Inputs(),
        mask,
        image_features,
        lambda condition, message: checks.append((condition, message)),
    )
    assert result == (mask, input_ids)
    assert checks == [(True, "Image features and image tokens do not match, tokens: 2, features: 2")]
