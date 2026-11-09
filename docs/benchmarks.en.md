# Common workload benchmarks

[中文](benchmarks.md) · [English](benchmarks.en.md)

| Task | Workload |
|---|---|
| `prefill` | Synthetic input forward pass |
| `generate` | Greedy generation with fixed output length |
| `classification` | Sequence-classification logits |

```bash
python tools/benchmark.py --backend jittor --device cpu --model "$MODEL_DIR" --task generate --input-tokens 32 --output-tokens 16 \
  --warmup 3 --iterations 10 --output "$STATE/benchmark.json"
```

The reference command uses `--backend torch` in an independent environment. Fix upstream version, device, dtype, seed and workload sizes on both sides. Transformers additionally requires the same local checkpoint/revision; classification requires a classification checkpoint. No weights are downloaded.

The script records identity/versions, configuration, warmup count, synchronized iteration latencies, median/p95 and units per second. Jittor is synchronized even on CPU to measure execution rather than lazy graph construction. CUDA is synchronized at timing boundaries; Jittor fallback causes failure.

Measurements exclude model loading, input creation and warmup. They do not measure peak memory, cold compilation, quality or full training throughput. Token throughput for prefill/classification counts input tokens; generation counts new tokens. Metric throughput counts samples. Tools currently support CPU/CUDA only.

## CUDA: Jittor vs native PyTorch

Inference runs save the measured output and its SHA256 after timing. Reports require matching shapes and dtypes, finite values, and numerical parity at `rtol=atol=1e-4`. Missing, altered, or mismatched outputs cannot produce a passing speed report. This verifies the measured output only; KV caches, continued decoding, and training loss/gradient/parameter updates require separate acceptance. Training reports explicitly identify that remaining numerical verification.

The primary comparison uses ordinary eager execution on both backends, without compilation, execution-graph reuse, or CUDA Graphs. The baseline commands below explicitly pass `--no-cuda-graphs`, which also disables Jittor automatic graph replay; omitting `--compile` alone does not establish that replay is disabled. A separate compiled comparison may add `--torch-compile default` on PyTorch while retaining `--no-cuda-graphs`. The tool rejects explicit replay modes with this flag and rejects comparisons with different graph policies. Report compiled and eager comparisons separately.

The historical tables below did not explicitly disable Jittor automatic replay and do not establish performance with replay disabled on both sides. New numerical and performance acceptance records belong in GitHub issues/PRs.

`tools/bench_cuda.py` measures the same workloads in two processes that share no environment. The native PyTorch oracle first writes each case's config, safetensors weights and npz inputs; each backend then rebuilds the model from the same config and loads exactly the same bytes, so the runtime implementation is the only variable. After 10 warmup calls, 30 synchronized iterations are recorded; median and p90 are reported, each iteration is bracketed by one `torch.cuda.synchronize()` on either backend; the Jittor compat API submits lazy work and waits for the device without an additional submission, and the first call in the process (cold start) is recorded separately. Timing excludes model loading, input creation and warmup.

```bash
# native oracle (CPU, independent environment)
python tools/bench_cuda.py prepare --workdir "$WORK" --qwen3-model "$MODEL"
# run both backends one after the other on the same node and GPU
python tools/bench_cuda.py run --backend torch   --device cuda --workdir "$WORK" --out "$WORK/torch" --no-cuda-graphs --warmup 10 --iterations 30
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor" --no-cuda-graphs --warmup 10 --iterations 30
python tools/bench_cuda.py report --reference "$WORK/torch" --candidate "$WORK/jittor" --out "$WORK/report.json"
```

Fairness constraints: float32 on both sides; the native side disables TF32 for matmul and cuDNN and sets float32 matmul precision to `highest`, while Jittor sets `float32_matmul_precision` and `float32_cudnn_precision` to `highest` and disables `cuda_allow_tf32`/`cuda_allow_cudnn_tf32`. Jittor runs with `backend_fallback="error"`, so the fallback counter must stay at zero, and every output tensor must be on `cuda`. Config, input and weight SHA256 values must match on both sides; Jittor stores the `position_ids` index buffer as int32 (native Torch uses int64), so the report lists every such dtype difference and requires identical values. Loading the 0.6B fp32 Qwen3 weights peaks above Slurm's default 8 GB per CPU, so more memory is required (this machine used `--cpus-per-task=4 --mem=60G`).

