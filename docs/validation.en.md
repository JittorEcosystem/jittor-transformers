# Validation records

[中文](validation.md) · [English](validation.en.md)

Unit tests first; then common workflows, extensions, scaling and specialized tasks.

Generated from the same scope and evidence as the support matrix. Each task has a stable section.

[Support matrix](support.en.md) · [Testing](testing.en.md)

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:test:tests/utils/test_model_output.py; test_nodes: tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-test-tests-utils-test-model-output-py-cpu) | The recorded runtime is the integration branch of the open Jittor PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072; the pin follows it until they merge. Scope: the nine listed ModelOutput/PyTree nodes only. |
| NVIDIA / CUDA | official:test:tests/utils/test_model_output.py; Selection not recorded | Unverified | — | The recorded runtime is the integration branch of the open Jittor PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072; the pin follows it until they merge. Scope: the nine listed ModelOutput/PyTree nodes only. |
| AMD / ROCm | official:test:tests/utils/test_model_output.py; Selection not recorded | Unverified | — | The recorded runtime is the integration branch of the open Jittor PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072; the pin follows it until they merge. Scope: the nine listed ModelOutput/PyTree nodes only. |
| Ascend | official:test:tests/utils/test_model_output.py; Selection not recorded | Unverified | — | The recorded runtime is the integration branch of the open Jittor PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072; the pin follows it until they merge. Scope: the nine listed ModelOutput/PyTree nodes only. |

<a id="examples-pytorch-text-generation"></a>

## Text generation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-generation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-generation/run_generation.py; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/text-generation/run_generation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/text-generation/run_generation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/text-generation/run_generation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-language-modeling"></a>

## Language modeling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/language-modeling/run_mlm.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/language-modeling/run_mlm.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/language-modeling/run_mlm.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/language-modeling/run_mlm.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-continuous-batching-simple-py"></a>
<a id="examples-pytorch-transformers-serve-cb-eval-job-py"></a>
<a id="examples-pytorch-continuous-batching-py"></a>

## Continuous batching inference

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/continuous_batching.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/continuous_batching.py; Selection not recorded | Unverified | — | Blocked: official continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| CPU | official:example:examples/pytorch/continuous_batching_simple.py; Selection not recorded | Unverified | — | Blocked: continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| CPU | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; Selection not recorded | Unverified | — | Blocked: continuous-batching evaluation requires flash-attention/kernels and a serving runtime, which are not available in this offline CPU environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/continuous_batching.py; Selection not recorded | Unverified | — | Blocked: official continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/continuous_batching_simple.py; Selection not recorded | Unverified | — | Blocked: continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; Selection not recorded | Unverified | — | Blocked: continuous-batching evaluation requires flash-attention/kernels and a serving runtime, which are not available in this offline CPU environment. |
| AMD / ROCm | official:example:examples/pytorch/continuous_batching.py; Selection not recorded | Unverified | — | Blocked: official continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| AMD / ROCm | official:example:examples/pytorch/continuous_batching_simple.py; Selection not recorded | Unverified | — | Blocked: continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| AMD / ROCm | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; Selection not recorded | Unverified | — | Blocked: continuous-batching evaluation requires flash-attention/kernels and a serving runtime, which are not available in this offline CPU environment. |
| Ascend | official:example:examples/pytorch/continuous_batching.py; Selection not recorded | Unverified | — | Blocked: official continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| Ascend | official:example:examples/pytorch/continuous_batching_simple.py; Selection not recorded | Unverified | — | Blocked: continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| Ascend | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; Selection not recorded | Unverified | — | Blocked: continuous-batching evaluation requires flash-attention/kernels and a serving runtime, which are not available in this offline CPU environment. |

<a id="examples-quantization"></a>

