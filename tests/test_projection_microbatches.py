import sys
from types import SimpleNamespace as NS
import pytest
from jittor_transformers_cuda import projection_microbatches


def test_projection_microbatches(monkeypatch):
    import numpy as np
    class Tensor(np.ndarray):
        requires_grad = False
        def contiguous(self):
            return self
    class Linear:
        weight = NS(requires_grad=False)
        bias = None
        def forward(self, x):
            calls.append(len(x))
            return x + 1
    calls = []
    layer = Linear()
    obj = NS(modules=lambda: [layer])
    mode = [False]
    monkeypatch.setitem(sys.modules, "torch", NS(nn=NS(Linear=Linear), Tensor=Tensor,
        cat=lambda x, dim: np.concatenate(x, axis=dim), is_grad_enabled=lambda: mode[0]))
    x = np.ones((6, 5, 2)).view(Tensor)
    with projection_microbatches(obj, 2, independent=True) as stats:
        assert np.array_equal(layer.forward(x), x+1)
        layer.forward(x[:5])
        mode[0] = True
        layer.forward(x)
        mode[0] = False
        layer.weight.requires_grad = True
        layer.forward(x)
    assert "forward" not in vars(layer) and calls == [2, 2, 2, 5, 6, 6]
    assert stats == dict(split=1, ordinary=3)
    layer.weight.requires_grad = False
    old = layer.forward
    layer.forward = old
    with projection_microbatches(obj, 2, independent=True):
        pass
    assert layer.forward is old
    with pytest.raises(RuntimeError):
        with projection_microbatches(obj, 2, independent=True):
            layer.forward = None
    assert layer.forward is None
    with pytest.raises(ValueError):
        with projection_microbatches(obj, 2):
            pass
