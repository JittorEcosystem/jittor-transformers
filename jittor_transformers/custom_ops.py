"""Private Transformers operator replacements, installed with rollback."""
from ._common import UnsupportedAdapterVersion, replace, require_version, required_patch


def grouped_mm(input, weight, offsets, *args, **kwargs):
    from .adapter import SUPPORTED_VERSIONS
    require_version("transformers", SUPPORTED_VERSIONS)
    import torch
    output = torch.zeros((input.shape[0], weight.shape[2]),
                         dtype=input.dtype, device=input.device)
    start = 0
    for index, end in enumerate(offsets.tolist()):
        end = int(end)
        if end > start:
            output[start:end] = torch.matmul(input[start:end], weight[index])
        start = end
    return output


@required_patch
def patch_custom_ops(module):
    original = vars(module).get("_CUSTOM_OP_OVERRIDES")
    if not isinstance(original, dict):
        raise UnsupportedAdapterVersion("Jittor integration operator registry changed")
    name = "transformers::grouped_mm_fallback"
    previous = original.get(name)
    if previous is grouped_mm:
        return False
    # Published 2.0-refactor still owns this implementation. Do not replace
    # it merely because newer, unpublished cores moved ownership here.
    core_owner = vars(module).get("_transformers_grouped_mm_fallback")
    if callable(core_owner) and previous is core_owner:
        return False
    if previous is not None:
        raise UnsupportedAdapterVersion("Transformers grouped matmul has another owner")
    replace(module, "_CUSTOM_OP_OVERRIDES", {**original, name: grouped_mm}, original)
    return True


def register(register_module_patch):
    register_module_patch("jittor.compat.integrations", patch_custom_ops)