## Quantization

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/quantization)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/quantization/custom_quantization.py; Selection not recorded | Unverified | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| CPU | official:example:examples/quantization/custom_quantization_int8_example.py; Selection not recorded | Unverified | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/quantization/custom_quantization.py; Selection not recorded | Unverified | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/quantization/custom_quantization_int8_example.py; Selection not recorded | Unverified | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| AMD / ROCm | official:example:examples/quantization/custom_quantization.py; Selection not recorded | Unverified | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| AMD / ROCm | official:example:examples/quantization/custom_quantization_int8_example.py; Selection not recorded | Unverified | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| Ascend | official:example:examples/quantization/custom_quantization.py; Selection not recorded | Unverified | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| Ascend | official:example:examples/quantization/custom_quantization_int8_example.py; Selection not recorded | Unverified | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |

<a id="examples-pytorch-text-classification"></a>

## Text classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-classification/run_classification.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-text-classification-run-classification-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/text-classification/run_classification.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/text-classification/run_classification.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/text-classification/run_classification.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-question-answering"></a>

## Question answering

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/question-answering/run_qa.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-question-answering-run-qa-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/question-answering/run_qa.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/question-answering/run_qa.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/question-answering/run_qa.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-summarization"></a>

## Summarization

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/summarization)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/summarization/run_summarization.py; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-summarization-run-summarization-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. A manual pytest probe without the runner's CPU runtime scope mixed CPU and accelerator tensors in jt.concat; the official runner records the passing execution. |
| CPU | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; Selection not recorded | Unverified | — | Official T5 determinism node failed on CPU (value mismatch); no passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. A manual pytest probe without the runner's CPU runtime scope mixed CPU and accelerator tensors in jt.concat; the official runner records the passing execution. |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; Selection not recorded | Unverified | — | Official T5 determinism node failed on CPU (value mismatch); no passing configuration recorded. |
| AMD / ROCm | official:example:examples/pytorch/summarization/run_summarization.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. A manual pytest probe without the runner's CPU runtime scope mixed CPU and accelerator tensors in jt.concat; the official runner records the passing execution. |
| AMD / ROCm | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; Selection not recorded | Unverified | — | Official T5 determinism node failed on CPU (value mismatch); no passing configuration recorded. |
| Ascend | official:example:examples/pytorch/summarization/run_summarization.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. A manual pytest probe without the runner's CPU runtime scope mixed CPU and accelerator tensors in jt.concat; the official runner records the passing execution. |
| Ascend | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; Selection not recorded | Unverified | — | Official T5 determinism node failed on CPU (value mismatch); no passing configuration recorded. |

<a id="examples-pytorch-translation"></a>

## Translation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/translation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/translation/run_translation.py; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: AMD EPYC 7543 32-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-translation-run-translation-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/translation/run_translation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/translation/run_translation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/translation/run_translation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-token-classification"></a>

## Token classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/token-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/token-classification/run_ner.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-token-classification-run-ner-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/token-classification/run_ner.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/token-classification/run_ner.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/token-classification/run_ner.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-image-classification"></a>

## Image classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-classification/run_image_classification.py; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/image-classification/run_image_classification.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/image-classification/run_image_classification.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/image-classification/run_image_classification.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-speech-recognition"></a>

## Speech recognition

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-contrastive-image-text"></a>

## Contrastive image-text learning

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/contrastive-image-text)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/contrastive-image-text/run_clip.py; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/contrastive-image-text/run_clip.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/contrastive-image-text/run_clip.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/contrastive-image-text/run_clip.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-object-detection"></a>

## Object detection

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/object-detection)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/object-detection/run_object_detection.py; Selection not recorded | Unverified | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| CPU | official:example:examples/pytorch/object-detection/run_object_detection_no_trainer.py; Selection not recorded | Unverified | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/pytorch/object-detection/run_object_detection.py; Selection not recorded | Unverified | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/pytorch/object-detection/run_object_detection_no_trainer.py; Selection not recorded | Unverified | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| AMD / ROCm | official:example:examples/pytorch/object-detection/run_object_detection.py; Selection not recorded | Unverified | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| AMD / ROCm | official:example:examples/pytorch/object-detection/run_object_detection_no_trainer.py; Selection not recorded | Unverified | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| Ascend | official:example:examples/pytorch/object-detection/run_object_detection.py; Selection not recorded | Unverified | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| Ascend | official:example:examples/pytorch/object-detection/run_object_detection_no_trainer.py; Selection not recorded | Unverified | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |

