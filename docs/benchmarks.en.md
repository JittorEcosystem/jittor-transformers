# Common workload benchmarks

[中文](benchmarks.md) · [English](benchmarks.en.md)

## API tasks with a local checkpoint

| Task | Workload |
|---|---|
| `prefill` | Forward over synthetic input |
| `generate` | Greedy generation with a fixed output length |
| `classification` | Sequence-classification logits |

```bash
python tools/benchmark.py --backend jittor --device cpu --model "$MODEL_DIR" \
  --task generate --input-tokens 32 --output-tokens 16 \
  --warmup 3 --iterations 10 --output "$STATE/benchmark.json"
```

`MODEL_DIR` must contain a complete local checkpoint; classification requires classification-model weights. The script downloads no models and records synchronized latency, median, p95 and throughput. Keep models, compilation caches and outputs outside the repository. This tool measures the selected API task; use the tool below for cross-framework numerical and ordinary eager comparisons.

## CUDA ordinary eager comparison

`tools/bench_cuda.py` prepares configuration, safetensors weights and npz inputs once in an independent native PyTorch environment, then loads exactly the same content in both environments. Common small cases:

| Case | Default workload |
|---|---|
| `t5_seq2seq` | B=8, encoder S=128, decoder S=32 |
| `whisper_forward` | B=8, 16×64 audio features, 32 decoder tokens |
| `clip_contrastive` | B=8, text S=128, images 3×32×32 |
| `bert_inference` | B=8, S=128 |
| `vit_inference` | B=8, images 3×64×64, 8×8 patches |
| `bert_train` | B=8, S=128; ordinary forward, backward and AdamW update |
| `vit_train` | B=8, images 3×64×64; ordinary forward, backward and AdamW update |

These cases use small generated model configurations to identify framework overhead. Prepare and run training separately with `--cases bert_train vit_train`. Keep larger configurations and complete weights in a separate `WORK` directory, retaining actual configuration, weight and input hashes; fixed acceptance configurations are recorded in the core PR. Local-model tasks such as `qwen3_prefill` can be selected separately; pass `--qwen3-model "$MODEL_DIR"` when preparing Qwen3.

Run each command in its corresponding environment; the native reference must not inherit the Jittor shim. Set `WORK` to an external directory. Run both stacks sequentially on the same idle GPU with matching thread, precision, attention and cache settings.

```bash
CASES=(t5_seq2seq whisper_forward clip_contrastive bert_inference vit_inference)
# Independent native PyTorch environment
python tools/bench_cuda.py prepare --workdir "$WORK" --cases "${CASES[@]}"
python tools/bench_cuda.py run --backend torch --device cuda \
  --workdir "$WORK" --out "$WORK/torch" --cases "${CASES[@]}" \
  --no-cuda-graphs --warmup 20 --iterations 200
# Independent Jittor environment
python tools/bench_cuda.py run --backend jittor --device cuda \
  --workdir "$WORK" --out "$WORK/jittor" --cases "${CASES[@]}" \
  --no-cuda-graphs --warmup 20 --iterations 200
python tools/bench_cuda.py report --reference "$WORK/torch" \
  --candidate "$WORK/jittor" --out "$WORK/report.json" --cases "${CASES[@]}"
```

`--no-cuda-graphs` explicitly disables and checks automatic Jittor graph replay; compilation is off on both sides. Each timed iteration uses the framework synchronization interface before and after the call to submit computation and wait for the device. Jittor does not synchronize redundantly. Reports separate the first call from warmed median, p90 and throughput; model loading, input preparation and warmup are excluded from steady-state latency.

Reports require matching configuration, actual loaded weights, inputs, precision, hardware and work units. Both FP32 stacks disable matmul / cuDNN TF32 and use `highest` precision. Candidate outputs must reside on CUDA with zero fallbacks. Inference outputs are saved with SHA256 and checked for shape, dtype, finite values and numerical agreement at `rtol=atol=1e-4`. Missing, modified or inconsistent outputs fail the report.

Repeat each configuration at least twice and check for other compute processes on the device. Retain both configurations, versions, source identity, outputs and monitoring records; latency alone does not establish a fair performance result.

## Results and scope

Implementation, numerical checks and performance records for the ordinary eager changes are in [core PR #18126](https://github.com/Jittor/jittor/pull/18126). Installation currently pins merged `2.0-refactor` core / compat commit `aee29b0da2e67b298d9d17cf8bfd56db192bf84f`; each measurement uses the source commit stated in the PR. Support claims follow the source-bound scope in the [validation ledger](validation.en.md).

Each conclusion binds its actual model configuration, dtype, device and execution mode. Subsequent decoding, KV cache, Trainer, save/resume, mixed precision, distributed execution, peak memory and other chips require separate acceptance. Training uses [layered numerical acceptance](training-quality.en.md): same-state complete computation, independent optimizer and independent task quality are joint requirements; free parameter trajectories remain attribution evidence. Record performance results in issues/PRs and keep raw logs and data outside the repository.

Historical benchmark tables remain at a [fixed commit](https://github.com/JittorEcosystem/jittor-transformers/blob/58a834f1c3590f84a33beb98fe80a480e6640b2d/docs/benchmarks.en.md) and include different graph policies. Give compilation experiments separate output directories and record their exact mode: `--torch-compile default --no-cuda-graphs` supports a native PyTorch compilation comparison; `--compile` and `--torch-compile reduce-overhead` are explicit replay modes and cannot be combined with `--no-cuda-graphs`. Report execution modes separately.

## Normalization scale gradients with frozen inputs

With `frozen_norms(..., train_scale=True)`, matched scaled and power formulas can train scale weights over frozen inputs. Only in CUDA FP32 with autocast and TF32 disabled does backward compute column sums by multiplying a row of ones by the matrix of elementwise products. This reduces run-to-run variation from broadcast reduction. Bitwise agreement across devices is not guaranteed. `scale_dot` counts executions. If precision settings change before backward, ordinary summation is counted in `scale_sum`. Inputs requiring gradients keep the original model implementation.
