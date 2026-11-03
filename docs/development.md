# 开发与维护

[中文](development.md) · [English](development.en.md)

本仓维护下游私有策略；通用数学和 Torch 语义修回 Jittor/compat。保留版本/源码校验与所有权回滚，复用官方 API。

```bash
python tools/upstream_inventory.py
python tools/support_matrix.py
python tools/run_host_tests.py
python -m build --outdir "$ARTIFACT_DIR"
python tools/check_package.py "$ARTIFACT_DIR"
```

host 执行器读取已安装的 `jittor-compat` 或显式的 `JITTOR_COMPAT_SOURCE`，不初始化原生框架。新工具包含快照篡改、运行时/设备错误、回退、缺少实际执行和无效证据的负向测试，CI 检查工具与 wheel/sdist 边界。

升级上游时从确切提交导入原件，保留许可证头和 fixtures，重建 SHA-256 lock、发现目录并使受影响支持记录失效。`python tools/upstream_inventory.py --update` 仅在逐文件字节校验后重建目录。原始报告和测速产物放仓外。

`upstream/runtime-wheel.json` 固定官方 wheel 地址、SHA-256 与包内完整文件清单；升级时与上游源码一起更新，并重跑受影响的验收记录。

`support/framework-runtime.json` 分别锁定 Jittor 核心与 jittor-compat 经源码逐字节核对的安装文件清单；执行前后拒绝新增、丢失或变更文件。

安装固定 wheel 后运行 `python tools/lock_framework.py --source-repository "$JITTOR_SOURCE" --write`；工具读取固定提交的 Git 原件，逐字节比较每个已安装运行时文件后生成锁。去掉 `--write` 可仅校验。

示例发现覆盖 main 入口、模块顶层工作负载及 shell 启动脚本，变体归入同一任务目录。模块化源码转换 fixture 与只有定义的辅助文件不列为运行任务。
