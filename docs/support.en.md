# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Hardware acceptance requires real execution. Host fixture contracts and discovered features do not grant numerical support.

Current official candidate runs: 0

| Scenario | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| Model output contracts | Unverified | Unverified | Unverified | Unverified |
| Generation/logits policy | Unverified | Unverified | Unverified | Unverified |
| Causal model generation | Unverified | Unverified | Unverified | Unverified |
| Sequence classification | Unverified | Unverified | Unverified | Unverified |
| Checkpoint loading | Unverified | Unverified | Unverified | Unverified |
| Training/backward | Unverified | Unverified | Unverified | Unverified |

## Host contracts

64 passed; 0 skipped. Controlled fixtures, package/import boundaries and tool negative tests only.

## Discovering feature breadth

Pinned upstream discovery: documentation=1261, static_registry=1589, test_module=954

The [catalog](../upstream/catalog.json) is generated from original test paths, documentation and available static registry declarations. Entries overlap; they are neither collected pytest cases nor a support percentage. See [official tests](testing.en.md) for runnable selections.

CPU/CUDA execution tools are available; ROCm/Ascend execution is not implemented and remains unverified. Even CPU/CUDA availability is not evidence until a real run is recorded.

Maintain scope/results under [support](../support/README.en.md), then regenerate this page. Benchmarks are separate from correctness claims.
