# 验证记录

[中文](validation.md) · [English](validation.en.md)

单测优先；其余按常用核心任务、扩展、规模化及专项场景排序。

与支持表由同一份范围和证据生成，每项任务有固定章节。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:test:tests/utils/test_model_output.py; test_nodes: tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-test-tests-utils-test-model-output-py-cpu) | The recorded runtime is the integration branch of the open Jittor PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072; the pin follows it until they merge. Scope: the nine listed ModelOutput/PyTree nodes only. |
| NVIDIA / CUDA | official:test:tests/utils/test_model_output.py; 未记录选择细节 | 未验证 | — | The recorded runtime is the integration branch of the open Jittor PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072; the pin follows it until they merge. Scope: the nine listed ModelOutput/PyTree nodes only. |
| AMD / ROCm | official:test:tests/utils/test_model_output.py; 未记录选择细节 | 未验证 | — | The recorded runtime is the integration branch of the open Jittor PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072; the pin follows it until they merge. Scope: the nine listed ModelOutput/PyTree nodes only. |
| Ascend | official:test:tests/utils/test_model_output.py; 未记录选择细节 | 未验证 | — | The recorded runtime is the integration branch of the open Jittor PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072; the pin follows it until they merge. Scope: the nine listed ModelOutput/PyTree nodes only. |

<a id="examples-pytorch-text-generation"></a>

## 文本生成

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-generation)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-generation/run_generation.py; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/text-generation/run_generation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/text-generation/run_generation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/text-generation/run_generation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-language-modeling"></a>

## 语言模型训练

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/language-modeling/run_mlm.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/language-modeling/run_mlm.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/language-modeling/run_mlm.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/language-modeling/run_mlm.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-continuous-batching-simple-py"></a>
<a id="examples-pytorch-transformers-serve-cb-eval-job-py"></a>
<a id="examples-pytorch-continuous-batching-py"></a>

## 连续批处理推理

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/continuous_batching.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/continuous_batching.py; 未记录选择细节 | 未验证 | — | Blocked: official continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| CPU | official:example:examples/pytorch/continuous_batching_simple.py; 未记录选择细节 | 未验证 | — | Blocked: continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| CPU | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; 未记录选择细节 | 未验证 | — | Blocked: continuous-batching evaluation requires flash-attention/kernels and a serving runtime, which are not available in this offline CPU environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/continuous_batching.py; 未记录选择细节 | 未验证 | — | Blocked: official continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/continuous_batching_simple.py; 未记录选择细节 | 未验证 | — | Blocked: continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; 未记录选择细节 | 未验证 | — | Blocked: continuous-batching evaluation requires flash-attention/kernels and a serving runtime, which are not available in this offline CPU environment. |
| AMD / ROCm | official:example:examples/pytorch/continuous_batching.py; 未记录选择细节 | 未验证 | — | Blocked: official continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| AMD / ROCm | official:example:examples/pytorch/continuous_batching_simple.py; 未记录选择细节 | 未验证 | — | Blocked: continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| AMD / ROCm | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; 未记录选择细节 | 未验证 | — | Blocked: continuous-batching evaluation requires flash-attention/kernels and a serving runtime, which are not available in this offline CPU environment. |
| Ascend | official:example:examples/pytorch/continuous_batching.py; 未记录选择细节 | 未验证 | — | Blocked: official continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| Ascend | official:example:examples/pytorch/continuous_batching_simple.py; 未记录选择细节 | 未验证 | — | Blocked: continuous-batching tests require flash-attention/kernels and multi-device generation, which are not available in this offline CPU environment. |
| Ascend | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; 未记录选择细节 | 未验证 | — | Blocked: continuous-batching evaluation requires flash-attention/kernels and a serving runtime, which are not available in this offline CPU environment. |

<a id="examples-quantization"></a>

