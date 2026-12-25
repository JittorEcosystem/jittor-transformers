from types import SimpleNamespace as NS
import sys
import pytest
import jittor_transformers_cuda as cuda

torch = NS(float32="fp32")


class Independent:
    def forward(self, hidden):
        old = hidden.dtype
        hidden = hidden.to(torch.float32)
        v = hidden.pow(2).mean(-1, keepdim=True)
        hidden = hidden * torch.rsqrt(v + self.variance_epsilon)
        return self.weight * hidden.to(old)


class WrongDimension:
    def forward(self, hidden):
        old = hidden.dtype
        hidden = hidden.to(torch.float32)
        v = hidden.pow(2).mean(0, keepdim=True)
        hidden = hidden * torch.rsqrt(v + self.variance_epsilon)
        return self.weight * hidden.to(old)


class Shifted:
    def _norm(self, v):
        return v * torch.rsqrt(v.pow(2).mean(-1, keepdim=True) + self.eps)

    def forward(self, v):
        output = self._norm(v.float())
        output = output * (1.0 + self.weight.float())
        return output.type_as(v)


class DifferentScale(Shifted):
    def forward(self, data):
        result = self._norm(data.float())
        result = result * (2.0 + self.weight.float())
        return result.type_as(data)


class Power:
    def _norm(self, y):
        v = y.pow(2).mean(-1,keepdim=True) + self.eps
        return y * torch.pow(v, -0.5)

    def forward(self, y):
        q = self._norm(y.float())
        if self.with_scale:
            q = q * self.weight.float()
        return q.type_as(y)


@pytest.mark.parametrize("cls,expected",[(Independent,"scaled"),(WrongDimension,None),(Shifted,"offset"),
                                         (DifferentScale,None),(Power,"power")])
def test_formula(cls, expected):
    m=cls()
    assert cuda._formula(m,torch)==expected
    m.forward = m.forward
    assert cuda._formula(m,torch) is None


def test_scope_and_restore(monkeypatch):
    class Tensor:
        device = NS(type="cuda")
        dtype = "fp32"
        requires_grad = False
        shape = (177,)
        ndim = 1
        def numel(self): return 177
        def to(self,*a): raise RuntimeError("original")
    jt = NS(Var=Tensor)
    monkeypatch.setitem(sys.modules,"torch",torch)
    monkeypatch.setitem(sys.modules,"jittor",jt)
    monkeypatch.setitem(sys.modules,"jittor.compat.torch.publication",NS(namespace_owner=lambda t:jt))
    monkeypatch.setattr(cuda,"_launch_rms",lambda *a,**kw:"fast")
    m=Independent()
    m.variance_epsilon=1e-6
    m.weight=Tensor()
    m.modules=lambda:[m]
    with cuda.frozen_norms(m):
        assert "forward" not in vars(m)
    with cuda.frozen_norms(m,formulas=("scaled",)) as calls:
        x=Tensor()
        assert m.forward(hidden=x)=="fast"
        for owner,key,value in [(x,"requires_grad",True),(m.weight,"requires_grad",True),
                                (x,"dtype","bf16"),(m,"variance_epsilon",float("nan"))]:
            before=getattr(owner,key)
            setattr(owner,key,value)
            with pytest.raises(RuntimeError, match="original"):
                m.forward(x)
            setattr(owner,key,before)
        assert calls["scaled"]==1 and calls["fallback"]==4
    assert "forward" not in vars(m)
    with pytest.raises(ValueError, match="scaled"):
        with cuda.frozen_norms(m, train_scale=True):
            pass
    unit=Tensor()
    unit.detach=lambda:unit
    monkeypatch.setattr(torch,"ones_like",lambda w:unit,raising=False)
    monkeypatch.setattr(Tensor,"__mul__",lambda w,y:(w,y),raising=False)
    monkeypatch.setattr(cuda,"frozen_rms",lambda x,w,*a:w)
    monkeypatch.setattr(torch,"is_grad_enabled",lambda:False,raising=False)
    with cuda.frozen_norms(m,formulas=("scaled",),train_scale=True) as stats:
        m.weight.requires_grad=True
        assert m.forward(x)==(m.weight,unit)
        x.requires_grad=True
        with pytest.raises(RuntimeError, match="original"):
            m.forward(x)
        assert stats["scale_gradient"]==stats["fallback"]==1
    with pytest.raises(RuntimeError,match="owner changed"):
        with cuda.frozen_norms(m,formulas=("scaled",)):
            m.forward=lambda x: "other"
    assert m.forward(None)=="other"


