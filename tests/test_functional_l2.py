from concurrent.futures import ThreadPoolExecutor
from types import ModuleType, SimpleNamespace
import asyncio
import pytest
from jittor_transformers_cuda._functional_l2 import _scope, _matches


class Value:
    dtype = "fp32"
    device = SimpleNamespace(type="cuda")
    requires_grad = False
    shape = (3, 5, 64)
    ndim = 3
    packed = 0

    def numel(self):
        return 960

    def is_contiguous(self):
        return False

    def stride(self, dim):
        return 5

    def __mul__(self, other):
        return self

    def __add__(self, other):
        return self

    def sum(self, **kw):
        return self

    def contiguous(self):
        self.packed += 1
        return self


def fixture():
    m = ModuleType("unseen")
    m.torch = SimpleNamespace(rsqrt=lambda x: x, float32="fp32", is_autocast_enabled=lambda: False)
    exec("""def independent(vector, axis=-1, epsilon=0.0001):
    scale = torch.rsqrt((vector * vector).sum(dim=axis, keepdim=True) + epsilon)
    return vector * scale

def incorrect(vector, axis=-1, epsilon=0.0001):
    scale = torch.rsqrt((vector * vector).sum(dim=axis, keepdim=False) + epsilon)
    return vector * scale
""", vars(m))
    return m


def test_general_function_and_current_owner_only():
    m, x = fixture(), Value()
    before, wrong = m.independent, m.incorrect
    with _scope(m, m.torch, Value) as stats:
        saved = m.independent
        assert m.incorrect is wrong
        assert saved(vector=x, epsilon=1e-5) is x
        before(x)
        with ThreadPoolExecutor(1) as pool:
            assert pool.submit(saved, x).result() is x
        with pytest.raises(RuntimeError):
            with _scope(m, m.torch, Value):
                pass
        assert stats == dict(installed=1, packed=1, fallback=0)
    assert m.independent is before
    saved(x)
    assert x.packed == 1


def test_async_isolation():
    async def run():
        m, x = fixture(), Value()
        with _scope(m, m.torch, Value) as stats:
            async def child():
                m.independent(x)
            await asyncio.create_task(child())
            assert x.packed == 0
            m.independent(x)
            assert stats["packed"] == 1
    asyncio.run(run())


@pytest.mark.parametrize("attr,value", [
    ("dtype","fp16"), ("dtype","bf16"), ("requires_grad",True),
    ("shape",(2,129)), ("shape",(2,1)), ("numel",lambda:0),
    ("is_contiguous",lambda:True), ("stride",lambda dim:1),
    ("device",SimpleNamespace(type="cpu")),
])
def test_ineligible(attr, value):
    m, x = fixture(), Value()
    setattr(x,attr,value)
    with _scope(m, m.torch, Value) as stats:
        assert m.independent(x) is x
        assert x.packed == 0 and stats["fallback"] == 1


def test_parameter_and_state_guards():
    m, x = fixture(), Value()
    with _scope(m, m.torch, Value) as stats:
        m.independent(x,0)
        m.independent(x,epsilon=-1.)
        m.torch.is_autocast_enabled=lambda: True
        m.independent(x)
        assert stats["fallback"] == 3 and not x.packed
        with pytest.raises(TypeError):
            m.independent(x, unknown=1)


def test_rollback_and_foreign_binding():
    m = fixture()
    before = m.independent
    with pytest.raises(ValueError):
        with _scope(m, m.torch, Value):
            raise ValueError("caller error")
    assert m.independent is before
    with pytest.raises(RuntimeError,match="owner"):
        with _scope(m, m.torch, Value):
            m.independent = m.incorrect
    assert m.independent is m.incorrect
    assert not _matches(before, {}, m.torch)


def test_mutation_and_aliases():
    m = fixture()
    original = m.independent
    m.alias = original
    with _scope(m, m.torch, Value) as stats:
        assert stats["installed"] == 2
        original.__defaults__ = (-1, 0.01)
        with pytest.raises(RuntimeError, match="definition"):
            m.alias(Value())
    assert m.alias is m.independent is original



def test_imported_torch_global_and_changed_formula():
    # Importing the global in the same compilation unit may change how
    # CPython loads rsqrt. Preserve the attribute, call and keyword checks.
    import sys
    m = ModuleType("independent_provider")
    api = SimpleNamespace(rsqrt=lambda x: x, float32="fp32", is_autocast_enabled=lambda: False)
    source = """import torch
def unit(vector, dim=-1, eps=1e-6):
    scale = torch.rsqrt((vector * vector).sum(dim=dim, keepdim=True) + eps)
    return vector * scale
"""
    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(sys.modules, "torch", api)
        exec(compile(source, "<provider>", "exec"), vars(m))
        assert _matches(m.unit, vars(m), api)
        for old, new in (("rsqrt", "sqrt"), ("+ eps", "- eps"), ("sum(", "mean("),
                         ("dim=dim", "dim=0"), ("keepdim=True", "keepdim=False")):
            exec(compile(source.replace(old, new), "<provider>", "exec"), vars(m))
            assert not _matches(m.unit, vars(m), api)

