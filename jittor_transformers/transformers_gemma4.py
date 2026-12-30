"""Route the verified Gemma 4 FP32 RMSNorm through the public fused API."""
import ast
import hashlib
import inspect
import textwrap
from functools import wraps

from ._common import UnsupportedAdapterVersion, replace, require_version, required_patch


SUPPORTED_VERSIONS = frozenset(("5.9.0",))
SOURCE_SHA256 = {
    "forward": "7db79da21ac2d7247b3bfaa8134eec6e49ae23d729d12a495d1010127911c4be",
    "_norm": "ce4f7a11bee66701c681df5bacbd4f183928c141b7e3e1b00e435eb179a0fe18",
    "model_forward": "fc11d35bb548d177f9a7afadb4ca2964a575442ef2d511a4772aff41a6dd91bc",
}

_IMAGE_CHECK_OLD = """        torch_compilable_check(
            inputs_embeds[image_mask].numel() == image_features.numel(),
            f"Image features and image tokens do not match, tokens: {n_image_tokens}, features:"
            f" {image_features.shape[0]}",
        )"""
_IMAGE_CHECK_NEW = """        torch_compilable_check(
            n_image_tokens * inputs_embeds.shape[-1] == image_features.numel(),
            f"Image features and image tokens do not match, tokens: {n_image_tokens}, features:"
            f" {image_features.shape[0]}",
        )"""
_MASKED_INPUT_OLD = """        llm_input_ids = input_ids.clone()
        llm_input_ids[multimodal_mask] = self.config.text_config.pad_token_id"""
_MASKED_INPUT_NEW = """        llm_input_ids = torch.where(
            multimodal_mask, self.config.text_config.pad_token_id, input_ids
        )"""


def _verify_source(function, name):
    try:
        source = inspect.getsource(function)
    except (TypeError, OSError) as error:
        raise UnsupportedAdapterVersion("Gemma 4 source is required: " + name) from error
    if hashlib.sha256(source.encode("utf-8")).hexdigest() != SOURCE_SHA256[name]:
        raise UnsupportedAdapterVersion("Gemma 4 source changed: " + name)


def _compile_model_forward(original, module_globals):
    _verify_source(original, "model_forward")
    source = textwrap.dedent(inspect.getsource(original))
    if source.count(_IMAGE_CHECK_OLD) != 1 or source.count(_MASKED_INPUT_OLD) != 1:
        raise UnsupportedAdapterVersion("Gemma 4 multimodal input source changed")
    source = source.replace(_IMAGE_CHECK_OLD, _IMAGE_CHECK_NEW)
    source = source.replace(_MASKED_INPUT_OLD, _MASKED_INPUT_NEW)
    tree = ast.parse(source)
    function = next((node for node in tree.body if isinstance(node, ast.FunctionDef)), None)
    decorators = [ast.unparse(node) for node in function.decorator_list] if function is not None else []
    if decorators != ["merge_with_config_defaults", "can_return_tuple", "auto_docstring"]:
        raise UnsupportedAdapterVersion("Gemma 4 forward decorators changed")
    function.decorator_list = []
    ast.fix_missing_locations(tree)
    namespace = dict(module_globals)
    exec(
        compile(
            tree,
            original.__code__.co_filename,
            "exec",
        ),
        namespace,
    )
    forward = namespace["can_return_tuple"](namespace["forward"])
    forward = namespace["merge_with_config_defaults"](forward)
    forward.__doc__ = original.__doc__
    forward._jittor_transformers_gemma4_static_image_check = True
    forward._jittor_original = original
    return forward


@required_patch
def patch_gemma4(module):
    require_version("transformers", SUPPORTED_VERSIONS)
    norm_cls = vars(module).get("Gemma4RMSNorm")
    model_cls = vars(module).get("Gemma4Model")
    if not isinstance(norm_cls, type):
        raise UnsupportedAdapterVersion("Gemma4RMSNorm class changed")
    if not isinstance(model_cls, type):
        raise UnsupportedAdapterVersion("Gemma4Model class changed")
    original = vars(norm_cls).get("forward")
    original_norm = vars(norm_cls).get("_norm")
    original_model = vars(model_cls).get("forward")
    norm_patched = getattr(original, "_jittor_transformers_gemma4_rms_norm", False)
    model_patched = getattr(original_model, "_jittor_transformers_gemma4_static_image_check", False)
    if not norm_patched and (not callable(original)
            or tuple(inspect.signature(original).parameters) != ("self", "hidden_states")):
        raise UnsupportedAdapterVersion("Gemma4RMSNorm.forward signature changed")
    if not norm_patched and (not callable(original_norm)
            or tuple(inspect.signature(original_norm).parameters) != ("self", "hidden_states")):
        raise UnsupportedAdapterVersion("Gemma4RMSNorm._norm signature changed")
    if not norm_patched:
        _verify_source(original, "forward")
        _verify_source(original_norm, "_norm")
    replacement_model = None if model_patched else _compile_model_forward(original_model, vars(module))
    torch = module.torch

    if not norm_patched:
        @wraps(original)
        def forward(self, hidden_states):
            weight = self.weight if self.with_scale else None
            if (type(self) is norm_cls and vars(norm_cls).get("_norm") is original_norm
                    and hidden_states.dtype == torch.float32
                    and (weight is None or weight.dtype == torch.float32)):
                return torch.nn.functional.rms_norm(
                    hidden_states, (hidden_states.shape[-1],), weight, self.eps,
                )
            return original(self, hidden_states)

        forward._jittor_transformers_gemma4_rms_norm = True
        forward._jittor_original = original
        from ._common import _remember_norm
        _remember_norm(norm_cls, forward, original, original_norm)
        replace(norm_cls, "forward", forward, original)
    if replacement_model is not None:
        replace(model_cls, "forward", replacement_model, original_model)
    return not (norm_patched and model_patched)


def register(register_module_patch):
    register_module_patch("transformers.models.gemma4.modeling_gemma4", patch_gemma4)
