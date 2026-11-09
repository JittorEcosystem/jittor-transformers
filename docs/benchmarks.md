# 常用任务测速

[中文](benchmarks.md) · [English](benchmarks.en.md)

| 任务 | 工作负载 |
|---|---|
| `prefill` | 合成输入前向 |
| `generate` | 固定输出长度贪心生成 |
| `classification` | 序列分类 logits |

```bash
python tools/benchmark.py --backend jittor --device cpu --model "$MODEL_DIR" --task generate --input-tokens 32 --output-tokens 16 \
  --warmup 3 --iterations 10 --output "$STATE/benchmark.json"
```

参考侧在独立环境使用 `--backend torch`。两侧固定上游版本、设备、精度、随机种子与工作负载尺寸；Transformers 还需相同本地 checkpoint/revision，分类任务需分类模型权重。不自动下载权重。

脚本记录运行时/版本、配置、预热次数、同步后的单次耗时、中位数/p95 和每秒处理量。Jittor 即使在 CPU 上也会同步，防止把惰性图构建当成执行速度；CUDA 在计时边界同步，Jittor 回退会失败。

计时不含模型加载、输入创建和预热，不测峰值显存、首次编译、质量或完整训练吞吐。prefill/分类的 token 吞吐统计输入 token，生成统计新 token，指标统计样本数。工具目前仅接入 CPU/CUDA。

## CUDA：Jittor 与原生 PyTorch 对比

推理测速在计时结束后保存输出及其 SHA256；报告要求两侧输出形状、dtype 一致、数值有限，并以 `rtol=atol=1e-4` 对拍。缺失、被修改或数值不一致的输出不能产生通过的速度报告。这只验证所测输出，不代替 KV cache、后续解码或训练的 loss/梯度/参数更新验收；训练报告明确标注需独立数值验证。

当前主比较使用双方的普通 eager 执行，不启用编译、执行图复用或 CUDA Graph。下面的基线命令显式传入 `--no-cuda-graphs`，它也关闭 Jittor 的自动图回放；仅仅不传 `--compile` 并不能证明没有回放。编译对照可在 PyTorch 侧另加 `--torch-compile default`，仍保留 `--no-cuda-graphs`。工具拒绝将禁用图与显式回放模式组合，并拒绝比较图策略不同的记录。编译对照与 eager 对照分别报告。

下方历史表没有显式关闭 Jittor 自动回放，不能作为双方无回放的速度证据；新的数值与测速验收记录写入 GitHub issue/PR。

`tools/bench_cuda.py` 在两个互不共享进程的环境中测量同一组工作负载。原生 PyTorch oracle 先生成每个用例的 config、safetensors 权重与 npz 输入；两个后端随后用同一 config 重建模型并加载完全相同的字节，因此唯一变量是运行时实现。预热 10 次后统计 30 次同步迭代的中位数与 p90；每次计时前后，双方均调用一次 `torch.cuda.synchronize()`；Jittor 的兼容接口负责提交惰性计算并等待设备，不额外重复提交；同进程首次调用（冷启动）单独记录。计时不含模型加载、输入创建和预热。

```bash
# 原生 oracle（CPU，独立环境）
python tools/bench_cuda.py prepare --workdir "$WORK" --qwen3-model "$MODEL"
# 同一节点、同一 GPU 上依次运行两个后端
python tools/bench_cuda.py run --backend torch   --device cuda --workdir "$WORK" --out "$WORK/torch" --no-cuda-graphs --warmup 10 --iterations 30
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor" --no-cuda-graphs --warmup 10 --iterations 30
python tools/bench_cuda.py report --reference "$WORK/torch" --candidate "$WORK/jittor" --out "$WORK/report.json"
```

