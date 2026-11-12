#!/usr/bin/env python3
"""Run independent supervised training from a fixed benchmark checkpoint.

Reference calibration uses its own held-out partition. Validation requires a
frozen protocol, uses the official test partition, and saves the first batch's
complete output/loss/gradients for a separate same-state numerical check.
This tool reports quality and numerical evidence, never benchmark latency.
"""
import argparse
from contextlib import nullcontext
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path[:0] = [str(TOOLS), str(TOOLS / "validation")]
import bench_cuda as bench
from validation.quality_contract import validate_protocol


def file_digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def metrics(logits, labels):
    x = np.asarray(logits, dtype=np.float64)
    labels = np.asarray(labels)
    if (x.ndim != 2 or not len(x) or labels.dtype.kind not in "iu"
            or labels.shape != (len(x),) or not np.isfinite(x).all()
            or labels.min() < 0 or labels.max() >= x.shape[1]):
        raise ValueError("Expected complete finite classification logits")
    shifted = x - x.max(axis=1, keepdims=True)
    log_prob = shifted - np.log(np.exp(shifted).sum(axis=1, keepdims=True))
    return dict(accuracy=float(np.mean(x.argmax(axis=1) == labels)),
        nll=float(-log_prob[np.arange(len(x)), labels].mean()), samples=len(x))


def settings(args):
    if args.phase == "calibration":
        if args.backend != "torch" or args.protocol:
            raise ValueError("Calibration uses native Torch before any candidate quality result")
        steps = args.steps if args.steps is not None else (600 if args.case == "bert_base_train" else 2000)
        lr = args.learning_rate if args.learning_rate is not None else 1e-4
        checkpoints = sorted({0, steps, *(int(x) for x in args.evaluate_at.split(",") if int(x) <= steps)})
        policy = None
    else:
        if not args.protocol or args.attention != "default":
            raise ValueError("Validation requires a frozen protocol and default attention")
        policy = validate_protocol(json.loads(args.protocol.read_text()))
        if policy["case"] != args.case:
            raise ValueError("Invalid or mismatched quality protocol")
        if args.seed not in policy["seeds"] or args.device != policy["device"]:
            raise ValueError("Seed/device differs from the frozen protocol")
        steps, lr, checkpoints = policy["steps"], policy["learning_rate"], policy["checkpoints"]
        if args.steps is not None and args.steps != steps:
            raise ValueError("Cannot change frozen step count")
        if args.learning_rate is not None and args.learning_rate != lr:
            raise ValueError("Cannot change frozen learning rate")
    if steps < 1 or not np.isfinite(lr) or lr <= 0 or any(x < 0 for x in checkpoints):
        raise ValueError("Invalid steps, checkpoints or learning rate")
    return steps, lr, checkpoints, policy


def vendor_libraries():
    result = {}
    for line in Path("/proc/self/maps").read_text().splitlines():
        path = Path(line.split()[-1])
        if path.is_file() and any(name in path.name for name in
                ("libcublas", "libcudnn", "libcudart", "libnvrtc", "libnvJitLink", "libcuda.so")):
            name = path.resolve().name
            actual = file_digest(path.resolve())
            if name in result and result[name] != actual:
                raise ValueError("Conflicting loaded vendor-library identities: " + name)
            result[name] = actual
    return result


def parameter_digest(model):
    digest = hashlib.sha256()
    for name, parameter in model.named_parameters():
        value = np.array(parameter.detach().cpu().numpy(), copy=True)
        digest.update(name.encode())
        digest.update(value.tobytes())
    return digest.hexdigest()