## 模型量化

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/quantization)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/quantization/custom_quantization.py; 未记录选择细节 | 未验证 | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| CPU | official:example:examples/quantization/custom_quantization_int8_example.py; 未记录选择细节 | 未验证 | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/quantization/custom_quantization.py; 未记录选择细节 | 未验证 | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/quantization/custom_quantization_int8_example.py; 未记录选择细节 | 未验证 | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| AMD / ROCm | official:example:examples/quantization/custom_quantization.py; 未记录选择细节 | 未验证 | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| AMD / ROCm | official:example:examples/quantization/custom_quantization_int8_example.py; 未记录选择细节 | 未验证 | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| Ascend | official:example:examples/quantization/custom_quantization.py; 未记录选择细节 | 未验证 | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |
| Ascend | official:example:examples/quantization/custom_quantization_int8_example.py; 未记录选择细节 | 未验证 | — | Blocked: hqq 0.2.8 and its pure-Python dependencies install and import under the shim, but the official hqq tests are skipped without RUN_SLOW plus an accelerator (one node) and Hub assets; bitsandbytes, torchao and quanto are not installed. No passing configuration recorded. |

<a id="examples-pytorch-text-classification"></a>

## 文本分类

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-classification/run_classification.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-text-classification-run-classification-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/text-classification/run_classification.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/text-classification/run_classification.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/text-classification/run_classification.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-question-answering"></a>

## 问答

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/question-answering/run_qa.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-question-answering-run-qa-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/question-answering/run_qa.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/question-answering/run_qa.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/question-answering/run_qa.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-summarization"></a>

## 文本摘要

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/summarization)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/summarization/run_summarization.py; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-summarization-run-summarization-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. A manual pytest probe without the runner's CPU runtime scope mixed CPU and accelerator tensors in jt.concat; the official runner records the passing execution. |
| CPU | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; 未记录选择细节 | 未验证 | — | Official T5 determinism node failed on CPU (value mismatch); no passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. A manual pytest probe without the runner's CPU runtime scope mixed CPU and accelerator tensors in jt.concat; the official runner records the passing execution. |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; 未记录选择细节 | 未验证 | — | Official T5 determinism node failed on CPU (value mismatch); no passing configuration recorded. |
| AMD / ROCm | official:example:examples/pytorch/summarization/run_summarization.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. A manual pytest probe without the runner's CPU runtime scope mixed CPU and accelerator tensors in jt.concat; the official runner records the passing execution. |
| AMD / ROCm | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; 未记录选择细节 | 未验证 | — | Official T5 determinism node failed on CPU (value mismatch); no passing configuration recorded. |
| Ascend | official:example:examples/pytorch/summarization/run_summarization.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. A manual pytest probe without the runner's CPU runtime scope mixed CPU and accelerator tensors in jt.concat; the official runner records the passing execution. |
| Ascend | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; 未记录选择细节 | 未验证 | — | Official T5 determinism node failed on CPU (value mismatch); no passing configuration recorded. |

<a id="examples-pytorch-translation"></a>

## 机器翻译

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/translation)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/translation/run_translation.py; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: AMD EPYC 7543 32-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-translation-run-translation-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/translation/run_translation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/translation/run_translation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/translation/run_translation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-token-classification"></a>

## 词元分类

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/token-classification)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/token-classification/run_ner.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-token-classification-run-ner-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/token-classification/run_ner.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/token-classification/run_ner.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/token-classification/run_ner.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-image-classification"></a>

## 图像分类

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-classification)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-classification/run_image_classification.py; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/image-classification/run_image_classification.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/image-classification/run_image_classification.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/image-classification/run_image_classification.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-speech-recognition"></a>

## 语音识别

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-contrastive-image-text"></a>

## 图文对比学习

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/contrastive-image-text)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/contrastive-image-text/run_clip.py; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/contrastive-image-text/run_clip.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/contrastive-image-text/run_clip.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/contrastive-image-text/run_clip.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-object-detection"></a>

## 目标检测

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/object-detection)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/object-detection/run_object_detection.py; 未记录选择细节 | 未验证 | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| CPU | official:example:examples/pytorch/object-detection/run_object_detection_no_trainer.py; 未记录选择细节 | 未验证 | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/pytorch/object-detection/run_object_detection.py; 未记录选择细节 | 未验证 | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/pytorch/object-detection/run_object_detection_no_trainer.py; 未记录选择细节 | 未验证 | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| AMD / ROCm | official:example:examples/pytorch/object-detection/run_object_detection.py; 未记录选择细节 | 未验证 | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| AMD / ROCm | official:example:examples/pytorch/object-detection/run_object_detection_no_trainer.py; 未记录选择细节 | 未验证 | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| Ascend | official:example:examples/pytorch/object-detection/run_object_detection.py; 未记录选择细节 | 未验证 | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |
| Ascend | official:example:examples/pytorch/object-detection/run_object_detection_no_trainer.py; 未记录选择细节 | 未验证 | — | Official DETR determinism node failed on CPU in jt.randint (TypeError: unsupported operand type(s) for -: int and tuple); no passing configuration recorded. |

