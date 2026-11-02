# 安装与使用

[中文](quickstart.md) · [English](quickstart.en.md)

使用独立 Python 3.11 环境，在本仓目录执行：

```bash
python3.11 -m venv "$VENV_DIR"
"$VENV_DIR/bin/python" -m pip install .
export PATH="$VENV_DIR/bin:$PATH"
python -m pip check
python -m jittor.compat.shim.deploy --target "$STATE/shim"
export PYTHONPATH="$STATE/shim${PYTHONPATH:+:$PYTHONPATH}"
export JITTOR_TORCH_SHIM=1 JITTOR_TORCH_KEEP_HOME=1
export JITTOR_HOME="$STATE/jittor"
```

执行前将 `VENV_DIR`、`STATE` 设为仓外目录。安装会取得固定版本的框架与下游依赖。设备通过框架配置选择；此配置步骤本身不授予硬件支持。

启用前端后照常使用官方库，已安装的插件会被自动发现。

如需启用源码锁定的 5.9.0 materialized-loading 策略，在前端注册前设置 `JITTOR_TRANSFORMERS_MATERIALIZED_INIT=1`。构造过程使用真实 CPU 存储，不是 meta 设备支持；量化、DeepSpeed、hub kernels、远程/自定义加载器与被修改的构造策略会被拒绝或不在支持范围。
