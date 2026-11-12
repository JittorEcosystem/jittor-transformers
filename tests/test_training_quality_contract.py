"""The layered gate rejects missing math, weak controls and degraded learning."""
from copy import deepcopy
import json
from types import SimpleNamespace

import numpy as np
import pytest

from tools.validation.quality_contract import (
    CAPS, TOLERANCES, bound, calibrate, digest, pair_records, report, same_state,
    validate_protocol,
)
from tools.training_quality import metrics, settings

CORE = "a" * 40
SEEDS = [17, 29, 43, 71, 101]


def record(seed, phase="calibration", backend="torch", attention="default"):
    return dict(schema=1, phase=phase, backend=backend, attention=attention,
        case="bert_train", device="cuda", seed=seed, steps=2, learning_rate=1e-4,
        batch_size=8, checkpoints=[0, 2], dataset_manifest_sha256="data",
        dataset_file_sha256="arrays", config_sha256="config", weights_sha256="weights",
        loaded_weights_digest="loaded", loaded_weight_dtypes={"w": "float32", "b": "float32"},
        initial_parameter_digest="initial", batches_sha256=str(seed), harness_sha256="harness",
        optimizer_steps={"w": 2, "b": 2}, actual_attention="sdpa", cpu_affinity=[0, 1, 2, 3],
        gpu="GPU-test, test card, test driver", libraries={"libcublas.so.13": "vendor"},
        training_losses=[1., .5], curves=[dict(step=0, accuracy=.33, nll=1.1, samples=355),
            dict(step=2, accuracy=.8, nll=.5, samples=355)],
        precision=dict(matmul_allow_tf32=False, cudnn_allow_tf32=False, matmul_precision="highest"),
        identity=dict(device="cuda"), compile=False, native_compile_counters={},
        framework=({"jittor": dict(source_commit=CORE), "jittor-compat": dict(source_commit=CORE)}
                   if backend == "jittor" else None),
        fallback=0 if backend == "jittor" else None, replay=0 if backend == "jittor" else None,
        versions=dict(torch="2.11.0+cu130", transformers="5.9.0", numpy="2.4.6",
                      safetensors="0.8.0", tokenizers="0.22.2", **{"huggingface-hub": "1.33.0"}))


def save(root, name, row):
    path = root / name
    path.mkdir()
    (path / "record.json").write_text(json.dumps(row))
    return path


def fixture(root, phase="calibration", backend="torch", attention="default", change=None):
    paths = []
    for seed in SEEDS:
        row = record(seed, phase, backend, attention)
        if change:
            change(row)
        paths.append(save(root, f"{phase}-{backend}-{attention}-{seed}", row))
    return paths


def probe(path, change=None):
    arrays = dict(output=np.zeros((2, 3), np.float32), loss=np.array(1., np.float32),
                  **{"gradient/w": np.ones((2, 2), np.float32), "gradient/b": np.ones(2, np.float32)})
    if change:
        change(arrays)
    np.savez(path / "first-step.npz", **arrays)
    (path / "first-step.json").write_text(json.dumps(dict(parameters=["w", "b"], missing=[],
        arrays_sha256=digest(path / "first-step.npz"))))


def frozen(root):
    ref = fixture(root)
    control = fixture(root, attention="math")
    policy = calibrate(ref, control, CORE)
    path = root / "protocol.json"
    path.write_text(json.dumps(policy))
    return path, policy


def validation(root, policy_path, backend, change=None):
    def edit(row):
        row["protocol_sha256"] = digest(policy_path)
        if change:
            change(row)
    paths = fixture(root, "validation", backend, change=edit)
    for path in paths:
        probe(path)
    return paths


def test_metrics_are_stable_for_large_logits_and_reject_invalid_targets():
    result = metrics(np.array([[10000., 9999.], [-10000., -9999.]]), np.array([0, 1]))
    assert result["accuracy"] == 1
    assert result["nll"] == pytest.approx(np.log1p(np.exp(-1)))
    for logits, labels in [(np.array([[np.nan, 1]]), np.array([0])),
            (np.array([[0, 1]]), np.array([-1])), (np.array([[0, 1]]), np.array([.5]))]:
        with pytest.raises(ValueError):
            metrics(logits, labels)


def test_native_calibration_freezes_before_candidate_and_preserves_hard_budgets(tmp_path):
    _, policy = frozen(tmp_path)
    assert validate_protocol(policy) is policy
    assert policy["same_state_tolerances"] == TOLERANCES
    assert policy["margins"]["accuracy"] == 1 / 355
    assert policy["margins"]["relative_nll"] == .001
    assert policy["margin_caps"] == CAPS
    assert policy["steps"] == 2 and len(policy["calibration_records"]) == 5


def test_matching_unlearned_models_cannot_calibrate(tmp_path):
    def unlearned(row):
        row["curves"][-1].update(accuracy=.34, nll=1.09)
    ref = fixture(tmp_path, change=unlearned)
    ctrl = fixture(tmp_path, attention="math", change=unlearned)
    with pytest.raises(ValueError, match="learnability"):
        calibrate(ref, ctrl, CORE)


def test_noisy_native_controls_do_not_silently_widen_quality_caps(tmp_path):
    ref = fixture(tmp_path)
    ctrl = fixture(tmp_path, attention="math", change=lambda r: r["curves"][-1].update(nll=.52))
    with pytest.raises(ValueError, match="caps"):
        calibrate(ref, ctrl, CORE)


