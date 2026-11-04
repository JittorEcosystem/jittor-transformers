# Jittor Transformers

[English](README.en.md) · [使用文档](docs/index.md)

为固定版本的 **Transformers** 提供 **Jittor + jittor-compat** 集成。安装并启用 Jittor 前端后，在已注明的支持范围内继续使用官方 `AutoTokenizer / AutoModel` API。

## 版本与状态

| 组件 | 配套版本 |
|---|---|
| Transformers | 5.9.0 |
| Jittor core | 2.0.2 / `3b47a65`（uyzhang/jittor 集成分支） |
| jittor-compat | 2.0.2 / `3b47a65`（uyzhang/jittor 集成分支） |
| 本 adapter | 2.0.0.dev1 （开发版） |

已通过 **132 项 host 契约与工具测试**；官方 CPU 节点证据覆盖 **9 项 ModelOutput/PyTree 单测**与 **18 项示例任务**的代表性官方测试（仅限所列节点），另有量化、连续批处理与模拟 XLA 示例的 L1 workflow 证据（XLA 行为 **APPROXIMATE** 的 Jittor torch_xla 模拟，并非 TPU/XLA；官方 torch_xla wheel 依赖 libtorch，未使用）；CUDA（RTX 4090）覆盖相同的单测、18 项示例任务、模拟 XLA workflow、官方分布式训练示例的双 rank NCCL 点对点 workflow，以及官方 context_parallel 示例的单 rank 与双 rank workflow（CP 为 **APPROXIMATE** 的序列分片 + K/V all-gather 实现，并非 ring attention；双 rank 运行完成前向、反向与 `optimizer.step`，两个 rank 的 logits 均为 `[1,64,151936]`；torch.fx、NCCL send/recv 与 CP 来自集成 fork）。[功能与芯片支持](docs/support.md) 将单测汇总为一行，与可执行示例并列。

## 开始使用

1. 按[安装与使用](docs/quickstart.md)安装配套依赖并启用 Jittor 前端。框架依赖自动安装，无需手动补丁。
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
