#!/usr/bin/env python3
"""CUDA latency benchmark: native PyTorch oracle vs the Jittor torch frontend.

The oracle (an independent native-Torch environment) builds each workload's
config, weights and inputs once and stores them.  Each backend then rebuilds
the model from the same config, loads those exact bytes, and measures
synchronized steady-state latency: warmup excludes JIT compilation and kernel
selection, every timed iteration is bracketed by synchronize(), and the first
call is reported separately as cold start.

    # native oracle, CPU only, creates shared config/weights/inputs
    python tools/bench_cuda.py prepare --workdir "$WORK" --qwen3-model "$MODEL"

    # one process per runtime; never share an environment between them
    python tools/bench_cuda.py run --backend torch   --device cuda \
        --workdir "$WORK" --out "$WORK/torch"
    python tools/bench_cuda.py run --backend jittor --device cuda \
        --workdir "$WORK" --out "$WORK/jittor"

    python tools/bench_cuda.py report --reference "$WORK/torch" \
        --candidate "$WORK/jittor" --out "$WORK/report.json"

Both sides run float32 with TF32 disabled: native Torch sets matmul and cuDNN
allow_tf32 to False and float32 matmul precision to "highest"; the Jittor
frontend sets float32_matmul_precision and float32_cudnn_precision to
"highest".  The Jittor run uses backend_fallback="error" and fails if any
fallback counter moves, so a CPU implementation cannot hide inside a CUDA
number.

Optimization runs use two extra switches, applied identically to both
backends: --attn-implementation eager selects transformers' eager attention
(the shim's SDPA wrapper reads the attention mask back to the host, which
disables Jittor's graph replay) and --forward-no-cache passes use_cache=False
to encoder-decoder models (a replay cannot rebuild a returned cache).
--compile enables Jittor graph replay via torch.compile(mode="reduce-overhead")
for inference modules and for a whole training-step callable.  --torch-compile
(default|reduce-overhead) does the same on the native PyTorch side and records
Dynamo/Inductor counters: the run refuses to complete if no frame was compiled,
so an eager fallback cannot be reported as a compiled number.  For like-for-like
claims compare Jittor default with torch eager, Jittor default with
torch.compile, and Jittor --compile with torch.compile.
"""
import argparse
import gc
import hashlib
import json
import math
import statistics
import sys
import time
import traceback
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

import _runtime  # noqa: E402
import l2_parity  # noqa: E402


# ---------------------------------------------------------------------------
# Workloads.  Tiny configs keep each run short; every shape is recorded in the
# result JSON and the docs table.  Dropout is zero so inference and training
# are deterministic under the same seed.
# ---------------------------------------------------------------------------

def _bert_config(tf):
    return tf.BertConfig(
        vocab_size=128, hidden_size=64, num_hidden_layers=2,
        num_attention_heads=2, intermediate_size=128,
        max_position_embeddings=128, type_vocab_size=2, num_labels=3,
        hidden_dropout_prob=0.0, attention_probs_dropout_prob=0.0,
    )


def _vit_config(tf):
    # 64x64 image, 8x8 patches -> 64 patch tokens + 1 CLS token.
    return tf.ViTConfig(
        hidden_size=64, num_hidden_layers=2, num_attention_heads=2,
        intermediate_size=128, image_size=64, patch_size=8, num_channels=3,
        num_labels=3, hidden_dropout_prob=0.0,
        attention_probs_dropout_prob=0.0,
    )


def _whisper_config(tf):
    # 16 mel bins x 64 frames (2*max_source_positions); 32 decoder tokens.
    return tf.WhisperConfig(
        d_model=64, encoder_layers=2, decoder_layers=2,
        encoder_attention_heads=2, decoder_attention_heads=2,
        encoder_ffn_dim=128, decoder_ffn_dim=128, vocab_size=128,
        num_mel_bins=16, max_source_positions=32, max_target_positions=32,
        dropout=0.0, attention_dropout=0.0, activation_dropout=0.0,
        pad_token_id=0, bos_token_id=1, eos_token_id=2,
        decoder_start_token_id=1,
    )


def _clip_config(tf):
    text = tf.CLIPTextConfig(
        vocab_size=128, hidden_size=64, intermediate_size=128,
        num_hidden_layers=2, num_attention_heads=2,
        max_position_embeddings=128, hidden_dropout_prob=0.0,
        attention_dropout=0.0, bos_token_id=0, eos_token_id=1,
    )
    vision = tf.CLIPVisionConfig(
        hidden_size=64, intermediate_size=128, num_hidden_layers=2,
        num_attention_heads=2, image_size=32, patch_size=8, num_channels=3,
        hidden_dropout_prob=0.0, attention_dropout=0.0,
    )
    return tf.CLIPConfig(
        text_config=text.to_dict(), vision_config=vision.to_dict(),
        projection_dim=32,
    )


def _t5_config(tf):
    return tf.T5Config(
        vocab_size=128, d_model=64, d_ff=128, d_kv=32, num_layers=2,
        num_decoder_layers=2, num_heads=2, dropout_rate=0.0,
        pad_token_id=0, eos_token_id=1, decoder_start_token_id=0,
    )


_BERT_INPUTS = {
    "input_ids": {"kind": "int64", "shape": (8, 128), "high": 128},
    "attention_mask": {"kind": "ones_int64", "shape": (8, 128)},
    "token_type_ids": {"kind": "int64", "shape": (8, 128), "high": 2},
    "labels": {"kind": "int64", "shape": (8,), "high": 3},
}

