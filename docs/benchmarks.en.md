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

Conclusion: with the optimization Jittor is faster than native PyTorch on the inference workloads (4.75–7.60x) and on Qwen3 prefill (2.39x). This is an equivalent execution configuration of the same model, not reduced precision; the default table remains the out-of-the-box result, while the optimized table requires explicitly selecting the attention implementation, disabling the cache and enabling replay.

Training-step graph replay is not counted in this conclusion before a separate fix: with the Jittor torch frontend's `torch.optim.AdamW` (in-place parameter updates), `StepCapture`'s capture call applies the update twice, so a four-step loss trajectory skips one optimizer step. The issue reproduces with eager attention and on the unpatched build, so it is unrelated to the SDPA host readback; the non-in-place update used by the repository's StepCapture tests reproduces the eager trajectory bit-for-bit. It needs a separate fix in optimizer-state/StepCapture write-back, and training replay numbers are not reported until then.