公平性约束：两侧 float32；原生侧关闭 matmul 与 cuDNN 的 TF32 并把 float32 matmul precision 设为 `highest`，Jittor 侧显式设置 `float32_matmul_precision` 与 `float32_cudnn_precision` 为 `highest`，并关闭 `cuda_allow_tf32`/`cuda_allow_cudnn_tf32`。Jittor 以 `backend_fallback="error"` 运行，回退计数必须保持为 0；输出张量必须在 `cuda`。两侧的 config、输入与权重 SHA256 必须一致；Jittor 把 `position_ids` 索引缓冲存为 int32（原生为 int64），报告逐项列出这类 dtype 差异并要求值一致。Qwen3 的 0.6B fp32 权重加载峰值超过 Slurm 默认每 CPU 8 GB 限额，需要更多内存（本机使用 `--cpus-per-task=4 --mem=60G`）。

默认配置（transformers 默认 SDPA，encoder-decoder 默认返回 cache；未显式使用 `torch.compile`，但未排除 Jittor 自动回放）：

| 工作负载 | 配置 | Jittor 中位数 (ms) | PyTorch 中位数 (ms) | Jittor/PyTorch | 加速比 (PyTorch/Jittor) | Jittor p90 (ms) | 吞吐 (Jittor vs PyTorch) |
|---|---|---|---|---|---|---|---|
| BERT 分类前向 | B=8, S=128 | 0.248 | 1.181 | 0.21x | 4.76x | 0.253 | 4,127,219 vs 866,729 tok/s |
| ViT 分类前向 | B=8, 3×64×64, 8×8 patch | 0.221 | 0.944 | 0.23x | 4.26x | 0.230 | 2,347,958 vs 551,128 tok/s |
| Whisper 前向 | B=8, 16×64 特征, 32 decoder token | 4.014 | 3.513 | 1.14x | 0.88x | 4.026 | 63,777 vs 72,865 tok/s |
| CLIP 对比前向 | B=8, 文本 S=128, 图像 3×32×32 | 0.500 | 2.205 | 0.23x | 4.41x | 0.511 | 2,047,693 vs 464,394 tok/s |
| T5 前向 | B=8, encoder S=128, decoder S=32 | 8.495 | 4.660 | 1.82x | 0.55x | 8.516 | 120,538 vs 219,724 tok/s |
| BERT 训练步 | B=8, S=128 | 7.448 | 4.024 | 1.85x | 0.54x | 7.475 | 137,483 vs 254,454 tok/s |
| ViT 训练步 | B=8, 3×64×64, 8×8 patch | 6.965 | 3.645 | 1.91x | 0.52x | 6.976 | 74,657 vs 142,678 tok/s |
| Qwen3-0.6B prefill | B=1, S=128, fp32, 无 KV cache | 10.473 | 26.767 | 0.39x | 2.56x | 10.484 | 12,222 vs 4,782 tok/s |

吞吐按每次迭代处理的 token 数除以中位耗时；ViT 的 token 计为每张图 65 个 patch token。训练行是单个 fwd+bwd+AdamW 步的吞吐。

冷启动（历史 `8ba6624` 运行，同进程首次调用，磁盘内核缓存已预热，数值受缓存状态影响，只作参考；pinned `936ce50` 的冷启动原始值见基准 JSON）：

| 工作负载 | Jittor (ms) | PyTorch (ms) |
|---|---|---|
| BERT 分类前向 | 215.6 | 92.9 |
| ViT 分类前向 | 144.4 | 93.5 |
| Whisper 前向 | 145.7 | 29.1 |
| CLIP 对比前向 | 781.4 | 62.8 |
| T5 前向 | 632.5 | 73.5 |
| BERT 训练步 | 245.0 | 46.8 |
| ViT 训练步 | 154.7 | 27.4 |
| Qwen3-0.6B prefill | 123.6 | 39.5 |

