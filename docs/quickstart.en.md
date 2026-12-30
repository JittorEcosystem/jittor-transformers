# Installation and usage

This branch pins merged `2.0-refactor` Jittor core / compat commit `aee29b0da2e67b298d9d17cf8bfd56db192bf84f` (including [PR #18347](https://github.com/Jittor/jittor/pull/18347), [PR #18348](https://github.com/Jittor/jittor/pull/18348), [PR #18349](https://github.com/Jittor/jittor/pull/18349), [PR #18351](https://github.com/Jittor/jittor/pull/18351), and [PR #18371](https://github.com/Jittor/jittor/pull/18371)). Installation fetches the pinned source automatically. Historical acceptance remains tied to the source commit in each record; changing dependencies does not transfer those acceptance claims.

[中文](quickstart.md) · [English](quickstart.en.md)

Use Python 3.11 and a fresh environment. Run from this checkout in the same terminal. Defaults can be overridden with existing environment variables. Models, caches and results stay outside the repository.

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

The package installs the pinned framework source and upstream version. Plugin discovery is automatic. CPU is the initial path; CUDA additionally needs a complete matching SDK and `JT_BACKEND=cuda` before importing the runtime. Set `CUDA_HOME`, `JT_BUILD_NVCC_PATH="$CUDA_HOME/bin/nvcc"` and your allocated `CUDA_VISIBLE_DEVICES` when testing CUDA.

For Transformers 5.9.0 materialized checkpoint loading, set the explicit opt-in before importing Transformers:

```bash
export JITTOR_TRANSFORMERS_MATERIALIZED_INIT=1
export MODEL_DIR="${MODEL_DIR:-$STATE/models/Qwen3-0.6B}"
python examples/generate.py --model "$MODEL_DIR" --backend jittor --device cpu
```

The path must already contain complete weights/config/tokenizer. No model is downloaded. Materialized construction uses real CPU storage; it is not meta support. Custom loaders, quantization and hub kernels are outside this policy.

See [official tutorials](upstream-guide.en.md) for API usage and [support](support.en.md) for the current boundary. Use a completely separate native-PyTorch environment for reference runs, without candidate shim paths.

## Optional Ascend detection for Transformers 4.56.2

This profile is available in the checkout and source distribution. Use a separate environment with `transformers==4.56.2`, the Jittor Torch frontend and a Core build that implements ACL fusion attention, as in [Core PR #19082](https://github.com/Jittor/jittor/pull/19082). The default wheel remains pinned to Transformers 5.9.0. Leave that wheel and other Transformers import hooks out of this environment.

Start a fresh process from the checkout or unpacked source distribution root. Register the profile before importing Transformers.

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

The probe uses only the ACL interfaces already published by Jittor. It returns `False` for mismatched device namespaces, replaced implementations or a fusion attention placeholder. This checks device availability only. See the [support table](support.en.md) for model coverage.
