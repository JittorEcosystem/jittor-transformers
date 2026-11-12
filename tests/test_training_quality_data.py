"""Quality fixtures reject leakage, malformed inputs and changed frozen data."""
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from tools.prepare_training_quality import (
    TEXT_CATEGORIES, calibration_split, digest, encode_digits, encode_text,
    prepare, prepare_text,
)


def test_vocabulary_fits_training_rows_without_calibration_or_test_words():
    labels = np.repeat(np.arange(3), 5)
    words = ["token" + chr(ord("a") + i) for i in range(len(labels))]
    news = {
        "train": SimpleNamespace(data=words, target=labels, target_names=TEXT_CATEGORIES,
            filenames=[f"/original/{TEXT_CATEGORIES[label]}/{i}" for i, label in enumerate(labels)]),
        "test": SimpleNamespace(data=["testsecret"], target=np.array([0]),
            filenames=["/original/comp.graphics/test"]),
    }
    arrays, vocab = prepare_text(news, set())
    training, calibration = calibration_split(labels)
    assert set(vocab) == {words[i] for i in training}
    assert not set(vocab) & {words[i] for i in calibration}
    assert "testsecret" not in vocab
    assert arrays["test/input_ids"][0, :2].tolist() == [1, 2]
    assert not set(arrays["train/source_ids"]) & set(arrays["calibration/source_ids"])


def test_text_boundaries_and_mask_fit_the_model_vocabulary():
    encoded = encode_text(["word " * 300, ""], {"word": 127})
    ids, mask = encoded["input_ids"], encoded["attention_mask"]
    assert ids.dtype == mask.dtype == np.int64
    assert ids.shape == (2, 128)
    assert ids[0, 0] == 1 and ids[0, -1] == 2
    assert np.all(ids[0, 1:-1] == 127) and mask[0].sum() == 128
    assert ids[1, :2].tolist() == [1, 2] and mask[1].sum() == 2
    assert np.all(ids[1, 2:] == 0)


def test_digits_retain_pixels_and_identical_channels():
    original = np.zeros((1, 64), dtype=np.int64)
    original[0, 0] = 16
    image = encode_digits(original)["pixel_values"]
    assert image.shape == (1, 3, 64, 64) and image.dtype == np.float32
    assert np.all(image[:, :, :8, :8] == 1)
    assert image[0, 0, -1, -1] == -1
    np.testing.assert_array_equal(image[:, 0], image[:, 1])
    np.testing.assert_array_equal(image[:, 1], image[:, 2])


@pytest.mark.parametrize("value", [np.full((2, 63), 1), np.full((1, 64), 17),
                                 np.full((1, 64), np.nan)])
def test_invalid_digit_features_are_rejected(value):
    with pytest.raises(ValueError):
        encode_digits(value)


def test_reuse_checks_frozen_fixture_bytes_before_downloading(tmp_path):
    path = tmp_path / "text.npz"
    path.write_bytes(b"original fixture")
    manifest = dict(schema=1, files_sha256={path.name: digest(path)})
    (tmp_path / "manifest.json").write_text(json.dumps(manifest))
    assert prepare(tmp_path) == manifest
    path.write_bytes(b"changed fixture")
    with pytest.raises(ValueError, match="modified"):
        prepare(tmp_path)


def test_too_small_class_cannot_silently_lose_a_partition():
    with pytest.raises(ValueError, match="three"):
        calibration_split(np.array([0, 0, 1, 1]))