def run(args):
    steps, lr, checkpoints, policy = settings(args)
    out = args.output.resolve()
    if out == ROOT or ROOT in out.parents:
        raise ValueError("Training outputs must stay outside the checkout")
    out.mkdir(parents=True)
    manifest_path = args.data / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    dataset = "digits" if args.case == "vit_train" else "text"
    data_path = args.data / (dataset + ".npz")
    if manifest["schema"] != 1 or file_digest(data_path) != manifest["files_sha256"][data_path.name]:
        raise ValueError("Changed or unsupported quality dataset")
    split = "calibration" if args.phase == "calibration" else "test"
    with np.load(data_path, allow_pickle=False) as data:
        training = {k.split("/", 1)[1]: data[k].copy() for k in data.files
                    if k.startswith("train/") and not k.endswith("source_ids")}
        evaluation = {k.split("/", 1)[1]: data[k].copy() for k in data.files
                      if k.startswith(split + "/") and not k.endswith("source_ids")}
    if len(training["labels"]) == 0 or len(evaluation["labels"]) == 0:
        raise ValueError("Empty training/evaluation partition")
    batches = np.random.RandomState(args.seed).randint(len(training["labels"]), size=(steps, 8))
    key = "bert_inference" if args.case == "bert_base_train" else args.case
    case = bench.CASES["bert_train" if args.case == "bert_base_train" else args.case]
    work = args.workdir.resolve()
    meta = json.loads((work / "meta" / (key + ".json")).read_text())
    if policy:
        for field, actual in [("dataset_manifest_sha256", file_digest(manifest_path)),
                              ("weights_sha256", meta["weights_sha256"]),
                              ("config_sha256", meta["config_sha256"]),
                              ("harness_sha256", file_digest(__file__))]:
            if actual != policy[field]:
                raise ValueError("Frozen protocol identity differs: " + field)
    if args.backend == "torch" and os.environ.get("JITTOR_TORCH_SHIM") == "1":
        raise ValueError("Native reference inherits the Jittor shim")
    with bench._runtime.runtime_context(args.backend, args.device) as (torch, selected, identity):
        jt = sys.modules.get("jittor")
        precision = bench._configure_precision(torch, jt, args.device)
        compile_before = bench._dynamo_counters() if jt is None else {}
        framework, integration = None, None
        if jt is not None:
            from _framework_installation import capture, capture_integration
            jt.flags.auto_graph_replay = 0
            jt.flags.backend_fallback = "error"
            if not jt.compiler.core_build_is_current():
                raise RuntimeError("Installed core build is stale")
            framework, integration = capture(), capture_integration()
            if {p["source_commit"] for p in framework.values()} != {policy["candidate_core"]}:
                raise ValueError("Candidate core differs from the frozen protocol")
        else:
            if torch.__version__ != "2.11.0+cu130":
                raise ValueError("Use the pinned independent native Torch reference")
        import transformers as tf
        config = tf.AutoConfig.from_pretrained(str(work / "config" / key))
        model = getattr(tf, case["model_class"])(config)
        loaded, dtypes = bench.load_weights(torch, model, work / "weights" / (key + ".safetensors"), meta["weights_sha256"])
        model.train().to(args.device)
        bench.l2_parity._rearm_grads(model)
        parameters = dict(model.named_parameters())
        for parameter in parameters.values():
            bench._runtime.check_tensor_device(parameter, args.device)
        optimizer = torch.optim.AdamW([p for p in parameters.values() if p.requires_grad],
            lr=lr, betas=(.9, .999), eps=1e-8, weight_decay=.01)
        initial = parameter_digest(model)
        curves, losses = [], []

        def tensors(partition, indices):
            return {name: torch.tensor(value[indices], device=args.device)
                    for name, value in partition.items()}

        def evaluate(step):
            model.eval()
            outputs = []
            with torch.no_grad():
                for start in range(0, len(evaluation["labels"]), 8):
                    indices = np.arange(start, min(start + 8, len(evaluation["labels"])))
                    valid = len(indices)
                    if valid < 8:
                        indices = np.concatenate([indices, np.repeat(indices[0], 8 - valid)])
                    inputs = tensors(evaluation, indices)
                    output = getattr(model(**{k: inputs[k] for k in case["forward_inputs"]}), case["output"])
                    bench._runtime.synchronize(torch, args.device)
                    bench._runtime.check_tensor_device(output, args.device)
                    outputs.append(np.array(output.detach().cpu().numpy(), copy=True)[:valid])
            logits = np.concatenate(outputs)
            row = dict(step=step, **metrics(logits, evaluation["labels"]))
            curves.append(row)
            print("QUALITY", args.case, args.backend, args.seed, row, flush=True)
            model.train()
            bench.l2_parity._rearm_grads(model)

        scope = (torch.nn.attention.sdpa_kernel(torch.nn.attention.SDPBackend.MATH)
                 if args.attention == "math" else nullcontext())
        with scope:
            evaluate(0)
            for step, indices in enumerate(batches, 1):
                inputs = tensors(training, indices)
                model.zero_grad()
                output = getattr(model(**{k: inputs[k] for k in case["forward_inputs"]}), case["output"])
                loss = torch.nn.functional.cross_entropy(output.float(), inputs["labels"])
                loss.backward()
                bench._runtime.synchronize(torch, args.device)
                bench._runtime.check_tensor_device(loss, args.device)
                value = float(loss.detach().cpu().numpy())
                if not np.isfinite(value):
                    raise RuntimeError("Nonfinite training loss")
                losses.append(value)
                if step == 1 and args.phase == "validation":
                    probe = {"output": np.array(output.detach().cpu().numpy(), copy=True),
                             "loss": np.array(loss.detach().cpu().numpy(), copy=True)}
                    missing = []
                    for name, parameter in parameters.items():
                        if parameter.grad is None:
                            missing.append(name)
                        else:
                            bench._runtime.check_tensor_device(parameter.grad, args.device)
                            probe["gradient/" + name] = np.array(parameter.grad.detach().cpu().numpy(), copy=True)
                    if not all(np.isfinite(array).all() for array in probe.values()):
                        raise RuntimeError("Nonfinite first-step output/loss/gradient")
                    np.savez(out / "first-step.npz", **probe)
                    (out / "first-step.json").write_text(json.dumps(dict(missing=missing,
                        parameters=list(parameters), arrays_sha256=file_digest(out / "first-step.npz")), indent=2) + "\n")
                    del probe
                optimizer.step()
                if step in checkpoints:
                    evaluate(step)
                del output, loss, inputs
        counters = {}
        for name, parameter in parameters.items():
            state = optimizer.state[parameter]
            if not state:
                raise RuntimeError("Missing optimizer state for trainable parameter: " + name)
            counters[name] = int(state["step"].item())
        if len(counters) != len(parameters) or any(value != steps for value in counters.values()):
            raise RuntimeError("Optimizer steps do not match the declared update count")
        fallback = int(jt.core.backend_fallback_count()) if jt is not None else None
        if jt is not None and (fallback != 0 or jt.flags.auto_graph_replay != 0):
            raise RuntimeError("Unexpected backend fallback or graph replay")
        compile_delta = bench._counter_delta(compile_before, bench._dynamo_counters()) if jt is None else {}
        if compile_delta.get("stats", {}).get("unique_graphs", 0):
            raise RuntimeError("Unexpected native compiled graph in ordinary quality validation")
        gpu = None
        if args.device == "cuda":
            visible = os.environ.get("CUDA_VISIBLE_DEVICES")
            if not visible or "," in visible:
                raise ValueError("Select one allocated GPU explicitly")
            gpu = subprocess.check_output(["nvidia-smi", "-i", visible,
                "--query-gpu=uuid,name,driver_version", "--format=csv,noheader"], text=True).strip()
        record = dict(schema=1, phase=args.phase, case=args.case, backend=args.backend,
            seed=args.seed, device=args.device, steps=steps, learning_rate=lr, batch_size=8,
            checkpoints=checkpoints, attention=args.attention,
            actual_attention=getattr(config, "_attn_implementation", None),
            dataset_manifest_sha256=file_digest(manifest_path), dataset_file_sha256=file_digest(data_path),
            config_sha256=meta["config_sha256"], weights_sha256=meta["weights_sha256"],
            loaded_weights_digest=loaded, loaded_weight_dtypes=dtypes,
            initial_parameter_digest=initial, final_parameter_digest=parameter_digest(model),
            batches_sha256=hashlib.sha256(batches.tobytes()).hexdigest(),
            curves=curves, training_losses=losses, optimizer_steps=counters,
            precision=precision, identity=bench._identity_record(identity),
            cpu_affinity=sorted(os.sched_getaffinity(0)), gpu=gpu,
            libraries=vendor_libraries(), framework=framework, integration=integration,
            fallback=fallback, replay=0 if jt is not None else None,
            compile=False, native_compile_counters=compile_delta,
            protocol_sha256=file_digest(args.protocol) if args.protocol else None,
            harness_sha256=file_digest(__file__), versions=bench.l2_parity.versions(args.backend),
            scope="Independent supervised quality run; fixed checkpoint, real-data partitions, default ordinary execution. No latency claim or parameter-trajectory waiver.")
        (out / "record.json").write_text(json.dumps(record, indent=2) + "\n")
        return record


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", choices=("torch", "jittor"), required=True)
    parser.add_argument("--case", choices=("bert_train", "vit_train", "bert_base_train"), required=True)
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cuda")
    parser.add_argument("--phase", choices=("calibration", "validation"), required=True)
    parser.add_argument("--protocol", type=Path)
    parser.add_argument("--workdir", type=Path, required=True)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--steps", type=int)
    parser.add_argument("--learning-rate", type=float)
    parser.add_argument("--evaluate-at", default="100,300,600,1000,2000")
    parser.add_argument("--attention", choices=("default", "math"), default="default")
    args = parser.parse_args(argv)
    if args.attention == "math" and (args.backend != "torch" or args.phase != "calibration"):
        parser.error("The math kernel is an independent native calibration control only")
    run(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