CASES = {
    "bert_inference": dict(
        workload="BertForSequenceClassification forward, B=8, S=128",
        model_class="BertForSequenceClassification", config=_bert_config,
        inputs=dict(_BERT_INPUTS),
        forward_inputs=("input_ids", "attention_mask", "token_type_ids"),
        output="logits", train=False, samples=8, tokens=8 * 128,
    ),
    "vit_inference": dict(
        workload="ViTForImageClassification forward, B=8, 3x64x64, 8x8 patches",
        model_class="ViTForImageClassification", config=_vit_config,
        inputs={
            "pixel_values": {"kind": "float32", "shape": (8, 3, 64, 64)},
            "labels": {"kind": "int64", "shape": (8,), "high": 3},
        },
        forward_inputs=("pixel_values",),
        output="logits", train=False, samples=8, tokens=8 * 65,
    ),
    "whisper_forward": dict(
        workload="WhisperForConditionalGeneration forward, B=8, 16x64 features, 32 decoder tokens",
        model_class="WhisperForConditionalGeneration", config=_whisper_config,
        inputs={
            "input_features": {"kind": "float32", "shape": (8, 16, 64)},
            "decoder_input_ids": {"kind": "int64", "shape": (8, 32), "high": 128},
        },
        forward_inputs=("input_features", "decoder_input_ids"),
        supports_use_cache=True,
        output="logits", train=False, samples=8, tokens=8 * 32,
    ),
    "clip_contrastive": dict(
        workload="CLIPModel forward, B=8, text S=128, image 3x32x32",
        model_class="CLIPModel", config=_clip_config,
        inputs={
            "input_ids": {"kind": "int64", "shape": (8, 128), "high": 128},
            "attention_mask": {"kind": "ones_int64", "shape": (8, 128)},
            "pixel_values": {"kind": "float32", "shape": (8, 3, 32, 32)},
        },
        forward_inputs=("input_ids", "attention_mask", "pixel_values"),
        output="logits_per_image", train=False, samples=8, tokens=8 * 128,
    ),
    "t5_seq2seq": dict(
        workload="T5ForConditionalGeneration forward, B=8, encoder S=128, decoder S=32",
        model_class="T5ForConditionalGeneration", config=_t5_config,
        inputs={
            "input_ids": {"kind": "int64", "shape": (8, 128), "high": 128},
            "attention_mask": {"kind": "ones_int64", "shape": (8, 128)},
            "decoder_input_ids": {"kind": "int64", "shape": (8, 32), "high": 128},
        },
        forward_inputs=("input_ids", "attention_mask", "decoder_input_ids"),
        supports_use_cache=True,
        output="logits", train=False, samples=8, tokens=8 * 128,
    ),
    "bert_train": dict(
        workload="BertForSequenceClassification fwd+bwd+AdamW, B=8, S=128",
        model_class="BertForSequenceClassification", config=_bert_config,
        inputs=dict(_BERT_INPUTS),
        forward_inputs=("input_ids", "attention_mask", "token_type_ids"),
        output="logits", train=True, samples=8, tokens=8 * 128,
    ),
    "vit_train": dict(
        workload="ViTForImageClassification fwd+bwd+AdamW, B=8, 3x64x64, 8x8 patches",
        model_class="ViTForImageClassification", config=_vit_config,
        inputs={
            "pixel_values": {"kind": "float32", "shape": (8, 3, 64, 64)},
            "labels": {"kind": "int64", "shape": (8,), "high": 3},
        },
        forward_inputs=("pixel_values",),
        output="logits", train=True, samples=8, tokens=8 * 65,
    ),
    "qwen3_prefill": dict(
        workload="Qwen3-0.6B prefill forward, B=1, S=128, fp32, no KV cache",
        from_config="AutoModelForCausalLM", checkpoint=True,
        inputs={
            "input_ids": {"kind": "int64", "shape": (1, 128), "high": 151936},
            "attention_mask": {"kind": "ones_int64", "shape": (1, 128)},
        },
        forward_inputs=("input_ids", "attention_mask"),
        forward_kwargs={"use_cache": False},
        supports_use_cache=True,
        output="logits", train=False, samples=1, tokens=128,
    ),
}


def selected_cases(names):
    if not names:
        return list(CASES.items())
    missing = [name for name in names if name not in CASES]
    if missing:
        raise SystemExit("unknown case(s): " + ", ".join(missing))
    return [(name, CASES[name]) for name in names]


# ---------------------------------------------------------------------------
# Shared weights and inputs
# ---------------------------------------------------------------------------

def _weights_inventory(model):
    return l2_parity._independent_inventory(l2_parity._transferable(model))


def _arrays_digest(arrays):
    return l2_parity._input_digest({name: np.asarray(value) for name, value in arrays.items()})


def export_weights(model, path):
    from safetensors.numpy import save_file

    arrays = {}
    for canonical, (_, value) in _weights_inventory(model).items():
        arrays[canonical] = np.ascontiguousarray(value.detach().cpu().numpy())
    path.parent.mkdir(parents=True, exist_ok=True)
    save_file(arrays, str(path))
    return l2_parity.sha256_file(path), _arrays_digest(arrays)


