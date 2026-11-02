# Validation records

[中文](validation.md) · [English](validation.en.md)

Generated from the same scope and evidence as the support matrix. Each task has a stable section.

[Support matrix](support.en.md) · [Testing](testing.en.md)

## Unit tests and current acceptance

Recorded host: 125 passed, 0 skipped. Controlled fixtures, package/import boundaries and tool negative tests only; no numerical or device acceptance.

Official candidate records: 1; recorded node executions: 9.

Native reference only: 9 official nodes passed.

Run `python tools/run_host_tests.py`; use [testing and reproduction commands](testing.en.md) for official executions and their limits.

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:test:tests/utils/test_model_output.py; test_nodes: tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree; hardware: AMD EPYC 9554 64-Core Processor | Partially verified | [Execution summary](#execution-official-test-tests-utils-test-model-output-py-cpu) | Other configurations |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-3d-parallel-py"></a>

## 3D parallelism

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/3D_parallel.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-3d-parallel-checks-py"></a>

## 3D parallel checks

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/3d_parallel_checks.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-audio-classification"></a>

## Audio classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/audio-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-continuous-batching-py"></a>

## Continuous batching

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/continuous_batching.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-continuous-batching-simple-py"></a>

## Simple continuous batching

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/continuous_batching_simple.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-contrastive-image-text"></a>

## Contrastive image-text learning

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/contrastive-image-text)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-image-classification"></a>

## Image classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-image-pretraining"></a>

## Image pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-instance-segmentation"></a>

## Instance segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/instance-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-language-modeling"></a>

## Language modeling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-multiple-choice"></a>

## Multiple choice

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/multiple-choice)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-object-detection"></a>

## Object detection

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/object-detection)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-question-answering"></a>

## Question answering

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-semantic-segmentation"></a>

## Semantic segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/semantic-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-pretraining"></a>

## Speech pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-recognition"></a>

## Speech recognition

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-summarization"></a>

## Summarization

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/summarization)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-text-classification"></a>

## Text classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-text-generation"></a>

## Text generation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-generation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-token-classification"></a>

## Token classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/token-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-transformers-serve-cb-eval-job-py"></a>

## Serving batch evaluation

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/transformers_serve_cb_eval_job.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-translation"></a>

## Translation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/translation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-xla-spawn-py"></a>

## XLA launcher

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/xla_spawn.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-quantization"></a>

## Quantization

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/quantization)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-run-on-remote-py"></a>

## Remote execution

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/run_on_remote.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-scheduler"></a>

## Scheduling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/scheduler)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-training"></a>

## Distributed training

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/training)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| ROCM | No configuration recorded | Unverified | — | All configurations unverified |
| ASCEND | No configuration recorded | Unverified | — | All configurations unverified |

<a id="execution-results"></a>

## Execution summaries

<a id="execution-official-test-tests-utils-test-model-output-py-cpu"></a>

### official:test:tests/utils/test_model_output.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 9 |
| call_results | passed: 9 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 1.26.4; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; peft: 0.18.1; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | f175b127ef388f13f5f9c28c4acfbcd93cdcfdd0 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties`
- `tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes`
- `tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices`
- `tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings`
- `tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict`
- `tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator`
- `tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes`
- `tests/utils/test_model_output.py::ModelOutputTester::test_set_keys`
- `tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree`
