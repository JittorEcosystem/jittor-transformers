"""Prospective quality gates; no framework import or candidate-based calibration.

The sampling unit is a paired data-order seed from one fixed initial checkpoint.
Confidence bounds concern these seeds, not unseen datasets or initializations.
"""
import hashlib
import json
import math
from pathlib import Path

import numpy as np

# t(.95, 4), rounded upwards. Conservative for every n >= 5 under the usual
# independent, approximately normal paired-mean model. Both endpoints must pass.
T95 = 2.132
CAPS = {"accuracy": .005, "relative_nll": .01}
FLOORS = {
    "bert_train": {"minimum_accuracy": .65, "maximum_nll": .9},
    "bert_base_train": {"minimum_accuracy": .65, "maximum_nll": .9},
    "vit_train": {"minimum_accuracy": .9, "maximum_nll": .3},
}
TOLERANCES = {
    "output": {"atol": 1e-4, "rtol": 1e-4},
    "loss": {"atol": 1e-7, "rtol": 1e-4},
    "gradient": {"atol": 1e-6, "rtol": 1e-3},
}
IDENTITY_FIELDS = (
    "case", "device", "steps", "learning_rate", "batch_size", "checkpoints",
    "dataset_manifest_sha256", "dataset_file_sha256", "config_sha256",
    "weights_sha256", "loaded_weights_digest", "loaded_weight_dtypes",
    "initial_parameter_digest", "batches_sha256", "cpu_affinity", "gpu",
    "harness_sha256", "optimizer_steps", "actual_attention",
)


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def load(path):
    return json.loads(Path(path).read_text())


def validate_protocol(policy):
    if (policy.get("schema") != 1 or policy.get("frozen") is not True
            or policy.get("case") not in FLOORS or policy.get("device") not in ("cpu", "cuda")):
        raise ValueError("Invalid frozen quality protocol")
    seeds, checkpoints = policy["seeds"], policy["checkpoints"]
    if (len(seeds) < 5 or sorted(set(seeds)) != seeds or policy["steps"] < 1
            or checkpoints != sorted(set(checkpoints)) or checkpoints[0] != 0
            or checkpoints[-1] != policy["steps"]):
        raise ValueError("Invalid frozen seeds or checkpoints")
    if (policy.get("margin_caps") != CAPS or policy.get("absolute_floor") != FLOORS[policy["case"]]
            or policy.get("same_state_tolerances") != TOLERANCES
            or policy.get("minimum_relative_nll_improvement") != .25
            or set(policy.get("margins", {})) != set(CAPS)
            or any(not 0 < policy["margins"][key] <= value for key, value in CAPS.items())):
        raise ValueError("Frozen contract loosens the predeclared numerical or quality limits")
    return policy


def bound(values, two_sided=False):
    values = np.asarray(values, dtype=np.float64)
    if values.ndim != 1 or len(values) < 5 or not np.isfinite(values).all():
        raise ValueError("At least five finite paired seeds are required")
    mean = float(values.mean())
    radius = T95 * float(values.std(ddof=1)) / math.sqrt(len(values))
    return dict(mean=mean, upper=(abs(mean) if two_sided else mean) + radius,
                radius=radius, seeds=len(values))


def validate_record(record, phase):
    if record.get("schema") != 1 or record.get("phase") != phase:
        raise ValueError("Incomplete or wrong-phase quality record")
    if record.get("compile") is not False or record.get("case") not in FLOORS:
        raise ValueError("Unknown task or compiled quality run")
    if record.get("attention") not in ("default", "math"):
        raise ValueError("Unknown attention control")
    steps = record["steps"]
    counters = record["optimizer_steps"]
    losses = np.asarray(record["training_losses"], dtype=np.float64)
    if (not counters or any(count != steps for count in counters.values())
            or losses.shape != (steps,) or not np.isfinite(losses).all()):
        raise ValueError("Missing updates or nonfinite/incomplete training losses")
    curves = record["curves"]
    if ([row["step"] for row in curves] != record["checkpoints"]
            or not curves or curves[0]["step"] != 0 or curves[-1]["step"] != steps):
        raise ValueError("Missing, duplicate or reordered evaluation checkpoints")
    for row in curves:
        if (not 0 <= row["accuracy"] <= 1 or row["samples"] < 1
                or not np.isfinite(row["nll"]) or row["nll"] <= 0):
            raise ValueError("Invalid evaluation metrics")
    precision = record["precision"]
    if (precision.get("matmul_allow_tf32") is not False
            or precision.get("cudnn_allow_tf32") is not False
            or precision.get("matmul_precision") != "highest"):
        raise ValueError("Quality run changed the prescribed precision")
    if record["backend"] == "torch":
        if (record.get("framework") is not None
                or record.get("versions", {}).get("torch") != "2.11.0+cu130"
                or record.get("native_compile_counters", {}).get("stats", {}).get("unique_graphs", 0)):
            raise ValueError("Reference is not pinned ordinary native Torch")
    elif record["backend"] == "jittor":
        framework = record.get("framework", {})
        if (set(framework) != {"jittor", "jittor-compat"}
                or record.get("fallback") != 0 or record.get("replay") != 0):
            raise ValueError("Candidate lacks installed identity or uses fallback/replay")
    else:
        raise ValueError("Unknown framework")
    if record["device"] == "cuda" and (not record.get("gpu")
            or record.get("identity", {}).get("device") != "cuda"):
        raise ValueError("Missing physical CUDA execution identity")


