#!/usr/bin/env python3
"""Cross-framework L2 numerical parity: emit under one runtime, compare later.

The two runtimes never share a process or an environment:

    # native PyTorch oracle (creates the shared weights and runs the reference)
    python tools/l2_parity.py weights --workdir "$WORK"
    python tools/l2_parity.py emit --backend torch  --workdir "$WORK" --out "$WORK/torch"

    # Jittor torch frontend (loads the oracle's exact weights)
    python tools/l2_parity.py emit --backend jittor --workdir "$WORK" --out "$WORK/jittor"

    python tools/l2_parity.py compare --reference "$WORK/torch" --candidate "$WORK/jittor" \\
        --out "$WORK/report.json"

`weights` runs in the independent native-Torch environment and stores every
parameter and buffer.  Each `emit` rebuilds the model from the same config,
loads those exact bytes, generates inputs from the same numpy seed, and runs a
forward pass (plus a backward pass and full parameter/input gradients when the
task is differentiable).  `compare` is pure numpy and applies the declared
per-dtype tolerance policy; it also binds config, weight and input digests so
the two runs cannot silently diverge in anything but operator semantics.

Tolerance policy (declared once, applied to every case and every tensor of that
device/dtype; not tuned per case): CPU float32 atol=1e-4 rtol=1e-3; CUDA
float32 atol=5e-3 rtol=2e-2 (the repository's existing CUDA scorecard budget).
Structural contracts and the GreedyLR learning-rate trajectory are exact.
"""
import argparse
import contextlib
import hashlib
import importlib.metadata
import json
import math
import os
import platform
import sys
import time
import traceback
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))
import l2_cases  # noqa: E402

#: Declared per-device, per-dtype budgets, applied uniformly to every case.
#: CPU uses tight FP32 agreement. CUDA keeps the repository's established
#: scorecard budget (atol 5e-3, rtol 2e-2): GPU reductions differ in order and
#: may use different algorithms, and native Torch's own CPU and CUDA results
#: can disagree beyond the CPU budget on cancellation-dominated gradients.
TOLERANCE = {
    "cpu": {
        "float32": {"atol": 1e-4, "rtol": 1e-3},
        "float64": {"atol": 0.0, "rtol": 0.0},
        0: {"atol": 0.0, "rtol": 0.0},
    },
    "cuda": {
        "float32": {"atol": 5e-3, "rtol": 2e-2},
        "float64": {"atol": 0.0, "rtol": 0.0},
        0: {"atol": 0.0, "rtol": 0.0},
    },
}


def tolerance_for(device, dtype):
    return TOLERANCE[device][dtype]
SEED_OFFSET_INPUTS = 1
SEED_OFFSET_LOSS = 1000003


def slug(task):
    return task.replace("/", "__").removesuffix(".py")


def outside(path, what="output"):
    resolved = Path(path).expanduser().resolve()
    if resolved == ROOT or ROOT in resolved.parents:
        raise SystemExit("%s must be outside the source checkout: %s" % (what, resolved))
    return resolved


def cpu_name():
    path = Path("/proc/cpuinfo")
    if path.exists():
        for line in path.read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    return platform.processor() or platform.machine()


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def upstream_payload():
    import transformers

    root = Path(transformers.__file__).resolve().parent
    files = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise RuntimeError("symlink in installed upstream payload")
        if path.is_file() and "__pycache__" not in path.parts:
            files[path.relative_to(root).as_posix()] = sha256_file(path)
    return files


