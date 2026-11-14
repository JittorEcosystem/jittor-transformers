#!/usr/bin/env python3
"""Prepare fixed real-data classification fixtures outside the checkout.

The official test split stays untouched by reference calibration. Vocabulary
fitting uses the training partition only. See validation/requirements-quality.txt
for the separate data-preparation environment; runtime environments are unchanged.
"""
import argparse
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import urllib.request
import zipfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DIGITS_URL = "https://archive.ics.uci.edu/static/public/80/optical+recognition+of+handwritten+digits.zip"
NEWS_SHA256 = "8f1b2514ca22a5ade8fbb9cfa5727df95fa587f4c87b786e15c759fa66d95610"
TEXT_CATEGORIES = ("comp.graphics", "rec.sport.baseball", "sci.space")
WORDS = re.compile(r"\b[a-z][a-z]+\b")


def calibration_split(labels, seed=173):
    """Stratify original training rows; preserve the official test partition."""
    rng = np.random.RandomState(seed)
    training, calibration = [], []
    for label in sorted(set(labels.tolist())):
        rows = np.flatnonzero(labels == label)
        if len(rows) < 3:
            raise ValueError("Each class needs at least three training rows")
        rng.shuffle(rows)
        count = max(1, int(round(.2 * len(rows))))
        calibration.extend(rows[:count])
        training.extend(rows[count:])
    return np.sort(training), np.sort(calibration)


def vocabulary(texts, stop_words, size=125):
    counts = Counter(word for text in texts for word in WORDS.findall(text.lower())
                     if word not in stop_words)
    chosen = sorted(counts, key=lambda word: (-counts[word], word))[:size]
    return {word: index + 3 for index, word in enumerate(chosen)}


def encode_text(texts, vocab):
    ids = np.zeros((len(texts), 128), dtype=np.int64)
    mask = np.zeros_like(ids)
    for row, text in enumerate(texts):
        words = [vocab[word] for word in WORDS.findall(text.lower()) if word in vocab]
        tokens = [1, *words[:126], 2]
        ids[row, :len(tokens)] = tokens
        mask[row, :len(tokens)] = 1
    return dict(input_ids=ids, attention_mask=mask, token_type_ids=np.zeros_like(ids))


def encode_digits(features):
    pixels = np.asarray(features, dtype=np.float32)
    if pixels.ndim != 2 or pixels.shape[1] != 64 or not np.isfinite(pixels).all():
        raise ValueError("Expected finite UCI 8x8 digit features")
    if pixels.min() < 0 or pixels.max() > 16:
        raise ValueError("UCI pixel values must be within [0, 16]")
    images = pixels.reshape(-1, 8, 8) / np.float32(8) - np.float32(1)
    images = np.repeat(np.repeat(images, 8, axis=1), 8, axis=2)
    return dict(pixel_values=np.repeat(images[:, None], 3, axis=1))


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def outside_checkout(path):
    path = Path(path).resolve()
    if path == ROOT or ROOT in path.parents:
        raise ValueError("Quality data and caches must stay outside the checkout")
    return path


def prepare_text(news, stop_words):
    if tuple(news["train"].target_names) != TEXT_CATEGORIES:
        raise ValueError("Unexpected newsgroup class mapping")
    train, calibration = calibration_split(news["train"].target)
    vocab = vocabulary([news["train"].data[i] for i in train], stop_words)
    arrays = {}
    for split, bunch, rows in [("train", news["train"], train),
            ("calibration", news["train"], calibration),
            ("test", news["test"], np.arange(len(news["test"].target)))]:
        encoded = encode_text([bunch.data[i] for i in rows], vocab)
        encoded["labels"] = np.asarray(bunch.target[rows], dtype=np.int64)
        encoded["source_ids"] = np.array([str(Path(bunch.filenames[i]).parent.name)
            + "/" + Path(bunch.filenames[i]).name for i in rows])
        arrays.update({split + "/" + key: value for key, value in encoded.items()})
    return arrays, vocab


