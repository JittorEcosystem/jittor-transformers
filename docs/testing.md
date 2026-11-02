# 测试与验证

[中文](testing.md) · [English](testing.en.md)

## 三种检查

- host 契约：受控 fixtures、注册/源码拒绝、所有权和工具负向测试，不执行原生框架。
- 官方测试：选择原始文件，保留原 conftest、fixtures 和断言；快照范围大于默认测试选择。
- 真实工作负载：模型/指标数值、设备和性能分别实际运行；导入成功不能代替验收。

```bash
python tools/upstream_inventory.py
python -m pip install -r requirements/upstream.txt
python tools/run_upstream_tests.py --backend jittor --device cpu \
  --suite smoke --evidence "$STATE/official-smoke.json"
```

可选套件：`smoke`, `generation`.

可在选项后传入快照内测试路径或节点 ID，替换默认选择。`--device cuda` 检查 CUDA 身份和真实设备探针，但原始测试仍可能使用 CPU 或其他设备，需逐节点确认。探针通过不代表整套测试都在指定设备执行。ROCm/昇腾执行器尚未实现。

参考侧在独立环境中使用同版本上游库、原生 Torch 依赖和 `--backend torch`。执行器拒绝 shim 混入、版本或源码不匹配，不改上游断言。为了显式文件选择，清除官方可选 pytest addopts（doctest/插件选项），保留 conftest 和 fixtures。选中文件需要的离线资源、可选依赖需另行准备；缺前置仍显示错误/跳过，不能算支持。

证据记录收集节点、各阶段结果、运行时身份和父进程回退计数。全部跳过/xfail 会使执行门禁失败。退出码成功不会自动更新支持，需审查结果并按 [support 说明](../support/README.md) 更新。

## 本地 adapter 检查

以下受控场景只检查私有 adapter 与工具边界，不授予官方设备支持。

- `outputs`: 模型输出对象契约
- `generation-policy`: 生成与 logits 策略
- `causal-generation`: 因果模型生成
- `classification`: 序列分类
- `loading`: 权重加载
- `training`: 训练与反向传播

**代表配置验收**：每项任务在运行前选择当前硬件可执行的代表脚本、模型/checkpoint、dtype、device、容差及目标验收等级，并与相同配置的独立原生 PyTorch 参考比较。指标任务可不涉及模型/checkpoint，但须声明具体指标、输入和状态。无需跑通整个目录的所有脚本或模型；未选择或缺少硬件的配置保持未验证，不记为失败，也不阻塞已选代表配置的验收。通过结论仅覆盖记录的配置，不外推其他模型。“部分”表示任务覆盖范围有限，不表示代表配置验收失败。

## 迁入的手动 Qwen3 探针

`tools/probes/run_qwen3_transformers.py` 保留原昇腾生成探针；`tools/probes/qwen_logits.py` 在独立 CPU 环境导出完整 logits，显式指定 `--model`、`--backend torch|jittor` 和仓外 `--output`。两者固定 Transformers **4.56.2**，与默认 5.9.0 官方测试使用独立环境。昇腾探针在导入前显式选择 ACL，并检查参数、输入、生成结果的实际驻留及零 fallback；旧 `use_acl` 别名不再用于选择后端。该探针的硬件验收待完成。

## 验收标准与状态含义

**未验证**表示没有匹配证据，或证据尚未达到所需深度，不等于不支持。**失败**表示实际执行违反了声明的断言；**阻塞**表示前置条件阻止执行；**不适用**必须写明场景理由（例如纯推理声明不要求反向）。

| 深度 | 所需证据 |
|---|---|
| Host | 仅工具、fixture、元数据与打包契约，不是数值或设备验收。 |
| L1：可执行 | 在声明设备上真实调用官方 API，完成且无错误。仅导入或收集测试不足；能运行不代表数值一致。 |
| L2：数值一致 | 独立原生 PyTorch 参考使用相同上游版本、checkpoint、全部参数与 buffers、输入、seed、dtype 和设备。按场景比较前向输出/logits/loss；指标库比较输出与累积状态。可微或训练声明还必须比较全部相关输入梯度与参数梯度，包括 None/零/NaN/Inf 语义一致。逐 dtype 声明 atol/rtol，不要求逐位相等；纯推理的反向可注明理由后标为不适用。 |
| L3：可训练 | 在 L2 基础上比较多步 loss、参数与优化器状态轨迹；声明保存/恢复能力时，还需验证 save/reload 后继续训练。单次前向反向或仅 loss 下降不足。 |
| L4：性能验收 | 满足所需正确性深度，再用真实规模任务、同步预热测量、峰值内存、独立基线和预先声明的阈值验收；只有计时结果不足。 |

**真实设备 placement 与零 fallback 是各适用等级的共同要求**，不是最后才补的标签。CPU 对比原生 CPU；CUDA、ROCm、Ascend 分别绑定具体实测硬件。父进程探针不能证明每个测试节点或子进程的设备；host 检查不能获得设备等级。

`bounded_pass` 表示记录中的节点通过其官方断言。