<a id="examples-pytorch-semantic-segmentation"></a>

## 语义分割

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/semantic-segmentation)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-instance-segmentation"></a>

## 实例分割

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/instance-segmentation)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: AMD EPYC 7543 32-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism node also needs scipy, installed in the runtime environment. |
| CPU | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py; 未记录选择细节 | 未验证 | — | Official Mask2Former determinism node failed on CPU: xavier_uniform_() got an unexpected keyword argument generator; no passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism node also needs scipy, installed in the runtime environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py; 未记录选择细节 | 未验证 | — | Official Mask2Former determinism node failed on CPU: xavier_uniform_() got an unexpected keyword argument generator; no passing configuration recorded. |
| AMD / ROCm | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism node also needs scipy, installed in the runtime environment. |
| AMD / ROCm | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py; 未记录选择细节 | 未验证 | — | Official Mask2Former determinism node failed on CPU: xavier_uniform_() got an unexpected keyword argument generator; no passing configuration recorded. |
| Ascend | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism node also needs scipy, installed in the runtime environment. |
| Ascend | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py; 未记录选择细节 | 未验证 | — | Official Mask2Former determinism node failed on CPU: xavier_uniform_() got an unexpected keyword argument generator; no passing configuration recorded. |

<a id="examples-pytorch-audio-classification"></a>

## 音频分类

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/audio-classification)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/audio-classification/run_audio_classification.py; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/audio-classification/run_audio_classification.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/audio-classification/run_audio_classification.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/audio-classification/run_audio_classification.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-pytorch-multiple-choice"></a>

## 多项选择

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/multiple-choice)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/multiple-choice/run_swag.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/pytorch/multiple-choice/run_swag.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/pytorch/multiple-choice/run_swag.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/pytorch/multiple-choice/run_swag.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-training"></a>

## 分布式训练

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/training)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/training/distributed_training.py; 未记录选择细节 | 未验证 | — | Blocked: distributed training needs multi-process torch.distributed across devices; not verified in this environment. |
| NVIDIA / CUDA | official:example:examples/training/distributed_training.py; 未记录选择细节 | 未验证 | — | Blocked: distributed training needs multi-process torch.distributed across devices; not verified in this environment. |
| AMD / ROCm | official:example:examples/training/distributed_training.py; 未记录选择细节 | 未验证 | — | Blocked: distributed training needs multi-process torch.distributed across devices; not verified in this environment. |
| Ascend | official:example:examples/training/distributed_training.py; 未记录选择细节 | 未验证 | — | Blocked: distributed training needs multi-process torch.distributed across devices; not verified in this environment. |

<a id="examples-pytorch-context-parallel-py"></a>

## 上下文并行

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/context_parallel.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/context_parallel.py; 未记录选择细节 | 未验证 | — | Blocked: context parallelism needs multi-process torch.distributed; not verified in this environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/context_parallel.py; 未记录选择细节 | 未验证 | — | Blocked: context parallelism needs multi-process torch.distributed; not verified in this environment. |
| AMD / ROCm | official:example:examples/pytorch/context_parallel.py; 未记录选择细节 | 未验证 | — | Blocked: context parallelism needs multi-process torch.distributed; not verified in this environment. |
| Ascend | official:example:examples/pytorch/context_parallel.py; 未记录选择细节 | 未验证 | — | Blocked: context parallelism needs multi-process torch.distributed; not verified in this environment. |

<a id="examples-pytorch-3d-parallel-checks-py"></a>
<a id="examples-3d-parallel-py"></a>