def test_module_import_call_spelling():
    # An import and an assignment produce different Python 3.11 call bytecode.
    import inspect
    source = "import math as torch\n" + inspect.getsource(Independent)
    ns = {}
    exec(source,ns)
    m = ns["Independent"]()
    assert cuda._formula(m,ns["torch"]) == "scaled"
    assert cuda._formula(m,torch) is None


def test_verified_power_wrapper_identity(monkeypatch):
    from functools import wraps
    from jittor_transformers._common import _remember_norm

    class Other:
        _norm = Power._norm
        forward = Power.forward

    original = Other.forward

    @wraps(original)
    def wrapped(self, y):
        return original(self, y)

    Other.forward = wrapped
    assert cuda._formula(Other(), torch) is None
    _remember_norm(Other, wrapped, original, Other._norm)
    assert cuda._formula(Other(), torch) == "power"

    class Child(Other):
        pass

    assert cuda._formula(Child(), torch) is None
    with monkeypatch.context() as m:
        m.setattr(Other, "_norm", lambda self, y: y)
        assert cuda._formula(Other(), torch) is None
    with monkeypatch.context() as m:
        m.setattr(wrapped, "__wrapped__", lambda self, y: y)
        assert cuda._formula(Other(), torch) is None

    @wraps(wrapped)
    def copied(self, y):
        return wrapped(self, y) + 1

    Other.forward = copied
    assert cuda._formula(Other(), torch) is None


def test_no_scale_power_requires_exact_false_and_frozen_input(monkeypatch):
    class Input:
        device = NS(type="cuda")
        dtype = "fp32"
        requires_grad = False
        shape = (2, 31, 257)
        ndim = 3
        def numel(self): return 2*31*257
        def float(self): raise RuntimeError("fallback")

    mod = Power()
    mod.with_scale = False
    mod.eps = 1e-6
    hits = dict(power=0, fallback=0)
    call = cuda._wrap(mod, "power", hits, torch, NS(Var=Input), False)
    monkeypatch.setattr(cuda, "frozen_rms", lambda x,w,*args,**kw: (w,kw))
    x = Input()
    assert call(x) == (None, {"power":True})
    mod.with_scale = 0
    with pytest.raises(RuntimeError, match="fallback"):
        call(x)
    mod.with_scale = False
    x.requires_grad = True
    with pytest.raises(RuntimeError, match="fallback"):
        call(x)
    assert hits == {"power":1, "fallback":2}


def test_source_cache_keeps_only_kernel_parameters():
    from jittor_transformers_cuda._kernel import _source
    _source.cache_clear()
    plain = (1537, 1e-6, False, False, 1.)
    first = _source(*plain)
    assert _source(*plain) is first
    assert _source.cache_info().hits == 1
    assert "1537.f" in first and "1e-06f" in first
    assert len({first, _source(1538, *plain[1:]),
                _source(1537, 1e-5, *plain[2:]),
                _source(1537, 1e-6, False, True, 1.),
                _source(1537, 1e-6, True, False, 1.),
                _source(1537, -0., False, False, -1.)}) == 6
    assert _source(1537, -0., False, False, -1.) != _source(1537, 0., False, False, 1.)
    for n in range(1, 257):
        _source(n, *plain[1:])
    assert _source.cache_info().currsize == 128
    _source.cache_clear()


