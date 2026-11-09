"""Ownership and rollback of the integration's private operator mapping."""
import types
from unittest import mock
import pytest

from jittor_transformers import custom_ops
from jittor_transformers._common import UnsupportedAdapterVersion


def test_operator_registry_install_is_idempotent_and_preserves_other_owners():
    other = lambda value: value
    original = {"other::operation": other}
    module = types.SimpleNamespace(_CUSTOM_OP_OVERRIDES=original)
    changes = []
    def replace(owner, name, value, expected):
        assert getattr(owner, name) is expected
        changes.append((owner, name, expected))
        setattr(owner, name, value)
    with mock.patch.object(custom_ops, "replace", replace):
        assert custom_ops.patch_custom_ops(module)
        assert not custom_ops.patch_custom_ops(module)
    assert module._CUSTOM_OP_OVERRIDES["other::operation"] is other
    assert original == {"other::operation": other}
    for owner, name, previous in reversed(changes):
        setattr(owner, name, previous)
    assert module._CUSTOM_OP_OVERRIDES is original


def test_operator_mapping_refuses_another_owner():
    owner = lambda *args: None
    module = types.SimpleNamespace(_CUSTOM_OP_OVERRIDES={"transformers::grouped_mm_fallback": owner})
    with pytest.raises(UnsupportedAdapterVersion, match="another owner"):
        custom_ops.patch_custom_ops(module)
    assert module._CUSTOM_OP_OVERRIDES["transformers::grouped_mm_fallback"] is owner


def test_existing_published_core_owner_is_preserved():
    owner = lambda *args: None
    mapping = {"transformers::grouped_mm_fallback": owner}
    module = types.SimpleNamespace(_CUSTOM_OP_OVERRIDES=mapping,
                                   _transformers_grouped_mm_fallback=owner)
    assert not custom_ops.patch_custom_ops(module)
    assert module._CUSTOM_OP_OVERRIDES is mapping
    foreign = lambda *args: None
    mapping["transformers::grouped_mm_fallback"] = foreign
    with pytest.raises(UnsupportedAdapterVersion, match="another owner"):
        custom_ops.patch_custom_ops(module)
    assert mapping["transformers::grouped_mm_fallback"] is foreign


def test_operator_execution_rejects_an_unadmitted_upstream_before_computing():
    fake = types.ModuleType("transformers")
    fake.__version__ = "0.0.0"
    with mock.patch.dict("sys.modules", {"transformers": fake}):
        with pytest.raises(UnsupportedAdapterVersion):
            custom_ops.grouped_mm(None, None, None)