<a id="examples-pytorch-semantic-segmentation"></a>

## Semantic segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/semantic-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-instance-segmentation"></a>

## Instance segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/instance-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: AMD EPYC 7543 32-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism node also needs scipy, installed in the runtime environment. |
| CPU | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py; Selection not recorded | Unverified | — | Official Mask2Former determinism node failed on CPU: xavier_uniform_() got an unexpected keyword argument generator; no passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism node also needs scipy, installed in the runtime environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py; Selection not recorded | Unverified | — | Official Mask2Former determinism node failed on CPU: xavier_uniform_() got an unexpected keyword argument generator; no passing configuration recorded. |
| AMD / ROCm | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism node also needs scipy, installed in the runtime environment. |
| AMD / ROCm | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py; Selection not recorded | Unverified | — | Official Mask2Former determinism node failed on CPU: xavier_uniform_() got an unexpected keyword argument generator; no passing configuration recorded. |
| Ascend | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism node also needs scipy, installed in the runtime environment. |
| Ascend | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py; Selection not recorded | Unverified | — | Official Mask2Former determinism node failed on CPU: xavier_uniform_() got an unexpected keyword argument generator; no passing configuration recorded. |

<a id="examples-pytorch-audio-classification"></a>

## Audio classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/audio-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/audio-classification/run_audio_classification.py; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/audio-classification/run_audio_classification.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/audio-classification/run_audio_classification.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/audio-classification/run_audio_classification.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-multiple-choice"></a>

## Multiple choice

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/multiple-choice)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/multiple-choice/run_swag.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/multiple-choice/run_swag.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/multiple-choice/run_swag.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/multiple-choice/run_swag.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-training"></a>

## Distributed training

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/training)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/training/distributed_training.py; Selection not recorded | Unverified | — | Blocked: distributed training needs multi-process torch.distributed across devices; not verified in this environment. |
| NVIDIA / CUDA | official:example:examples/training/distributed_training.py; Selection not recorded | Unverified | — | Blocked: distributed training needs multi-process torch.distributed across devices; not verified in this environment. |
| AMD / ROCm | official:example:examples/training/distributed_training.py; Selection not recorded | Unverified | — | Blocked: distributed training needs multi-process torch.distributed across devices; not verified in this environment. |
| Ascend | official:example:examples/training/distributed_training.py; Selection not recorded | Unverified | — | Blocked: distributed training needs multi-process torch.distributed across devices; not verified in this environment. |

<a id="examples-pytorch-context-parallel-py"></a>

## Context parallelism

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/context_parallel.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/context_parallel.py; Selection not recorded | Unverified | — | Blocked: context parallelism needs multi-process torch.distributed; not verified in this environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/context_parallel.py; Selection not recorded | Unverified | — | Blocked: context parallelism needs multi-process torch.distributed; not verified in this environment. |
| AMD / ROCm | official:example:examples/pytorch/context_parallel.py; Selection not recorded | Unverified | — | Blocked: context parallelism needs multi-process torch.distributed; not verified in this environment. |
| Ascend | official:example:examples/pytorch/context_parallel.py; Selection not recorded | Unverified | — | Blocked: context parallelism needs multi-process torch.distributed; not verified in this environment. |

<a id="examples-pytorch-3d-parallel-checks-py"></a>
<a id="examples-3d-parallel-py"></a>