测量环境：NVIDIA GeForce RTX 4090 24 GB，驱动 580.178.04；Jittor 2.0.2（集成 head `936ce50617a822e67bf83310f7adb57f5e3224f0`，CUDA 13.0.88 pip wheels，sm_89；与下文公平表同一次 pinned 运行）；PyTorch 2.11.0+cu126；transformers 5.9.0；2026-11-06；两个后端在同一次 Slurm GPU 分配内先后运行。

默认配置下，Jittor 在 BERT/ViT/CLIP 前向和 Qwen3 prefill 上快于 eager PyTorch（2.56–4.76 倍）；Whisper、T5 前向和 BERT/ViT 训练步慢 1.14–1.91 倍。

### 历史优化：绕过 SDPA 主机读回（#19 前）

定位结果：

- jittor-compat 的 `scaled_dot_product_attention` 包装在每次前向调用 `causal_mask_rewrite`，把注意力 mask 读回主机以判断它是否等价于 causal mask。这次主机读回使 Jittor 的 `auto_graph_replay` 和训练步的 `StepCapture` 都拒绝捕获（`the traced call read a value back to the host`），于是默认 SDPA 路径每次调用都重建 Python 图。
- T5/Whisper 默认返回 `EncoderDecoderCache`，图重放无法重建（`the module returned a EncoderDecoderCache`）。

不改变模型语义的解决方式：transformers 自身提供 `attn_implementation="eager"`，两侧都支持且计算同样的注意力，但它不经过 shim 的 SDPA 主机读回；encoder-decoder 用例再传 `use_cache=False`。之后 Jittor 的自动图重放对推理生效；训练步用 `torch.compile(step, mode="reduce-overhead")`（Jittor 映射为 `StepCapture`）把 forward+backward+optimizer 作为一个调用重放。

```bash
# 两侧使用同一 eager-attention / no-cache 配置
python tools/bench_cuda.py run --backend torch   --device cuda --workdir "$WORK" --out "$WORK/torch-eagerattn"   --warmup 10 --iterations 30 --attn-implementation eager --forward-no-cache
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor-eagerattn" --warmup 10 --iterations 30 --attn-implementation eager --forward-no-cache
# Jittor 再显式开启推理/训练步图重放
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor-eagerattn-replay" --warmup 10 --iterations 30 --attn-implementation eager --forward-no-cache --compile
```

修复 #19 之前，jittor-compat 的 SDPA 包装会在每次前向把 causal mask 读回主机，使自动图重放拒绝捕获；当时的绕过方式是两侧都使用 `attn_implementation="eager"` 并为 encoder-decoder 关闭 cache。该配置在 `8ba6624` 上的历史结果（BERT 5.03x、ViT 4.75x、Whisper 7.60x、CLIP 5.15x、T5 7.41x、Qwen3 2.39x，均为对 eager PyTorch 的加速比）不再代表当前 pin。`936ce50` 已让默认 SDPA 路径在 tracing 时跳过主机读回，因此上表与下文 pinned 公平表都直接使用默认配置，不再需要 eager-attention/no-cache 绕过。

训练步重放另有一个 StepCapture 双更新问题（AdamW 的原地更新被应用两次），已在 #22 修复；当前 pin 的训练行使用该修复，四步轨迹与 eager 一致。

### 与 torch.compile 的同类比较

原生 PyTorch 也有等价的编译期优化：`torch.compile`（Inductor/Triton；`mode="reduce-overhead"` 再叠加 CUDA graphs）。脚本新增 `--torch-compile {default,reduce-overhead}`，在原生侧编译同一模型或训练步，并在计时后检查 Dynamo/Inductor 计数器：如果没有编译任何 frame（eager 静默回退），该用例直接失败。Jittor 侧未改动；`--compile` 仍映射到其图重放，重放的 `stats`/`refused` 也写入结果。

