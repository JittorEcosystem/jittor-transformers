# Jittor Transformers

[中文](README.md) · [Documentation](docs/index.en.md)

Integrate a pinned **Transformers** release with **Jittor + jittor-compat**. After installing and activating the Jittor frontend, retain the official `AutoTokenizer / AutoModel` APIs within the documented support scope.

## Versions and status

| Component | Compatible version |
|---|---|
| Transformers | 5.9.0 |
| Jittor core | 2.0.2 / `aee29b0da2e6` (merged on `2.0-refactor`, including [#18347](https://github.com/Jittor/jittor/pull/18347), [#18348](https://github.com/Jittor/jittor/pull/18348), [#18349](https://github.com/Jittor/jittor/pull/18349), [#18351](https://github.com/Jittor/jittor/pull/18351), [#18371](https://github.com/Jittor/jittor/pull/18371)) |
| jittor-compat | 2.0.2 / `aee29b0da2e6` (merged on `2.0-refactor`, including [#18347](https://github.com/Jittor/jittor/pull/18347), [#18348](https://github.com/Jittor/jittor/pull/18348), [#18349](https://github.com/Jittor/jittor/pull/18349), [#18351](https://github.com/Jittor/jittor/pull/18351), [#18371](https://github.com/Jittor/jittor/pull/18371)) |
| Adapter | 2.0.0.dev1 (development release) |

Current acceptance is defined by source-bound records in the [support matrix](docs/support.en.md) and [validation ledger](docs/validation.en.md). The integration owns private custom-operation registration and Trainer lifecycle/resume workflows. [Historical records](https://github.com/JittorEcosystem/jittor-transformers/blob/58a834f1c3590f84a33beb98fe80a480e6640b2d/support/results.json) keep their original framework and hardware identity; only rerun scopes are granted to the current pin.

## Getting started

1. Follow [installation and usage](docs/quickstart.en.md) to install pinned dependencies and activate the Jittor frontend.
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

### Experimental CUDA normalization

In the Jittor torch environment, wrap single-owner training or inference with `with jittor_transformers_cuda.frozen_norms(model) as calls:`. Three RMSNorm formulas match the operation order of the built-in templates independently of class and local variable names. Both inputs and weights must be frozen CUDA FP32 tensors with a last dimension of at most 16384. Other cases use the original implementation. The calls dictionary records formula hits and fallbacks. This does not guarantee faster training steps.

Use `with jittor_transformers_cuda.frozen_blocks(model) as stats:` only for single-owner Transformer blocks with fully registered state and grad-mode-independent forward behavior. Each call checks inputs, parameters, buffers and hooks. Trainable state or unknown inputs retain the ordinary path. Do not use this with trainable tensors captured outside the module.

Only offset weights are enabled by default. Opt into other formulas explicitly via formulas because existing fused implementations may be faster. Existing wrapped methods retain ownership.

The optional context manager `linear_projections(model, expansions=True, readout=True)` independently selects expansion layers (output wider than input, excluding the declared output head, independent of sibling structure) and output projections. It requires bias-free CUDA FP32 linear maps with frozen weights. Expansion inputs must also be frozen. The output projection supports first-order gradients only. Matching the structure does not imply a speedup.

For scaled and power RMSNorm, the explicit option `frozen_norms(model, formulas=("scaled","power"), train_scale=True)` also permits trainable weights on frozen inputs. It computes the unweighted normalization first and leaves multiplication to autograd. Inputs requiring gradients keep the original path.

Use `with jittor_transformers_cuda.grouped_decode(model) as stats:` for single-owner inference. This temporarily wraps eager_attention_forward in matching model modules, routes only owned objects and restores on exit. Requires the standard grouped attention equation, one query token, frozen CUDA FP32 inputs, no dropout or softcap and a broadcastable additive mask or no mask. Unrecognized formulas keep the original implementation.

`short_attention(model)` is a separate opt-in scope for frozen CUDA FP32 self-attention with equal query/key lengths of 1 to 64, head widths up to 512 divisible by four, no dropout and no softcap. Unmatched calls retain their original path. Do not nest with grouped decoding. The probability-value product preserves the head axis and reads shared values by group directly into the target layout without replication. Accumulation order may affect FP32 rounding. Validate each workload separately.

The frozen-block guard checks plain dict and standard UserDict values recursively on every call. Unknown subclasses, extra state, cycles and trainable values keep the original path.

Use `with jittor_transformers_cuda.fractional_grids(model) as calls` in a single-owner scope for CUDA FP32 vision embeddings matching fractional position bucketing. Integer-indexed edges preserve mask semantics and embedding gradients. Other formulas remain untouched. The scope reports grid and fallback counts. This is a numerical compatibility feature with no speed guarantee.

Use `with jittor_transformers_cuda.paired_vision(encoder) as stats` only for frozen deterministic row-independent encoders with no state updates and only last_hidden_state as output. Identical FP32 image and mask halves are encoded once per call. Both halves reach the trainable projection in their original order. Requires exclusive ownership and no grad-mode dependence, external trainable captures or cross-example operations.

With the power option in frozen_norms, source-verified normalization adapters can match their original formula. Unknown wrappers and changed helpers keep their existing path.

Frozen power normalization with scaling explicitly disabled uses a single input and allocates no unit weight tensor.

With readout enabled, row-packed slices with gaps between examples use a batched projection with shared weights. The batch_view counter records these calls. Contiguous inputs keep the flat path. The batched path can cost more while reducing numerical drift.

frozen_gates(model) optionally fuses SiLU or tanh GELU with pointwise multiplication on frozen CUDA FP32 feed-forward layers. Requires an immutable tree, no global hooks or autocast, and the standard gate_proj, up_proj, down_proj and act_fn formula. Live inputs or weights keep the original path.

With readout enabled in linear_projections, a frozen bias-free CUDA FP32 output layer packs batch and sequence rows into one batched product with a shared weight. Row views with gaps between examples retain the grouped path. Packed rows use the batched product’s own backward to avoid retaining extra vocabulary tensors across a custom gradient boundary. The packed_autograd counter tracks packed calls with differentiable inputs. Validate performance and numerics for each device and layout.

Frozen expansions reuse a weight view within one scope while the version, shape and device match. Inputs and outputs are never cached. Use version-tracked updates only and avoid raw storage writes.

For matched frozen gates, frozen_gates(model, packed=True) shares one contiguous input view between equal-shaped projections before fusing activation and multiplication. The packed_pairs counter records projection pairs. Use only for immutable bias-free frozen CUDA FP32 modules without autocast or global hooks. Do not install another expansion rewrite concurrently.

Packed weight views live only inside the current context. Replacing a weight or changing its logical write version invokes the original forward. Re-enter the context to prepare new views.

Use `paired_vision(encoder, packed_positions=True)` only for independent frozen encoders taking FP32 patches and int64 coordinate pairs and concatenating valid tokens in image order along axis zero. Both pixels and coordinates, including padding, must match across halves. The only output must be a two-dimensional last_hidden_state. There is no cross-batch cache.

Opt into trim_padding=True in packed_positions mode only for encoders invariant to trailing (-1,-1) padding with square pooling given by config.pooling_kernel_size. A host read checks row-major coordinates and complete pooling blocks, removing only padding shared across all rows. Invalid grids retain the original length.

Frozen-weight normalization checks live inputs, weights and shape once per call before launching the kernel. It does not cache tensors across calls.

Use `frozen_norms(model, formulas=("gated",))` to run matching CUDA FP32 gated RMSNorm under no_grad when input, gate and weight are frozen. It keeps the original arithmetic. See gated and fallback counters.

### Optional layout for functional L2 normalization

In the Jittor torch environment, use `with jittor_transformers_cuda.functional_l2_norms(modeling_module) as counts:` around single-owner computation. Pass the Python module defining the helper. The scope temporarily replaces module bindings that strictly match the template. All calls through those bindings on the owning thread and asyncio task are in scope. Avoid nested scopes and concurrent module edits. Exit restores the bindings. Existing direct references retain the original function.

The formula is `x * rsqrt(sum(x * x, dim=-1, keepdim=True) + eps)`. The helper packs squared values for frozen noncontiguous CUDA FP32 tensors with autocast off, last stride above one, rank at least two, last width 2 through 128 and at most 2147483647 elements. These limits follow the target backend's short row reduction. Other calls use the original implementation. The counters `installed`, `packed` and `fallback` record bindings, selections and fallbacks. Packing may copy data and guarantees neither a speedup nor bitwise agreement.