## 3D parallelism

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/3D_parallel.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/3D_parallel.py; Selection not recorded | Unverified | — | Blocked: 3D parallelism needs multi-process torch.distributed; not verified in this environment. |
| CPU | official:example:examples/pytorch/3d_parallel_checks.py; Selection not recorded | Unverified | — | Blocked: 3D parallelism checks need multi-process torch.distributed; not verified in this environment. |
| NVIDIA / CUDA | official:example:examples/3D_parallel.py; Selection not recorded | Unverified | — | Blocked: 3D parallelism needs multi-process torch.distributed; not verified in this environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/3d_parallel_checks.py; Selection not recorded | Unverified | — | Blocked: 3D parallelism checks need multi-process torch.distributed; not verified in this environment. |
| AMD / ROCm | official:example:examples/3D_parallel.py; Selection not recorded | Unverified | — | Blocked: 3D parallelism needs multi-process torch.distributed; not verified in this environment. |
| AMD / ROCm | official:example:examples/pytorch/3d_parallel_checks.py; Selection not recorded | Unverified | — | Blocked: 3D parallelism checks need multi-process torch.distributed; not verified in this environment. |
| Ascend | official:example:examples/3D_parallel.py; Selection not recorded | Unverified | — | Blocked: 3D parallelism needs multi-process torch.distributed; not verified in this environment. |
| Ascend | official:example:examples/pytorch/3d_parallel_checks.py; Selection not recorded | Unverified | — | Blocked: 3D parallelism checks need multi-process torch.distributed; not verified in this environment. |

<a id="examples-pytorch-image-pretraining"></a>

## Image pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-pretraining/run_mae.py; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism and outputs-equivalence nodes are skipped upstream by design (random mask per forward); test_save_load is the recorded node. |
| CPU | official:example:examples/pytorch/image-pretraining/run_mim.py; Selection not recorded | Unverified | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| CPU | official:example:examples/pytorch/image-pretraining/run_mim_no_trainer.py; Selection not recorded | Unverified | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| NVIDIA / CUDA | official:example:examples/pytorch/image-pretraining/run_mae.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism and outputs-equivalence nodes are skipped upstream by design (random mask per forward); test_save_load is the recorded node. |
| NVIDIA / CUDA | official:example:examples/pytorch/image-pretraining/run_mim.py; Selection not recorded | Unverified | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| NVIDIA / CUDA | official:example:examples/pytorch/image-pretraining/run_mim_no_trainer.py; Selection not recorded | Unverified | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| AMD / ROCm | official:example:examples/pytorch/image-pretraining/run_mae.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism and outputs-equivalence nodes are skipped upstream by design (random mask per forward); test_save_load is the recorded node. |
| AMD / ROCm | official:example:examples/pytorch/image-pretraining/run_mim.py; Selection not recorded | Unverified | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| AMD / ROCm | official:example:examples/pytorch/image-pretraining/run_mim_no_trainer.py; Selection not recorded | Unverified | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| Ascend | official:example:examples/pytorch/image-pretraining/run_mae.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism and outputs-equivalence nodes are skipped upstream by design (random mask per forward); test_save_load is the recorded node. |
| Ascend | official:example:examples/pytorch/image-pretraining/run_mim.py; Selection not recorded | Unverified | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| Ascend | official:example:examples/pytorch/image-pretraining/run_mim_no_trainer.py; Selection not recorded | Unverified | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |

<a id="examples-pytorch-speech-pretraining"></a>

## Speech pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; Selection not recorded | Unverified | — | Official Wav2Vec2 determinism node failed on CPU: jittor rejects requires_grad changes on non-leaf variables during feature-extractor setup (compat autograd gap); no passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; Selection not recorded | Unverified | — | Official Wav2Vec2 determinism node failed on CPU: jittor rejects requires_grad changes on non-leaf variables during feature-extractor setup (compat autograd gap); no passing configuration recorded. |
| AMD / ROCm | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; Selection not recorded | Unverified | — | Official Wav2Vec2 determinism node failed on CPU: jittor rejects requires_grad changes on non-leaf variables during feature-extractor setup (compat autograd gap); no passing configuration recorded. |
| Ascend | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; Selection not recorded | Unverified | — | Official Wav2Vec2 determinism node failed on CPU: jittor rejects requires_grad changes on non-leaf variables during feature-extractor setup (compat autograd gap); no passing configuration recorded. |

<a id="examples-scheduler"></a>

