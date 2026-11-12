# 持续训练的数值验收

[中文](training-quality.md) · [English](training-quality.en.md)

本协议用于普通执行的 FP32 小 BERT、小 ViT 与 BERT base 配置。当前设备验收范围
限定 CUDA、Transformers 5.9.0 和独立原生 PyTorch 2.11.0+cu130。它不代表所有模型、
预训练模型的任务精度或其他芯片已经通过。执行结果与源码身份记在 issue/PR。

## 必须同时满足的证据

| 层 | 通过要求 |
|---|---|
| 同状态计算 | 相同参数和输入下比较完整输出、loss、全部请求的参数梯度；检查缺失项、dtype、shape、NaN/Inf。 |
| 独立优化器 | 固定梯度序列下比较参数、一阶/二阶矩和实际步数，覆盖 epsilon 附近的小梯度；共享回归维护在 Jittor 主仓。 |
| 持续训练 | 从相同 checkpoint 独立完成真实监督任务；检查测试集 accuracy、NLL、绝对质量下限及相对初始状态的学习效果。 |
| 归因诊断 | 保留自由训练的参数、梯度和优化器轨迹，区分计算错误与参数已经不同后的差异。新协议不删除历史失败。 |

前三层与真实设备、零 fallback、源码/依赖身份全部满足后，才能接受记录中的训练
配置。保存/恢复、冻结参数、混合精度和分布式训练另设门禁；现有精确接口断言不变。
报告工具只输出质量和同状态结果，不自动授予整库支持。

同状态 FP32 门槛为 `abs(candidate-reference) <= atol + rtol*abs(reference)`：

| 内容 | atol | rtol |
|---|---|---|
| 完整输出 | `1e-4` | `1e-4` |
| loss | `1e-7` | `1e-4` |
| 全部参数梯度 | `1e-6` | `1e-3` |

独立训练不重新同步参数，不注入参考输出或梯度。首步产物的生成与比较不在测速区间。
既有 `l2_parity.py` scorecard 预算、恢复测试和官方断言保持各自原有范围。

## 数据与原生校准

在单独的数据准备环境安装 `tools/validation/requirements-quality.txt`，不要修改两侧
固定运行环境。数据、模型、缓存、协议和输出全部放在仓外。

```bash
python tools/prepare_training_quality.py --output "$DATA"
# 下载受限时，可传入与官方 scikit-learn SHA256 完全一致的原始归档。
python tools/prepare_training_quality.py --output "$DATA" --text-archive "$ARCHIVE"
```

文本使用 [20 Newsgroups](https://scikit-learn.org/stable/datasets/real_world.html#the-20-newsgroups-text-dataset)
的 comp.graphics、rec.sport.baseball、sci.space，移除 headers、footers、quotes。
图像使用 [UCI Optdigits](https://archive.ics.uci.edu/dataset/80/optical%2Brecognition%2Bof%2Bhandwritten%2Bdigits)
的 0、1、2。保留官方 train/test 边界，从训练集分层划出 20% 校准数据。文本词表只在
剩余训练数据拟合，匹配模型的 128 词容量；8×8 图像重复为 64×64 并复制为三个通道。
这是有界框架回归任务，不是完整标准数据集的模型排名。准备器记录来源、许可、类别、
分割 ID 和文件哈希；拒绝数据改写和分区重叠。

仅使用原生 Torch 与校准分区选择学习率、步数和质量 margin。官方测试分区与候选
质量不能参与选择。至少五个预定 seed 从同一 checkpoint 开始，seed 仅改变 batch
顺序；每个 seed 分别运行默认 attention 与 MATH 内核。

```bash
python tools/training_quality.py --backend torch --device cuda \
  --phase calibration --case bert_train --workdir "$WORK" --data "$DATA" \
  --seed 17 --steps 2000 --learning-rate 1e-4 --evaluate-at 600,1000,1500,2000 \
  --attention default --output "$STATE/calibration-17-default"
# 对每个预定 seed 另跑 --attention math；数组变量列出全部对应运行目录。
python tools/quality_report.py calibrate --core "$CORE_SHA" \
  --reference "${NATIVE_DEFAULT_RUNS[@]}" --control "${NATIVE_MATH_RUNS[@]}" \
  --output "$STATE/protocol.json"
```

小模型加载 `bench_cuda.py prepare` 产生的对应完整配置与权重。`bert_base_train`
加载预先物化的 BERT base `bert_inference` 配置与权重，全部参数参与训练。三项均为
交叉熵、B=8、AdamW；不替换为小模型或只训练分类头。

生成器选择所有 seed、两种原生内核都满足下限的检查点：文本 accuracy≥65%、
NLL≤0.9；图像 accuracy≥90%、NLL≤0.3；NLL 还须比各自初始状态降低至少 25%。
margin 为原生配对差异置信上界的 1.5 倍，accuracy 最少一个校准样本的粒度，relative
NLL 最少 0.1%；硬上限分别为 0.5 个百分点和 1%。原生未学习或超过上限时拒绝冻结，
继续原生校准。不能查看候选结果后调宽预算。

使用单侧 95% 配对均值 t 上界，至少五个 seed 时保守取
[`t(.95,4)=2.132`](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm)。
这是固定初始化、固定数据下对独立 batch-order seed 的近似推断，要求配对均值模型
合理。五个 seed 是最低数量，不保证检验能力足够。两项指标都必须通过；协议绑定
checkpoint、数据、执行器、源码 SHA 和原生校准收据。

## 冻结后的独立验收

两侧在同一张分配 GPU、相同四个 CPU 核心与全部协议设置下依次运行。原生进程不载入
shim；候选使用字节校验的非 editable 安装包。禁用 CUDA Graph、执行图重放、编译
捕获和 CPU fallback。两侧 matmul/cuDNN TF32 为 false，精度为 highest；这不等于
禁止 attention 内核内部所有 Tensor Core 算法，须记录实际 attention 选择。

```bash
# 分别在原生/候选环境执行，并完成全部冻结 seed。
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

报告检查首步完整数值、每个参数的更新计数、全部训练 loss 有限、学习下限，以及
数据、参数、依赖、实际 GPU/CPU 和已加载 vendor DSO 一致性。质量退化定义为
`reference_accuracy-candidate_accuracy`、`candidate_NLL/reference_NLL-1`；各自配对
均值置信上界须严格小于冻结 margin。缺失或改写证据、任一硬门槛失败都会拒绝通过。
质量执行器不报告速度；[普通执行测速](benchmarks.md)在所需正确性通过后单独验收。