## 三维并行

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/3D_parallel.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/3D_parallel.py; 未记录选择细节 | 未验证 | — | Blocked: 3D parallelism needs multi-process torch.distributed; not verified in this environment. |
| CPU | official:example:examples/pytorch/3d_parallel_checks.py; 未记录选择细节 | 未验证 | — | Blocked: 3D parallelism checks need multi-process torch.distributed; not verified in this environment. |
| NVIDIA / CUDA | official:example:examples/3D_parallel.py; 未记录选择细节 | 未验证 | — | Blocked: 3D parallelism needs multi-process torch.distributed; not verified in this environment. |
| NVIDIA / CUDA | official:example:examples/pytorch/3d_parallel_checks.py; 未记录选择细节 | 未验证 | — | Blocked: 3D parallelism checks need multi-process torch.distributed; not verified in this environment. |
| AMD / ROCm | official:example:examples/3D_parallel.py; 未记录选择细节 | 未验证 | — | Blocked: 3D parallelism needs multi-process torch.distributed; not verified in this environment. |
| AMD / ROCm | official:example:examples/pytorch/3d_parallel_checks.py; 未记录选择细节 | 未验证 | — | Blocked: 3D parallelism checks need multi-process torch.distributed; not verified in this environment. |
| Ascend | official:example:examples/3D_parallel.py; 未记录选择细节 | 未验证 | — | Blocked: 3D parallelism needs multi-process torch.distributed; not verified in this environment. |
| Ascend | official:example:examples/pytorch/3d_parallel_checks.py; 未记录选择细节 | 未验证 | — | Blocked: 3D parallelism checks need multi-process torch.distributed; not verified in this environment. |

<a id="examples-pytorch-image-pretraining"></a>

## 图像预训练

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-pretraining)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-pretraining/run_mae.py; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism and outputs-equivalence nodes are skipped upstream by design (random mask per forward); test_save_load is the recorded node. |
| CPU | official:example:examples/pytorch/image-pretraining/run_mim.py; 未记录选择细节 | 未验证 | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| CPU | official:example:examples/pytorch/image-pretraining/run_mim_no_trainer.py; 未记录选择细节 | 未验证 | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| NVIDIA / CUDA | official:example:examples/pytorch/image-pretraining/run_mae.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism and outputs-equivalence nodes are skipped upstream by design (random mask per forward); test_save_load is the recorded node. |
| NVIDIA / CUDA | official:example:examples/pytorch/image-pretraining/run_mim.py; 未记录选择细节 | 未验证 | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| NVIDIA / CUDA | official:example:examples/pytorch/image-pretraining/run_mim_no_trainer.py; 未记录选择细节 | 未验证 | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| AMD / ROCm | official:example:examples/pytorch/image-pretraining/run_mae.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism and outputs-equivalence nodes are skipped upstream by design (random mask per forward); test_save_load is the recorded node. |
| AMD / ROCm | official:example:examples/pytorch/image-pretraining/run_mim.py; 未记录选择细节 | 未验证 | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| AMD / ROCm | official:example:examples/pytorch/image-pretraining/run_mim_no_trainer.py; 未记录选择细节 | 未验证 | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| Ascend | official:example:examples/pytorch/image-pretraining/run_mae.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. The determinism and outputs-equivalence nodes are skipped upstream by design (random mask per forward); test_save_load is the recorded node. |
| Ascend | official:example:examples/pytorch/image-pretraining/run_mim.py; 未记录选择细节 | 未验证 | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |
| Ascend | official:example:examples/pytorch/image-pretraining/run_mim_no_trainer.py; 未记录选择细节 | 未验证 | — | Official ViT-MAE determinism node is skipped upstream by design (random mask per forward); no passing configuration recorded yet. |

<a id="examples-pytorch-speech-pretraining"></a>

## 语音预训练

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-pretraining)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; 未记录选择细节 | 未验证 | — | Official Wav2Vec2 determinism node failed on CPU: jittor rejects requires_grad changes on non-leaf variables during feature-extractor setup (compat autograd gap); no passing configuration recorded. |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; 未记录选择细节 | 未验证 | — | Official Wav2Vec2 determinism node failed on CPU: jittor rejects requires_grad changes on non-leaf variables during feature-extractor setup (compat autograd gap); no passing configuration recorded. |
| AMD / ROCm | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; 未记录选择细节 | 未验证 | — | Official Wav2Vec2 determinism node failed on CPU: jittor rejects requires_grad changes on non-leaf variables during feature-extractor setup (compat autograd gap); no passing configuration recorded. |
| Ascend | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; 未记录选择细节 | 未验证 | — | Official Wav2Vec2 determinism node failed on CPU: jittor rejects requires_grad changes on non-leaf variables during feature-extractor setup (compat autograd gap); no passing configuration recorded. |

<a id="examples-scheduler"></a>

