# 安装与使用

当前工作分支固定到本地集成提交。请先使用文末的本地 wheel 交付步骤；随附源码归档、Git 增量 bundle 和清单保留完整源码身份。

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

## 本地 wheel 交付

尚未发布的框架集成提交可以通过源码与 wheel 交付。使用此类交付时，应先准备固定上游依赖的独立环境，再运行交付目录的 `install.py` 安装随附 core/compat 与集成 wheel，并加载其 `activate.sh`。安装器校验产物哈希，避免解析尚未发布的 GitHub 源码 URL。源码身份以本仓兼容性配置中的完整提交及 Git 派生的运行时锁为准。
