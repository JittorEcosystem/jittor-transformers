# 安装与使用

本分支固定到已合并至 `2.0-refactor` 的 Jittor core / compat 提交 `aee29b0da2e67b298d9d17cf8bfd56db192bf84f`（含 [PR #18347](https://github.com/Jittor/jittor/pull/18347)、[PR #18348](https://github.com/Jittor/jittor/pull/18348)、[PR #18349](https://github.com/Jittor/jittor/pull/18349)、[PR #18351](https://github.com/Jittor/jittor/pull/18351) 与 [PR #18371](https://github.com/Jittor/jittor/pull/18371)）；安装会自动取得固定源码。历史验收仍以各记录中的源码提交为准；切换依赖不会自动继承旧提交的验收结论。

[中文](quickstart.md) · [English](quickstart.en.md)

使用 Python 3.11 和独立环境，在本仓目录、同一个终端执行。已有环境变量可以覆盖默认值；模型、缓存与结果均放仓外。

```bash
export STATE="${STATE:-${XDG_STATE_HOME:-$HOME/.local/state}/jittor-transformers}"
VENV_DIR="${VENV_DIR:-$STATE/venv}"
export JITTOR_HOME="$STATE/jittor"
export TMPDIR="$STATE/tmp"
mkdir -p "$JITTOR_HOME" "$TMPDIR"
python3.11 -m venv "$VENV_DIR"
"$VENV_DIR/bin/python" -m pip install .
export PATH="$VENV_DIR/bin:$PATH"
python -m pip check
python -m jittor.compat.shim.deploy --target "$STATE/shim"
export PYTHONPATH="$STATE/shim${PYTHONPATH:+:$PYTHONPATH}"
export JITTOR_TORCH_SHIM=1 JITTOR_TORCH_KEEP_HOME=1
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
export JT_BACKEND=cpu
```

安装自动取得固定的框架源码和上游版本，插件自动发现。默认先使用 CPU；CUDA 需要完整配套 SDK，并在导入前设置 `JT_BACKEND=cuda`、`CUDA_HOME`、`JT_BUILD_NVCC_PATH="$CUDA_HOME/bin/nvcc"` 及分配给你的 `CUDA_VISIBLE_DEVICES`。

Transformers 5.9.0 的 materialized 权重加载策略需要在导入前显式开启：

```bash
export JITTOR_TRANSFORMERS_MATERIALIZED_INIT=1
export MODEL_DIR="${MODEL_DIR:-$STATE/models/Qwen3-0.6B}"
python examples/generate.py --model "$MODEL_DIR" --backend jittor --device cpu
```

该路径必须已有完整权重、配置与 tokenizer，不自动下载模型。materialized 构造使用真实 CPU 存储，不是 meta 支持；自定义加载器、量化和 hub kernels 不在此策略内。

API 用法见[官方教程](upstream-guide.md)，当前边界见[支持表](support.md)。原生 PyTorch 参考侧必须使用另一套环境，不继承候选的 shim 路径。
