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

`tools/bench_cuda.py` measures the same workloads in two processes that share no environment. The native PyTorch oracle first writes each case's config, safetensors weights and npz inputs; each backend then rebuilds the model from the same config and loads exactly the same bytes, so the runtime implementation is the only variable. After 10 warmup calls, 30 synchronized iterations are recorded; median and p90 are reported, each iteration is bracketed by `jt.sync_all()` / `torch.cuda.synchronize()`, and the first call in the process (cold start) is recorded separately. Timing excludes model loading, input creation and warmup.

```bash
# native oracle (CPU, independent environment)
python tools/bench_cuda.py prepare --workdir "$WORK" --qwen3-model "$MODEL"
# run both backends one after the other on the same node and GPU
python tools/bench_cuda.py run --backend torch   --device cuda --workdir "$WORK" --out "$WORK/torch"   --warmup 10 --iterations 30
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor" --warmup 10 --iterations 30
python tools/bench_cuda.py report --reference "$WORK/torch" --candidate "$WORK/jittor" --out "$WORK/report.json"
```

Fairness constraints: float32 on both sides; the native side disables TF32 for matmul and cuDNN and sets float32 matmul precision to `highest`, while Jittor sets `float32_matmul_precision` and `float32_cudnn_precision` to `highest` and disables `cuda_allow_tf32`/`cuda_allow_cudnn_tf32`. Jittor runs with `backend_fallback="error"`, so the fallback counter must stay at zero, and every output tensor must be on `cuda`. Config, input and weight SHA256 values must match on both sides; Jittor stores the `position_ids` index buffer as int32 (native Torch uses int64), so the report lists every such dtype difference and requires identical values. Loading the 0.6B fp32 Qwen3 weights peaks above Slurm's default 8 GB per CPU, so more memory is required (this machine used `--cpus-per-task=4 --mem=60G`).

Default configuration (transformers' default SDPA, encoder-decoder models return a cache by default; both sides run eagerly, without `torch.compile`):

| Workload | Config | Jittor median (ms) | PyTorch median (ms) | Jittor/PyTorch | Speedup (PyTorch/Jittor) | Jittor p90 (ms) | Throughput (Jittor vs PyTorch) |
|---|---|---|---|---|---|---|---|
| BERT classification forward | B=8, S=128 | 1.283 | 1.191 | 1.08x | 0.93x | 1.292 | 798,070 vs 859,712 tok/s |
| ViT classification forward | B=8, 3x64x64, 8x8 patches | 0.985 | 0.954 | 1.03x | 0.97x | 0.996 | 527,851 vs 544,828 tok/s |
| Whisper forward | B=8, 16x64 features, 32 decoder tokens | 4.663 | 3.564 | 1.31x | 0.76x | 4.710 | 54,895 vs 71,828 tok/s |
| CLIP contrastive forward | B=8, text S=128, image 3x32x32 | 2.411 | 2.220 | 1.09x | 0.92x | 2.442 | 424,678 vs 461,323 tok/s |
| T5 forward | B=8, encoder S=128, decoder S=32 | 8.691 | 4.702 | 1.85x | 0.54x | 8.721 | 117,826 vs 217,770 tok/s |
| BERT training step | B=8, S=128 | 7.588 | 4.373 | 1.74x | 0.58x | 8.560 | 134,954 vs 234,179 tok/s |
| ViT training step | B=8, 3x64x64, 8x8 patches | 7.029 | 3.666 | 1.92x | 0.52x | 7.063 | 73,983 vs 141,848 tok/s |
| Qwen3-0.6B prefill | B=1, S=128, fp32, no KV cache | 15.057 | 27.162 | 0.55x | 1.80x | 15.152 | 8,501 vs 4,712 tok/s |

Throughput is tokens processed per iteration divided by the median; ViT counts 65 patch tokens per image. Training rows report one fwd+bwd+AdamW step.

Cold start (first call in the process, including graph construction/first kernel use and library loading; the on-disk kernel cache was warm, so these values depend on cache state and are indicative only):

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

Measurement environment: NVIDIA GeForce RTX 4090 24 GB, driver 580.178.04; Jittor 2.0.2 (fork `8ba6624df0f3372d4375a8d418f985c93cca9c45`, CUDA 13.0.88 pip wheels, sm_89); PyTorch 2.11.0+cu126; transformers 5.9.0; 2026-11-06; both backends ran one after the other inside the same Slurm GPU allocation.

In the default configuration Jittor is slower on 7 of 8 workloads by 1.03–1.92x; the only exception is Qwen3-0.6B prefill, where Jittor is 1.80x faster.

### Optimization: bypass the SDPA host readback and enable graph replay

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

Results under the same eager-attention / no-cache configuration (automatic graph replay is already on for inference by default; `--compile` mainly affects training steps):

| Workload | Jittor (automatic replay) (ms) | Jittor + explicit replay (ms) | PyTorch eager (ms) | Explicit replay/PyTorch | Speedup |
|---|---|---|---|---|---|
| BERT classification forward | 0.295 | 0.270 | 1.356 | 0.20x | 5.03x |
| ViT classification forward | 0.247 | 0.238 | 1.132 | 0.21x | 4.75x |
| Whisper forward | 0.508 | 0.481 | 3.654 | 0.13x | 7.60x |
| CLIP contrastive forward | 0.571 | 0.549 | 2.831 | 0.19x | 5.15x |
| T5 forward | 0.586 | 0.572 | 4.239 | 0.14x | 7.41x |
| Qwen3-0.6B prefill | 10.896 | 10.731 | 25.620 | 0.42x | 2.39x |

Numerical checks: under the optimized configuration the five inference outputs agree with native PyTorch within the repository's existing CUDA L2 tolerance (atol 5e-3, rtol 2e-2); observed output max-abs differences were 1.1e-8–2.0e-6, and Jittor's replayed inference outputs are bit-identical to its own eager outputs. The training-step replay limitation is described below.

Conclusion: with the optimization Jittor is faster than **eager** native PyTorch on the inference workloads (4.75–7.60x; this is not a like-for-like comparison with torch.compile) and on Qwen3 prefill (2.39x). This is an equivalent execution configuration of the same model, not reduced precision; the default table remains the out-of-the-box result, while the optimized table requires explicitly selecting the attention implementation, disabling the cache and enabling replay.

Training-step graph replay was affected by a separate correctness issue: with the Jittor torch frontend's `torch.optim.AdamW`, `StepCapture`'s capture call applied the in-place update twice, so a four-step loss trajectory skipped one optimizer step. It reproduced with eager attention and on the unpatched core, so it is unrelated to the SDPA host readback. The Jittor training replay below uses the preview source that fixes it (uyzhang/jittor PR #22: run the post-capture sync only when a root still lacks materialized storage); before that fix, training replay numbers must not be reported.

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