## GreedyLR 学习率调度训练

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/scheduler)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/scheduler/run_greedy.py; test_nodes: tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params; hardware: AMD EPYC 7763 64-Core Processor | 部分验证 | [执行摘要](#execution-official-example-examples-scheduler-run-greedy-py-cpu) | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| NVIDIA / CUDA | official:example:examples/scheduler/run_greedy.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| AMD / ROCm | official:example:examples/scheduler/run_greedy.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |
| Ascend | official:example:examples/scheduler/run_greedy.py; 未记录选择细节 | 未验证 | — | Depends on the open Jittor compat PRs https://github.com/Jittor/jittor/pull/18064, https://github.com/Jittor/jittor/pull/18071 and https://github.com/Jittor/jittor/pull/18072 through the pinned integration branch; advance the pin when they merge. Evidence covers only the official test nodes listed; the example script, dataset and training configuration remain unverified. |

<a id="examples-run-on-remote-py"></a>

## 远程任务执行

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/run_on_remote.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/run_on_remote.py; 未记录选择细节 | 未验证 | — | Blocked: requires a configured remote execution service. |
| NVIDIA / CUDA | official:example:examples/run_on_remote.py; 未记录选择细节 | 未验证 | — | Blocked: requires a configured remote execution service. |
| AMD / ROCm | official:example:examples/run_on_remote.py; 未记录选择细节 | 未验证 | — | Blocked: requires a configured remote execution service. |
| Ascend | official:example:examples/run_on_remote.py; 未记录选择细节 | 未验证 | — | Blocked: requires a configured remote execution service. |

<a id="examples-pytorch-xla-spawn-py"></a>

## XLA 多进程启动

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/xla_spawn.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/xla_spawn.py; 未记录选择细节 | 未验证 | — | Blocked: requires torch_xla, which is not installed. |
| NVIDIA / CUDA | official:example:examples/pytorch/xla_spawn.py; 未记录选择细节 | 未验证 | — | Blocked: requires torch_xla, which is not installed. |
| AMD / ROCm | official:example:examples/pytorch/xla_spawn.py; 未记录选择细节 | 未验证 | — | Blocked: requires torch_xla, which is not installed. |
| Ascend | official:example:examples/pytorch/xla_spawn.py; 未记录选择细节 | 未验证 | — | Blocked: requires torch_xla, which is not installed. |

<a id="execution-results"></a>

## 执行摘要

<a id="execution-official-test-tests-utils-test-model-output-py-cpu"></a>

### official:test:tests/utils/test_model_output.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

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

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-text-classification-run-classification-py-cpu"></a>

### official:example:examples/pytorch/text-classification/run_classification.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-question-answering-run-qa-py-cpu"></a>

### official:example:examples/pytorch/question-answering/run_qa.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-token-classification-run-ner-py-cpu"></a>

### official:example:examples/pytorch/token-classification/run_ner.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu"></a>

### official:example:examples/pytorch/multiple-choice/run_swag.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-translation-run-translation-py-cpu"></a>

### official:example:examples/pytorch/translation/run_translation.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu"></a>

### official:example:examples/pytorch/image-classification/run_image_classification.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu"></a>

### official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu"></a>

### official:example:examples/pytorch/contrastive-image-text/run_clip.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-text-generation-run-generation-py-cpu"></a>

### official:example:examples/pytorch/text-generation/run_generation.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor`

<a id="execution-official-example-examples-scheduler-run-greedy-py-cpu"></a>

### official:example:examples/scheduler/run_greedy.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params`

<a id="execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu"></a>

### official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu"></a>

### official:example:examples/pytorch/audio-classification/run_audio_classification.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-summarization-run-summarization-py-cpu"></a>

### official:example:examples/pytorch/summarization/run_summarization.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu"></a>

### official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu"></a>

### official:example:examples/pytorch/image-pretraining/run_mae.py:cpu

| 字段 | 记录值 |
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

原始选定节点：

- `tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load`

## 单测与当前验收

已记录 Host：125 项通过、0 项跳过。仅受控 fixtures、打包/导入边界与工具负向测试，不是数值或设备验收。

官方候选端记录：17 份；记录内节点执行数：25。

仅原生参考：9 个官方节点通过。

执行 `python tools/run_host_tests.py`；官方测试与复现命令及边界见[测试与验证](testing.md)。