def test_duplicate_seeds_and_candidate_records_cannot_be_calibration(tmp_path):
    ref = fixture(tmp_path)
    ctrl = fixture(tmp_path, attention="math")
    with pytest.raises(ValueError, match="Duplicate"):
        calibrate(ref[:4] + [ref[0]], ctrl, CORE)
    candidate = fixture(tmp_path, backend="jittor")
    with pytest.raises(ValueError, match="runtime"):
        calibrate(candidate, ctrl, CORE)


def test_calibration_rejects_mixed_task_identity_across_seeds(tmp_path):
    def edit(row):
        if row["seed"] == 29:
            row["weights_sha256"] = "another-model"
    ref = fixture(tmp_path, change=edit)
    ctrl = fixture(tmp_path, attention="math", change=edit)
    with pytest.raises(ValueError, match="across seeds"):
        calibrate(ref, ctrl, CORE)


def test_uncertain_small_samples_cannot_prove_noninferiority():
    assert bound([0., .01, -.01, .01, -.01])["upper"] > .005
    with pytest.raises(ValueError, match="five"):
        bound([0., 0., 0., 0.])


def test_first_step_gate_covers_last_parameter_and_rejects_missing_or_nonfinite_gradients(tmp_path):
    ref = save(tmp_path, "reference", {})
    cand = save(tmp_path, "candidate", {})
    probe(ref)
    probe(cand)
    assert same_state(ref, cand, TOLERANCES) == dict(passed=True, checks=4, failures=[])
    probe(cand, lambda a: a["gradient/b"].fill(.9))
    assert same_state(ref, cand, TOLERANCES)["failures"] == ["gradient/b"]
    probe(cand, lambda a: a["gradient/b"].fill(np.nan))
    assert not same_state(ref, cand, TOLERANCES)["passed"]
    probe(cand, lambda a: a.pop("gradient/b"))
    with pytest.raises(ValueError, match="Incomplete"):
        same_state(ref, cand, TOLERANCES)


def test_changed_first_step_artifact_is_not_trusted(tmp_path):
    ref = save(tmp_path, "reference", {})
    cand = save(tmp_path, "candidate", {})
    probe(ref)
    probe(cand)
    with (cand / "first-step.npz").open("ab") as stream:
        stream.write(b"changed")
    with pytest.raises(ValueError, match="Changed"):
        same_state(ref, cand, TOLERANCES)


def test_quality_report_requires_math_quality_and_separate_optimizer_evidence(tmp_path):
    policy, _ = frozen(tmp_path)
    ref = validation(tmp_path, policy, "torch")
    cand = validation(tmp_path, policy, "jittor")
    result = report(policy, ref, cand)
    assert result["quality_passed"] and result["same_state_passed"]
    assert not result["training_accepted"]  # independent optimizer gate still needed
    probe(cand[-1], lambda a: a["gradient/b"].fill(.9))
    result = report(policy, ref, cand)
    assert result["quality_passed"] and not result["same_state_passed"]


def test_matching_first_gradients_do_not_hide_later_quality_regression(tmp_path):
    policy, _ = frozen(tmp_path)
    ref = validation(tmp_path, policy, "torch")
    cand = validation(tmp_path, policy, "jittor", change=lambda r: r["curves"][-1].update(nll=.51))
    result = report(policy, ref, cand)
    assert result["same_state_passed"] and not result["quality_passed"]


def test_common_gradient_omission_is_checked_against_training_parameter_inventory(tmp_path):
    policy, _ = frozen(tmp_path)
    ref = validation(tmp_path, policy, "torch")
    cand = validation(tmp_path, policy, "jittor")
    for path in (ref[0], cand[0]):
        probe(path, lambda a: a.pop("gradient/b"))
        inventory = json.loads((path / "first-step.json").read_text())
        inventory["parameters"] = ["w"]
        (path / "first-step.json").write_text(json.dumps(inventory))
    with pytest.raises(ValueError, match="omits recorded"):
        report(policy, ref, cand)


@pytest.mark.parametrize("field,value", [("gpu", "another GPU"), ("cpu_affinity", [4, 5, 6, 7]),
    ("batches_sha256", "different batches"), ("weights_sha256", "different weights")])
def test_pairing_rejects_unequal_execution_and_data(field, value):
    a, b = record(17), record(17, backend="jittor")
    b[field] = value
    with pytest.raises(ValueError, match=field):
        pair_records(a, b)


def test_frozen_protocol_cannot_relax_quality_or_gradient_limits(tmp_path):
    _, policy = frozen(tmp_path)
    for edited in (dict(policy, margins={"accuracy": .01, "relative_nll": .01}),
            dict(policy, seeds=[17] * 5), dict(policy, same_state_tolerances={})):
        with pytest.raises(ValueError):
            validate_protocol(edited)


def test_calibration_cli_settings_reject_candidate_and_zero_updates():
    args = SimpleNamespace(phase="calibration", backend="jittor", protocol=None)
    with pytest.raises(ValueError, match="native"):
        settings(args)
    args = SimpleNamespace(phase="calibration", backend="torch", protocol=None,
        steps=0, learning_rate=1e-4, evaluate_at="100", case="bert_train")
    with pytest.raises(ValueError, match="steps"):
        settings(args)