```bash
# 原生侧：eager 与两种 torch.compile 模式
python tools/bench_cuda.py run --backend torch --device cuda --workdir "$WORK" --out "$WORK/torch-eager" --warmup 10 --iterations 30
python tools/bench_cuda.py run --backend torch --device cuda --workdir "$WORK" --out "$WORK/torch-tc-default" --warmup 10 --iterations 30 --torch-compile default
python tools/bench_cuda.py run --backend torch --device cuda --workdir "$WORK" --out "$WORK/torch-tc-reduce" --warmup 10 --iterations 30 --torch-compile reduce-overhead
# Jittor 侧：默认自动重放与显式重放（与上文一致）
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor-default" --warmup 10 --iterations 30
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor-compile" --warmup 10 --iterations 30 --compile
```

同一默认 SDPA 配置、同一 oracle 权重/输入/容差下的中位耗时（ms；Jittor 侧统一在 pinned 运行时上测量：集成 head `936ce50`，SDPA 与 StepCapture 修复均已合入，`direct_url` 与 `support/framework-runtime.json` 均 pin 到该 SHA。原生侧 torch 2.11.0+cu126 / Triton 3.6.0）：

| 工作负载 | Jittor 默认 | Jittor --compile | PyTorch eager | torch.compile default | torch.compile reduce-overhead |
|---|---|---|---|---|---|
| BERT 分类前向 | 0.248 | 0.234 | 1.181 | 0.556 | 0.231 |
| ViT 分类前向 | 0.221 | 0.207 | 0.944 | 0.639 | 0.224 |
| Whisper 前向 | 4.014 | 4.021 | 3.513 | 2.079 | 0.856 |
| CLIP 对比前向 | 0.500 | 0.473 | 2.205 | 1.072 | 0.376 |
| T5 前向 | 8.495 | 8.442 | 4.660 | 1.871 | 0.752 |
| BERT 训练步 | 7.448 | 0.597 | 4.024 | 2.809 | 0.883 |
| ViT 训练步 | 6.926 | 0.575 | 3.601 | 2.892 | 不可运行（见下） |
| Qwen3-0.6B prefill | 10.473 | 10.333 | 26.767 | 8.297 | 6.863 |

J/T 比值（>1 表示 Jittor 更慢）：

| 工作负载 | J默认/eager | J--compile/eager | J默认/torch.compile default | J默认/torch.compile reduce-overhead | J--compile/torch.compile default | J--compile/torch.compile reduce-overhead |
|---|---|---|---|---|---|---|
| BERT 分类前向 | 0.21x | 0.20x | 0.45x | 1.07x | 0.42x | 1.01x |
| ViT 分类前向 | 0.23x | 0.22x | 0.35x | 0.99x | 0.32x | 0.92x |
| Whisper 前向 | 1.14x | 1.14x | 1.93x | 4.69x | 1.93x | 4.70x |
| CLIP 对比前向 | 0.23x | 0.21x | 0.47x | 1.33x | 0.44x | 1.26x |
| T5 前向 | 1.82x | 1.81x | 4.54x | 11.30x | 4.51x | 11.23x |
| BERT 训练步 | 1.85x | 0.15x | 2.65x | 8.43x | 0.21x | 0.68x |
| ViT 训练步 | 1.92x | 0.16x | 2.39x | 不可运行 | 0.20x | 不可运行 |
| Qwen3-0.6B prefill | 0.39x | 0.39x | 1.26x | 1.53x | 1.25x | 1.51x |

