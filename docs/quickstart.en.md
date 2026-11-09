# Installation and usage

This branch pins published Jittor core / compat commit `3983a2b4c19c5b2b50ffc1ab8723ad25e6b8a5df` from [core PR #18126](https://github.com/Jittor/jittor/pull/18126). That PR targets the latest `2.0-refactor` and is pending merge. Installation fetches the pinned source automatically. Historical acceptance remains tied to the source commit in each record; changing dependencies does not transfer those acceptance claims.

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
