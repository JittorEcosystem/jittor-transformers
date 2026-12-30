"""Explicit ACL profile for the Transformers 4.56.2 source configuration."""
from functools import lru_cache
import inspect
import sys
from types import ModuleType

from jittor_transformers import adapter
from jittor_transformers._common import (
    UnsupportedAdapterVersion, replace, replace_bound_aliases, require_version, required_patch,
)

_TARGET = "transformers.utils.import_utils"
_PROBE = "is_torch_npu_available"


def _acl_npu_available(frontend, check_device):
    """Use only the ACL objects the active Jittor frontend already published."""
    facade = sys.modules.get("torch_npu")
    npu = sys.modules.get("torch.npu")
    fidelity = sys.modules.get("jittor.compat.torch.fidelity")
    if (frontend is not sys.modules.get("torch")
            or not all(isinstance(m, ModuleType) for m in (frontend, facade, npu, fidelity))
            or vars(facade).get("__jittor_acl_facade__") is not True
            or vars(facade).get("__jittor_provider__") != "jittor.backends.acl"
            or vars(frontend).get("npu") is not npu or vars(facade).get("npu") is not npu):
        return False

    # Older ACL builds publish the same facade with a callable refusal for
    # fusion attention. Transformers 4.56.2 also uses this probe for that path.
    lookup = vars(fidelity).get("fidelity_of")
    if not callable(lookup):
        return False
    for owner, name in ((npu, "is_available"), (npu, "device_count"),
                        (facade, "npu_fusion_attention")):
        function = vars(owner).get(name)
        try:
            record = lookup(f"{owner.__name__}.{name}")
        except KeyError:
            return False
        if (not callable(function) or record.implementation is not function
                or record.level not in ("exact", "approximate")):
            return False

    return bool(npu.is_available()) and (not check_device or npu.device_count() > 0)


@required_patch
def patch_import_utils(module):
    """Keep the package's import guards and publish one probe in their transaction."""
    version = require_version("transformers", adapter.SUPPORTED_VERSIONS)
    if version != "4.56.2":
        return adapter.patch_import_utils(module)

    original = vars(module).get(_PROBE)
    if getattr(original, "_jittor_acl_profile", None) is patch_import_utils:
        return False
    # Reject a default guard, a foreign wrapper or an unrelated module before
    # the normal package registration can alter any of its other probes.
    source = inspect.unwrap(original)
    if (getattr(source, "__globals__", None) is not vars(module)
            or getattr(source, "__name__", None) != _PROBE
            or getattr(original, "__globals__", vars(module)) is not vars(module)):
        raise UnsupportedAdapterVersion("Transformers NPU probe has another owner")

    adapter.patch_import_utils(module)
    refusal = vars(module).get(_PROBE)
    if (getattr(refusal, "_jittor_transformers_npu_guard", None) is not True
            or getattr(refusal, "_jittor_original_probe", None) is not original):
        raise UnsupportedAdapterVersion("Transformers NPU guard ownership changed")
    frontend = sys.modules["torch"]

    # Keep cache_clear without retaining a device result across ownership changes.
    @lru_cache(maxsize=0)
    def guarded(check_device=False):
        return _acl_npu_available(frontend, check_device)

    guarded._jittor_transformers_npu_guard = True
    guarded._jittor_original_probe = original
    guarded._jittor_acl_profile = patch_import_utils
    replace(module, _PROBE, guarded, refusal)
    replace_bound_aliases("transformers", _PROBE, refusal, guarded)
    return True


def register(register_module_patch):
    """Select this callback instead of the default one in a fresh source profile."""
    from jittor.compat.module_patcher import registered_module_patches

    callbacks = registered_module_patches().get(_TARGET, ())
    if any(callback is not patch_import_utils for callback in callbacks):
        raise UnsupportedAdapterVersion("Another Transformers import-utils adapter is registered")

    def select(path, callback):
        if path == _TARGET and callback is adapter.patch_import_utils:
            callback = patch_import_utils
        return register_module_patch(path, callback)

    adapter.register(select)