## Training with GreedyLR learning-rate scheduling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/scheduler)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/scheduler/run_greedy.py; test_nodes: tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params; hardware: AMD EPYC 7763 64-Core Processor | Partially verified | [Execution summary](#execution-official-example-examples-scheduler-run-greedy-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/scheduler/run_greedy.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/scheduler/run_greedy.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/scheduler/run_greedy.py; Selection not recorded | Unverified | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-run-on-remote-py"></a>

## Remote execution

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/run_on_remote.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/run_on_remote.py; Selection not recorded | Unverified | — | Blocked: requires a configured remote execution service. |
| NVIDIA / CUDA | official:example:examples/run_on_remote.py; Selection not recorded | Unverified | — | Blocked: requires a configured remote execution service. |
| AMD / ROCm | official:example:examples/run_on_remote.py; Selection not recorded | Unverified | — | Blocked: requires a configured remote execution service. |
| Ascend | official:example:examples/run_on_remote.py; Selection not recorded | Unverified | — | Blocked: requires a configured remote execution service. |

<a id="examples-pytorch-xla-spawn-py"></a>

## XLA multiprocess launch

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/xla_spawn.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/xla_spawn.py; Selection not recorded | Unverified | — | Blocked: requires torch_xla, which is not installed. |
| NVIDIA / CUDA | official:example:examples/pytorch/xla_spawn.py; Selection not recorded | Unverified | — | Blocked: requires torch_xla, which is not installed. |
| AMD / ROCm | official:example:examples/pytorch/xla_spawn.py; Selection not recorded | Unverified | — | Blocked: requires torch_xla, which is not installed. |
| Ascend | official:example:examples/pytorch/xla_spawn.py; Selection not recorded | Unverified | — | Blocked: requires torch_xla, which is not installed. |

<a id="execution-results"></a>

## Execution summaries

<a id="execution-official-test-tests-utils-test-model-output-py-cpu"></a>

### official:test:tests/utils/test_model_output.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 9 |
| call_results | passed: 9 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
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

<a id="execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu"></a>

### official:example:examples/pytorch/language-modeling/run_mlm.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-text-classification-run-classification-py-cpu"></a>

### official:example:examples/pytorch/text-classification/run_classification.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-question-answering-run-qa-py-cpu"></a>

### official:example:examples/pytorch/question-answering/run_qa.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-token-classification-run-ner-py-cpu"></a>

### official:example:examples/pytorch/token-classification/run_ner.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu"></a>

### official:example:examples/pytorch/multiple-choice/run_swag.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-translation-run-translation-py-cpu"></a>

### official:example:examples/pytorch/translation/run_translation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu"></a>

### official:example:examples/pytorch/image-classification/run_image_classification.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu"></a>

### official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu"></a>

### official:example:examples/pytorch/contrastive-image-text/run_clip.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-text-generation-run-generation-py-cpu"></a>

### official:example:examples/pytorch/text-generation/run_generation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor`

<a id="execution-official-example-examples-scheduler-run-greedy-py-cpu"></a>

### official:example:examples/scheduler/run_greedy.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params`

<a id="execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu"></a>

### official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu"></a>

### official:example:examples/pytorch/audio-classification/run_audio_classification.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-summarization-run-summarization-py-cpu"></a>

### official:example:examples/pytorch/summarization/run_summarization.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu"></a>

### official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu"></a>

### official:example:examples/pytorch/image-pretraining/run_mae.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 0a23c2410cf3571e15200466b4caf4019f90d8cf |
| compat_source_commit | 45b9842a47fd050f8817a416bf920e3d78dc38ae |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load`

## Unit tests and current acceptance

Recorded host: 125 passed, 0 skipped. Controlled fixtures, package/import boundaries and tool negative tests only; no numerical or device acceptance.

Official candidate records: 17; recorded node executions: 25.

Native reference only: 9 official nodes passed.

Run `python tools/run_host_tests.py`; use [testing and reproduction commands](testing.en.md) for official executions and their limits.
