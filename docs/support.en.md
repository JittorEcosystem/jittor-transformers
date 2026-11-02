# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Version admission is a guard, not a full-library guarantee. The following host contracts are maintained; numerical/device acceptance is unverified for this standalone distribution.

| Scenario | Admitted versions | Host contracts | CPU numerics | CUDA | ROCm | Ascend |
|---|---|---|---|---|---|---|
| Import/backend probes | 4.56.2, 5.5.3, 5.9.0, 5.13.0 | Tested | Unverified | Unverified | Unverified | Unverified |
| Materialized CPU construction policy (opt-in) | 5.9.0 | Tested | Unverified | Unverified | Unverified | Unverified |
| Qwen3.5 recurrent fallback/source guards | 5.9.0 | Tested | Unverified | Unverified | Unverified | Unverified |

The Qwen3.5 chunk callable remains upstream; only the recurrent fallback is replaced. Loading contracts use controlled HF excerpts and fake leaves, not model execution.

For each new claim, complete `support/case.template.json` with exact upstream commit, test nodes, model/precision, device hardware and raw result references. Never copy support across chips.
