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

`tools/bench_cuda.py` 在两个互不共享进程的环境中测量同一组工作负载。原生 PyTorch oracle 先生成每个用例的 config、safetensors 权重与 npz 输入；两个后端随后用同一 config 重建模型并加载完全相同的字节，因此唯一变量是运行时实现。预热 10 次后统计 30 次同步迭代的中位数与 p90；每次计时前后分别调用 `jt.sync_all()` / `torch.cuda.synchronize()`；同进程首次调用（冷启动）单独记录。计时不含模型加载、输入创建和预热。

```bash
# 原生 oracle（CPU，独立环境）
python tools/bench_cuda.py prepare --workdir "$WORK" --qwen3-model "$MODEL"
# 同一节点、同一 GPU 上依次运行两个后端
python tools/bench_cuda.py run --backend torch   --device cuda --workdir "$WORK" --out "$WORK/torch"   --warmup 10 --iterations 30
python tools/bench_cuda.py run --backend jittor --device cuda --workdir "$WORK" --out "$WORK/jittor" --warmup 10 --iterations 30
python tools/bench_cuda.py report --reference "$WORK/torch" --candidate "$WORK/jittor" --out "$WORK/report.json"
```

公平性约束：两侧 float32；原生侧关闭 matmul 与 cuDNN 的 TF32 并把 float32 matmul precision 设为 `highest`，Jittor 侧显式设置 `float32_matmul_precision` 与 `float32_cudnn_precision` 为 `highest`，并关闭 `cuda_allow_tf32`/`cuda_allow_cudnn_tf32`。Jittor 以 `backend_fallback="error"` 运行，回退计数必须保持为 0；输出张量必须在 `cuda`。两侧的 config、输入与权重 SHA256 必须一致；Jittor 把 `position_ids` 索引缓冲存为 int32（原生为 int64），报告逐项列出这类 dtype 差异并要求值一致。Qwen3 的 0.6B fp32 权重加载峰值超过 Slurm 默认每 CPU 8 GB 限额，需要更多内存（本机使用 `--cpus-per-task=4 --mem=60G`）。

默认配置（transformers 默认 SDPA，encoder-decoder 默认返回 cache；两侧均为 eager 执行，未使用 `torch.compile`）：

| 工作负载 | 配置 | Jittor 中位数 (ms) | PyTorch 中位数 (ms) | Jittor/PyTorch | 加速比 (PyTorch/Jittor) | Jittor p90 (ms) | 吞吐 (Jittor vs PyTorch) |
|---|---|---|---|---|---|---|---|
| BERT 分类前向 | B=8, S=128 | 1.283 | 1.191 | 1.08x | 0.93x | 1.292 | 798,070 vs 859,712 tok/s |
| ViT 分类前向 | B=8, 3×64×64, 8×8 patch | 0.985 | 0.954 | 1.03x | 0.97x | 0.996 | 527,851 vs 544,828 tok/s |
| Whisper 前向 | B=8, 16×64 特征, 32 decoder token | 4.663 | 3.564 | 1.31x | 0.76x | 4.710 | 54,895 vs 71,828 tok/s |
| CLIP 对比前向 | B=8, 文本 S=128, 图像 3×32×32 | 2.411 | 2.220 | 1.09x | 0.92x | 2.442 | 424,678 vs 461,323 tok/s |
| T5 前向 | B=8, encoder S=128, decoder S=32 | 8.691 | 4.702 | 1.85x | 0.54x | 8.721 | 117,826 vs 217,770 tok/s |
| BERT 训练步 | B=8, S=128 | 7.588 | 4.373 | 1.74x | 0.58x | 8.560 | 134,954 vs 234,179 tok/s |
| ViT 训练步 | B=8, 3×64×64, 8×8 patch | 7.029 | 3.666 | 1.92x | 0.52x | 7.063 | 73,983 vs 141,848 tok/s |
| Qwen3-0.6B prefill | B=1, S=128, fp32, 无 KV cache | 15.057 | 27.162 | 0.55x | 1.80x | 15.152 | 8,501 vs 4,712 tok/s |

吞吐按每次迭代处理的 token 数除以中位耗时；ViT 的 token 计为每张图 65 个 patch token。训练行是单个 fwd+bwd+AdamW 步的吞吐。

冷启动（同进程首次调用，包含图构建/内核首次使用与库加载；磁盘内核缓存已预热，因此数值受缓存状态影响，只作参考）：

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

测量环境：NVIDIA GeForce RTX 4090 24 GB，驱动 580.178.04；Jittor 2.0.2（fork `8ba6624df0f3372d4375a8d418f985c93cca9c45`，CUDA 13.0.88 pip wheels，sm_89）；PyTorch 2.11.0+cu126；transformers 5.9.0；2026-11-06；两个后端在同一次 Slurm GPU 分配内先后运行。

默认配置下 Jittor 在 8 个工作负载中的 7 个上慢 1.03–1.92 倍，唯一例外是 Qwen3-0.6B prefill（Jittor 快 1.80 倍）。

### 优化：绕过 SDPA 主机读回并启用图重放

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

同一 eager-attention / no-cache 配置下的结果（推理的自动图重放默认已开启，`--compile` 主要体现在训练步）：

| 工作负载 | Jittor（自动重放）(ms) | Jittor + 显式重放 (ms) | PyTorch eager (ms) | 显式重放/PyTorch | 加速比 |
|---|---|---|---|---|---|
| BERT 分类前向 | 0.295 | 0.270 | 1.356 | 0.20x | 5.03x |
| ViT 分类前向 | 0.247 | 0.238 | 1.132 | 0.21x | 4.75x |
| Whisper 前向 | 0.508 | 0.481 | 3.654 | 0.13x | 7.60x |
| CLIP 对比前向 | 0.571 | 0.549 | 2.831 | 0.19x | 5.15x |
| T5 前向 | 0.586 | 0.572 | 4.239 | 0.14x | 7.41x |
| Qwen3-0.6B prefill | 10.896 | 10.731 | 25.620 | 0.42x | 2.39x |

数值校验：优化配置下五个推理用例的输出与原生 PyTorch 的差异均在仓库既有 CUDA L2 容差（atol 5e-3, rtol 2e-2）内（实测输出最大绝对差 1.1e-8–2.0e-6）；Jittor 图重放的推理输出与其自身 eager 输出逐位相同。训练步重放见下方限制说明。

结论：优化后 Jittor 在推理工作负载上快于原生 PyTorch（4.75–7.60 倍），Qwen3 prefill 快 2.39 倍。这是同一模型的等价执行配置，不是降低精度；默认表的数字仍应作为“开箱即用”结论，优化表需要显式选择 attention 实现、关闭 cache 并开启重放。

训练步的图重放在修复前不计入结论：使用 Jittor torch 前端的 `torch.optim.AdamW`（原地更新参数）时，`StepCapture` 的捕获调用会把更新应用两次，四步 loss 轨迹会跳过一个优化步。该问题在 eager attention 路径和未打补丁的版本上同样复现，与 SDPA 主机读回无关；仓库测试使用的非原地更新可以逐位复现 eager 轨迹。需要在优化器状态与 StepCapture 写入侧单独修复，修复前不报告训练重放数字。
