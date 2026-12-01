# 测试与验证

[中文](testing.md) · [English](testing.en.md)

## 三种检查

- host 契约：受控 fixtures、注册/源码拒绝、所有权和工具负向测试，不执行原生框架。
- 官方测试：选择原始文件，保留原 conftest、fixtures 和断言；快照范围大于默认测试选择。
- 真实工作负载：模型/指标数值、设备和性能分别实际运行。

```bash
python tools/upstream_inventory.py
python -m pip install -r requirements/upstream.txt
python tools/run_upstream_tests.py --backend jittor --device cpu \
  --suite smoke --evidence "$STATE/official-smoke.json"
```

可选套件：`smoke`, `generation`.

可在选项后传入快照内测试路径或节点 ID，替换默认选择。`--device cuda` 检查 CUDA 身份和真实设备探针，但原始测试仍可能使用 CPU 或其他设备，需逐节点确认。ROCm/昇腾执行器尚未实现。

参考侧在独立环境中使用同版本上游库、原生 Torch 依赖和 `--backend torch`。执行器拒绝 shim 混入、版本或源码不匹配，不改上游断言。执行器在仓外复制原文 tests、conftest 与 pyproject，加载官方 pytest 配置及所需 xdist/pytest-env 插件。安装包完整文件与固定官方 wheel 校验一致，执行前后均检查。选中文件需要的离线资源、可选依赖需另行准备；缺失的前置条件记录为错误或跳过。

证据记录收集节点、各阶段结果、运行时身份和父进程回退计数。全部跳过/xfail 会使执行门禁失败。审查结果并按 [support 说明](../support/README.md) 更新。

## 本地 adapter 检查

以下受控场景检查私有 adapter 与工具边界。

- `outputs`: 模型输出对象契约
- `generation-policy`: 生成与 logits 策略
- `causal-generation`: 因果模型生成
- `classification`: 序列分类
- `loading`: 权重加载
- `training`: 训练与反向传播

**代表配置验收**：每项任务在运行前选择当前硬件可执行的代表脚本、模型/checkpoint、dtype、device、容差及目标验收等级，并与相同配置的独立原生 PyTorch 参考比较。指标任务可不涉及模型/checkpoint，但须声明具体指标、输入和状态。以选定配置为验收范围。其他配置保持未验证；部分验证记录已覆盖的配置。