def prepare(output, text_archive=None):
    output = outside_checkout(output)
    output.mkdir(parents=True, exist_ok=True)
    manifest_path = output / "manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text())
        if manifest.get("schema") != 1:
            raise ValueError("Unsupported quality-data manifest schema")
        for name, expected in manifest["files_sha256"].items():
            if digest(output / name) != expected:
                raise ValueError("Frozen fixture was modified: " + name)
        return manifest

    import sklearn
    from sklearn.datasets import fetch_20newsgroups
    from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

    if sklearn.__version__ != "1.7.2":
        raise ValueError("Use the pinned data-preparation requirements")
    cache = output / "raw-cache"
    cache.mkdir(exist_ok=True)
    if text_archive is not None:
        text_archive = Path(text_archive).resolve()
        if digest(text_archive) != NEWS_SHA256:
            raise ValueError("Text archive differs from the pinned official scikit-learn checksum")
        target = cache / "20news_home/20news-bydate.tar.gz"
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(text_archive, target)
    news = {split: fetch_20newsgroups(subset=split, categories=list(TEXT_CATEGORIES),
        remove=("headers", "footers", "quotes"), shuffle=False, data_home=cache)
        for split in ("train", "test")}
    text_arrays, vocab = prepare_text(news, ENGLISH_STOP_WORDS)

    archive = cache / "optdigits.zip"
    if not archive.exists():
        partial = archive.with_suffix(".part")
        with urllib.request.urlopen(DIGITS_URL, timeout=60) as response, partial.open("wb") as stream:
            while chunk := response.read(1024 * 1024):
                stream.write(chunk)
        partial.replace(archive)
    with zipfile.ZipFile(archive) as z:
        data = {}
        for split, filename, count in [("train", "optdigits.tra", 3823), ("test", "optdigits.tes", 1797)]:
            names = [name for name in z.namelist() if Path(name).name == filename]
            if len(names) != 1:
                raise ValueError("Missing or ambiguous official UCI split: " + filename)
            rows = np.loadtxt(io.BytesIO(z.read(names[0])), delimiter=",", dtype=np.int64)
            if rows.shape != (count, 65):
                raise ValueError("Unexpected official UCI split shape")
            selected = np.flatnonzero(rows[:, -1] < 3)
            data[split] = (rows[selected, :-1], rows[selected, -1], selected)
    train, calibration = calibration_split(data["train"][1])
    image_arrays = {}
    for split, source, rows in [("train", "train", train), ("calibration", "train", calibration),
            ("test", "test", np.arange(len(data["test"][1])))]:
        features, labels, ids = data[source]
        encoded = encode_digits(features[rows])
        encoded["labels"] = labels[rows].astype(np.int64)
        encoded["source_ids"] = np.array([source + "/" + str(i) for i in ids[rows]])
        image_arrays.update({split + "/" + key: value for key, value in encoded.items()})

    counts = {}
    for name, arrays in [("text", text_arrays), ("digits", image_arrays)]:
        sets = [set(arrays[split + "/source_ids"].tolist()) for split in ("train", "calibration", "test")]
        if any(sets[i] & sets[j] for i in range(3) for j in range(i)):
            raise ValueError("Training/calibration/test source identities overlap")
        np.savez(output / (name + ".npz"), **arrays)
        counts[name] = {split: dict(samples=len(arrays[split + "/labels"]),
            classes=np.bincount(arrays[split + "/labels"], minlength=3).tolist())
            for split in ("train", "calibration", "test")}
    (output / "vocabulary.json").write_text(json.dumps(vocab, indent=2, sort_keys=True) + "\n")
    manifest = dict(schema=1, datasets=counts, classes=dict(text=list(TEXT_CATEGORIES), digits=[0, 1, 2]),
        sources=dict(text="https://scikit-learn.org/1.7/datasets/real_world.html#the-20-newsgroups-text-dataset",
                     text_archive_sha256=NEWS_SHA256, digits=DIGITS_URL, digits_archive_sha256=digest(archive),
                     digits_citation="Alpaydin and Kaynak (1998), Optical Recognition of Handwritten Digits, doi:10.24432/C50P49, CC BY4.0"),
        preprocessing=dict(text="Headers/footers/quotes removed by the pinned official loader; train-only top125 non-stopword vocabulary; CLS1/SEP2/PAD0, length128",
            digits="Official train/test partitions, labels0/1/2; nearest-neighbor8x enlargement and three equal channels; pixel/8-1",
            calibration="20percent stratified holdout of original training rows, seed173; official test never used for reference calibration"),
        sklearn=sklearn.__version__, numpy=np.__version__,
        files_sha256={name: digest(output / name) for name in ["text.npz", "digits.npz", "vocabulary.json"]})
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--text-archive", type=Path,
        help="Local official20news-bydate.tar.gz; verified against the pinned loader's SHA256")
    args = parser.parse_args(argv)
    print(json.dumps(prepare(args.output, args.text_archive), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