def pair_records(reference, candidate):
    if reference["seed"] != candidate["seed"]:
        raise ValueError("Unpaired training seeds")
    for field in IDENTITY_FIELDS:
        if reference[field] != candidate[field]:
            raise ValueError("Training identity differs: " + field)
    for field in ("transformers", "numpy", "safetensors", "tokenizers", "huggingface-hub"):
        if reference["versions"][field] != candidate["versions"][field]:
            raise ValueError("Runtime dependency differs: " + field)
    libraries = reference["libraries"].keys() & candidate["libraries"].keys()
    if reference["device"] == "cuda" and not any("libcublas." in name for name in libraries):
        raise ValueError("No comparable actual vendor-library identity")
    if any(reference["libraries"][name] != candidate["libraries"][name] for name in libraries):
        raise ValueError("Loaded vendor libraries differ")
    return True


def learning_floor(record, curve, floor):
    return (curve["accuracy"] >= floor["minimum_accuracy"]
            and curve["nll"] <= floor["maximum_nll"]
            and curve["nll"] <= record["curves"][0]["nll"] * .75)


def by_seed(paths, phase, backend, attention):
    records = {}
    for path in paths:
        record = load(Path(path) / "record.json")
        validate_record(record, phase)
        if record["backend"] != backend or record["attention"] != attention:
            raise ValueError("Calibration/validation runtime or attention differs")
        if record["seed"] in records:
            raise ValueError("Duplicate seed cannot increase statistical power")
        records[record["seed"]] = (record, Path(path))
    if len(records) < 5:
        raise ValueError("At least five independent paired seeds are required")
    return records


def calibrate(reference_paths, control_paths, core):
    references = by_seed(reference_paths, "calibration", "torch", "default")
    controls = by_seed(control_paths, "calibration", "torch", "math")
    if references.keys() != controls.keys():
        raise ValueError("Native controls do not cover the same seeds")
    seeds = sorted(references)
    first = references[seeds[0]][0]
    floor = FLOORS[first["case"]]
    for seed in seeds:
        pair_records(references[seed][0], controls[seed][0])
        for field in IDENTITY_FIELDS:
            if field != "batches_sha256" and references[seed][0][field] != first[field]:
                raise ValueError("Calibration mixes task identities across seeds: " + field)
    # All seeds and both legal native kernels must learn. Select a checkpoint
    # only from calibration data, before any candidate or official test result.
    for index, step in enumerate(first["checkpoints"]):
        if step == 0:
            continue
        pairs = [(references[s][0], controls[s][0]) for s in seeds]
        if any(r["checkpoints"] != first["checkpoints"] for pair in pairs for r in pair):
            raise ValueError("Calibration checkpoints differ across seeds")
        if not all(learning_floor(r, r["curves"][index], floor) for pair in pairs for r in pair):
            continue
        differences = {
            "accuracy": [r["curves"][index]["accuracy"] - c["curves"][index]["accuracy"] for r, c in pairs],
            "relative_nll": [c["curves"][index]["nll"] / r["curves"][index]["nll"] - 1 for r, c in pairs],
        }
        bounds = {name: bound(values, two_sided=True) for name, values in differences.items()}
        # At least one calibration example of accuracy and 0.1% relative NLL;
        # reserve 50% headroom over the native-control confidence envelope.
        margins = {"accuracy": max(1 / first["curves"][index]["samples"], bounds["accuracy"]["upper"] * 1.5),
                   "relative_nll": max(.001, bounds["relative_nll"]["upper"] * 1.5)}
        if any(margins[name] > CAPS[name] for name in CAPS):
            continue
        checkpoints = [s for s in first["checkpoints"] if s <= step]
        receipts = [{"seed": s, "reference_sha256": digest(references[s][1] / "record.json"),
                     "control_sha256": digest(controls[s][1] / "record.json")} for s in seeds]
        return dict(schema=1, frozen=True, case=first["case"], device=first["device"],
            seeds=seeds, steps=step, learning_rate=first["learning_rate"], checkpoints=checkpoints,
            dataset_manifest_sha256=first["dataset_manifest_sha256"],
            weights_sha256=first["weights_sha256"], config_sha256=first["config_sha256"],
            harness_sha256=first["harness_sha256"], candidate_core=core,
            margins=margins, margin_caps=CAPS, absolute_floor=floor,
            minimum_relative_nll_improvement=.25, calibration_bounds=bounds,
            calibration_records=receipts, same_state_tolerances=TOLERANCES,
            confidence="One-sided 95% paired-mean t bounds, conservative t(.95,4)=2.132 for n>=5; both quality endpoints must pass. Fixed initialization; seeds vary batch order only.",
            scope="This task, fixed initialization/data/vocabulary, device and runtime only. Not pretrained-model accuracy or another chip. Independent optimizer and same-state math gates remain required.")
    raise ValueError("Native controls lack learnability or precision at the predeclared caps; collect more native calibration, never inspect candidate quality to choose a margin")


