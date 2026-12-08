"""Avoid recounting a static Trainer model for every FLOP telemetry update."""
import hashlib
import inspect
from functools import wraps

from ._common import UnsupportedAdapterVersion, replace, require_version, required_patch


SUPPORTED_VERSIONS = frozenset(("5.9.0",))
SOURCE_SHA256 = "ffd8b0eb8cf7c98b1e7f87e65584a17d87a4a61741743099e9fe3ded1216f4ee"
_CACHE_ATTRIBUTE = "_jittor_transformers_floating_point_ops_cache"


def _verify_source(function):
    try:
        source = inspect.getsource(function)
    except (TypeError, OSError) as error:
        raise UnsupportedAdapterVersion("Trainer.floating_point_ops source is required") from error
    if hashlib.sha256(source.encode("utf-8")).hexdigest() != SOURCE_SHA256:
        raise UnsupportedAdapterVersion("Trainer.floating_point_ops source changed")


@required_patch
def patch_trainer(module):
    require_version("transformers", SUPPORTED_VERSIONS)
    cls = vars(module).get("Trainer")
    if not isinstance(cls, type):
        raise UnsupportedAdapterVersion("Transformers Trainer class changed")
    original = vars(cls).get("floating_point_ops")
    if getattr(original, "_jittor_transformers_floating_point_ops", False):
        return False
    if (not callable(original)
            or tuple(inspect.signature(original).parameters) != ("self", "inputs")):
        raise UnsupportedAdapterVersion("Trainer.floating_point_ops signature changed")
    _verify_source(original)

    @wraps(original)
    def floating_point_ops(self, inputs):
        model = self.model
        main_input = getattr(model, "main_input_name", "input_ids")
        count_parameters = getattr(model, "num_parameters", None)
        if main_input not in inputs or not callable(count_parameters):
            return 0

        # Trainer keeps one model topology throughout a run.  Cache only this
        # telemetry count, never a tensor or a training result.  Replacing the
        # model object invalidates the entry automatically.
        model_identity = id(model)
        cached = getattr(self, _CACHE_ATTRIBUTE, None)
        if not isinstance(cached, tuple) or len(cached) != 2 or cached[0] != model_identity:
            cached = (model_identity, count_parameters(exclude_embeddings=True))
            setattr(self, _CACHE_ATTRIBUTE, cached)
        return 6 * inputs[main_input].numel() * cached[1]

    floating_point_ops._jittor_transformers_floating_point_ops = True
    floating_point_ops._jittor_original = original
    replace(cls, "floating_point_ops", floating_point_ops, original)
    return True


def register(register_module_patch):
    register_module_patch("transformers.trainer", patch_trainer)