同一个已执行的官方测试节点可对应多个任务。验证页链接同一份当前版本执行摘要，确认已有的 L1 范围。任务原有验收目标为 L2 时，缺少当前版本的数值对照会显示「部分验证」。对于 `official:example:*` 任务，仅有单测节点与 L2 数值对拍仍只显示「部分验证」；必须通过 `tools/run_official_example.py` 在声明设备上零回退实跑未修改的官方示例脚本，并用 `tools/support_matrix.py --workflow-record` 汇入 `workflow_runs` 后，才可授予「验证」。旧版本的完整对照仍可在[历史验证页](https://github.com/JittorEcosystem/jittor-transformers/blob/58a834f1c3590f84a33beb98fe80a480e6640b2d/docs/validation.md)查阅。

### L2 数值对比

`tools/l2_parity.py` 生成上述独立对比。参考环境安装固定官方 Transformers 载荷与原生 PyTorch 构建，候选侧在 Jittor 环境执行。`weights` 在参考侧为每项任务物化一个微小代表配置；`emit --backend torch|jittor` 在两侧用同一 config 重建模型、加载逐字节相同的参数与 buffer、用同一 numpy seed 生成输入，并采集前向输出；可微任务另做固定权重 loss 的全部参数与输入梯度。`compare` 绑定 config/权重/输入摘要、上游与框架载荷哈希、device/硬件、seed、dtype、torch API 级别、精度策略及零回退区间，再应用声明的逐设备容差：CPU float32 `atol=1e-4`、`rtol=1e-3`；CUDA float32 `atol=5e-3`、`rtol=2e-2`（本仓既有 CUDA scorecard 预算）。CUDA 运行在两侧关闭 matmul 与 cuDNN 的 TF32，并使用 Jittor 自带的 jtcuda nvcc，因为 CUDA 13 的 CCCL 不再提供部分生成内核引用的 `cub::LaneId`。结构契约与 GreedyLR 学习率轨迹要求精确相等。通过的报告用 `tools/support_matrix.py --l2-record` 导入；失败用例只记为发现，绝不作为证据。

## 迁入的手动 Qwen3 探针

`tools/probes/run_qwen3_transformers.py` 保留原昇腾生成探针；`tools/probes/qwen_logits.py` 在独立 CPU 环境导出完整 logits，显式指定 `--model`、`--backend torch|jittor` 和仓外 `--output`。两者固定 Transformers **4.56.2**，与默认 5.9.0 官方测试使用独立环境。昇腾探针在导入前显式选择 ACL，并检查参数、输入、生成结果的实际驻留及零 fallback；旧 `use_acl` 别名不再用于选择后端。该探针的硬件验收待完成。

## 验收标准与状态含义

**未验证**表示所需深度的证据待完成。**失败**表示实际执行违反了声明的断言；**阻塞**表示前置条件阻止执行；**不适用**必须写明场景理由（例如纯推理声明不要求反向）。

| 深度 | 所需证据 |
|---|---|
| Host | 仅工具、fixture、元数据与打包契约，不是数值或设备验收。 |
| L1：可执行 | 在声明设备上真实调用官方 API，完成且无错误。 |
| L2：数值一致 | 独立原生 PyTorch 参考使用相同上游版本、checkpoint、全部参数与 buffers、输入、seed、dtype 和设备。按场景比较前向输出/logits/loss；指标库比较输出与累积状态。可微或训练声明还必须比较全部相关输入梯度与参数梯度，包括 None/零/NaN/Inf 语义一致。逐 dtype 声明 atol/rtol，不要求逐位相等；纯推理的反向可注明理由后标为不适用。 |
| L3：可训练 | 在 L2 基础上采用[分层训练验收](training-quality.md)：同状态完整计算、独立优化器与独立持续训练质量共同设门槛，自由参数与优化器状态轨迹用于归因并保留原始差异。声明保存/恢复能力时，另验证 save/reload 后继续训练，保留原有恢复断言。单次前向反向或仅 loss 下降不足。 |
| L4：性能验收 | 满足所需正确性深度，再用真实规模任务、同步预热测量、峰值内存、独立基线和预先声明的阈值验收；只有计时结果不足。 |

**各适用等级都要求真实设备 placement 与零 fallback。**CPU 对比原生 CPU；CUDA、ROCm、Ascend 分别绑定具体实测硬件。记录每个测试节点及子进程的真实设备。

`bounded_pass` 表示记录中的节点通过其官方断言。

当前 CPU 配方覆盖 ModelOutput 构造、索引、字典行为及 PyTree 注册/序列化共九个节点。导出序列化节点保留官方 `@unittest.skip("CPU OOM")`；模型推理与训练另选测试。

## Trainer 训练与新进程恢复

完整 Trainer 验收由本仓的 `tools/run_trainer.py` 维护，`lifecycle` 执行训练、评估、回调与 Safetensors 保存重载，`resume` 执行初始化、连续训练、分段训练及新进程恢复。默认使用完整 BERT 小配置；`--peft` 是独立的可选扩展。两端使用相同初始权重并分别比较梯度、参数、优化器、scheduler 和样本顺序。执行器在运行前后检查安装包、框架源码锁和零 fallback，并将身份写入 `report.json`。

```bash
python tools/run_trainer.py lifecycle run --runtime torch --device cpu --output-dir "$STATE/reference" --weights-out "$STATE/initial.npz" --base-weights-out "$STATE/base.npz"
python tools/run_trainer.py lifecycle run --runtime jittor --device cpu --output-dir "$STATE/candidate" --weights "$STATE/initial.npz" --base-weights "$STATE/base.npz"
python tools/run_trainer.py lifecycle compare --left "$STATE/reference/result.npz" --right "$STATE/candidate/result.npz"
python tools/run_trainer.py resume run --help
```

CUDA 使用同一分配内的独立解释器，将 `--device` 改为 `cuda`。历史 4.56.2 完整回放与默认 5.9.0 场景保持各自独立的依赖环境。框架 wheel 可由固定 Git 提交在仓外构建；回放同时核验 wheel 收据、实际字节及 Git 派生的运行时锁，文件名或路径不能单独证明源码身份。

同后端的新进程恢复比较中，样本顺序、整数/布尔/RNG 状态、scheduler 状态与 optimizer step 计数要求精确一致。CPU 浮点轨迹要求精确一致；CUDA float32 的参数、梯度和优化器浮点轨迹使用 `atol=1e-7, rtol=1e-6`，以覆盖并行归约的舍入差异。比较命令默认仍为零容差，CUDA 预算必须显式传入；原始零容差诊断保留。

可选 `--stateful-dataloader` 使用本仓 `jittor_transformers.trainer_stateful` 的显式 Trainer 子类，保留原 4.56.2 / Accelerate 1.10.1 版本限制、单进程和首个 epoch 内的检查点约束。默认 5.9.0 轨迹不启用此项；此迁移提供受控契约回归，其真实 torchdata 端到端轨迹尚未重新验收。

归档版本 `e9f9369` 的 CUDA 训练协议与新进程恢复验收使用 `CUDA_LAUNCH_BLOCKING=1` 的同步配置；异步配置下超出预算的原始记录单独保留，不据此授予异步恢复通过状态。

归档版本 `e9f9369` 的 Transformers 5.9.0 CUDA 官方节点验收同样使用 `CUDA_LAUNCH_BLOCKING=1`；原始上游断言不变，并在相同同步配置下另跑原生参考。候选异步整组复验两次均仅 DETR 确定性节点失败（单项隔离复验通过），原因尚未定位；该异步组合不授予通过状态。完整命令、环境及原始报告 SHA 记录在外部 invocation 收据和本仓验证配置摘要中。

## Host CI 的公共依赖

push/PR 的 host 作业通过 `requirements/host-frontend.txt` 安装公共 frontend，并校验归档哈希；随后用 `tools/check_host_frontend.py` 检查 `support/host-frontend.json`。该公开版本的注册、事务辅助代码与数值验收所用核心版本的六个记录文件逐字节一致。Host 测试在受控 fixture 中加载这些辅助代码，不导入原生运行时。运行时依赖与 CPU/CUDA 证据仍绑定 `compatibility.json`；host 配置不授予设备验收。当前运行时固定到公开的 `2.0-refactor` 提交；历史证据不因依赖更新而重新授予设备验收。

[旧框架证据归档](../support/prior-framework-evidence.json)保留上游 main 新增的昇腾记录、原始核心版本与原始结果文件哈希；这些记录需要在当前 pin 上重新执行后，才能授予当前设备验收。
