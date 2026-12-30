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

## 可选的 Transformers 4.56.2 昇腾探测

此配置只随源码和源码发行包提供。请在单独的环境中准备 `transformers==4.56.2`，启用 Jittor 的 Torch 前端，并使用已实现 ACL 融合注意力的 Core 版本，参见 [Core PR #19082](https://github.com/Jittor/jittor/pull/19082)。默认 wheel 仍固定使用 Transformers 5.9.0。在此环境中请勿安装默认 wheel 或同时注册其他 Transformers 导入适配器。

从仓库根目录或解压后的源码发行包根目录启动新进程，在首次导入 Transformers 前显式注册。

~~~bash
JT_BACKEND=acl JITTOR_TORCH_SHIM=1 JT_BACKEND_FALLBACK=error python - <<'PY'
import jittor as jt
import torch
from jittor.compat import module_patcher
from tools import transformers_456_acl

transformers_456_acl.register(module_patcher.register_module_patch)
module_patcher.install_module_patches(load_entry_points=False)
from transformers.utils import is_torch_npu_available
print(is_torch_npu_available(check_device=True))
PY
~~~

探测只读取 Jittor 已发布的 ACL 接口。设备命名空间不一致、实现被替换或融合注意力仍为占位接口时返回 `False`。本检查仅确认设备可用性，模型验证范围仍见[支持表](support.md)。
