"""Route the verified Gemma 4 FP32 RMSNorm through the public fused API."""
import hashlib
import inspect
from functools import wraps

from ._common import UnsupportedAdapterVersion, replace, require_version, required_patch


SUPPORTED_VERSIONS = frozenset(("5.9.0",))
SOURCE_SHA256 = {
    "forward": "7db79da21ac2d7247b3bfaa8134eec6e49ae23d729d12a495d1010127911c4be",
    "_norm": "ce4f7a11bee66701c681df5bacbd4f183928c141b7e3e1b00e435eb179a0fe18",
}


def _verify_source(function, name):
    try:
        source = inspect.getsource(function)
    except (TypeError, OSError) as error:
        raise UnsupportedAdapterVersion("Gemma 4 RMSNorm source is required: " + name) from error
    if hashlib.sha256(source.encode("utf-8")).hexdigest() != SOURCE_SHA256[name]:
        raise UnsupportedAdapterVersion("Gemma 4 RMSNorm source changed: " + name)


@required_patch
def patch_gemma4(module):
    require_version("transformers", SUPPORTED_VERSIONS)
    cls = vars(module).get("Gemma4RMSNorm")
    if not isinstance(cls, type):
        raise UnsupportedAdapterVersion("Gemma4RMSNorm class changed")
    original = vars(cls).get("forward")
    original_norm = vars(cls).get("_norm")
    if getattr(original, "_jittor_transformers_gemma4_rms_norm", False):
        return False
    if (not callable(original)
            or tuple(inspect.signature(original).parameters) != ("self", "hidden_states")):
        raise UnsupportedAdapterVersion("Gemma4RMSNorm.forward signature changed")
    if (not callable(original_norm)
            or tuple(inspect.signature(original_norm).parameters) != ("self", "hidden_states")):
        raise UnsupportedAdapterVersion("Gemma4RMSNorm._norm signature changed")
    _verify_source(original, "forward")
    _verify_source(original_norm, "_norm")
    torch = module.torch

    @wraps(original)
    def forward(self, hidden_states):
        weight = self.weight if self.with_scale else None
        if (type(self) is cls and vars(cls).get("_norm") is original_norm
                and hidden_states.dtype == torch.float32
                and (weight is None or weight.dtype == torch.float32)):
            return torch.nn.functional.rms_norm(
                hidden_states, (hidden_states.shape[-1],), weight, self.eps,
            )
        return original(self, hidden_states)

    forward._jittor_transformers_gemma4_rms_norm = True
    forward._jittor_original = original
    replace(cls, "forward", forward, original)
    return True


def register(register_module_patch):
    register_module_patch("transformers.models.gemma4.modeling_gemma4", patch_gemma4)
