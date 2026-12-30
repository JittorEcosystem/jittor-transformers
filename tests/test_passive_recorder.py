"""Only the pinned observer may collect references in a frozen block."""
from types import ModuleType, FunctionType
import sys
import pytest
from jittor_transformers_cuda import _blocks


@pytest.fixture
def recorder(monkeypatch, tmp_path):
    name = "transformers.utils.output_capturing"
    owner = ModuleType(name)
    monkeypatch.setitem(sys.modules, name, owner)
    source = b"""
class CompileableContextVar:
    def __init__(self):
        self.active = {"hidden_states": []}
    def get(self):
        return self.active
_active_collector = CompileableContextVar()
def install_output_capuring_hook(key, index=0, capture_initial_hidden_state=True):
    def output_capturing_hook():
        return capture_initial_hidden_state, index, key
    return output_capturing_hook
"""
    path = tmp_path/"recorder.py"
    path.write_bytes(source)
    owner.__file__ = str(path)
    exec(compile(source, str(path), "exec", dont_inherit=True), vars(owner))
    hook = owner.install_output_capuring_hook("hidden_states")
    assert not _blocks._passive({1:hook})
    _blocks._recorder_code.cache_clear()
    class Pinned:
        def hexdigest(self):
            return "65fa93bcfd2314d2a680c08c3699773f2ffea44340e85cd0e6392698b83b37bb"
    monkeypatch.setattr(_blocks, "sha256", lambda b: Pinned())
    yield owner, hook
    _blocks._recorder_code.cache_clear()


@pytest.mark.parametrize("bad", ["custom", "same_name", "foreign", "collector", "sink", "closure", "factory"])
def test_only_recorder_hooks(recorder, bad):
    owner, hook = recorder
    hooks = {0: hook}
    assert _blocks._passive(hooks)
    owner._active_collector.active = None
    assert _blocks._passive(hooks)
    if bad == "custom":
        hooks[1] = lambda *a: None
    if bad == "same_name":
        exec("def output_capturing_hook(): pass", vars(owner))
        hooks[0] = owner.output_capturing_hook
    if bad == "foreign":
        hooks[0] = FunctionType(hook.__code__, {}, closure=hook.__closure__)
    if bad == "collector":
        owner._active_collector = object()
    if bad == "sink":
        owner._active_collector.active = {"hidden_states": object()}
    if bad == "closure":
        hooks[0] = owner.install_output_capuring_hook(object())
    if bad == "factory":
        exec("def install_output_capuring_hook(): pass", vars(owner))
    assert not _blocks._passive(hooks)
