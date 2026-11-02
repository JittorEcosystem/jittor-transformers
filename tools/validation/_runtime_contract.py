"""Backend and fallback observations using installed public Jittor APIs."""
from contextlib import contextmanager

def check_accelerator(name, *, backend):
    capability = backend.introspection.capabilities.backend(name)
    if capability.failed:
        raise RuntimeError("Requested backend failed: " + str(capability.reason))
    return capability

@contextmanager
def forbid_backend_fallbacks():
    import jittor as jt
    before = jt.core.backend_fallback_count()
    with jt.runtime.scope(backend_fallback="error"):
        yield
        if jt.core.backend_fallback_count() != before:
            raise RuntimeError("Backend fallback attempted during validation")
