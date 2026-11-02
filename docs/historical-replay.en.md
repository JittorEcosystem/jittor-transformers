# Complete pinned-version numerical replay

This entry point was migrated from Jittor and preserves the original **Transformers 4.56.2** scenarios and tolerances.
It is separate from the default 5.9.0 official-test entry point. Migration and host contracts do not establish fresh numerical or hardware acceptance.

## Scope and acceptance

Ten scenarios cover BERT, CLIP, GPT-2, Llama, 2048-token RoPE, Mixtral MoE, T5, ViT, Whisper and 32768-token Longformer.
Each device runs 80 independent workers: ten cases, two runtimes and four phases (base, two input perturbations, three-step SGD).
The formal gate compares **3927 array pairs**, including forward outputs, every requested parameter/input gradient and training trajectories.
Missing arrays, nonfinite values, ineffective perturbations, unchanged training parameters or tolerance violations fail the gate.

The upstream commit is `cd74917ffc3e8f84e4a886052c5ab32b7ac623cc`; the official wheel SHA256 is
`79c03d0e85b26cb573c109ff9eafa96f3c8d4febfd8a0774e8bba32702dd6dde`.
The candidate uses installed core, compat and integration packages. No Jittor checkout test helper is required.
The framework source is the full commit in `compatibility.json`; wheel RECORD integrity is checked before hashing installed payload, metadata and actual import ownership. Installed integration sources must match this checkout.
`validation_commit` identifies this repository's tools; `framework_installation` identifies the framework independently.

## Automated CPU acceptance

From a clean checkout with Python 3.11, a compiler toolchain and network access:

```bash
python tools/provision_replay.py --state /path/outside/checkout/transformers-replay
```

The provisioner creates separate candidate and genuine PyTorch environments, pins Torch 2.11.0+cpu, verifies upstream source/wheel identity and executes the complete numerical gate.
This historical profile explicitly selects admitted Transformers 4.56.2 over the project's default 5.9.0 dependency choice; default installation is unchanged.
A weekly CPU workflow runs this entry point and uploads raw evidence as CI artifacts. Numerical failures never become host-only successes.

## Manual CPU / CUDA

With two correctly installed interpreters and the pinned upstream checkout/wheel:

```bash
python -m pip install numpy==1.26.4
python tools/run_transformers_gate.py \
  --candidate-python /path/to/candidate/python --oracle-python /path/to/oracle/python \
  --transformers-checkout /path/to/transformers --transformers-wheel /path/to/official.whl \
  --device cpu --output /path/outside/checkout/results
```

CUDA uses `--device cuda`, one explicitly allocated `CUDA_VISIBLE_DEVICES` and a real NVCC toolchain.
The gate checks tensor/gradient residency, CUDA pointer devices, physical GPU UUID, loaded runtimes and zero fallback.
ROCm and Ascend have no execution entry for this profile and remain unverified. `--preflight` is a single-case diagnostic, never complete acceptance.
Use `tools/validation/collect_transformers_scorecards.py --help` to independently re-audit the CPU and CUDA outputs;
the report argument must point to this page or another maintained document. Update support claims only after numerical execution passes.