def _inventory_summary(inventory):
    """Return (value digest, per-key dtype map) in one pass.

    Integer arrays are cast to int64 for the digest: the Jittor frontend
    stores index buffers such as ``position_ids`` as int32 while native Torch
    stores int64, with identical values.  The dtype difference is returned in
    the map and reported, so it stays visible instead of being hidden.
    Floating-point dtypes are hashed as they are, so a real precision
    difference still changes the digest.
    """
    digest = hashlib.sha256()
    dtypes = {}
    for canonical in sorted(inventory):
        array = np.ascontiguousarray(
            inventory[canonical][1].detach().cpu().numpy())
        dtypes[canonical] = str(array.dtype)
        if np.issubdtype(array.dtype, np.integer):
            array = array.astype(np.int64)
        digest.update(canonical.encode())
        digest.update(str(array.dtype).encode())
        digest.update(str(array.shape).encode())
        digest.update(array.tobytes())
    return digest.hexdigest(), dtypes


def load_weights(torch, model, path, weights_sha256):
    from safetensors import safe_open

    if l2_parity.sha256_file(path) != weights_sha256:
        raise RuntimeError("weights file does not match the oracle digest")
    available = _weights_inventory(model)
    with safe_open(str(path), framework="numpy") as handle:
        missing = sorted(set(handle.keys()) - set(available))
        unset = sorted(set(available) - set(handle.keys()))
        if missing or unset:
            raise RuntimeError(
                "weight inventory differs: no counterpart %s; no saved weight %s"
                % (missing[:5], unset[:5])
            )
        with torch.no_grad():
            # Streaming read: get_tensor returns one array at a time, so a
            # 0.6B-parameter checkpoint does not materialize twice in host RAM.
            for canonical, (_, value) in available.items():
                array = handle.get_tensor(canonical)
                # safetensors stores 0-dim arrays as shape (1,); restore the
                # parameter's declared shape so scalar weights copy exactly.
                if tuple(array.shape) != tuple(value.shape):
                    if int(np.prod(array.shape)) != int(np.prod(value.shape)):
                        raise RuntimeError("weight shape differs: " + canonical)
                    array = array.reshape(tuple(value.shape))
                value.copy_(torch.from_numpy(array))
    return _inventory_summary(available)


def load_inputs(torch, path, device):
    data = np.load(path)
    arrays, tensors = {}, {}
    for name in sorted(data.files):
        array = np.array(data[name], copy=True)
        arrays[name] = array
        tensor = torch.from_numpy(array)
        if device != "cpu":
            tensor = tensor.to(device)
        if array.dtype == np.float32:
            tensor.requires_grad_(True)
        tensors[name] = tensor
    return arrays, tensors


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def command_prepare(options):
    workdir = l2_parity.outside(options.workdir, "workdir")
    cases = selected_cases(options.cases)
    if any(case.get("checkpoint") for _, case in cases) and not options.qwen3_model:
        raise SystemExit("--qwen3-model is required for the qwen3_prefill case")
    for sub in ("config", "weights", "inputs", "meta"):
        (workdir / sub).mkdir(parents=True, exist_ok=True)

    record = {"schema_version": 1, "command": "prepare", "seed": options.seed,
              "cases": {}, "status": "running"}
    try:
        with _runtime.runtime_context("torch", "cpu") as (torch, selected, identity):
            import transformers as tf

            for name, case in cases:
                torch.manual_seed(options.seed)
                if case.get("checkpoint"):
                    checkpoint = Path(options.qwen3_model).expanduser().resolve()
                    if not (checkpoint / "config.json").is_file():
                        raise ValueError("--qwen3-model must be a local checkpoint directory")
                    config = tf.AutoConfig.from_pretrained(str(checkpoint))
                    model = tf.AutoModelForCausalLM.from_pretrained(
                        str(checkpoint), dtype=torch.float32, local_files_only=True)
                    if "vocab_size" in case.get("inputs", {}).get("input_ids", {}) and (
                            case["inputs"]["input_ids"]["high"] != config.vocab_size):
                        raise RuntimeError("qwen3 vocab_size differs from the declared input range")
                else:
                    config = case["config"](tf)
                    model = getattr(tf, case["model_class"])(config)

                config_dir = workdir / "config" / name
                config_dir.mkdir(parents=True, exist_ok=True)
                config.save_pretrained(config_dir)
                weights_path = workdir / "weights" / (name + ".safetensors")
                weights_sha, weights_digest = export_weights(model, weights_path)

                input_arrays, _ = l2_parity._make_inputs(
                    torch, case["inputs"], options.seed + l2_parity.SEED_OFFSET_INPUTS, "cpu")
                input_path = workdir / "inputs" / (name + ".npz")
                np.savez(input_path, **input_arrays)

                meta = {
                    "schema_version": 1, "case": name,
                    "workload": case["workload"],
                    "model_class": (case.get("from_config") or case["model_class"]),
                    "train": bool(case.get("train")),
                    "output": case["output"],
                    "forward_inputs": list(case["forward_inputs"]),
                    "forward_kwargs": case.get("forward_kwargs", {}),
                    "checkpoint": bool(case.get("checkpoint")),
                    "samples_per_iter": case["samples"],
                    "tokens_per_iter": case.get("tokens"),
                    "dtype": "float32",
                    "seed": options.seed,
                    "config": config.to_dict(),
                    "config_sha256": l2_parity._config_digest(config),
                    "parameters": int(sum(value.numel() for value in model.parameters())),
                    "weights_sha256": weights_sha,
                    "weights_digest": weights_digest,
                    "inputs_sha256": l2_parity._input_digest(input_arrays),
                    "input_shapes": {key: list(np.asarray(value).shape)
                                     for key, value in input_arrays.items()},
                    "versions": l2_parity.versions("torch"),
                    "hardware": identity.get("hardware"),
                    "upstream_commit": json.loads(
                        (ROOT / "upstream/lock.json").read_text())["commit"],
                }
                (workdir / "meta" / (name + ".json")).write_text(
                    json.dumps(meta, indent=1) + "\n")
                record["cases"][name] = {"parameters": meta["parameters"],
                                         "weights_sha256": weights_sha,
                                         "inputs_sha256": meta["inputs_sha256"]}
                print("BENCH_PREPARE " + json.dumps({"case": name,
                                                     "parameters": meta["parameters"]}))
        record["status"] = "completed"
    except Exception as error:  # noqa: BLE001 - one failure still leaves a record
        record.update(status="failed", error=type(error).__name__ + ": " + str(error))
        raise
    finally:
        target = workdir / "prepare.json"
        if target.exists():
            target.unlink()
        target.write_text(json.dumps(record, indent=1) + "\n")
    return 0


