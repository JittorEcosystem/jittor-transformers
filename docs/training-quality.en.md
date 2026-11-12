# Numerical acceptance for sustained training

[中文](training-quality.md) · [English](training-quality.en.md)

This protocol covers ordinary FP32 small BERT, small ViT and BERT base fixtures.
Device acceptance currently concerns CUDA, Transformers 5.9.0 and independent native
PyTorch 2.11.0+cu130. It does not establish all-model support, pretrained-model task
accuracy or another chip. Record actual results and source identities in issues/PRs.

## Required evidence

| Layer | Requirement |
|---|---|
| Same-state computation | Identical parameters/inputs; compare complete outputs, loss and every requested parameter gradient, including missing values, dtype, shape and NaN/Inf. |
| Independent optimizer | Fixed gradient sequences compare parameters, first/second moments and actual step counters, including gradients near epsilon; shared regressions live in Jittor core. |
| Sustained training | Independently train the same checkpoint on a real supervised task; check test accuracy, NLL, absolute floors and learning relative to initialization. |
| Attribution | Retain free-running parameter, gradient and optimizer trajectories to distinguish a computation error from differences after parameters diverge. New protocols do not delete historical failures. |

The first three layers, physical devices, zero fallback and source/dependency identity
must all pass to accept the recorded training configuration. Save/resume, frozen
parameters, mixed precision and distributed training need separate gates; exact API
assertions remain unchanged. The reporter does not automatically grant library support.

The same-state FP32 bound is `abs(candidate-reference) <= atol + rtol*abs(reference)`:

| Content | atol | rtol |
|---|---|---|
| Complete output | `1e-4` | `1e-4` |
| Loss | `1e-7` | `1e-4` |
| Every parameter gradient | `1e-6` | `1e-3` |

Independent training never resynchronizes parameters or injects reference outputs or
gradients. First-step evidence generation/comparison is outside timing. Existing
`l2_parity.py` scorecard budgets, resume tests and upstream assertions retain their scope.

## Data and native calibration

Install `tools/validation/requirements-quality.txt` in a separate preparation
environment without changing either pinned runtime. Keep data, models, caches,
protocols and outputs outside the checkout.

```bash
python tools/prepare_training_quality.py --output "$DATA"
# Restricted downloads: use the original archive with the exact official sklearn SHA256.
python tools/prepare_training_quality.py --output "$DATA" --text-archive "$ARCHIVE"
```

Text uses [20 Newsgroups](https://scikit-learn.org/stable/datasets/real_world.html#the-20-newsgroups-text-dataset)
classes comp.graphics, rec.sport.baseball and sci.space, removing headers, footers
and quotes. Images use [UCI Optdigits](https://archive.ics.uci.edu/dataset/80/optical%2Brecognition%2Bof%2Bhandwritten%2Bdigits)
classes 0, 1 and 2. Preserve official train/test boundaries and stratify 20% of training
rows into calibration. Fit the vocabulary only on remaining training rows to match
the model's 128-token vocabulary. Repeat 8x8 pixels to 64x64 and copy three channels.
These are bounded framework regressions, not full standard-dataset model rankings.
The preparer records provenance, license, classes, split IDs and hashes, rejecting
changed data and overlapping partitions.

Only native Torch and the calibration partition choose learning rate, step count and
quality margins. Neither the official test partition nor candidate quality may influence
selection. At least five predeclared seeds share one checkpoint and vary batch order
only; run default attention and MATH for each seed.

```bash
python tools/training_quality.py --backend torch --device cuda \
  --phase calibration --case bert_train --workdir "$WORK" --data "$DATA" \
  --seed 17 --steps 2000 --learning-rate 1e-4 --evaluate-at 600,1000,1500,2000 \
  --attention default --output "$STATE/calibration-17-default"
# Run --attention math for every predeclared seed; arrays enumerate all matching directories.
python tools/quality_report.py calibrate --core "$CORE_SHA" \
  --reference "${NATIVE_DEFAULT_RUNS[@]}" --control "${NATIVE_MATH_RUNS[@]}" \
  --output "$STATE/protocol.json"
```

Small models load the complete matching configurations/weights from `bench_cuda.py
prepare`. `bert_base_train` loads a previously materialized BERT base `bert_inference`
configuration/checkpoint and trains every parameter. All three use cross-entropy,
B=8 and AdamW; do not substitute a smaller model or train only its head.

The calibrator selects checkpoints where every seed and both native kernels learn:
text accuracy>=65%, NLL<=0.9; images accuracy>=90%, NLL<=0.3. Each run must reduce
NLL by at least 25% relative to initialization. Margins are 1.5 times the native
paired-difference confidence envelope, with at least one calibration example of
accuracy granularity and 0.1% relative NLL. Hard caps are 0.5 percentage points and
1%, respectively. Missing learning or exceeding a cap prevents freezing and requires
more native calibration. Candidate results cannot be used to widen a budget.

Use one-sided 95% paired-mean t bounds, conservatively
[`t(.95,4)=2.132`](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm)
for at least five seeds. This is approximate inference over independent batch-order
seeds with fixed initialization/data, assuming a reasonable paired-mean model.
Five seeds are a minimum, not a promise of sufficient power. Both endpoints must
pass. The protocol binds checkpoints, data, harness, source SHA and native receipts.

## Independent validation after freezing

Run both environments sequentially on one allocated GPU and identical four CPU
cores/settings. Native Torch must not load the shim; the candidate uses byte-verified
noneditable installed packages. Prohibit CUDA Graph, execution-graph replay, compiled
capture and CPU fallback. Disable matmul/cuDNN TF32 and use highest precision; this
does not disable every attention kernel's internal Tensor Core algorithm. Record the
actual attention selection.

```bash
# Run in the respective native/candidate environments and complete every frozen seed.
python tools/training_quality.py --backend torch --device cuda \
  --phase validation --case bert_train --protocol "$STATE/protocol.json" \
  --workdir "$WORK" --data "$DATA" --seed 17 --output "$STATE/torch-17"
python tools/training_quality.py --backend jittor --device cuda \
  --phase validation --case bert_train --protocol "$STATE/protocol.json" \
  --workdir "$WORK" --data "$DATA" --seed 17 --output "$STATE/jittor-17"
python tools/quality_report.py report --protocol "$STATE/protocol.json" \
  --reference "${TORCH_RUNS[@]}" --candidate "${JITTOR_RUNS[@]}" \
  --output "$STATE/quality-report.json"
```

The report checks complete first-step numerics, each parameter's update count,
finite losses throughout, learning floors and matching data, parameters, dependencies,
physical GPU/CPU cores and loaded vendor DSOs. Degradations are
`reference_accuracy-candidate_accuracy` and `candidate_NLL/reference_NLL-1`; each
paired-mean confidence upper bound must be strictly below its frozen margin.
Missing/changed evidence or any failed hard gate prevents a pass. This runner makes
no latency claim; [ordinary timing](benchmarks.en.md) is accepted separately after
the required correctness gates pass.
