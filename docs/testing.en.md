# Testing and validation

[中文](testing.md) · [English](testing.en.md)

## Three different checks

- Host contracts: controlled fixtures, registration/source rejection, ownership and tool negative cases. No native framework execution.
- Official tests: selected original files with original conftest, fixtures and assertions. The snapshot is broader than the selected suites.
- Real workloads: model/metric numerics, devices and performance require independent executions.

```bash
python tools/upstream_inventory.py
python -m pip install -r requirements/upstream.txt
python tools/run_upstream_tests.py --backend jittor --device cpu \
  --suite smoke --evidence "$STATE/official-smoke.json"
```

Available suites: `smoke`, `generation`.

Pass explicit snapshot paths/node IDs after options to replace the selection. `--device cuda` verifies the CUDA runtime and a real device probe, but original tests may still use CPU or other devices; inspect each accepted node. ROCm/Ascend runners are not implemented.

Run reference tests with `--backend torch` in a separate environment containing the same upstream version. Install its native Torch requirements independently. The runner rejects shim contamination and package-version/source mismatches. Upstream assertions remain unchanged. The runner stages original tests, conftest and pyproject outside the checkout, loading the official pytest configuration and required xdist/pytest-env plugins. The complete installed package is checked against the pinned official wheel before and after execution. Offline assets or optional packages required by a chosen file must be prepared; missing prerequisites are recorded as errors or skips.

Evidence records collected nodes, per-phase outcomes, runtime identity and parent fallback counters. An all-skipped/xfail run fails the execution gate. Review results and follow [support records](../support/README.en.md).

## Local adapter checks

These controlled cases validate private adapter and tooling boundaries only.

- `outputs`: Model output contracts
- `generation-policy`: Generation/logits policy
- `causal-generation`: Causal model generation
- `classification`: Sequence classification
- `loading`: Checkpoint loading
- `training`: Training/backward

**Representative-configuration acceptance**: Before execution, choose a representative script, model/checkpoint, dtype, device, tolerances and target acceptance level that the current hardware can run, then compare against an independent native PyTorch reference with the same configuration. Metric tasks may omit a model/checkpoint but must identify the metric, inputs and state. The selected configuration defines the acceptance scope. Other configurations remain unverified; partial verification records the covered configurations.

