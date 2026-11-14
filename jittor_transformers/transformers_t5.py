"""Map the verified FP32 T5 normalization to the public functional API."""
import hashlib
import inspect
from functools import wraps

from ._common import UnsupportedAdapterVersion, replace, require_version, required_patch

SOURCE_SHA256 = "dfa1fc9512845898df464bfd54debb77fb2e6a3e734f0d5d3957ed8b58b2e780"


@required_patch
def patch_t5(module):
    require_version("transformers", {"5.9.0"})
    cls = vars(module).get("T5LayerNorm")
    if not isinstance(cls, type):
        raise UnsupportedAdapterVersion("T5LayerNorm class changed")
    original = vars(cls).get("forward")
    if getattr(original, "_jittor_transformers_t5_norm", False):
        return False
    if not callable(original) or tuple(inspect.signature(original).parameters) != ("self", "hidden_states"):
        raise UnsupportedAdapterVersion("T5LayerNorm.forward signature changed")
    try:
        source = inspect.getsource(original)
    except (TypeError, OSError) as error:
        raise UnsupportedAdapterVersion("T5LayerNorm.forward source is required") from error
    if hashlib.sha256(source.encode()).hexdigest() != SOURCE_SHA256:
        raise UnsupportedAdapterVersion("T5LayerNorm.forward source changed or has another owner")
    torch = module.torch

    @wraps(original)
    def forward(self, hidden_states):
        # Preserve upstream's intermediate rounding for narrow or mixed dtypes.
        if (type(self) is cls and not torch.is_grad_enabled()
                and hidden_states.dtype == torch.float32
                and self.weight.dtype == torch.float32):
            return torch.nn.functional.rms_norm(
                hidden_states, tuple(self.weight.shape), self.weight, self.variance_epsilon)
        return original(self, hidden_states)

    forward._jittor_transformers_t5_norm = True
    replace(cls, "forward", forward, original)
    return True


def register(register_module_patch):
    register_module_patch("transformers.models.t5.modeling_t5", patch_t5)
