# Jittor Transformers

[English](README.en.md) · [使用文档](docs/index.md)

为固定版本的 **Transformers** 提供 **Jittor + jittor-compat** 集成。安装并启用 Jittor 前端后，在已注明的支持范围内继续使用官方 `AutoTokenizer / AutoModel` API。

## 版本与状态

| 组件 | 配套版本 |
|---|---|
| Transformers | 5.9.0 |
| Jittor core | 2.0.2 / `aee29b0da2e6`（已合并至 `2.0-refactor`，含 [#18347](https://github.com/Jittor/jittor/pull/18347)、[#18348](https://github.com/Jittor/jittor/pull/18348)、[#18349](https://github.com/Jittor/jittor/pull/18349)、[#18351](https://github.com/Jittor/jittor/pull/18351)、[#18371](https://github.com/Jittor/jittor/pull/18371)） |
| jittor-compat | 2.0.2 / `aee29b0da2e6`（已合并至 `2.0-refactor`，含 [#18347](https://github.com/Jittor/jittor/pull/18347)、[#18348](https://github.com/Jittor/jittor/pull/18348)、[#18349](https://github.com/Jittor/jittor/pull/18349)、[#18351](https://github.com/Jittor/jittor/pull/18351)、[#18371](https://github.com/Jittor/jittor/pull/18371)） |
| 本 adapter | 2.0.0.dev1 （开发版） |

当前验收以[支持表](docs/support.md)和[验证记录](docs/validation.md)中绑定当前源码的记录为准。本仓维护私有自定义算子注册及 Trainer 训练、保存和新进程恢复流程。[历史记录](https://github.com/JittorEcosystem/jittor-transformers/blob/58a834f1c3590f84a33beb98fe80a480e6640b2d/support/results.json) 保留原框架与硬件身份，当前提交仅授予已经重新执行的范围。

## 开始使用

1. 按[安装与使用](docs/quickstart.md)安装配套依赖并启用 Jittor 前端。
2. 参考[固定版本的官方教程](docs/upstream-guide.md)与本仓最小示例，保持官方 API。
3. 确认功能边界后，按[测速指南](docs/benchmarks.md)测量常用任务。

## 文档

| 我要做什么 | 入口 |
|---|---|
| 安装并尝试运行 | [安装与使用](docs/quickstart.md) |
| 查询某功能、某芯片是否支持 | [功能与芯片支持](docs/support.md) |
| 查看选定配置与执行证据 | [验证记录](docs/validation.md) |
| 运行测试、查看当前验收 | [测试与验证](docs/testing.md) |
| 比较延迟与吞吐 | [测速](docs/benchmarks.md) |
| 升级适配或创建其他库的 adapter | [开发与维护](docs/development.md) |

## 仓库结构

```text
jittor_transformers/  Transformers 专属适配代码
upstream/             固定版本的官方测试、文档与来源校验
tests/                adapter 自身测试
examples/             最小官方 API 示例
support/              支持声明、当前测试证据及场景模板
tools/                测试、测速和维护工具
docs/                 面向使用者与维护者的文档
```

每个下游项目独立维护一个仓库；通用计算能力修回 Jittor，Torch 公共语义修回 compat。本仓维护集成代码和该库专属测试。

[许可证](LICENSE.txt) · [官方 Transformers](https://github.com/huggingface/transformers)

### 实验性 CUDA 归一化

在 Jittor 的 torch 兼容环境中，可用 `with jittor_transformers_cuda.frozen_norms(model) as calls:` 包围单进程、独占模型的训练或推理。仅识别与内置模板运算顺序相同的三种 RMSNorm 公式，允许不同类名和局部变量名。输入和权重必须为冻结的 CUDA FP32 张量，末维最多 16384。其他情况沿用原始实现。calls 记录各公式的调用和回退。该接口不保证整步提速。

可显式使用 `with jittor_transformers_cuda.frozen_blocks(model) as stats:`。仅适用于独占模型、参数和缓冲区都已注册、前向逻辑不依赖梯度模式的 Transformer 块。每次调用检查输入、参数、缓冲区和钩子。遇到可训练项或未知输入结构时保留原路径。不要用于闭包捕获外部可训练张量的模块。

默认仅启用权重偏移公式。另两种公式需显式传入 formulas，已有融合路径可能更快。不会覆盖已有包装。

`linear_projections(model, expansions=True, readout=True)` 是可选的上下文管理器。两个开关独立控制扩展层（输出宽于输入，排除已声明的输出头，不限制兄弟模块结构）和输出投影，仅支持无偏置、权重冻结的 CUDA FP32 线性层。扩展层还要求输入无梯度，输出投影仅支持一阶反向。匹配层结构不保证提速。

普通缩放和 power 公式可显式使用 `frozen_norms(model, formulas=("scaled","power"), train_scale=True)` 允许训练缩放权重。先归一化，再由自动求导系统计算权重乘法。输入需要梯度时仍走原实现。

在单一调用方的推理作用域中可使用 `with jittor_transformers_cuda.grouped_decode(model) as stats:`。仅匹配普通分组注意力公式，单词元、无梯度、FP32 CUDA、无概率丢弃、无分数截断，支持可广播的加法掩码。作用域临时包装模型所在模块的 eager_attention_forward，仅对该模型内的对象生效。退出时恢复。未识别公式保留原实现。

`short_attention(model)` 是独立的短序列自注意力上下文，支持冻结 FP32 CUDA 输入、相同查询与键长度（1 至 64）、头维度不超过 512 且能被 4 整除、无丢弃、无分数截断。无法匹配时走原实现。不要和分组解码作用域叠用。 概率与值的乘法保留独立注意力头，直接按组读取共享值并写入目标布局，避免复制。累加顺序可能影响 FP32 末位，仍需逐任务验证。

冻结层每次调用都会递归检查内置字典和标准库 UserDict 中的值。未知子类、额外状态、循环引用或可训练值均回退。

可在单一调用方的上下文中用 `with jittor_transformers_cuda.fractional_grids(model) as calls` 为匹配分数坐标分桶公式的 CUDA FP32 视觉嵌入修正边界。按整数索引生成等距边界，保留补齐掩码和嵌入层梯度。其他公式保持原样，记录 grid 和 fallback 次数。该入口用于数值兼容，未承诺提速。

对已确认逐行独立、无随机性及状态更新、仅返回 last_hidden_state 的冻结视觉编码器，可显式使用 `with jittor_transformers_cuda.paired_vision(encoder) as stats`。只在 FP32 图像和补齐掩码的前后两半逐项相等时省去后一半计算。输出仍按原顺序交给可训练投影层。不得用于依赖梯度模式、外部可训练状态或跨样本运算的编码器。仅在单次调用内复用，需独占该实例。

启用 frozen_norms 的 power 选项时，经过源码校验的归一化适配器可按原始公式参与匹配。未知包装器和变更的辅助函数仍走原路径。

当幂函数归一化明确禁用缩放且输入冻结时，CUDA 内核无需额外的全一权重张量。

启用 readout 时，若同一批次中各样本的行连续但样本间有间隔，输出层按样本做共享权重的批量投影。batch_view 记录命中数。连续输入沿用展平路径。该选择用于控制舍入差异，可能增加单层耗时。

frozen_gates(model) 可选合并冻结前馈层的 SiLU 或 tanh GELU 与逐元素门控乘法。只用于静态、无全局钩子、无自动混合精度的 CUDA FP32 模块。要求标准的 gate_proj、up_proj、down_proj 和 act_fn 公式。输入或权重需要梯度时保留原路径。

显式启用 linear_projections 的 readout 后，冻结无偏置 CUDA FP32 输出层将批次和序列合并为行，按一个共享权重做批量矩阵乘法。样本间有间隔的行视图仍走原分组路径。连续行的输入梯度由批量矩阵乘法直接反传，避免在自定义反向边界保留额外的词表张量。packed_autograd 记录有输入梯度的连续行调用。实际数值与耗时须按设备与布局验证。

冻结扩展投影在单次作用域中按权重版本、形状和设备复用权重视图。不缓存输入或结果。必须通过可追踪版本的操作更新权重，禁止绕过版本记录修改底层存储。

对已匹配的冻结门控层，frozen_gates(model, packed=True) 让两个同形投影共享一个连续的输入视图，再融合激活与逐元素乘法。packed_pairs 记录投影对数。仅限权重冻结、无偏置、结构不变的 CUDA FP32 模块，禁用自动混合精度与全局钩子。不要同时安装其他投影改写。

packed=True 的权重视图仅在当前上下文中使用。权重对象替换或任一逻辑写入版本变化后，调用原始前向，重新进入上下文时再创建视图。

对以 FP32 图块和 int64 二维坐标为输入、按图像顺序沿第零维拼接有效词元的编码器，可使用 `paired_vision(encoder, packed_positions=True)`。仍须满足上述冻结和独立性约束。像素与坐标均须前后两半相等，含补齐位置。输出必须只有二维 last_hidden_state。不会跨批缓存。

只有编码器保证尾部 (-1,-1) 补齐不影响有效输出、按 config.pooling_kernel_size 做正方形池化时，才可在 packed_positions 模式显式启用 trim_padding=True。逐行检查坐标顺序与完整池化块，仅删除所有样本共同的尾部补齐。检查不通过则保留原长度。坐标校验包含一次主机读取。

冻结权重的归一化调用每次检查当前输入、权重和形状，检查通过后直接启动内核，不跨调用缓存张量。

显式选用 `frozen_norms(model, formulas=("gated",))` 时，仅对公式匹配且输入、门控和权重均冻结的 CUDA FP32 门控 RMSNorm 关闭梯度记录。仍调用原始实现，保留运算顺序。其他情况回退，计数见 gated 与 fallback。

### 可选的函数式 L2 归一化布局

在 Jittor 的 torch 环境中，用 `with jittor_transformers_cuda.functional_l2_norms(modeling_module) as counts:` 包围单一所有者的计算。参数是定义辅助函数的 Python 模块。作用域会临时替换该模块内与模板严格匹配的函数绑定，同线程、同一异步任务中通过这些绑定发起的调用都会受影响。请勿并发修改模块或嵌套开启。退出后恢复绑定，已有的直接引用仍使用原函数。

处理的公式为 `x * rsqrt(sum(x * x, dim=-1, keepdim=True) + eps)`。仅为冻结、未开启自动混合精度、末轴步长大于 1 的非连续 CUDA FP32 张量在平方后整理布局，末轴宽度限 2 到 128，至少二维且元素总数不超过 2147483647。该范围对应目标后端的短轴归约能力。其他调用保留原实现。`installed`、`packed`、`fallback` 分别记录绑定数、选中次数和回退次数。该操作可能产生额外拷贝，不保证逐位一致或加速。
