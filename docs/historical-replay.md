# 固定版本完整数值验收

此入口从 Jittor 主仓迁入，保留原来的 **Transformers 4.56.2** 场景和容差。
它与默认 5.9.0 官方测试入口分开维护。

## 覆盖与通过条件

共 10 个场景：BERT、CLIP、GPT-2、Llama、2048-token RoPE、Mixtral MoE、T5、ViT、Whisper、32768-token Longformer。
每个设备执行 80 个独立 worker：10 场景 × 两个运行时 × 基准、两组输入扰动、三步 SGD 四阶段。
正式入口必须逐一比较 **3927 组数组**，包括前向、全部参数/输入梯度及训练轨迹；缺数组、非有限值、扰动无效、参数未更新或容差失败都必须失败。

上游固定为提交 `cd74917ffc3e8f84e4a886052c5ab32b7ac623cc`，官方 wheel SHA256
为 `79c03d0e85b26cb573c109ff9eafa96f3c8d4febfd8a0774e8bba32702dd6dde`。
候选只使用已安装的 core、compat 和本集成；验证器不读取 Jittor 主仓的私有测试文件。
框架来源沿用 `compatibility.json` 的完整提交，并校验 wheel RECORD，再记录安装文件、元数据和实际导入位置的哈希；安装后的集成源码必须与本仓一致。
`validation_commit` 标识本仓验收工具版本，`framework_installation` 单独标识框架来源，不能混淆。

## CPU 自动验收

干净 checkout、Python 3.11、编译工具链和网络准备好后：

```bash
python tools/provision_replay.py --state /path/outside/checkout/transformers-replay
```

准备器创建独立候选与原生 Torch oracle 环境，固定 Torch 2.11.0+cpu，下载并核对上游源码与 wheel，随后运行完整数值门禁。
历史 profile 显式采用适配器允许的 4.56.2；它覆盖项目依赖声明中的默认 5.9.0 选择，不改变默认安装。
每周 CPU workflow 执行这一入口，原始证据作为 CI artifact 上传；失败不会降级成 host 通过。

## 手动 CPU / CUDA

已有两套正确安装的解释器、固定上游 checkout 与 wheel 时：

```bash
python -m pip install numpy==1.26.4
python tools/run_transformers_gate.py \
  --candidate-python /path/to/candidate/python --oracle-python /path/to/oracle/python \
  --transformers-checkout /path/to/transformers --transformers-wheel /path/to/official.whl \
  --device cpu --output /path/outside/checkout/results
```

CUDA 使用 `--device cuda`，必须显式分配一个 `CUDA_VISIBLE_DEVICES` 和真实 NVCC。
会检查实际张量驻留、梯度、CUDA 指针设备、物理 GPU UUID、运行库与零 fallback。
ROCm、Ascend 尚无此 profile 的执行入口，保持未验证。`--preflight` 只做单场景导入/计算排障，不能算完整验收。
两个设备的结果可用 `tools/validation/collect_transformers_scorecards.py --help` 所列参数重新独立审核；
报告参数指向本页或另一个真实维护的文档。数值通过后再更新支持表。

## 本轮服务器复验

固定核心 `e9f936937565ecf5608eabaa86b82f91385fcd60`、验证工具 `2a0f9ac079c3419927ac4e5ff1e2642f65376c40` 的完整 CPU/CUDA 回放和独立审核均通过：每设备 10 场景、80 worker、3927 组数组，共 20 个设备场景、160 worker、7854 组数组，拒绝 0 项。32768-token Longformer 包含原前向、全部相关梯度、两组扰动及三步训练比较，保留原容差。详细摘要和外部原始证据哈希见 [历史回放记录](../support/historical-replay.json)。此结果仅适用 4.56.2 的固定配置，不能移用为默认 5.9.0 或更大模型的验收。

上述为固定小模型配置；Longformer 使用 hidden size 32、4 个注意力头、窗口 256，序列长度实际为 32768。