def _configure_precision(torch, jt, device):
    precision = l2_parity._configure_precision(torch, device) if device == "cuda" else {
        "device": device}
    cudnn = getattr(getattr(torch, "backends", None), "cudnn", None)
    if cudnn is not None:
        try:
            cudnn.benchmark = False
            precision["cudnn_benchmark"] = bool(cudnn.benchmark)
        except Exception:  # noqa: BLE001 - not every frontend exposes the flag
            pass
    if jt is not None:
        jt.flags.float32_matmul_precision = "highest"
        jt.flags.float32_cudnn_precision = "highest"
        jt.flags.cuda_allow_tf32 = 0
        jt.flags.cuda_allow_cudnn_tf32 = 0
        # The torch shim has no set_float32_matmul_precision(), so declare the
        # effective policy explicitly instead of leaving the key unset.
        precision["matmul_allow_tf32"] = False
        precision["cudnn_allow_tf32"] = False
        precision["matmul_precision"] = "highest"
        precision["jittor"] = {
            "float32_matmul_precision": str(jt.flags.float32_matmul_precision),
            "float32_cudnn_precision": str(jt.flags.float32_cudnn_precision),
            "cuda_allow_tf32": int(jt.flags.cuda_allow_tf32),
            "cuda_allow_cudnn_tf32": int(jt.flags.cuda_allow_cudnn_tf32),
        }
        state = getattr(jt, "float32_precision_state", None)
        if callable(state):
            precision["jittor"]["precision_state"] = list(state())
    return precision


def _identity_record(identity):
    keys = ("hardware", "backend", "device", "tensor_device", "upstream_commit",
            "framework_source_commit", "compat_source_commit", "fallback_before")
    return {key: identity.get(key) for key in keys if key in identity}


def _model_step(torch, model, case, inputs, forward_kwargs=None):
    forward = {name: inputs[name] for name in case["forward_inputs"]}
    forward.update(case.get("forward_kwargs", {}))
    if forward_kwargs:
        forward.update(forward_kwargs)
    if case.get("train"):
        optimizer = torch.optim.AdamW(
            [parameter for parameter in model.parameters()
             if getattr(parameter, "requires_grad", True)], lr=1e-4)

        def step():
            model.zero_grad()
            output = getattr(model(**forward), case["output"])
            loss = output.float().square().mean()
            loss.backward()
            optimizer.step()
            return loss
    else:
        def step():
            return getattr(model(**forward), case["output"])
    return step


def _measure(step, sync, warmup, iterations):
    gc.collect()
    sync()
    started = time.perf_counter()
    output = step()
    sync()
    cold_start = time.perf_counter() - started
    del output
    for _ in range(warmup):
        output = step()
        sync()
        del output
    times = []
    gc.disable()
    try:
        for _ in range(iterations):
            sync()
            started = time.perf_counter()
            output = step()
            sync()
            times.append(time.perf_counter() - started)
            del output
    finally:
        gc.enable()
    ordered = sorted(times)
    return {
        "iterations": iterations,
        "warmup": warmup,
        "cold_start_seconds": cold_start,
        "latency_seconds": times,
        "median_seconds": statistics.median(times),
        "mean_seconds": statistics.fmean(times),
        "p90_seconds": ordered[min(len(ordered) - 1,
                                   int(math.ceil(0.90 * len(ordered))) - 1)],
        "p95_seconds": ordered[min(len(ordered) - 1,
                                   int(math.ceil(0.95 * len(ordered))) - 1)],
        "min_seconds": ordered[0],
        "max_seconds": ordered[-1],
        "total_seconds": sum(times),
    }


def _dynamo_counters():
    """A plain copy of torch._dynamo's compile counters, or {} if absent."""
    try:
        from torch._dynamo import utils as dynamo_utils

        def plain(value):
            if isinstance(value, dict):
                return {str(key): plain(item) for key, item in value.items()}
            return int(value) if isinstance(value, int) else str(value)

        return plain(dynamo_utils.counters)
    except Exception:  # noqa: BLE001 - instrumentation must not hide a run
        return {}


def _counter_delta(before, after):
    delta = {}
    for key, value in after.items():
        if isinstance(value, dict):
            old = before.get(key, {}) if isinstance(before.get(key), dict) else {}
            delta[key] = {}
            for name, item in value.items():
                previous = old.get(name, 0)
                delta[key][name] = (item - previous
                                    if isinstance(item, int) and isinstance(previous, int)
                                    else item)
        else:
            delta[key] = value
    return delta


