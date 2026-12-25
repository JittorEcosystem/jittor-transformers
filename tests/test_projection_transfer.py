import json
import pytest
from tools.check_projection_transfer import inventory,compare


def test_transfer_inventory():
    cases=list(inventory())
    assert len(cases)==48
    assert len(set(cases))==len(cases)
    for dtype in ("float32","float16","bfloat16"):
        current=[x for x in cases if x[1]==dtype]
        assert sum(c[-1] for c in current)==1
        assert sum(c[-2] for c in current)==4
        assert {c[3][-1] for c in current if c[0]=="readout"}=={513,8195,49280}


def test_projection_compare_rejects_mixed_inputs(tmp_path):
    for arm in ("native","base","public"):
        with (tmp_path/(arm+".jsonl")).open("w") as f:
            for case in inventory():
                print(json.dumps(dict(case=case,arm=arm,inputs="equal",ms=1,errors={},calls={})),file=f)
    assert len(compare(tmp_path))==48
    file=tmp_path/"public.jsonl"
    file.write_text(file.read_text().replace("equal","other",1))
    with pytest.raises(AssertionError):
        compare(tmp_path)


@pytest.mark.parametrize("shape,stride,expect",[
    ((3,7,512),(5120,512,1),True),
    ((5,31,256),(8704,256,1),True),
    ((1,7,512),(5120,512,1),False),
    ((3,7,512),(3584,512,1),False),
    ((3,7,512),(8192,1024,1),False),
    ((3,7,512),(4096,512,2),False),
])
def test_batch_view_layout(shape,stride,expect):
    from types import SimpleNamespace as NS
    from jittor_transformers_cuda._readout import batch_view
    x=NS(shape=shape,stride=lambda:stride,is_contiguous=lambda:stride[0]==shape[1]*shape[2])
    assert batch_view(x,NS(numel=lambda:513*shape[2])) is expect
    assert not batch_view(x,NS(numel=lambda:2**31))


def test_batch_view_projection():
    from types import SimpleNamespace as NS
    import numpy as np
    from jittor_transformers_cuda._readout import project_batch
    class W(np.ndarray):
        def expand(self,*shape):
            return np.broadcast_to(self,shape)
    x=np.arange(3*7*8).reshape(3,7,8)
    w=np.arange(13*8).reshape(13,8).view(W)
    def product(x,y):
        assert y.strides[1]==0 and np.shares_memory(y,w)
        return x@y.swapaxes(-1,-2)
    np.testing.assert_array_equal(project_batch(x,w,NS(nn=NS(bmm_transpose=product))),x@w.T)


@pytest.mark.parametrize("b,n,d,v", [(1,31,64,513), (3,63,37,129), (5,257,9,17)])
def test_packed_readout_preserves_rows(b,n,d,v):
    from types import SimpleNamespace as NS
    import numpy as np
    from jittor_transformers_cuda._readout import project_rows
    x = np.arange(b*n*d, dtype=np.float32).reshape(b,n,d) % 7
    w = np.arange(v*d, dtype=np.float32).reshape(v,d) % 5
    def product(a, weight):
        assert a.shape == (1,b*n,d) and weight.shape == (1,v,d)
        return a @ weight.swapaxes(-1,-2)
    np.testing.assert_array_equal(project_rows(x,w,NS(nn=NS(bmm_transpose=product))), x @ w.T)


@pytest.mark.parametrize("b,n,d,v", [(1,31,13,513),(3,63,37,129),(5,257,9,17)])
@pytest.mark.parametrize("grouped",[False,True])
def test_readout_backward_layout(b,n,d,v,grouped):
    from types import SimpleNamespace as NS
    import numpy as np
    from jittor_transformers_cuda._readout import readout_gradient

    class Tensor(np.ndarray):
        def sync(self):
            pass

        def contiguous(self):
            return np.ascontiguousarray(self).view(Tensor)

        def unsqueeze(self,axis):
            return np.expand_dims(self,axis)

        def expand(self,*shape):
            return np.broadcast_to(self,shape)

    def product(left,right):
        assert left.shape == ((1,b,n,v) if grouped else (1,b*n,v))
        assert right.shape == ((1,b,v,d) if grouped else (1,v,d))
        assert np.shares_memory(right,weight)
        if grouped:
            assert right.strides[1]==0
        return left@right

    rng=np.random.default_rng(4)
    g=rng.integers(-3,4,(b,n,2*v)).astype("f")[:,:,::2].view(Tensor)
    weight=rng.integers(-3,4,(v,d)).astype("f").view(Tensor)
    out=readout_gradient(g,weight,NS(bmm=product),grouped_bmm=product if grouped else None)
    np.testing.assert_array_equal(out,g@weight)


def test_packed_readout_uses_product_gradient(monkeypatch):
    import jittor_transformers_cuda._linear as linear
    from types import SimpleNamespace as S

    class Tensor:
        dtype = "float32"
        device = S(type="cuda")
        def __init__(self, shape, grad):
            self.shape = shape
            self.ndim = len(shape)
            self.requires_grad = grad
        def numel(self):
            return 42
        def is_contiguous(self):
            return True
        def contiguous(self):
            return self
        def sync(self):
            pass

    def unexpected(*a, **kw):
        raise AssertionError("Unexpected custom backward or fallback")

    monkeypatch.setattr(linear, "operation", lambda *a, **kw: unexpected)
    weight = Tensor((17, 7), False)
    owner = S(weight=weight, bias=None, forward=unexpected)
    calls = []
    monkeypatch.setattr(linear, "project_rows", lambda x, w, jt: calls.append((x, w)) or x)
    stats = dict(readout=0, fallback=0)
    run = linear._wrap(owner, "readout", S(float32="float32"), S(Var=Tensor, nn=S(bmm=None)), stats)
    for grad in (True, False):
        x = Tensor((3, 5, 7), grad)
        assert run(x) is x and calls[-1] == (x, weight)
    assert stats == dict(readout=2, fallback=0, packed_rows=2, packed_autograd=1)