Default configuration (transformers' default SDPA, encoder-decoder models return a cache by default; no explicit `torch.compile`, but Jittor automatic replay was not excluded):

| Workload | Config | Jittor median (ms) | PyTorch median (ms) | Jittor/PyTorch | Speedup (PyTorch/Jittor) | Jittor p90 (ms) | Throughput (Jittor vs PyTorch) |
|---|---|---|---|---|---|---|---|
| BERT classification forward | B=8, S=128 | 0.248 | 1.181 | 0.21x | 4.76x | 0.253 | 4,127,219 vs 866,729 tok/s |
| ViT classification forward | B=8, 3x64x64, 8x8 patches | 0.221 | 0.944 | 0.23x | 4.26x | 0.230 | 2,347,958 vs 551,128 tok/s |
| Whisper forward | B=8, 16x64 features, 32 decoder tokens | 4.014 | 3.513 | 1.14x | 0.88x | 4.026 | 63,777 vs 72,865 tok/s |
| CLIP contrastive forward | B=8, text S=128, image 3x32x32 | 0.500 | 2.205 | 0.23x | 4.41x | 0.511 | 2,047,693 vs 464,394 tok/s |
| T5 forward | B=8, encoder S=128, decoder S=32 | 8.495 | 4.660 | 1.82x | 0.55x | 8.516 | 120,538 vs 219,724 tok/s |
| BERT training step | B=8, S=128 | 7.448 | 4.024 | 1.85x | 0.54x | 7.475 | 137,483 vs 254,454 tok/s |
| ViT training step | B=8, 3x64x64, 8x8 patches | 6.965 | 3.645 | 1.91x | 0.52x | 6.976 | 74,657 vs 142,678 tok/s |
| Qwen3-0.6B prefill | B=1, S=128, fp32, no KV cache | 10.473 | 26.767 | 0.39x | 2.56x | 10.484 | 12,222 vs 4,782 tok/s |

Throughput is tokens processed per iteration divided by the median; ViT counts 65 patch tokens per image. Training rows report one fwd+bwd+AdamW step.

Cold start (historical `8ba6624` run; first call in the process, on-disk kernel cache warm, values depend on cache state and are indicative only; pinned `936ce50` cold-start values are in the benchmark JSON):

| Workload | Jittor (ms) | PyTorch (ms) |
|---|---|---|
| BERT classification forward | 215.6 | 92.9 |
| ViT classification forward | 144.4 | 93.5 |
| Whisper forward | 145.7 | 29.1 |
| CLIP contrastive forward | 781.4 | 62.8 |
| T5 forward | 632.5 | 73.5 |
| BERT training step | 245.0 | 46.8 |
| ViT training step | 154.7 | 27.4 |
| Qwen3-0.6B prefill | 123.6 | 39.5 |

Measurement environment: NVIDIA GeForce RTX 4090 24 GB, driver 580.178.04; Jittor 2.0.2 (integration head `936ce50617a822e67bf83310f7adb57f5e3224f0`, CUDA 13.0.88 pip wheels, sm_89; same pinned run as the fair table below); PyTorch 2.11.0+cu126; transformers 5.9.0; 2026-11-06; both backends ran one after the other inside the same Slurm GPU allocation.

In the default configuration Jittor is faster than eager PyTorch on the BERT/ViT/CLIP forwards and Qwen3 prefill (2.56–4.76x); it is 1.14–1.91x slower on the Whisper/T5 forwards and the BERT/ViT training steps.

### Historical optimization: bypassing the SDPA host readback (pre-#19)

Findings:

- jittor-compat's `scaled_dot_product_attention` wrapper calls `causal_mask_rewrite` on every forward, which reads the attention mask back to the host to decide whether it equals a causal mask. That host read makes both Jittor's `auto_graph_replay` and the training-step `StepCapture` refuse the capture (`the traced call read a value back to the host`), so the default SDPA path rebuilds the Python graph on every call.
- T5/Whisper return an `EncoderDecoderCache` by default, which replay cannot rebuild (`the module returned a EncoderDecoderCache`).

The semantics-preserving fix: transformers itself offers `attn_implementation="eager"`, supported on both backends and computing the same attention, but it does not go through the shim's SDPA host readback; encoder-decoder cases additionally pass `use_cache=False`. Jittor's automatic graph replay then engages for inference, and training steps use `torch.compile(step, mode="reduce-overhead")` (Jittor maps it to `StepCapture`) to replay forward+backward+optimizer as one call.

```bash
# same eager-attention / no-cache configuration on both sides
python tools/bench_cuda.py run --backend torch   --device cuda --workdir "$WORK" --out "$WORK/torch-eagerattn"   --warmup 10 --iterations 30 --attn-implementation eager --forward-no-cache
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor-eagerattn" --warmup 10 --iterations 30 --attn-implementation eager --forward-no-cache
# Jittor additionally enables explicit inference/training-step replay
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor-eagerattn-replay" --warmup 10 --iterations 30 --attn-implementation eager --forward-no-cache --compile
```

Before #19, the jittor-compat SDPA wrapper read the causal mask back to the host on every forward, which made automatic graph replay refuse capture; the workaround was `attn_implementation="eager"` on both sides plus `use_cache=False` for encoder-decoder models. Its historical results on `8ba6624` (BERT 5.03x, ViT 4.75x, Whisper 7.60x, CLIP 5.15x, T5 7.41x, Qwen3 2.39x, all speedups over eager PyTorch) no longer represent the current pin. At `936ce50` the default SDPA path skips the host read while tracing, so both the table above and the pinned fair table below use the default configuration and no longer need the eager-attention/no-cache workaround.

Training-step replay had a separate StepCapture double-update issue (the AdamW in-place update was applied twice), fixed in #22; the training row at the current pin uses that fix and its four-step trajectory matches eager.

### Like-for-like comparison with torch.compile

Native PyTorch has the equivalent compile-time optimization: `torch.compile` (Inductor/Triton; `mode="reduce-overhead"` adds CUDA graphs). The script now accepts `--torch-compile {default,reduce-overhead}`, compiles the same model or training step on the native side, and checks the Dynamo/Inductor counters after timing: a case fails if no frame was compiled (a silent eager fallback). The Jittor side is unchanged; `--compile` still maps to its graph replay, and the replay `stats`/`refused` are recorded per case.

```bash
# native side: eager and the two torch.compile modes
python tools/bench_cuda.py run --backend torch --device cuda --workdir "$WORK" --out "$WORK/torch-eager" --warmup 10 --iterations 30
python tools/bench_cuda.py run --backend torch --device cuda --workdir "$WORK" --out "$WORK/torch-tc-default" --warmup 10 --iterations 30 --torch-compile default
python tools/bench_cuda.py run --backend torch --device cuda --workdir "$WORK" --out "$WORK/torch-tc-reduce" --warmup 10 --iterations 30 --torch-compile reduce-overhead
# Jittor side: default automatic replay and explicit replay (as above)
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor-default" --warmup 10 --iterations 30
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor-compile" --warmup 10 --iterations 30 --compile
```

Median latency (ms) on the same default-SDPA configuration, oracle weights/inputs and tolerances (Jittor side: measured on the pinned runtime at integration head `936ce50`, which contains both the SDPA and StepCapture fixes; both `direct_url` and `support/framework-runtime.json` pin that SHA. Native side: torch 2.11.0+cu126 / Triton 3.6.0):

| Workload | Jittor default | Jittor --compile | PyTorch eager | torch.compile default | torch.compile reduce-overhead |
|---|---|---|---|---|---|
| BERT classification forward | 0.248 | 0.234 | 1.181 | 0.556 | 0.231 |
| ViT classification forward | 0.221 | 0.207 | 0.944 | 0.639 | 0.224 |
| Whisper forward | 4.014 | 4.021 | 3.513 | 2.079 | 0.856 |
| CLIP contrastive forward | 0.500 | 0.473 | 2.205 | 1.072 | 0.376 |
| T5 forward | 8.495 | 8.442 | 4.660 | 1.871 | 0.752 |
| BERT training step | 7.448 | 0.597 | 4.024 | 2.809 | 0.883 |
| ViT training step | 6.926 | 0.575 | 3.601 | 2.892 | not runnable (see below) |
| Qwen3-0.6B prefill | 10.473 | 10.333 | 26.767 | 8.297 | 6.863 |

J/T ratios (>1 means Jittor is slower):

| Workload | J default/eager | J --compile/eager | J default/torch.compile default | J default/torch.compile reduce-overhead | J --compile/torch.compile default | J --compile/torch.compile reduce-overhead |
|---|---|---|---|---|---|---|
| BERT classification forward | 0.21x | 0.20x | 0.45x | 1.07x | 0.42x | 1.01x |
| ViT classification forward | 0.23x | 0.22x | 0.35x | 0.99x | 0.32x | 0.92x |
| Whisper forward | 1.14x | 1.14x | 1.93x | 4.69x | 1.93x | 4.70x |
| CLIP contrastive forward | 0.23x | 0.21x | 0.47x | 1.33x | 0.44x | 1.26x |
| T5 forward | 1.82x | 1.81x | 4.54x | 11.30x | 4.51x | 11.23x |
| BERT training step | 1.85x | 0.15x | 2.65x | 8.43x | 0.21x | 0.68x |
| ViT training step | 1.92x | 0.16x | 2.39x | not runnable | 0.20x | not runnable |
| Qwen3-0.6B prefill | 0.39x | 0.39x | 1.26x | 1.53x | 1.25x | 1.51x |

Compilation evidence: every torch.compile case records `frames_ok > 0` and a Triton kernel count (for example BERT inference frames=1 / 40 kernels; BERT training frames=28 / 216 kernels with 4 graph breaks; T5 frames=5 / 216 kernels with 3 graph breaks); no case silently fell back to eager. Jittor replay actually engaged for BERT/ViT/CLIP/Qwen3 inference (`jit_replay.stats.replayed > 0`, `refused` empty); the training-step StepCapture replay is confirmed by the timings (BERT 0.597 / ViT 0.575 ms against eager 4.024 / 3.601 ms) and by the core regression test `compat/tests/torch/test_step_capture_optimizer.py` (asserts the captured trajectory matches eager and `replayed >= 2`); Whisper/T5 cannot replay because they return `EncoderDecoderCache`, and the refusal reason is recorded per case. ViT training under `torch.compile(mode="reduce-overhead")` is not runnable: it hits an upstream CUDA-graph output-reuse error (`accessing tensor output of CUDAGraphs that has been overwritten`) even with `torch.compiler.cudagraph_mark_step_begin()` before every call, so that cell is N/A and the ViT training reference uses `torch.compile` default.

Conclusion (like-for-like): the earlier "4.75–7.60x faster" figures compared Jittor with **eager** PyTorch. Against `torch.compile(reduce-overhead)`, ViT inference is at parity (0.99x default; 0.92x with `--compile`, Jittor 1.09x faster); BERT inference is 1.07x slower by default and at parity with `--compile` (1.01x); CLIP is 1.26–1.33x slower, Qwen3 1.51–1.53x slower, Whisper about 4.7x slower and T5 about 11.2–11.3x slower. For training, Jittor `--compile` is 4.8–5.0x faster than `torch.compile` default (0.21x/0.20x) and 1.47x faster than `torch.compile(reduce-overhead)` on BERT (0.68x; the ViT reduce-overhead reference is not runnable). Jittor default is 2.1–2.9x faster than `torch.compile` default on BERT/ViT/CLIP inference (0.45x/0.35x/0.47x), but 2.4–2.7x slower on training and 1.26x slower on Qwen3. The `J --compile/eager` column keeps the eager training ratios (BERT/ViT 6.7x/6.25x) for labeling only; it is not a like-for-like conclusion.

### Forward-only inference without returning the cache

Whisper/T5 return an `EncoderDecoderCache` by default, which Jittor's graph replay cannot rebuild, so the default configuration runs eagerly. A forward-only benchmark never uses that cache output; passing `use_cache=False` on both sides keeps the logits unchanged while letting Jittor replay.

Same oracle weights/inputs/tolerances, 10 warmup + 30 synchronized iterations, and the same `use_cache=False` configuration on both sides.

| Workload | Jittor default | Jittor --compile | PyTorch eager | torch.compile default | torch.compile reduce-overhead |
|---|---:|---:|---:|---:|---:|
| Whisper forward | 0.486 | 0.440 | 3.596 | 1.384 | 0.423 |
| T5 forward | 0.613 | 0.590 | 4.913 | 1.323 | 0.422 |

J/T ratios (>1 means Jittor is slower):

| Workload | J default/eager | J --compile/eager | J default/torch.compile default | J default/torch.compile reduce-overhead | J --compile/torch.compile default | J --compile/torch.compile reduce-overhead |
|---|---|---|---|---|---|---|
| Whisper forward | 0.14x | 0.12x | 0.35x | 1.15x | 0.32x | 1.04x |
| T5 forward | 0.12x | 0.12x | 0.46x | 1.45x | 0.45x | 1.40x |

Conclusion: after dropping the unused cache return, Jittor replay engages and the Whisper/T5 gap against `torch.compile(reduce-overhead)` shrinks from 4.69x/11.30x in the default table to 1.15x/1.45x (1.04x/1.40x with `--compile`); Jittor is 2.2–3.1x faster than `torch.compile default` and about 7.4–8.3x faster than eager PyTorch. It still does not beat the CUDA-graph reduce-overhead path (T5 remains 1.40x slower). The default table (cache returned) remains the framework default; this is an application-level choice for forward-only inference with the same configuration on both sides.