def _run_case(torch, jt, identity, precision, workdir, name, case, options):
    meta = json.loads((workdir / "meta" / (name + ".json")).read_text())
    import transformers as tf

    config = tf.AutoConfig.from_pretrained(str(workdir / "config" / name))
    if options.attn_implementation != "default":
        # Transformers' own attention-selection switch.  "eager" avoids the
        # shim SDPA's causal-mask host readback, which otherwise defeats
        # Jittor's graph replay on every forward.
        config._attn_implementation = options.attn_implementation
    if case.get("from_config"):
        # The checkpoint config may declare bfloat16; this benchmark compares
        # float32 on both sides, so build the model in float32.
        try:
            config.dtype = torch.float32
        except Exception:  # noqa: BLE001 - older configs lack the alias
            pass
        model = getattr(tf, case["from_config"]).from_config(
            config, dtype=torch.float32)
    else:
        model = getattr(tf, case["model_class"])(config)
    loaded_digest, loaded_dtypes = load_weights(
        torch, model, workdir / "weights" / (name + ".safetensors"),
        meta["weights_sha256"])
    if case.get("train"):
        model.train()
    else:
        model.eval()
    model.to(options.device)
    for parameter in model.parameters():
        _runtime.check_tensor_device(parameter, options.device)
    l2_parity._rearm_grads(model)

    input_arrays, inputs = load_inputs(torch, workdir / "inputs" / (name + ".npz"),
                                       options.device)
    inputs_sha = l2_parity._input_digest(input_arrays)
    if inputs_sha != meta["inputs_sha256"]:
        raise RuntimeError("input digest differs from the oracle")
    if options.compile and not case.get("train"):
        # Under the Jittor frontend this is jittor._runtime.graph_replay:
        # inference modules replay a captured graph instead of rebuilding it.
        model = torch.compile(model, mode="reduce-overhead")
    native_compile = None
    if jt is None and options.torch_compile != "none":
        native_compile = {"mode": options.torch_compile,
                          "before": _dynamo_counters()}
        try:
            import triton
            native_compile["triton_version"] = triton.__version__
        except Exception:  # noqa: BLE001 - recorded as null, not hidden
            native_compile["triton_version"] = None
        if not case.get("train"):
            model = torch.compile(model, mode=options.torch_compile)
    forward_overrides = {}
    if options.forward_no_cache and case.get("supports_use_cache"):
        forward_overrides["use_cache"] = False
    step = _model_step(torch, model, case, inputs, forward_overrides)
    if options.compile and case.get("train"):
        # A training-step callable replays forward+backward+optimizer.update
        # as one captured call (jittor _runtime.step_capture.StepCapture).
        step = torch.compile(step, mode="reduce-overhead")
    if native_compile is not None and case.get("train"):
        step = torch.compile(step, mode=options.torch_compile)
    if (native_compile is not None and options.torch_compile == "reduce-overhead"):
        # CUDA-graph replay reuses its output buffers. A model called again
        # must mark the new step or a retained tensor from the previous call
        # is reported as overwritten (ViT's patch-embedding output does this).
        mark = getattr(getattr(torch, "compiler", None),
                       "cudagraph_mark_step_begin", None)
        if callable(mark):
            raw_step = step

            def step():  # noqa: F811 - wraps the compiled callable
                mark()
                return raw_step()

            native_compile["cudagraph_mark_step_begin"] = True
    sync = lambda: _runtime.synchronize(torch, options.device)

    context = torch.no_grad() if not case.get("train") else _nullcontext()
    with context:
        result = _measure(step, sync, options.warmup, options.iterations)
        # A device check after the timed region still proves no silent CPU run.
        output = step()
        sync()
        _runtime.check_tensor_device(output, options.device)
        output_shape = [int(size) for size in tuple(output.shape)]
        output_dtype = str(getattr(output, "dtype", "unknown"))
        output_artifact = None
        if not case.get("train"):
            # Save after timing. Metadata equality alone does not prove that
            # a faster runtime computed the same answer.
            output_path = Path(options.out).expanduser().resolve() / (name + "-output.npz")
            np.savez(output_path, output=output.detach().cpu().numpy())
            output_artifact = {"file": output_path.name,
                               "sha256": hashlib.sha256(output_path.read_bytes()).hexdigest()}
        del output

    if native_compile is not None:
        after = _dynamo_counters()
        delta = _counter_delta(native_compile.pop("before"), after)
        native_compile["delta"] = delta
        frames_ok = int(delta.get("frames", {}).get("ok", 0) or 0)
        kernels = int(delta.get("inductor", {}).get("triton_bundler_save_kernel", 0) or 0)
        native_compile["frames_ok"] = frames_ok
        native_compile["inductor_triton_kernels"] = kernels
        native_compile["graph_breaks"] = delta.get("graph_break", {})
        if frames_ok <= 0:
            raise RuntimeError(
                "torch.compile compiled no frame; refusing an eager-fallback timing")

    jit_replay = None
    if jt is not None and options.compile:
        compiled_object = step if case.get("train") else model
        # Inference wraps a module whose `_replay` is a GraphReplay with
        # stats. A training step is a StepCapture, whose `_replay` is a
        # method; the capture object itself carries the stats and refusal.
        replay = getattr(compiled_object, "_replay", None)
        if not (replay is not None and hasattr(replay, "stats")):
            replay = compiled_object
        jit_replay = {"stats": getattr(replay, "stats", None),
                      "refused": getattr(replay, "refused", None)}

    samples = case["samples"]
    tokens = case.get("tokens")
    record = {
        "schema_version": 1, "case": name, "status": "completed",
        "backend": "jittor" if jt is not None else "torch",
        "compile": bool(options.compile),
        "torch_compile": options.torch_compile if jt is None else "none",
        "compile_mode": (options.torch_compile if jt is None else
                         ("reduce-overhead" if options.compile else "none")),
        "native_compile": native_compile,
        "jit_replay": jit_replay,
        "attn_implementation": options.attn_implementation,
        "forward_no_cache": bool(options.forward_no_cache),
        "device": options.device, "dtype": "float32",
        "workload": case["workload"],
        "train": bool(case.get("train")),
        "samples_per_iter": samples,
        "tokens_per_iter": tokens,
        "config_sha256": meta["config_sha256"],
        "weights_sha256": meta["weights_sha256"],
        "loaded_weights_digest": loaded_digest,
        "loaded_weight_dtypes": loaded_dtypes,
        "inputs_sha256": inputs_sha,
        "parameters": meta["parameters"],
        "output_shape": output_shape,
        "output_dtype": output_dtype,
        "output_artifact": output_artifact,
        "precision": precision,
        "versions": l2_parity.versions("jittor" if jt is not None else "torch"),
        "torch_api_version": getattr(torch, "__torch_version__", None) or torch.__version__,
        "hardware": identity.get("hardware"),
        "identity": _identity_record(identity),
        "measurement": result,
        "samples_per_second": samples / result["median_seconds"],
        "cold_samples_per_second": samples / result["cold_start_seconds"],
    }
    if tokens:
        record["tokens_per_second"] = tokens / result["median_seconds"]
        record["cold_tokens_per_second"] = tokens / result["cold_start_seconds"]
    if jt is not None:
        record["fallback_count"] = int(jt.core.backend_fallback_count())
    return record