编译确认：每个 torch.compile 用例都记录 `frames_ok > 0` 与 Triton kernel 数（例如 BERT 推理 frames=1 / 40 kernels；BERT 训练 frames=28 / 216 kernels，4 个 graph break；T5 frames=5 / 216 kernels，3 个 graph break），没有 eager 静默回退。Jittor 重放在 BERT/ViT/CLIP/Qwen3 推理中实际发生（`jit_replay.stats.replayed > 0`、`refused` 为空）；训练步的 StepCapture 重放由耗时（BERT 0.597 / ViT 0.575 ms，对 eager 4.024 / 3.601 ms）以及核心回归测试 `compat/tests/torch/test_step_capture_optimizer.py`（断言 captured 轨迹与 eager 一致且 `replayed >= 2`）确认；Whisper/T5 因返回 `EncoderDecoderCache` 无法重放，`refused` 原因逐用例记录。ViT 训练在 `torch.compile(mode="reduce-overhead")` 下不可运行：上游 CUDA-graph 输出复用错误（`accessing tensor output of CUDAGraphs that has been overwritten`），即使每次调用前执行 `torch.compiler.cudagraph_mark_step_begin()` 仍会触发；该单元格记为 N/A，ViT 训练的同配置参考使用 `torch.compile` default。

结论（同类比较）：此前“快 4.75–7.60 倍”是与 **eager** PyTorch 的比值。与 `torch.compile(reduce-overhead)` 相比，ViT 推理基本持平（默认 0.99x；`--compile` 0.92x，Jittor 快 1.09x）；BERT 推理默认慢 1.07x、`--compile` 基本持平（1.01x）；CLIP 慢 1.26–1.33x；Qwen3 慢 1.51–1.53x；Whisper 慢约 4.7x；T5 慢约 11.2–11.3x。训练方面，Jittor `--compile` 比 `torch.compile` default 快 4.8–5.0x（0.21x/0.20x），比 `torch.compile(reduce-overhead)` 在 BERT 训练快 1.47x（0.68x；ViT 的 reduce-overhead 参考不可运行）。默认 Jittor 对 `torch.compile` default 在 BERT/ViT/CLIP 推理上快 2.1–2.9x（0.45x/0.35x/0.47x），但训练慢 2.4–2.7x，Qwen3 慢 1.26x。表中 `J--compile/eager` 列保留训练重放的 eager 比值（BERT/ViT 6.7x/6.25x），仅用于标注，不作为同类比较结论。

### 前向不返回 cache：encoder-decoder 推理

Whisper/T5 默认返回 `EncoderDecoderCache`，Jittor 的图重放无法重建这个对象，因此默认配置下只能走 eager。只做前向推理时 cache 输出没有被使用；两侧都传 `use_cache=False` 后，语义与 logits 不变，但 Jittor 可以重放。

测量沿用同一 oracle 权重/输入/容差与 10 次预热 + 30 次同步迭代；两侧使用相同的 `use_cache=False` 配置。

| 工作负载 | Jittor 默认 | Jittor --compile | PyTorch eager | torch.compile default | torch.compile reduce-overhead |
|---|---:|---:|---:|---:|---:|
| Whisper 前向 | 0.486 | 0.440 | 3.596 | 1.384 | 0.423 |
| T5 前向 | 0.613 | 0.590 | 4.913 | 1.323 | 0.422 |

J/T 比值（>1 表示 Jittor 更慢）：

| 工作负载 | J默认/eager | J--compile/eager | J默认/torch.compile default | J默认/torch.compile reduce-overhead | J--compile/torch.compile default | J--compile/torch.compile reduce-overhead |
|---|---|---|---|---|---|---|
| Whisper 前向 | 0.14x | 0.12x | 0.35x | 1.15x | 0.32x | 1.04x |
| T5 前向 | 0.12x | 0.12x | 0.46x | 1.45x | 0.45x | 1.40x |

结论：关闭未使用的 cache 返回后，Jittor 重放生效，Whisper/T5 对 `torch.compile(reduce-overhead)` 的差距从默认表的 4.69x/11.30x 收窄到 1.15x/1.45x（`--compile` 为 1.04x/1.40x）；对 `torch.compile default` 快 2.2–3.1x，对 eager PyTorch 快约 7.4–8.3x。它仍没有超过 CUDA-graph 的 reduce-overhead（T5 慢 1.40x）。默认表（返回 cache）仍是框架默认行为；本节是前向推理的应用级选择，两侧配置一致。