def same_state(reference_path, candidate_path, tolerances, parameter_names=None):
    inventories = [load(Path(path) / "first-step.json") for path in (reference_path, candidate_path)]
    if inventories[0]["parameters"] != inventories[1]["parameters"] or inventories[0]["missing"] != inventories[1]["missing"]:
        raise ValueError("Incomplete or mismatched parameter/gradient inventory")
    parameters, missing = inventories[0]["parameters"], inventories[0]["missing"]
    if parameter_names is not None and parameters != list(parameter_names):
        raise ValueError("First-step inventory omits recorded trainable parameters")
    if len(parameters) != len(set(parameters)) or not set(missing) <= set(parameters):
        raise ValueError("Invalid parameter inventory")
    expected = {"output", "loss"} | {"gradient/" + name for name in parameters if name not in missing}
    # These supervised models request a gradient for every trainable parameter.
    if missing:
        raise ValueError("Missing requested trainable gradients")
    for path, inventory in zip((reference_path, candidate_path), inventories):
        if digest(Path(path) / "first-step.npz") != inventory["arrays_sha256"]:
            raise ValueError("Changed first-step numerical evidence")
    failures, checks = [], 0
    with np.load(Path(reference_path) / "first-step.npz", allow_pickle=False) as a, np.load(Path(candidate_path) / "first-step.npz", allow_pickle=False) as b:
        if set(a.files) != expected or set(b.files) != expected:
            raise ValueError("Incomplete output/loss/all-gradient arrays")
        for key in sorted(expected):
            x, y = a[key], b[key]
            tolerance = tolerances["gradient" if key.startswith("gradient/") else key]
            if (x.shape != y.shape or x.dtype != np.dtype("float32") or x.dtype != y.dtype or not np.isfinite(x).all()
                    or not np.isfinite(y).all()
                    or not np.all(np.abs(y.astype(np.float64) - x) <= tolerance["atol"] + tolerance["rtol"] * np.abs(x))):
                failures.append(key)
            checks += 1
    return dict(passed=not failures, checks=checks, failures=failures)


def report(protocol_path, reference_paths, candidate_paths):
    policy = validate_protocol(load(protocol_path))
    references = by_seed(reference_paths, "validation", "torch", "default")
    candidates = by_seed(candidate_paths, "validation", "jittor", "default")
    seeds = policy["seeds"]
    if sorted(references) != seeds or sorted(candidates) != seeds:
        raise ValueError("Validation omits or adds frozen seeds")
    floor_passed, numerical = True, []
    differences = {"accuracy": [], "relative_nll": []}
    for seed in seeds:
        reference, ref_path = references[seed]
        candidate, cand_path = candidates[seed]
        pair_records(reference, candidate)
        for record in (reference, candidate):
            for field in ("case", "device", "steps", "learning_rate", "checkpoints", "harness_sha256",
                          "dataset_manifest_sha256", "weights_sha256", "config_sha256"):
                if record[field] != policy[field]:
                    raise ValueError("Frozen validation identity differs: " + field)
            if record["protocol_sha256"] != digest(protocol_path):
                raise ValueError("Quality run used another protocol")
            floor_passed &= learning_floor(record, record["curves"][-1], policy["absolute_floor"])
        if {value["source_commit"] for value in candidate["framework"].values()} != {policy["candidate_core"]}:
            raise ValueError("Wrong installed core/compat commit")
        numerical.append(dict(seed=seed, **same_state(ref_path, cand_path,
            policy["same_state_tolerances"], reference["optimizer_steps"])))
        r, c = reference["curves"][-1], candidate["curves"][-1]
        differences["accuracy"].append(r["accuracy"] - c["accuracy"])
        differences["relative_nll"].append(c["nll"] / r["nll"] - 1)
    bounds = {name: bound(values) for name, values in differences.items()}
    quality_passed = floor_passed and all(bounds[name]["upper"] < policy["margins"][name] for name in bounds)
    math_passed = all(row["passed"] for row in numerical)
    return dict(schema=1, quality_passed=bool(quality_passed), same_state_passed=math_passed,
                absolute_floor_passed=bool(floor_passed), bounds=bounds, margins=policy["margins"],
                paired_differences=differences, numerical=numerical,
                protocol_sha256=digest(protocol_path),
                training_accepted=False,
                remaining="Compose these gates with independently verified optimizer/component checks and declared device/source provenance; this report alone never grants overall support or a speed claim.")