class _nullcontext:
    def __enter__(self):
        return None

    def __exit__(self, *exc):
        return False


def command_run(options):
    workdir = Path(options.workdir).expanduser().resolve()
    if not (workdir / "meta").is_dir():
        raise SystemExit("workdir has no meta directory; run prepare first")
    outdir = _runtime.outside_output(options.out)
    outdir.mkdir(parents=True, exist_ok=True)
    if options.backend == "torch" and options.compile:
        raise SystemExit("use --torch-compile for the native torch backend")
    if options.backend == "jittor" and options.torch_compile != "none":
        raise SystemExit("--torch-compile applies to the native torch backend only")
    cases = selected_cases(options.cases)
    if options.iterations < 1:
        raise SystemExit("--iterations must be positive")
    failure = 0
    with _runtime.runtime_context(options.backend, options.device) as (
            torch, selected, identity):
        jt = sys.modules.get("jittor")
        precision = _configure_precision(torch, jt, options.device)
        if options.no_cuda_graphs:
            if jt is not None:
                jt.flags.auto_graph_replay = 0
            else:
                import torch._inductor.config as inductor_config
                inductor_config.triton.cudagraphs = False
        for name, case in cases:
            started = time.time()
            try:
                record = _run_case(torch, jt, identity, precision, workdir,
                                   name, case, options)
                record["cuda_graphs_disabled"] = options.no_cuda_graphs
                if options.no_cuda_graphs and jt is not None:
                    if jt.flags.auto_graph_replay:
                        raise RuntimeError("automatic graph replay was re-enabled")
                print("BENCH_CASE " + json.dumps({
                    "case": name, "backend": options.backend, "ok": True,
                    "median_seconds": record["measurement"]["median_seconds"],
                    "p90_seconds": record["measurement"]["p90_seconds"],
                    "seconds": round(time.time() - started, 3)}))
            except Exception as error:  # noqa: BLE001 - one case must not hide the rest
                failure = 1
                traceback.print_exc()
                record = {"schema_version": 1, "case": name, "status": "failed",
                          "backend": options.backend, "device": options.device,
                          "error": type(error).__name__ + ": " + str(error),
                          "precision": precision,
                          "versions": l2_parity.versions(
                              "jittor" if jt is not None else "torch"),
                          "hardware": identity.get("hardware")}
                print("BENCH_CASE " + json.dumps({
                    "case": name, "backend": options.backend, "ok": False,
                    "error": record["error"]}))
            target = outdir / (name + ".json")
            with target.open("x") as handle:
                handle.write(json.dumps(record, indent=1) + "\n")
    return failure


def _load_records(directory):
    records = {}
    for path in sorted(Path(directory).glob("*.json")):
        record = json.loads(path.read_text())
        if isinstance(record, dict) and "case" in record:
            records[record["case"]] = record
    return records