def versions(backend):
    names = ["transformers", "torch", "numpy", "safetensors", "tokenizers", "huggingface-hub"]
    if backend == "jittor":
        names += ["jittor", "jittor-compat", "jittor-transformers"]
    result = {}
    for name in names:
        try:
            result[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            pass
    return result


def _import_torch(backend):
    if backend == "jittor":
        os.environ["JITTOR_TORCH_SHIM"] = "1"
        import jittor as jt  # noqa: F401
        import torch

        if not issubclass(torch.Tensor, jt.Var):
            raise SystemExit("torch did not resolve to the Jittor shim")
        if not getattr(torch, "__torch_version__", None):
            raise SystemExit("Jittor torch API version is unavailable")
        return torch, jt
    if os.environ.get("JITTOR_TORCH_SHIM") == "1":
        raise SystemExit("reference environment inherits the Jittor shim")
    import torch

    if not hasattr(torch, "_C") or hasattr(torch, "_torch_compat_install_context"):
        raise SystemExit("torch did not resolve to an independent PyTorch")
    return torch, None


def _device_scope(jt, device):
    stack = contextlib.ExitStack()
    if jt is not None:
        use_cuda = int(device == "cuda")
        if use_cuda and not jt.has_cuda:
            raise SystemExit("CUDA requested but this Jittor build has no CUDA")
        stack.enter_context(jt.runtime.scope(use_cuda=use_cuda, backend_fallback="error"))
    return stack


def _to_device(torch, value, device):
    if device == "cuda":
        value = value.cuda()
    result = value.device.type
    if result != device:
        raise RuntimeError("tensor placement differs: %s" % result)
    return value


def _make_inputs(torch, spec, seed, device):
    generator = np.random.RandomState(seed)
    arrays = {}
    for name, item in spec.items():
        kind = item["kind"]
        shape = tuple(item["shape"])
        if kind == "int64":
            array = generator.randint(0, item["high"], size=shape).astype("int64")
        elif kind == "ones_int64":
            array = np.ones(shape, dtype="int64")
        elif kind == "float32":
            array = generator.randn(*shape).astype("float32")
        elif kind == "bool_masked":
            array = generator.rand(*shape) < item.get("p", 0.5)
            array.reshape(shape[0], -1)[:, 0] = True
        else:
            raise ValueError("unknown input kind: " + kind)
        arrays[name] = array
    tensors = {}
    for name, array in arrays.items():
        tensor = _to_device(torch, torch.from_numpy(array), device)
        if array.dtype == np.float32:
            tensor.requires_grad_(True)
        tensors[name] = tensor
    return arrays, tensors


def _input_digest(arrays):
    digest = hashlib.sha256()
    for name in sorted(arrays):
        array = np.ascontiguousarray(arrays[name])
        digest.update(name.encode())
        digest.update(str(array.dtype).encode())
        digest.update(str(array.shape).encode())
        digest.update(array.tobytes())
    return digest.hexdigest()


def _numpy_snapshot(value):
    return np.array(value.detach().cpu().numpy(), dtype="float32", copy=True)


def _transferable(model):
    entries = list(model.named_parameters())
    named_buffers = getattr(model, "named_buffers", None)
    if callable(named_buffers):
        entries += list(named_buffers())
    return entries


def _canonical_parameter(name):
    """Map torch parametrization names onto their legacy weight-norm halves.

    Native Torch 2.x implements ``nn.utils.weight_norm`` with
    ``torch.nn.utils.parametrizations`` and exposes
    ``<module>.parametrizations.weight.original0`` (gain) and ``original1``
    (direction).  The Jittor frontend implements the same reparameterization
    with the legacy ``weight_g``/``weight_v`` names.  Both compute
    ``direction * gain / ||direction||``; only the storage names differ, so the
    declared basis for comparison is the legacy name.
    """
    marker = ".parametrizations."
    if marker in name:
        prefix, rest = name.split(marker, 1)
        prefix = prefix + "." if prefix else ""
        tensor, _, original = rest.rpartition(".")
        if original == "original0":
            return prefix + tensor + "_g"
        if original == "original1":
            return prefix + tensor + "_v"
        if original == "original":
            return prefix + tensor
    return name


def _independent_inventory(entries):
    """Canonical name -> (stored name, value), dropping derived weight aliases."""
    canonical = {}
    for name, value in entries:
        canonical[_canonical_parameter(name)] = (name, value)
    result = {}
    for name, item in canonical.items():
        if name == "weight" or name.endswith(".weight"):
            prefix = name[: -len("weight")]
            if prefix + "weight_g" in canonical and prefix + "weight_v" in canonical:
                # The forward uses the value recomputed from the two halves;
                # the bare alias is not an independent checkpoint entry.
                continue
        result[name] = item
    return result


def _config_digest(config):
    payload = json.dumps(config.to_dict(), sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def _directory_digest(directory):
    entries = {}
    for path in sorted(Path(directory).rglob("*")):
        if path.is_file():
            entries[path.relative_to(directory).as_posix()] = sha256_file(path)
    return hashlib.sha256(
        json.dumps(entries, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def _save_weights(tf, case, model, config, workdir, seed):
    target = workdir / "weights" / (slug(case["task"]) + ".npz")
    target.parent.mkdir(parents=True, exist_ok=True)
    entries = dict(_transferable(model))
    np.savez(target, **{name: value.detach().cpu().numpy() for name, value in entries.items()})
    config_dir = workdir / "config" / slug(case["task"])
    config_dir.mkdir(parents=True, exist_ok=True)
    config.save_pretrained(config_dir)
    weights_sha256 = sha256_file(target)
    checkpoint_sha256 = None
    if case.get("loader") == "quantized_pretrained":
        checkpoint_dir = workdir / "checkpoints" / slug(case["task"])
        model.save_pretrained(checkpoint_dir)
        checkpoint_sha256 = _directory_digest(checkpoint_dir)
        weights_sha256 = checkpoint_sha256
    info = {
        "task": case["task"],
        "case_id": case["case_id"],
        "kind": case["kind"],
        "model_class": case["model_class"],
        "config": config.to_dict(),
        "config_sha256": _config_digest(config),
        "parameters": len(entries),
        "weights_sha256": weights_sha256,
        "checkpoint_sha256": checkpoint_sha256,
        "seed": seed,
    }
    (workdir / "weights" / (slug(case["task"]) + ".json")).write_text(json.dumps(info, indent=1) + "\n")
    return info


def _load_weights(torch, model, path):
    loaded_raw = np.load(path)
    available = _independent_inventory(_transferable(model))
    loaded = _independent_inventory(list(loaded_raw.items()))
    missing = sorted(set(loaded) - set(available))
    unset = sorted(set(available) - set(loaded))
    if missing or unset:
        raise RuntimeError(
            "weight inventory differs: no counterpart %s; no saved weight %s"
            % (missing[:5], unset[:5])
        )
    no_grad = getattr(torch, "no_grad", None)
    context = no_grad() if callable(no_grad) else contextlib.nullcontext()
    with context:
        for canonical, (_, value) in available.items():
            value.copy_(torch.from_numpy(loaded[canonical][1]))
    return sha256_file(path)


def _rearm_grads(model):
    for parameter in model.parameters():
        start = getattr(parameter, "start_grad", None)
        if callable(start):
            start()
        else:
            parameter.requires_grad_(True)


def _run_structural(tf, torch):
    from transformers.utils import ModelOutput
    a = np.linspace(-1.0, 1.0, 12, dtype="float32").reshape(3, 4)
    b = np.arange(12, dtype="float32").reshape(3, 4) / 7.0
    at = torch.from_numpy(a.copy())
    bt = torch.from_numpy(b.copy())

    def equal(x, y):
        return x.shape == y.shape and bool((x - y).abs().max().item() == 0)

    out = ModelOutput(last_hidden_state=at, pooler_output=bt, hidden_states=(at * 2.0, bt * 3.0))
    missing = None
    try:
        _ = out["does_not_exist"]
    except Exception as error:  # noqa: BLE001 - the exception type is the contract
        missing = type(error).__name__
    structure = {
        "keys": list(out.keys()),
        "to_tuple_len": len(out.to_tuple()),
        "values_len": len(list(out.values())),
        "index0_equal": equal(out[0], at),
        "index_last_is_tuple": isinstance(out[-1], (tuple, list)),
        "index_last_len": len(out[-1]) if isinstance(out[-1], (tuple, list)) else 1,
        "index_last_first_equal": equal(out[-1][0], at * 2.0),
        "index_string_equal": equal(out["last_hidden_state"], at),
        "slice_len": len(out[0:2]),
        "membership": "last_hidden_state" in out,
        "missing_key_error": missing,
        "dict_keys": list(dict(out).keys()),
    }
    pytree = None
    try:
        from torch.utils import _pytree as pytree_module

        leaves, spec = pytree_module.tree_flatten(out)
        # torch 2.11's signature is tree_unflatten(leaves, treespec), which is
        # also the order the official ModelOutput pytree node uses.
        rebuilt = pytree_module.tree_unflatten(leaves, spec)
        structure["pytree_leaves"] = len(leaves)
        structure["pytree_roundtrip_keys"] = list(rebuilt.keys())
        pytree = True
    except Exception as error:  # noqa: BLE001 - absence is part of the observed contract
        structure["pytree_error"] = type(error).__name__ + ": " + str(error)
        pytree = False
    arrays = {
        "out::last_hidden_state": _numpy_snapshot(at),
        "out::pooler_output": _numpy_snapshot(bt),
        "out::hidden_states_0": _numpy_snapshot(at * 2.0),
        "out::hidden_states_1": _numpy_snapshot(bt * 3.0),
        "structural::json": np.frombuffer(
            json.dumps(structure, sort_keys=True).encode("utf-8"), dtype=np.uint8
        ),
    }
    return arrays, {"structural_json_sha256": hashlib.sha256(
        json.dumps(structure, sort_keys=True).encode("utf-8")).hexdigest(), "pytree": pytree}


def _plain(value):
    if isinstance(value, dict):
        return {str(key): _plain(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    if isinstance(value, (int, float, str, bool)) or value is None:
        return value
    item = getattr(value, "item", None)
    if callable(item):
        return _plain(item())
    return str(value)


def _seed_linear(torch, layer, seed):
    """Give a Linear layer the same initial bytes in every runtime."""
    generator = np.random.RandomState(seed)
    weight = generator.standard_normal(tuple(layer.weight.shape)).astype("float32")
    bias = generator.standard_normal(tuple(layer.bias.shape)).astype("float32")
    no_grad = getattr(torch, "no_grad", None)
    context = no_grad() if callable(no_grad) else contextlib.nullcontext()
    with context:
        layer.weight.copy_(torch.from_numpy(weight))
        layer.bias.copy_(torch.from_numpy(bias))


def _run_scheduler(tf, torch):
    from transformers.optimization import GreedyLR

    metrics = [2.0 - 0.03 * index + 0.01 * math.sin(index) for index in range(40)]
    model = torch.nn.Linear(4, 1)
    _seed_linear(torch, model, 11)
    optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
    scheduler = GreedyLR(
        optimizer, mode="min", factor=0.95, patience=2, min_lr=1e-3, max_lr=1.0
    )
    lrs = []
    for epoch, metric in enumerate(metrics):
        scheduler.step(float(metric), epoch=epoch)
        lrs.append(float(optimizer.param_groups[0]["lr"]))
    state = _plain(scheduler.state_dict())

    training_model = torch.nn.Linear(4, 1)
    _seed_linear(torch, training_model, 12)
    training_optimizer = torch.optim.SGD(training_model.parameters(), lr=0.1)
    training_scheduler = GreedyLR(
        training_optimizer, mode="min", factor=0.95, patience=2, min_lr=1e-3, max_lr=1.0
    )
    x = torch.from_numpy(np.linspace(-1.0, 1.0, 16, dtype="float32").reshape(4, 4))
    y = torch.from_numpy(np.array([[0.5], [-0.5], [1.0], [-1.0]], dtype="float32"))
    losses, training_lrs = [], []
    for _ in range(8):
        training_optimizer.zero_grad()
        loss = ((training_model(x) - y) ** 2).mean()
        loss.backward()
        training_optimizer.step()
        value = float(loss.item())
        training_scheduler.step(value)
        losses.append(value)
        training_lrs.append(float(training_optimizer.param_groups[0]["lr"]))
    arrays = {
        "lr_trajectory": np.asarray(lrs, dtype="float64"),
        "metric_trajectory": np.asarray(metrics, dtype="float64"),
        "loss_trajectory": np.asarray(losses, dtype="float64"),
        "training_lr_trajectory": np.asarray(training_lrs, dtype="float64"),
        "scheduler_state::json": np.frombuffer(
            json.dumps(state, sort_keys=True).encode("utf-8"), dtype=np.uint8
        ),
    }
    return arrays, {"scheduler_state_sha256": hashlib.sha256(
        json.dumps(state, sort_keys=True).encode("utf-8")).hexdigest()}


def _run_model(torch, case, model, inputs, arrays, seed, device):
    model.zero_grad()
    output = model(**inputs)
    captured = {}
    for name in case["outputs"]:
        value = getattr(output, name, None)
        if value is None:
            raise RuntimeError("model output has no attribute: " + name)
        captured[name] = value
        arrays["out::" + name] = _numpy_snapshot(value)
    if not case["backward"]:
        return arrays, None
    primary = captured[case["backward_output"]]
    weights = np.asarray(
        np.random.RandomState(seed + SEED_OFFSET_LOSS).standard_normal(
            size=tuple(primary.shape)), dtype="float32")
    weight_tensor = _to_device(torch, torch.from_numpy(weights), device)
    loss = (primary * weight_tensor).sum()
    loss.backward()
    arrays["loss"] = np.asarray([float(loss.detach().cpu().item())], dtype="float32")
    gradients = []
    for canonical, (_, parameter) in _independent_inventory(
            list(model.named_parameters())).items():
        gradient = getattr(parameter, "grad", None)
        if gradient is None:
            continue
        gradients.append(canonical)
        arrays["grad::" + canonical] = _numpy_snapshot(gradient)
    input_gradients = []
    for name, tensor in inputs.items():
        gradient = getattr(tensor, "grad", None)
        if gradient is None:
            continue
        input_gradients.append(name)
        arrays["ingrad::" + name] = _numpy_snapshot(gradient)
    return arrays, {
        "loss": float(arrays["loss"][0]),
        "gradients": sorted(gradients),
        "input_gradients": sorted(input_gradients),
    }


def _load_quantized(tf, torch, checkpoint_dir):
    """Load a local checkpoint through the official example's custom quantizer.

    The classes below are the example's own definitions (examples/quantization/
    custom_quantization.py); its quantizer performs no weight transformation, so
    the numeric content of this path is the unmodified model forward.  Comparing
    it still exercises the quantization-config loading route end to end.
    """
    import json as _json
    from typing import Any

    from transformers import AutoModelForCausalLM
    from transformers.quantizers import (
        HfQuantizer,
        register_quantization_config,
        register_quantizer,
    )
    from transformers.utils.quantization_config import QuantizationConfigMixin

    @register_quantization_config("custom")
    class CustomConfig(QuantizationConfigMixin):
        def __init__(self):
            self.quant_method = "custom"
            self.bits = 8

        def to_dict(self) -> dict:
            return {"num_bits": self.bits}

        def __repr__(self):
            return self.__class__.__name__ + " " + _json.dumps(
                self.to_dict(), indent=2, sort_keys=True) + "\n"

        def to_diff_dict(self) -> dict:
            output = self.to_dict()
            default = CustomConfig().to_dict()
            return {key: value for key, value in output.items() if value != default[key]}

    @register_quantizer("custom")
    class CustomQuantizer(HfQuantizer):
        def __init__(self, quantization_config, **kwargs):
            super().__init__(quantization_config, **kwargs)
            self.quantization_config = quantization_config
            self.scale_map = {}
            self.device = kwargs.get(
                "device", "cuda" if torch.cuda.is_available() else "cpu")
            self.dtype = kwargs.get("dtype", torch.float32)

        def _process_model_before_weight_loading(self, model, **kwargs):
            return True

        def _process_model_after_weight_loading(self, model, **kwargs):
            return True

        def is_serializable(self):
            return True

        def is_trainable(self):
            return False

    return AutoModelForCausalLM.from_pretrained(
        str(checkpoint_dir), quantization_config=CustomConfig(), dtype="auto")


def _configure_precision(torch, device):
    """Pin both backends to strict FP32 on CUDA and report the effective policy.

    Native Torch enables TF32 for cuDNN convolutions by default while the
    Jittor frontend's cuDNN tier is also "high". Both sides must execute the
    same accumulation precision for the comparison to mean anything, so the
    declared policy is IEEE FP32 for matmul and cuDNN on both backends.
    """
    if device == "cuda":
        backends = getattr(torch, "backends", None)
        matmul = getattr(getattr(backends, "cuda", None), "matmul", None)
        cudnn = getattr(backends, "cudnn", None)
        if matmul is not None and hasattr(matmul, "allow_tf32"):
            matmul.allow_tf32 = False
        if cudnn is not None and hasattr(cudnn, "allow_tf32"):
            cudnn.allow_tf32 = False
        set_precision = getattr(torch, "set_float32_matmul_precision", None)
        if callable(set_precision):
            set_precision("highest")
    backends = getattr(torch, "backends", None)
    matmul = getattr(getattr(backends, "cuda", None), "matmul", None)
    cudnn = getattr(backends, "cudnn", None)
    get_precision = getattr(torch, "get_float32_matmul_precision", None)
    return {
        "device": device,
        "matmul_allow_tf32": bool(getattr(matmul, "allow_tf32", False))
        if matmul is not None else None,
        "cudnn_allow_tf32": bool(getattr(cudnn, "allow_tf32", False))
        if cudnn is not None else None,
        "matmul_precision": get_precision() if callable(get_precision) else None,
    }


def _base_meta(torch, jt, case, device, seed, precision=None, preview_commit=None):
    meta = {
        "schema_version": 1,
        "task": case["task"],
        "case_id": case["case_id"],
        "kind": case["kind"],
        "backend": "jittor" if jt is not None else "torch",
        "native_torch": jt is None,
        "device": device,
        "dtype": case["dtype"],
        "seed": seed,
        "torch_api_version": getattr(torch, "__torch_version__", None) or torch.__version__,
        "versions": versions("jittor" if jt is not None else "torch"),
        "upstream_commit": json.loads((ROOT / "upstream/lock.json").read_text())["commit"],
        "upstream_runtime_files_sha256": upstream_payload(),
        "hardware": cpu_name() if device == "cpu" else _cuda_name(torch),
        "exact_outputs": case.get("exact_outputs", []),
        "parameter_name_basis": "legacy weight-norm names (weight_g/weight_v)",
        "precision": precision,
        "tolerance": tolerance_for(device, case["dtype"]),
    }
    if jt is not None:
        import framework_identity

        if preview_commit:
            # Fix-verification run against an unreleased integration head.
            # The installed payload is the preview build, not the pinned one,
            # so it cannot back an official L2 claim; record what actually ran.
            import jittor

            root = Path(jittor.__file__).resolve().parent
            meta["framework_source_commit"] = preview_commit
            meta["compat_source_commit"] = preview_commit
            meta["framework_payload_sha256"] = {
                "jittor": framework_identity.digest(
                    framework_identity.payload(root, exclude_compat=True)),
                "jittor-compat": framework_identity.digest(
                    framework_identity.payload(root / "compat")),
            }
            meta["preview"] = True
            meta["preview_commit"] = preview_commit
        else:
            config = json.loads((ROOT / "compatibility.json").read_text())
            commits = {
                "jittor": config["framework_source"]["commit"],
                "jittor-compat": config["framework_source"].get(
                    "compat_commit", config["framework_source"]["commit"]
                ),
            }
            meta["framework_source_commit"] = commits["jittor"]
            meta["compat_source_commit"] = commits["jittor-compat"]
            meta["framework_payload_sha256"] = framework_identity.verify(commits)
    return meta


def _emit_one(tf, torch, jt, case, workdir, outdir, device, seed, precision=None,
              preview_commit=None):
    started = time.time()
    task = case["task"]
    arrays = {}
    extra = {}
    if case["kind"] == "structural":
        arrays, extra = _run_structural(tf, torch)
    elif case["kind"] == "scheduler":
        arrays, extra = _run_scheduler(tf, torch)
    elif case["kind"] == "non_numeric":
        extra = {"reason": case["reason"]}
    else:
        info = json.loads((workdir / "weights" / (slug(task) + ".json")).read_text())
        config = tf.AutoConfig.from_pretrained(workdir / "config" / slug(task))
        if case.get("loader") == "quantized_pretrained":
            checkpoint_dir = workdir / "checkpoints" / slug(task)
            model = _load_quantized(tf, torch, checkpoint_dir)
            weights_sha256 = _directory_digest(checkpoint_dir)
        else:
            model = l2_cases.build_model(tf, case, config)
            weights_path = workdir / "weights" / (slug(task) + ".npz")
            weights_sha256 = _load_weights(torch, model, weights_path)
        model.eval()
        if device == "cuda":
            model.to(device)
        _rearm_grads(model)
        input_arrays, inputs = _make_inputs(torch, case["inputs"], seed + SEED_OFFSET_INPUTS, device)
        arrays, run = _run_model(torch, case, model, inputs, arrays, seed, device)
        extra = {
            "model_class": case["model_class"],
            "config_sha256": info["config_sha256"],
            "weights_sha256": weights_sha256,
            "inputs_sha256": _input_digest(input_arrays),
            "parameters": info["parameters"],
            "outputs": {name: {"shape": list(np.asarray(arrays["out::" + name]).shape),
                               "dtype": "float32"} for name in case["outputs"]},
            "loss": run["loss"] if run else None,
            "gradients": run["gradients"] if run else [],
            "input_gradients": run["input_gradients"] if run else [],
        }
        if jt is not None:
            jt.sync_all()
    path = outdir / (slug(task) + ".npz")
    np.savez(path, **arrays)
    meta = _base_meta(torch, jt, case, device, seed, precision, preview_commit)
    meta.update({
        "ok": True,
        "seconds": round(time.time() - started, 3),
        "output_file": path.name,
        "output_sha256": sha256_file(path),
    })
    meta.update(extra)
    (outdir / (slug(task) + ".meta.json")).write_text(json.dumps(meta, indent=1) + "\n")
    return meta


def _cuda_name(torch):
    return torch.cuda.get_device_name(torch.cuda.current_device())


def command_weights(options):
    workdir = outside(options.workdir, "workdir")
    (workdir / "weights").mkdir(parents=True, exist_ok=True)
    torch, jt = _import_torch("torch")
    if jt is not None:
        raise SystemExit("weights must be produced by the native torch oracle")
    results = {}
    for task, case in l2_cases.CASES.items():
        if options.tasks and task not in options.tasks:
            continue
        if case["kind"] != "model":
            continue
        tf = __import__("transformers")
        torch.manual_seed(options.seed)
        config = l2_cases.build_config(tf, case)
        model = l2_cases.build_model(tf, case, config)
        results[task] = _save_weights(tf, case, model, config, workdir, options.seed)
        print("L2_WEIGHTS " + json.dumps({"task": task, "parameters": results[task]["parameters"]}))
    (workdir / "weights" / "oracle.json").write_text(
        json.dumps({"versions": versions("torch"), "seed": options.seed,
                    "upstream_commit": json.loads((ROOT / "upstream/lock.json").read_text())["commit"],
                    "upstream_runtime_files_sha256": upstream_payload(),
                    "torch_native": hasattr(torch, "_C"),
                    "cases": sorted(results)}, indent=1) + "\n"
    )
    return 0


def command_emit(options):
    workdir = outside(options.workdir, "workdir")
    outdir = outside(options.out, "output directory")
    outdir.mkdir(parents=True, exist_ok=True)
    torch, jt = _import_torch(options.backend)
    precision = _configure_precision(torch, options.device)
    failure = 0
    with _device_scope(jt, options.device) as scope:
        fallback_before = jt.core.backend_fallback_count() if jt is not None else None
        for task, case in l2_cases.CASES.items():
            if options.tasks and task not in options.tasks:
                continue
            try:
                meta = _emit_one(tf_module(torch), torch, jt, case, workdir, outdir,
                                 options.device, options.seed, precision,
                                 options.preview_commit)
                print("L2_CASE " + json.dumps({
                    "task": task,
                    "backend": meta["backend"],
                    "ok": True,
                    "seconds": meta["seconds"],
                    "output": str(outdir / meta["output_file"]),
                }))
            except Exception as error:  # noqa: BLE001 - one case must not hide the rest
                failure = 1
                traceback.print_exc()
                message = type(error).__name__ + ": " + str(error)
                try:
                    failure_meta = _base_meta(torch, jt, case, options.device,
                                              options.seed, precision,
                                              options.preview_commit)
                except Exception:  # noqa: BLE001 - identity collection must not mask the cause
                    failure_meta = {"task": task, "case_id": case["case_id"],
                                    "kind": case["kind"], "backend": options.backend,
                                    "native_torch": jt is None, "device": options.device,
                                    "dtype": case["dtype"], "seed": options.seed}
                failure_meta.update(ok=False, error=message)
                (outdir / (slug(task) + ".meta.json")).write_text(
                    json.dumps(failure_meta, indent=1) + "\n")
                print("L2_CASE " + json.dumps({
                    "task": task,
                    "backend": options.backend,
                    "ok": False,
                    "error": message,
                }))
        if jt is not None:
            jt.sync_all()
            fallback_after = jt.core.backend_fallback_count()
            if fallback_after != fallback_before:
                raise SystemExit("Jittor backend fallback occurred during L2 emit")
            (outdir / "fallback.json").write_text(
                json.dumps({"before": fallback_before, "after": fallback_after}) + "\n"
            )
    return failure


def tf_module(torch):
    import transformers

    if getattr(transformers, "__file__", "").startswith(str(ROOT)):
        raise SystemExit("transformers resolved inside the source checkout")
    return transformers


def _compare_tensor(reference, candidate, atol, rtol):
    row = {"shape": list(reference.shape), "dtype": str(reference.dtype)}
    if reference.shape != candidate.shape:
        row.update(passed=False, error="shape differs")
        return row
    if reference.dtype != candidate.dtype:
        row.update(passed=False, error="dtype differs")
        return row
    ref = reference.astype("float64")
    cand = candidate.astype("float64")
    ref_nan, cand_nan = np.isnan(ref), np.isnan(cand)
    ref_inf, cand_inf = np.isinf(ref), np.isinf(cand)
    row["nan_count"] = int(ref_nan.sum())
    row["inf_count"] = int(ref_inf.sum())
    row["nan_mask_match"] = bool(np.array_equal(ref_nan, cand_nan))
    row["inf_mask_match"] = bool(
        np.array_equal(ref_inf, cand_inf)
        and np.array_equal(np.sign(ref[ref_inf]), np.sign(cand[cand_inf]))
    )
    finite = ~(ref_nan | cand_nan | ref_inf | cand_inf)
    if finite.any():
        delta = np.abs(ref[finite] - cand[finite])
        denominator = np.maximum(np.abs(ref[finite]), 1e-12)
        row["max_abs_diff"] = float(delta.max())
        row["max_rel_diff"] = float((delta / denominator).max())
        row["mean_abs_diff"] = float(delta.mean())
        budget = atol + rtol * np.abs(ref[finite])
        row["max_tolerance_overrun"] = float((delta - budget).max())
        with np.errstate(divide="ignore", invalid="ignore"):
            ratio = np.where(budget > 0, delta / budget,
                             np.where(delta == 0, 0.0, np.inf))
        row["max_error_ratio"] = float(ratio.max()) if ratio.size else 0.0
        row["passed"] = bool(
            row["max_tolerance_overrun"] <= 0
            and row["nan_mask_match"]
            and row["inf_mask_match"]
        )
    else:
        row.update(max_abs_diff=0.0, max_rel_diff=0.0, mean_abs_diff=0.0,
                   max_tolerance_overrun=0.0, max_error_ratio=0.0,
                   passed=bool(row["nan_mask_match"] and row["inf_mask_match"]))
    return row


def _canonical_digest(mapping):
    return hashlib.sha256(
        json.dumps(mapping, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def _precision_equal(reference, candidate):
    if reference is None and candidate is None:
        # Records created before the precision policy was recorded did not
        # declare one; neither side can contradict the other.
        return True
    if reference is None or candidate is None:
        return False
    keys = ("matmul_allow_tf32", "cudnn_allow_tf32", "matmul_precision")
    return all(reference.get(key) == candidate.get(key) for key in keys)


def _load_meta(directory):
    metas = {}
    for path in sorted(Path(directory).glob("*.meta.json")):
        meta = json.loads(path.read_text())
        metas[meta["task"]] = meta
    return metas


def command_compare(options):
    reference_dir = outside(options.reference, "reference directory")
    candidate_dir = outside(options.candidate, "candidate directory")
    report_path = outside(options.out, "report")
    report_path.parent.mkdir(parents=True, exist_ok=True)
    ref_metas, cand_metas = _load_meta(reference_dir), _load_meta(candidate_dir)
    tasks = options.tasks or sorted(set(ref_metas) | set(cand_metas))
    report = {"schema_version": 1, "backend_pair": ["torch", "jittor"],
              "upstream_commit": None, "preview_commit": None,
              "tolerance_policy": TOLERANCE, "cases": {}}
    overall = True
    for task in tasks:
        if task not in ref_metas or not cand_metas.get(task):
            present = ref_metas.get(task) or cand_metas.get(task) or {}
            missing = "reference" if task not in ref_metas else "candidate"
            report["cases"][task] = {
                "passed": False, "case_id": present.get("case_id"),
                "kind": present.get("kind"), "device": present.get("device"),
                "seed": present.get("seed"), "dtype": present.get("dtype"),
                "error": "missing %s meta record" % missing,
            }
            overall = False
            print("L2_COMPARE " + json.dumps({
                "task": task, "passed": False,
                "error": report["cases"][task]["error"]}))
            continue
        ref_meta, cand_meta = ref_metas[task], cand_metas[task]
        ref_meta, cand_meta = ref_metas[task], cand_metas[task]
        case = l2_cases.CASES.get(task, {})
        entry = {"case_id": ref_meta["case_id"], "kind": ref_meta["kind"],
                 "device": ref_meta["device"], "seed": ref_meta["seed"],
                 "dtype": ref_meta["dtype"],
                 "tolerance": tolerance_for(ref_meta["device"], ref_meta["dtype"])}
        if not ref_meta.get("ok", True) or not cand_meta.get("ok", True):
            entry.update(
                passed=False,
                error=(ref_meta.get("error") or cand_meta.get("error")
                       or "one backend did not complete this case"),
                reference={"backend": "torch", "torch": ref_meta["versions"].get("torch"),
                           "transformers": ref_meta["versions"].get("transformers"),
                           "hardware": ref_meta.get("hardware"),
                           "upstream_commit": ref_meta.get("upstream_commit")},
                candidate={"backend": "jittor",
                           "torch_api": cand_meta.get("torch_api_version"),
                           "jittor": cand_meta["versions"].get("jittor"),
                           "jittor_compat": cand_meta["versions"].get("jittor-compat"),
                           "jittor_transformers": cand_meta["versions"].get("jittor-transformers"),
                           "framework_source_commit": cand_meta.get("framework_source_commit"),
                           "framework_payload_sha256": cand_meta.get("framework_payload_sha256"),
                           "hardware": cand_meta.get("hardware")},
                versions={"transformers": ref_meta["versions"].get("transformers"),
                          "jittor-transformers": cand_meta["versions"].get("jittor-transformers")},
                upstream_commit=ref_meta.get("upstream_commit"))
            report["cases"][task] = entry
            report["upstream_commit"] = ref_meta.get("upstream_commit")
            overall = False
            print("L2_COMPARE " + json.dumps({
                "task": task, "passed": False,
                "error": entry["error"],
            }))
            continue
        if ref_meta["kind"] == "non_numeric":
            entry.update(passed=True, status="not_applicable",
                         reason=cand_meta.get("reason", ref_meta.get("reason")))
            report["cases"][task] = entry
            continue
        checks = {
            "native_reference": bool(ref_meta.get("native_torch")),
            "jittor_candidate": cand_meta.get("native_torch") is False,
            "same_device": ref_meta["device"] == cand_meta["device"],
            "same_hardware": ref_meta["hardware"] == cand_meta["hardware"],
            "same_torch_api": str(ref_meta["versions"].get("torch", "")).split("+")[0]
            == str(cand_meta.get("torch_api_version", "")).split("+")[0],
            "same_precision": _precision_equal(ref_meta.get("precision"),
                                               cand_meta.get("precision")),
            "same_dtype": ref_meta["dtype"] == cand_meta["dtype"],
            "same_seed": ref_meta["seed"] == cand_meta["seed"],
            "same_upstream_commit": ref_meta["upstream_commit"] == cand_meta["upstream_commit"],
            "same_transformers_version": ref_meta["versions"].get("transformers")
            == cand_meta["versions"].get("transformers"),
            "same_upstream_payload": ref_meta["upstream_runtime_files_sha256"]
            == cand_meta["upstream_runtime_files_sha256"],
        }
        if ref_meta["kind"] == "model":
            checks["same_config"] = ref_meta["config_sha256"] == cand_meta["config_sha256"]
            checks["same_weights"] = ref_meta["weights_sha256"] == cand_meta["weights_sha256"]
            checks["same_inputs"] = ref_meta["inputs_sha256"] == cand_meta["inputs_sha256"]
            checks["same_gradient_inventory"] = ref_meta["gradients"] == cand_meta["gradients"]
            checks["same_input_gradient_inventory"] = (
                ref_meta["input_gradients"] == cand_meta["input_gradients"])
        if cand_meta.get("backend") == "jittor":
            fallback = candidate_dir / "fallback.json"
            if fallback.exists():
                counts = json.loads(fallback.read_text())
                checks["zero_fallback"] = counts["before"] == counts["after"]
            else:
                checks["zero_fallback"] = False
        entry["provenance_checks"] = checks
        provenance_ok = all(checks.values())
        rows = {}
        ref = np.load(reference_dir / ref_meta["output_file"])
        cand = np.load(candidate_dir / cand_meta["output_file"])
        ref_keys, cand_keys = set(ref.files), set(cand.files)
        key_set_ok = ref_keys == cand_keys
        if ref_meta["kind"] == "structural":
            if "structural::json" in ref_keys and "structural::json" in cand_keys:
                structural_ok = bool(np.array_equal(
                    ref["structural::json"], cand["structural::json"]))
            else:
                structural_ok = False
            entry["structural_json_equal"] = structural_ok
            tolerance = {"atol": 0.0, "rtol": 0.0}
        else:
            structural_ok = True
            tolerance = tolerance_for(ref_meta["device"], ref_meta["dtype"])
        exact = set(ref_meta.get("exact_outputs", [])) | {"lr_trajectory", "metric_trajectory"}
        for key in sorted(ref_keys & cand_keys):
            if key == "structural::json":
                continue
            name = key
            row_tolerance = (
                {"atol": 0.0, "rtol": 0.0}
                if name in exact or name.replace("out::", "") in exact
                else tolerance
            )
            rows[key] = _compare_tensor(ref[key], cand[key],
                                        row_tolerance["atol"], row_tolerance["rtol"])
            rows[key]["atol"] = row_tolerance["atol"]
            rows[key]["rtol"] = row_tolerance["rtol"]
        entry["tensors"] = rows
        entry["key_set_equal"] = key_set_ok
        entry["passed"] = bool(provenance_ok and structural_ok and key_set_ok
                               and all(row["passed"] for row in rows.values()))
        if not entry["passed"]:
            reasons = []
            failed_checks = [name for name, value in checks.items() if not value]
            if failed_checks:
                reasons.append("provenance failed: " + ", ".join(failed_checks))
            if ref_meta["kind"] == "model":
                missing = sorted(set(ref_meta["gradients"]) - set(cand_meta["gradients"]))
                extra = sorted(set(cand_meta["gradients"]) - set(ref_meta["gradients"]))
                if missing:
                    reasons.append("%d reference gradient(s) missing in candidate: %s"
                                   % (len(missing), ", ".join(missing[:3])))
                if extra:
                    reasons.append("%d candidate gradient(s) absent from reference: %s"
                                   % (len(extra), ", ".join(extra[:3])))
            failed_tensors = sorted(name for name, row in rows.items()
                                    if not row.get("passed"))
            if failed_tensors:
                reasons.append("%d tensor(s) outside tolerance: %s"
                               % (len(failed_tensors), ", ".join(failed_tensors[:3])))
            if not structural_ok:
                reasons.append("structural contract differs")
            if not key_set_ok:
                reasons.append("tensor key sets differ")
            entry["error"] = "; ".join(reasons) or "comparison failed"
        outputs = [row for key, row in rows.items() if key.startswith("out::")]
        gradients = [row for key, row in rows.items() if key.startswith("grad::")]
        input_gradients = [row for key, row in rows.items() if key.startswith("ingrad::")]
        entry["max_abs_diff_outputs"] = max(
            (row.get("max_abs_diff", 0.0) for row in outputs), default=0.0)
        entry["max_rel_diff_outputs"] = max(
            (row.get("max_rel_diff", 0.0) for row in outputs), default=0.0)
        entry["max_abs_diff_gradients"] = max(
            (row.get("max_abs_diff", 0.0) for row in gradients + input_gradients), default=0.0)
        entry["max_rel_diff_gradients"] = max(
            (row.get("max_rel_diff", 0.0) for row in gradients + input_gradients), default=0.0)
        entry["max_error_ratio_outputs"] = max(
            (row.get("max_error_ratio", 0.0) for row in outputs), default=0.0)
        entry["max_error_ratio_gradients"] = max(
            (row.get("max_error_ratio", 0.0) for row in gradients + input_gradients),
            default=0.0)
        entry["compared_tensors"] = len(rows)
        entry["reference"] = {
            "backend": "torch",
            "torch": ref_meta["versions"].get("torch"),
            "torch_api": ref_meta.get("torch_api_version"),
            "transformers": ref_meta["versions"].get("transformers"),
            "hardware": ref_meta["hardware"],
            "upstream_commit": ref_meta["upstream_commit"],
            "upstream_payload_sha256": _canonical_digest(
                ref_meta["upstream_runtime_files_sha256"]),
        }
        entry["candidate"] = {
            "backend": "jittor",
            "torch_api": cand_meta.get("torch_api_version"),
            "transformers": cand_meta["versions"].get("transformers"),
            "jittor": cand_meta["versions"].get("jittor"),
            "jittor_compat": cand_meta["versions"].get("jittor-compat"),
            "jittor_transformers": cand_meta["versions"].get("jittor-transformers"),
            "framework_source_commit": cand_meta.get("framework_source_commit"),
            "compat_source_commit": cand_meta.get("compat_source_commit"),
            "framework_payload_sha256": cand_meta.get("framework_payload_sha256"),
            "hardware": cand_meta["hardware"],
        }
        entry["versions"] = {
            "transformers": cand_meta["versions"].get("transformers"),
            "jittor-transformers": cand_meta["versions"].get("jittor-transformers"),
        }
        entry["precision"] = ref_meta.get("precision")
        entry["preview_commit"] = cand_meta.get("preview_commit")
        if cand_meta.get("preview_commit"):
            report["preview_commit"] = cand_meta["preview_commit"]
        entry["upstream_commit"] = ref_meta["upstream_commit"]
        report["upstream_commit"] = ref_meta["upstream_commit"]
        if ref_meta["kind"] == "model":
            entry["digests"] = {
                "config_sha256": ref_meta["config_sha256"],
                "weights_sha256": ref_meta["weights_sha256"],
                "inputs_sha256": ref_meta["inputs_sha256"],
            }
            entry["model_class"] = ref_meta.get("model_class")
            entry["parameters"] = ref_meta.get("parameters")
            entry["outputs"] = ref_meta["outputs"]
            entry["gradient_count"] = len(ref_meta["gradients"])
            entry["input_gradient_count"] = len(ref_meta["input_gradients"])
        report["cases"][task] = entry
        overall = overall and entry["passed"]
        print("L2_COMPARE " + json.dumps({
            "task": task,
            "passed": entry["passed"],
            "max_abs_output": entry["max_abs_diff_outputs"],
            "max_rel_output": entry["max_rel_diff_outputs"],
            "max_abs_grad": entry["max_abs_diff_gradients"],
            "tensors": entry["compared_tensors"],
        }))
    report["passed"] = overall
    report_path.write_text(json.dumps(report, indent=1) + "\n")
    print("L2_RESULT " + json.dumps({"passed": overall, "cases": len(report["cases"])}))
    return 0 if overall else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    weights = sub.add_parser("weights", help="oracle builds and saves all shared weights")
    weights.add_argument("--workdir", required=True)
    weights.add_argument("--seed", type=int, default=0)
    weights.add_argument("--tasks", nargs="*")
    weights.set_defaults(func=command_weights)
    emit = sub.add_parser("emit", help="run every case under one backend")
    emit.add_argument("--backend", choices=("torch", "jittor"), required=True)
    emit.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    emit.add_argument("--workdir", required=True)
    emit.add_argument("--out", required=True)
    emit.add_argument("--seed", type=int, default=0)
    emit.add_argument("--tasks", nargs="*")
    emit.add_argument("--preview-commit",
                      help="Jittor frontend commit of a fix-verification build; "
                           "records a preview, never a pinned L2 claim")
    emit.set_defaults(func=command_emit)
    compare = sub.add_parser("compare", help="compare candidate against the oracle")
    compare.add_argument("--reference", required=True)
    compare.add_argument("--candidate", required=True)
    compare.add_argument("--out", required=True)
    compare.add_argument("--tasks", nargs="*")
    compare.set_defaults(func=command_compare)
    options = parser.parse_args()
    return options.func(options)


if __name__ == "__main__":
    raise SystemExit(main())