One executed upstream test node can cover the L1 scope of several tasks. Each task links to the same current-runtime execution summary. Tasks with an L2 target show Partially verified while the comparison on the current runtime is pending. For `official:example:*` tasks, unit-test nodes plus L2 parity alone remain Partially verified; Verified status also requires executing the unmodified official example script with zero fallbacks via `tools/run_official_example.py` and importing the workflow evidence with `tools/support_matrix.py --workflow-record`. Comparisons on the previous runtime are available in the [historical validation page](https://github.com/JittorEcosystem/jittor-transformers/blob/58a834f1c3590f84a33beb98fe80a480e6640b2d/docs/validation.en.md).

### L2 parity runs

`tools/l2_parity.py` produces the independent comparison required above. The oracle environment installs the pinned official Transformers payload with a real PyTorch build; the candidate runs in the Jittor environment. `weights` materializes one tiny representative configuration per task in the oracle. `emit --backend torch|jittor` rebuilds it on both sides from the same config, loads identical parameter/buffer bytes, generates inputs from the same numpy seed, and captures forward outputs plus, for differentiable tasks, a fixed-weight loss with every parameter and input gradient. `compare` binds the config, weight and input digests, the upstream and framework payload hashes, device/hardware, seed, dtype, torch API level, precision policy and the zero-fallback interval, then applies the declared per-device tolerance: CPU float32 `atol=1e-4`, `rtol=1e-3`; CUDA float32 `atol=5e-3`, `rtol=2e-2` (the repository's existing CUDA scorecard budget). CUDA runs disable TF32 for both matmul and cuDNN on both backends and use Jittor's bundled jtcuda nvcc, because CUDA 13's CCCL no longer provides the `cub::LaneId` symbol emitted by some generated kernels. Structural contracts and the GreedyLR learning-rate trajectory are exact. Import a passed report with `tools/support_matrix.py --l2-record`; a failed case is kept as a finding, never as evidence.

## Migrated manual Qwen3 probes

`tools/probes/run_qwen3_transformers.py` retains the Ascend generation probe. `tools/probes/qwen_logits.py` exports complete CPU logits in separate environments using explicit `--model`, `--backend torch|jittor` and external `--output`. Both pin Transformers **4.56.2** in an environment separate from default 5.9.0 official tests. The Ascend probe selects ACL before import and checks materialized parameter/input/output residency and zero fallback; it no longer uses the obsolete `use_acl` alias to select a backend. Hardware acceptance has not been repeated at the new location; a single export is not numerical parity evidence.

## Acceptance criteria and status meanings

**Unverified** means evidence is pending at the required depth. **Failure** means an executed check violated its stated assertion. **Blocked** means a prerequisite prevented execution. **Not applicable** requires a scenario-specific reason (for example, no backward requirement for a pure inference claim).

| Depth | Required evidence |
|---|---|
| Host | Tool, fixture, metadata and package contracts only; no numerical or device acceptance. |
| L1: execution | The actual official API completes without errors on the claimed device. |
| L2: numerical agreement | An independent native PyTorch reference uses the same upstream version, checkpoint, all parameters and buffers, inputs, seed, dtype and device. Compare forward outputs/logits/loss as applicable; metrics require outputs and accumulated state. Differentiable/training claims also compare all relevant input and parameter gradients, including matching None/zero/NaN/Inf semantics. Declare per-dtype atol/rtol; agreement need not be bitwise equality. Inference-only backward may be not applicable with a reason. |
| L3: training | L2 plus [layered training acceptance](training-quality.en.md): same-state complete computation, independent optimizer and independent sustained quality are joint hard gates; free parameter and optimizer-state trajectories remain attribution evidence with original differences retained. Save/reload continuation retains its separate original assertions wherever claimed. A single forward/backward or decreasing loss alone is insufficient. |
| L4: performance | Correctness at the required depth plus realistic workload sizes, synchronized warm measurements, peak memory, independent baselines and declared acceptance thresholds. Merely recording timings is insufficient. |

**Every applicable level requires device placement and zero fallback.** Compare CPU with native CPU; CUDA, ROCm and Ascend each need separate evidence on exact recorded hardware. Record placement for each node and subprocess.

`bounded_pass` means the recorded nodes passed their official assertions.

The selected CPU recipe covers nine ModelOutput construction/indexing/dictionary and PyTree registration/serialization nodes. The export-serialization node retains the upstream `@unittest.skip("CPU OOM")`; model inference and training use separate test selections.

## Trainer lifecycle and fresh-process resume

`tools/run_trainer.py` owns the full Trainer validation. `lifecycle` runs training, evaluation, callbacks and Safetensors save/reload; `resume` provides initialization, continuous training, interrupted training and fresh-process continuation. The default is a complete tiny BERT; `--peft` selects a separate optional extension. Independent runtimes share initial weights and compare gradients, parameters, optimizer/scheduler state and sample order. The runner checks installed packages, framework source locks and zero fallback before and after execution, recording identity in `report.json`.

```bash
python tools/run_trainer.py lifecycle run --runtime torch --device cpu --output-dir "$STATE/reference" --weights-out "$STATE/initial.npz" --base-weights-out "$STATE/base.npz"
python tools/run_trainer.py lifecycle run --runtime jittor --device cpu --output-dir "$STATE/candidate" --weights "$STATE/initial.npz" --base-weights "$STATE/base.npz"
python tools/run_trainer.py lifecycle compare --left "$STATE/reference/result.npz" --right "$STATE/candidate/result.npz"
python tools/run_trainer.py resume run --help
```

For CUDA, use independent interpreters within the same allocation and change `--device` to `cuda`. The historical 4.56.2 replay retains an environment separate from the default 5.9.0 cases. Framework wheels can be built outside the checkout from the pinned Git revision; replay verifies the wheel receipt, installed bytes and Git-derived runtime locks. A filename or path alone is not source proof.

Same-backend fresh-process resume comparisons require exact sample order, integer/boolean/RNG state, scheduler state and optimizer step counters. CPU floating trajectories are exact; CUDA float32 parameters, gradients and floating optimizer state use `atol=1e-7, rtol=1e-6` for parallel-reduction roundoff. The comparison CLI still defaults to zero tolerance, so the CUDA budget must be explicit; retain the original zero-tolerance diagnostic.

The optional `--stateful-dataloader` uses this repository’s explicit `jittor_transformers.trainer_stateful` subclass. It retains the original Transformers 4.56.2 / Accelerate 1.10.1 guards, single-process requirement and first-epoch checkpoint bounds. Default 5.9.0 trajectories leave this option disabled. Controlled contracts are covered; the real torchdata end-to-end trajectory has not been revalidated for this migration.

The archived `e9f9369` migration accepts CUDA training protocols and fresh-process resume under `CUDA_LAUNCH_BLOCKING=1`. Original asynchronous over-budget records remain separate and do not grant asynchronous resume acceptance.

The archived `e9f9369` runtime also accepted Transformers 5.9.0 CUDA official nodes with `CUDA_LAUNCH_BLOCKING=1`, retaining the original upstream assertions and running an independent native control with the same profile. Two asynchronous candidate suite runs failed only the DETR determinism node, while isolated probes passed; the cause remains unresolved and that asynchronous combination is not accepted. External invocation receipts and the versioned validation-profile summary bind the actual commands, environment and report hashes.

## Public host-only CI dependency

The push/PR host job installs `requirements/host-frontend.txt` with archive hash verification, then checks `support/host-frontend.json` using `tools/check_host_frontend.py`. This published frontend provides registration/transaction helpers whose six recorded files are byte-identical to the numerical integration pin. Host tests load these helpers in controlled fixtures without importing the native runtime. The runtime dependencies and CPU/CUDA evidence remain bound to `compatibility.json`; the host profile does not grant device acceptance. The current runtime is pinned to a published `2.0-refactor` commit; changing this dependency does not renew historical device acceptance.

The [prior-framework evidence archive](../support/prior-framework-evidence.json) retains upstream main's additional Ascend records with their original core pins and results-file hash. They require a new run on the current pin before granting current-device acceptance.