def _compare_output_artifacts(reference_dir, candidate_dir, reference, candidate):
    """Check independent inference answers; missing or altered evidence fails."""
    arrays = []
    for directory, record in ((reference_dir, reference), (candidate_dir, candidate)):
        artifact = record.get("output_artifact")
        if not artifact:
            return {"passed": False, "reason": "missing inference output artifact"}
        name = artifact.get("file", "")
        if not name or Path(name).name != name:
            return {"passed": False, "reason": "invalid output artifact path"}
        path = Path(directory) / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != artifact.get("sha256"):
            return {"passed": False, "reason": "missing or altered inference output"}
        with np.load(path, allow_pickle=False) as archive:
            arrays.append(archive["output"].copy())
    a, b = arrays
    if a.shape != b.shape or a.dtype != b.dtype:
        return {"passed": False, "reason": "different output shape or dtype"}
    if not np.isfinite(a).all() or not np.isfinite(b).all():
        return {"passed": False, "reason": "nonfinite inference output"}
    error = float(np.abs(a.astype(np.float64) - b.astype(np.float64)).max(initial=0))
    return {"passed": bool(np.allclose(a, b, rtol=1e-4, atol=1e-4, equal_nan=False)),
            "max_abs_error": error, "rtol": 1e-4, "atol": 1e-4}


def _ratio(reference, candidate):
    return reference / candidate if candidate else None


