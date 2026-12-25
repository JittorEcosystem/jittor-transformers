# 常用任务测速

[中文](benchmarks.md) · [English](benchmarks.en.md)

## 本地 checkpoint 的 API 任务

| 任务 | 工作负载 |
|---|---|
| `prefill` | 合成输入前向 |
| `generate` | 固定输出长度的贪心生成 |
| `classification` | 序列分类 logits |

```bash
python tools/benchmark.py --backend jittor --device cpu --model "$MODEL_DIR" \
  --task generate --input-tokens 32 --output-tokens 16 \
  --warmup 3 --iterations 10 --output "$STATE/benchmark.json"
```

`MODEL_DIR` 需要完整的本地 checkpoint；分类任务使用分类模型权重。脚本不下载模型，记录同步后的耗时、中位数、p95 和吞吐。模型、编译缓存和输出均放在仓库外。该工具测量选定 API 的运行时间；跨框架数值与普通执行速度对比使用下方工具。

## CUDA 普通执行对比

`tools/bench_cuda.py` 在独立的原生 PyTorch 环境中一次性生成 config、safetensors 权重和 npz 输入，再让两套环境加载完全相同的内容。常用的小规模用例：

| 用例 | 默认工作负载 |
|---|---|
| `t5_seq2seq` | B=8，encoder S=128，decoder S=32 |
| `whisper_forward` | B=8，16×64 音频特征，32 decoder token |
| `clip_contrastive` | B=8，文本 S=128，图像 3×32×32 |
| `bert_inference` | B=8，S=128 |
| `vit_inference` | B=8，图像 3×64×64，8×8 patch |
| `bert_train` | B=8，S=128；普通前向、反向与 AdamW 更新 |
| `vit_train` | B=8，图像 3×64×64；普通前向、反向与 AdamW 更新 |

这些用例使用工具生成的小模型配置，用于定位框架开销。训练用例可通过 `--cases bert_train vit_train` 单独准备和运行。更大的模型配置与完整权重放在独立 `WORK` 目录，记录实际 config、权重与输入哈希；固定验收配置见核心 PR。`qwen3_prefill` 等本地模型任务可另行选取；准备 Qwen3 时传入 `--qwen3-model "$MODEL_DIR"`。

下面命令分别在对应环境运行；原生参考环境不继承 Jittor shim。`WORK` 指向仓外目录。两侧依次使用同一张空闲 GPU，保持相同的线程、精度、注意力和 cache 设置。

```bash
CASES=(t5_seq2seq whisper_forward clip_contrastive bert_inference vit_inference)
# 独立的原生 PyTorch 环境
python tools/bench_cuda.py prepare --workdir "$WORK" --cases "${CASES[@]}"
python tools/bench_cuda.py run --backend torch --device cuda \
  --workdir "$WORK" --out "$WORK/torch" --cases "${CASES[@]}" \
  --no-cuda-graphs --warmup 20 --iterations 200
# 独立的 Jittor 环境
python tools/bench_cuda.py run --backend jittor --device cuda \
  --workdir "$WORK" --out "$WORK/jittor" --cases "${CASES[@]}" \
  --no-cuda-graphs --warmup 20 --iterations 200
python tools/bench_cuda.py report --reference "$WORK/torch" \
  --candidate "$WORK/jittor" --out "$WORK/report.json" --cases "${CASES[@]}"
```

`--no-cuda-graphs` 显式关闭并检查 Jittor 自动图重放；双方不启用编译。每次计时前后均通过框架的同步接口提交计算并等待设备，Jittor 不额外重复同步。报告区分首次调用和预热后的中位数、p90、吞吐；模型加载、输入准备和预热不计入稳态耗时。

报告要求配置、实际加载的权重、输入、精度、硬件和工作量一致。FP32 两侧关闭 matmul / cuDNN TF32，使用 `highest` 精度；候选输出在 CUDA，fallback 计数为零。推理输出保存为带 SHA256 的产物，并检查形状、dtype、有限值及 `rtol=atol=1e-4` 数值一致性。缺失、被修改或不一致的输出会使报告失败。

每组至少重复两轮，并检查设备上没有其他计算进程。保留双方配置、版本、源码身份、输出和监测记录；仅有耗时数字不足以得出公平的性能结论。

## 结果与范围

普通执行优化的实现、数值校验和测速记录见[核心 PR #18126](https://github.com/Jittor/jittor/pull/18126)。当前安装固定已合并的 `2.0-refactor` core / compat 提交 `aee29b0da2e67b298d9d17cf8bfd56db192bf84f`；每轮测速以 PR 标注的源码提交为准。支持声明以[验证记录](validation.md)中与源码绑定的范围为准。

每项结论绑定实际模型配置、dtype、设备和执行模式。后续解码、KV cache、Trainer、保存/恢复、混合精度、分布式、峰值显存和其它芯片分别验收。训练采用[分层数值验收](training-quality.md)，同时要求同状态完整计算、独立优化器和独立任务质量通过；自由参数轨迹保留用于归因。性能结果写入 issue/PR，原始日志与数据留在仓外。

历史测速表可在[固定提交](https://github.com/JittorEcosystem/jittor-transformers/blob/58a834f1c3590f84a33beb98fe80a480e6640b2d/docs/benchmarks.md)查看，其中包含不同的图策略。选择编译实验时另建输出目录，并记录具体模式：`--torch-compile default --no-cuda-graphs` 可用于原生 PyTorch 编译对照；`--compile` 与 `--torch-compile reduce-overhead` 属于显式重放模式，工具拒绝将其与 `--no-cuda-graphs` 组合。不同执行模式分别报告。

## 冻结输入的归一化缩放梯度

使用 `frozen_norms(..., train_scale=True)` 时，已匹配的 scaled 或 power 公式可在冻结输入上训练缩放权重。仅在 CUDA FP32 且关闭自动混合精度和 TF32 时，反向用全 1 行向量乘逐元素乘积矩阵，计算每列的和。此路径减少广播归约的重复运行差异，不保证跨设备逐位一致。`scale_dot` 记录实际执行次数，反向时精度条件变化则用普通求和并计入 `scale_sum`。输入需要梯度时，沿用模型原实现。
