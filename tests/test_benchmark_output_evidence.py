"""A speed report must reject incorrect or unverifiable inference answers."""
import hashlib
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from bench_cuda import _compare_output_artifacts


def artifact(directory, array):
    directory.mkdir()
    path = directory / "output.npz"
    np.savez(path, output=np.asarray(array, dtype=np.float32))
    return {"output_artifact": {"file": path.name,
                                "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}}


@pytest.mark.parametrize("candidate,passed", [([1., 2.], True), ([1., 9.], False),
                                             ([1.], False), ([1., float("nan")], False)])
def test_numerical_evidence(tmp_path, candidate, passed):
    ref = artifact(tmp_path / "ref", [1., 2.])
    cand = artifact(tmp_path / "cand", candidate)
    assert _compare_output_artifacts(tmp_path / "ref", tmp_path / "cand", ref, cand)["passed"] is passed


def test_missing_and_tampered_evidence(tmp_path):
    ref = artifact(tmp_path / "ref", [1., 2.])
    cand = artifact(tmp_path / "cand", [1., 2.])
    compare = lambda value: _compare_output_artifacts(tmp_path / "ref", tmp_path / "cand", ref, value)
    assert not compare({})["passed"]
    (tmp_path / "cand" / "output.npz").write_bytes(b"changed")
    assert not compare(cand)["passed"]
    cand["output_artifact"]["file"] = "../ref/output.npz"
    assert not compare(cand)["passed"]