def command_report(options):
    reference_dir = l2_parity.outside(options.reference, "reference directory")
    candidate_dir = l2_parity.outside(options.candidate, "candidate directory")
    report_path = _runtime.outside_output(options.out)
    reference = _load_records(reference_dir)
    candidate = _load_records(candidate_dir)
    names = options.cases or (
        [name for name in CASES if name in reference or name in candidate] +
        sorted((set(reference) | set(candidate)) - set(CASES)))
    report = {"schema_version": 1, "reference": "torch", "candidate": "jittor",
              "cases": {}, "status": "completed"}
    for name in names:
        ref, cand = reference.get(name), candidate.get(name)
        if not ref or not cand:
            report["cases"][name] = {"passed": False,
                                     "error": "missing backend record"}
            continue
        entry = {"passed": True, "workload": ref.get("workload"),
                 "train": ref.get("train"),
                 "reference_compile": bool(ref.get("compile")) or
                 ref.get("torch_compile", "none") != "none",
                 "candidate_compile": bool(cand.get("compile")) or
                 cand.get("torch_compile", "none") != "none",
                 "reference_compile_mode": ref.get("compile_mode"),
                 "candidate_compile_mode": cand.get("compile_mode"),
                 "reference_native_compile": ref.get("native_compile"),
                 "candidate_jit_replay": cand.get("jit_replay"),
                 "samples_per_iter": ref.get("samples_per_iter"),
                 "tokens_per_iter": ref.get("tokens_per_iter"),
                 "reference": {}, "candidate": {}}
        if ref.get("status") != "completed" or cand.get("status") != "completed":
            entry.update(passed=False,
                         error=ref.get("error") or cand.get("error") or
                         "one backend did not complete the case")
        checks = {
            "same_weights": ref.get("weights_sha256") == cand.get("weights_sha256"),
            "same_loaded_weights": (ref.get("loaded_weights_digest") ==
                                    cand.get("loaded_weights_digest")),
            "same_inputs": ref.get("inputs_sha256") == cand.get("inputs_sha256"),
            "same_config": ref.get("config_sha256") == cand.get("config_sha256"),
            "same_attn_implementation":
                ref.get("attn_implementation", "default") ==
                cand.get("attn_implementation", "default"),
            "same_forward_no_cache":
                bool(ref.get("forward_no_cache")) == bool(cand.get("forward_no_cache")),
            "same_cuda_graph_policy":
                ref.get("cuda_graphs_disabled") == cand.get("cuda_graphs_disabled"),
            "same_work_units": (ref.get("samples_per_iter") == cand.get("samples_per_iter")
                                and ref.get("tokens_per_iter") ==
                                cand.get("tokens_per_iter")),
            "same_precision": l2_parity._precision_equal(ref.get("precision"),
                                                         cand.get("precision")),
            "same_hardware": ref.get("hardware") == cand.get("hardware"),
            "same_torch_api": str(ref.get("torch_api_version", "")).split("+")[0] ==
                              str(cand.get("torch_api_version", "")).split("+")[0],
        }
        entry["checks"] = checks
        if not ref.get("train") and not cand.get("train"):
            entry["output_check"] = _compare_output_artifacts(reference_dir, candidate_dir, ref, cand)
            checks["same_inference_output"] = entry["output_check"]["passed"]
        else:
            entry["output_check"] = {"passed": None,
                                     "reason": "training requires separate loss, gradient and update parity"}
        # Integer index buffers are int32 in the Jittor frontend and int64 in
        # native Torch; record every dtype difference and gate only on floats.
        ref_dtypes = ref.get("loaded_weight_dtypes") or {}
        cand_dtypes = cand.get("loaded_weight_dtypes") or {}
        dtype_mismatches = {
            key: [ref_dtypes.get(key), cand_dtypes.get(key)]
            for key in sorted(set(ref_dtypes) | set(cand_dtypes))
            if ref_dtypes.get(key) != cand_dtypes.get(key)
        }
        float_mismatch = [key for key, pair in dtype_mismatches.items()
                          if str(pair[0]).startswith("float") or
                          str(pair[1]).startswith("float")]
        checks["same_float_weight_dtypes"] = not float_mismatch
        entry["weight_dtype_mismatches"] = dtype_mismatches
        if not all(checks.values()):
            entry["passed"] = False
        if entry.get("passed"):
            ref_median = ref["measurement"]["median_seconds"]
            cand_median = cand["measurement"]["median_seconds"]
            entry["reference"] = {
                "median_ms": ref_median * 1e3,
                "p90_ms": ref["measurement"]["p90_seconds"] * 1e3,
                "cold_start_ms": ref["measurement"]["cold_start_seconds"] * 1e3,
                "samples_per_second": ref.get("samples_per_second"),
                "tokens_per_second": ref.get("tokens_per_second"),
            }
            entry["candidate"] = {
                "median_ms": cand_median * 1e3,
                "p90_ms": cand["measurement"]["p90_seconds"] * 1e3,
                "cold_start_ms": cand["measurement"]["cold_start_seconds"] * 1e3,
                "samples_per_second": cand.get("samples_per_second"),
                "tokens_per_second": cand.get("tokens_per_second"),
            }
            entry["jittor_over_torch"] = _ratio(cand_median, ref_median)
            entry["torch_over_jittor"] = _ratio(ref_median, cand_median)
            entry["cold_jittor_over_torch"] = _ratio(
                cand["measurement"]["cold_start_seconds"],
                ref["measurement"]["cold_start_seconds"])
        report["cases"][name] = entry

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=1) + "\n")

    print("| Workload | Jittor median (ms) | PyTorch median (ms) | "
          "Jittor/PyTorch | Speedup | Throughput |")
    print("|---|---|---|---|---|---|")
    for name in names:
        entry = report["cases"][name]
        if not entry.get("passed"):
            print("| %s | FAILED: %s | | | | |" % (name, entry.get("error", "check failed")))
            continue
        throughput = ""
        if entry.get("tokens_per_iter"):
            throughput = "%.0f tok/s (J) vs %.0f tok/s (T)" % (
                entry["candidate"]["tokens_per_second"],
                entry["reference"]["tokens_per_second"])
        else:
            throughput = "%.1f samp/s (J) vs %.1f samp/s (T)" % (
                entry["candidate"]["samples_per_second"],
                entry["reference"]["samples_per_second"])
        print("| %s | %.2f | %.2f | %.2fx | %.2fx | %s |" % (
            entry["workload"], entry["candidate"]["median_ms"],
            entry["reference"]["median_ms"], entry["jittor_over_torch"],
            entry["torch_over_jittor"], throughput))
    for name in names:
        entry = report["cases"][name]
        if entry.get("passed") and entry.get("weight_dtype_mismatches"):
            pairs = sorted(set("%s->%s" % tuple(pair) for pair in
                               entry["weight_dtype_mismatches"].values()))
            print("note: %s integer buffers differ in dtype (%s); values match."
                  % (name, ", ".join(pairs)))
        refused = (entry.get("candidate_jit_replay") or {}).get("refused")
        if entry.get("passed") and entry.get("candidate_compile") and refused:
            print("note: %s Jittor replay did not engage: %s" % (name, refused))
        native = entry.get("reference_native_compile") or {}
        if entry.get("passed") and native.get("mode") not in (None, "none"):
            print("note: %s native torch.compile mode=%s frames_ok=%s "
                  "triton_kernels=%s graph_breaks=%s"
                  % (name, native.get("mode"), native.get("frames_ok"),
                     native.get("inductor_triton_kernels"),
                     sum((native.get("graph_breaks") or {}).values())))
    return 0 if all(entry.get("passed") for entry in report["cases"].values()) else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    prepare = sub.add_parser("prepare", help="native oracle writes config/weights/inputs")
    prepare.add_argument("--workdir", required=True)
    prepare.add_argument("--seed", type=int, default=0)
    prepare.add_argument("--qwen3-model")
    prepare.add_argument("--cases", nargs="*")
    prepare.set_defaults(func=command_prepare)

    run = sub.add_parser("run", help="measure every case under one backend")
    run.add_argument("--backend", choices=("torch", "jittor"), required=True)
    run.add_argument("--device", choices=("cuda", "cpu"), default="cuda")
    run.add_argument("--workdir", required=True)
    run.add_argument("--out", required=True)
    run.add_argument("--warmup", type=int, default=5)
    run.add_argument("--iterations", type=int, default=30)
    run.add_argument("--no-cuda-graphs", action="store_true",
                     help="disable automatic Jittor replay and PyTorch CUDA graphs; "
                          "incompatible with explicit replay modes")
    run.add_argument("--compile", action="store_true",
                     help="wrap inference modules / training steps in "
                          "torch.compile(mode='reduce-overhead') (Jittor graph replay)")
    run.add_argument("--torch-compile",
                     choices=("none", "default", "reduce-overhead"), default="none",
                     help="native PyTorch torch.compile mode (torch backend only); "
                          "the run fails if no frame is compiled")
    run.add_argument("--attn-implementation",
                     choices=("default", "eager", "sdpa"), default="default",
                     help="transformers attention implementation for both backends")
    run.add_argument("--forward-no-cache", action="store_true",
                     help="pass use_cache=False to encoder-decoder models")
    run.add_argument("--cases", nargs="*")
    run.set_defaults(func=command_run)

    report = sub.add_parser("report", help="compare candidate against the oracle")
    report.add_argument("--reference", required=True)
    report.add_argument("--candidate", required=True)
    report.add_argument("--out", required=True)
    report.add_argument("--cases", nargs="*")
    report.set_defaults(func=command_report)

    options = parser.parse_args()
    if getattr(options, "no_cuda_graphs", False) and (
            options.compile or options.torch_compile == "reduce-overhead"):
        parser.error("--no-cuda-graphs cannot be combined with a replay mode")
    if getattr(options, "warmup", 0) < 0:
        parser.error("--warmup must be non-negative")
    return options.func(options)


if __name__ == "__main__":
    raise SystemExit(main())