def test_power_trainable_scale_keeps_weight_outside_kernel(monkeypatch):
    class Input:
        device = NS(type="cuda")
        dtype = "fp32"
        requires_grad = False
        shape = (2, 31, 257)
        ndim = 3
        def numel(self): return 2*31*257
        def float(self): raise RuntimeError("fallback")
        def __rmul__(self, unit): return unit, self

    mod = Power()
    mod.with_scale = True
    mod.eps = 1e-6
    mod.weight = Input()
    mod.weight.shape = (257,)
    mod.weight.requires_grad = True
    monkeypatch.setattr(torch,"is_grad_enabled",lambda:False,raising=False)
    hits = dict(power=0, fallback=0, scale_gradient=0)
    monkeypatch.setattr(cuda, "frozen_rms", lambda x,w,*a,**kw: (w,kw))
    x = Input()
    with pytest.raises(RuntimeError, match="fallback"):
        cuda._wrap(mod, "power", hits, torch, NS(Var=Input), False)(x)
    call = cuda._wrap(mod, "power", hits, torch, NS(Var=Input), True)
    assert call(x) == ((None, {"power":True}), mod.weight)
    x.requires_grad = True
    with pytest.raises(RuntimeError, match="fallback"):
        call(x)
    assert hits == dict(power=0, fallback=2, scale_gradient=1)


def test_scoped_rms_checks_current_size_once_and_never_reuses_inputs():
    class Tensor:
        device = NS(type="cuda")
        dtype = "fp32"
        requires_grad = False
        ndim = 2
        reads = 0

        def __init__(self, *shape):
            self.shape = shape

        def numel(self):
            self.reads += 1
            return self.size

        def contiguous(self):
            return self

        def to(self, *_):
            raise RuntimeError("original")

    def code(shape, dtype, inputs, **kw):
        assert shape == inputs[0].shape
        assert dtype == "float32" and kw["backend"] == "cuda"
        return NS(detach=lambda: inputs)

    m = Independent()
    m.variance_epsilon = 1e-6
    hits = dict(scaled=0, fallback=0)
    jt = NS(Var=Tensor, code=code)
    call = cuda._wrap(m, "scaled", hits, torch, jt, False)
    for n, d in [(3, 17), (1, 256), (5, 4096)]:
        x = Tensor(n, d)
        x.size = n*d
        m.weight = Tensor(d)
        assert call(x) == [x, m.weight]
        assert x.reads == 1
        x.size -= 1
        with pytest.raises(RuntimeError, match="original"):
            call(x)
        with pytest.raises(ValueError, match="compatible"):
            cuda.frozen_rms(x, m.weight, 1e-6, torch, jt)
    assert hits == dict(scaled=3, fallback=3)


@pytest.mark.parametrize("shape", [(7,), (3, 31, 17), (1, 128, 63), (5, 33, 64)])
@pytest.mark.parametrize("first", [False, True])
def test_trainable_scale_dot(shape, first, monkeypatch):
    t = pytest.importorskip("torch")
    monkeypatch.setattr(cuda, "_strict_scale_math", lambda _: True)
    gen = t.Generator().manual_seed(117)
    x = t.randn(*shape, generator=gen)
    dy = t.randn(*shape, generator=gen)
    w = t.randn(shape[-1], generator=gen, requires_grad=True)
    calls = dict(scale_dot=0, scale_sum=0)
    y = cuda._scale(x, w, t, calls, weight_first=first)
    assert t.equal(y, x * w)
    y.backward(dy)
    t.testing.assert_close(w.grad, (x * dy).reshape(-1, shape[-1]).sum(0),
                           atol=1e-5, rtol=1e-4)
    assert calls == dict(scale_dot=1, scale_sum=0)
    w.grad = None
    result = cuda._scale(x, w, t, calls)
    monkeypatch.setattr(cuda, "_strict_scale_math", lambda _: False)
    result.backward(dy)
    assert calls == dict(scale_dot=1, scale_sum=1)
    assert t.equal(w.grad, (x * dy).reshape(-1, shape[-1]).sum(0))


def test_scale_math_flags_and_unfrozen_input():
    t = pytest.importorskip("torch")
    for tf32, amp in [(True, False), (False, True), (True, True), (False, False)]:
        api = NS(backends=NS(cuda=NS(matmul=NS(allow_tf32=tf32))),
                 is_autocast_enabled=lambda: amp)
        assert cuda._strict_scale_math(api) == (not tf32 and not amp)
    x = t.ones((4, 7), requires_grad=True)
    weight = t.ones(7, requires_grad=True)
    calls = dict(scale_dot=0, scale_sum=0)
    cuda._scale(x, weight, t, calls).sum().backward()
    assert t.equal(x.grad, t.ones_like(x))
    assert t.equal(weight.grad, 4 * t.ones_like(weight))
    assert calls == dict(scale_dot=0, scale_sum=0)
