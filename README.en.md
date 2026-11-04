# Jittor Transformers

[中文](README.md) · [Documentation](docs/index.en.md)

Integrate a pinned **Transformers** release with **Jittor + jittor-compat**. After installing and activating the Jittor frontend, retain the official `AutoTokenizer / AutoModel` APIs within the documented support scope.

## Versions and status

| Component | Compatible version |
|---|---|
| Transformers | 5.9.0 |
| Jittor core | 2.0.2 / `3b47a65` (uyzhang/jittor integration branch) |
| jittor-compat | 2.0.2 / `3b47a65` (uyzhang/jittor integration branch) |
| Adapter | 2.0.0.dev1 (development release) |

**132 host contract/tool tests pass**; official CPU node evidence covers 9 ModelOutput/PyTree unit-test nodes and representative official tests for 18 example tasks (listed nodes only), plus L1 workflow runs for the quantization, continuous-batching and emulated-XLA examples (the XLA row is an APPROXIMATE Jittor torch_xla emulation, not TPU/XLA; real torch_xla is not used because its wheel requires libtorch). CUDA (RTX 4090) covers the unit tests, 18 example tasks, the emulated-XLA workflow, the official distributed-training example as a two-rank NCCL point-to-point workflow, and the official context_parallel example as one- and two-rank workflows (CP is an APPROXIMATE sequence-sharding + K/V all-gather implementation, not ring attention; the two-rank run completes forward, backward and `optimizer.step`, with `[1,64,151936]` logits on both ranks; torch.fx, NCCL send/recv and CP come from the integration fork). The [feature and hardware support matrix](docs/support.en.md) combines one unit-test summary with executable examples.

## Getting started

1. Follow [installation and usage](docs/quickstart.en.md) to install pinned dependencies and activate the Jittor frontend. Framework dependencies install automatically; no manual patches are required.
2. Use the [pinned official tutorials](docs/upstream-guide.en.md) and the local example, retaining the official APIs.
3. After checking the support scope, measure common tasks with the [benchmark guide](docs/benchmarks.en.md).

## Documentation

| Task | Guide |
|---|---|
| Install and try the integration | [Installation and usage](docs/quickstart.en.md) |
| Check a feature or chip | [Feature and hardware support](docs/support.en.md) |
| Inspect selected configurations and execution evidence | [Validation records](docs/validation.en.md) |
| Run tests and inspect current acceptance | [Testing](docs/testing.en.md) |
| Compare latency and throughput | [Benchmarks](docs/benchmarks.en.md) |
| Maintain this integration or start another | [Development](docs/development.en.md) |

## Repository layout

```text
jittor_transformers/  Transformers-specific integration
upstream/             Pinned official tests, documentation and source checks
tests/                Integration-owned tests
examples/             Minimal official API examples
support/              Support claims, current evidence and scenario template
tools/                Test, benchmark and maintenance tools
docs/                 User and maintainer documentation
```

Maintain one repository per downstream project. General computation belongs in Jittor; public Torch semantics belong in compat. Integration code and library-specific tests are maintained in this repository.

[License](LICENSE.txt) · [Official Transformers](https://github.com/huggingface/transformers)
