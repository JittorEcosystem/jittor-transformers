# Validation records

[中文](validation.md) · [English](validation.en.md)

Unit tests first; then common workflows, extensions, scaling and specialized tasks.

Generated from the same scope and evidence as the support matrix. Each task has a stable section.

[Support matrix](support.en.md) · [Testing](testing.en.md)

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:test:tests/utils/test_model_output.py; level: L2; scope: Declared representative scope: the 9 selected official node(s) tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7. Other corpus modules are outside this declared scope and are not claimed.; test_nodes: tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-utils-test-model-output-py-cpu) · [L2 comparison](#execution-l2-official-test-tests-utils-test-model-output-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:test:tests/utils/test_model_output.py; scope: Declared representative scope: the 9 selected official node(s) tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-test-tests-utils-test-model-output-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-text-generation"></a>

## Text generation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-generation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-generation/run_generation.py; level: L2; scope: Declared representative scope: official node(s) tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-generation-run-generation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/text-generation/run_generation.py; level: L2; scope: Declared representative scope: official node(s) tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-generation-run-generation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-language-modeling"></a>

## Language modeling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/language-modeling/run_mlm.py; level: L2; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/language-modeling/run_mlm.py; level: L2; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-language-modeling-run-mlm-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-continuous-batching-simple-py"></a>
<a id="examples-pytorch-transformers-serve-cb-eval-job-py"></a>
<a id="examples-pytorch-continuous-batching-py"></a>

## Continuous batching inference

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/continuous_batching.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/continuous_batching.py; scope: Declared representative scope: the documented continuous_batching.py generate_batch workflow (model.generate_batch + ContinuousBatchingConfig + GenerationConfig) with Qwen3-0.6B and two fixed prompts, exit 0, 8 tokens per request, executed under Slurm on cscg-qh06. Runtime pin: merged compat branch 2.0-refactor-zy at 3b47a65fd3d7 (Jittor/jittor#18064, #18071, #18072, #18078). Other configurations are outside this declared scope. Fallback counters were not instrumented for this manual run.; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-continuous-batching-example-cpu) | Other configurations |
| CPU | official:example:examples/pytorch/continuous_batching_simple.py; scope: Variant outside the declared representative scope; the continuous-batching task declares the continuous_batching.py generate_batch workflow. | Not applicable | — | Other configurations |
| CPU | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; scope: Variant outside the declared representative scope; the continuous-batching task declares the continuous_batching.py generate_batch workflow. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/continuous_batching.py; scope: Blocked: the official continuous-batching workflow needs paged/flash-attention kernels and multi-device generation, which the offline frontend does not provide. | Blocked | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/continuous_batching_simple.py; scope: Variant outside the declared representative scope; the continuous-batching task declares the continuous_batching.py generate_batch workflow. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; scope: Variant outside the declared representative scope; the continuous-batching task declares the continuous_batching.py generate_batch workflow. | Not applicable | — | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-quantization"></a>

## Quantization

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/quantization)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/quantization/custom_quantization.py; level: L2; scope: L2 numerical comparison: the example's CustomConfig/CustomQuantizer load a tiny local GPT-2 checkpoint in both backends; forward logits agree within the declared float32 tolerance with identical config, weights, inputs and seed, and zero fallback. L1 workflow acceptance: official example examples/quantization/custom_quantization.py with a custom quantizer + from_pretrained(quantization_config=CustomConfig()) + generate(), model checkpoint Qwen3-0.6B (Hub id substituted), exit 0. Official hqq unit nodes need RUN_SLOW/accelerator and are outside this declared scope. Out-of-scope observation: the bitsandbytes backend cannot import under the frontend (module torch.library has no attribute define). Framework pin integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7. Fallback counters were not instrumented for this manual run.; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-quantization-example-cpu) · [L2 comparison](#execution-l2-official-example-examples-quantization-custom-quantization-py-cpu) | Other configurations |
| CPU | official:example:examples/quantization/custom_quantization_int8_example.py; scope: Variant outside the declared representative scope; the quantization task declares the custom_quantization.py workflow. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-text-classification"></a>

## Text classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-classification/run_classification.py; level: L2; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-classification-run-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-classification-run-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/text-classification/run_classification.py; level: L2; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-classification-run-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-classification-run-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-question-answering"></a>

## Question answering

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/question-answering/run_qa.py; level: L2; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-question-answering-run-qa-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-question-answering-run-qa-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/question-answering/run_qa.py; level: L2; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-question-answering-run-qa-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-question-answering-run-qa-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-summarization"></a>

## Summarization

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/summarization)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/summarization/run_summarization.py; level: L2; scope: Declared representative scope: official node(s) tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-summarization-run-summarization-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-summarization-run-summarization-py-cpu) | Other configurations |
| CPU | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; scope: Variant outside the declared representative scope: the summarization task declares the run_summarization.py workflow. This no-trainer script has no official test mapping (official_paths is empty) and needs an external summarization corpus that is not available offline. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization.py; level: L2; scope: Declared representative scope: official node(s) tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism, executed on Jittor CUDA (RTX 4090) under the guarded runner, exit 0. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7. The earlier CUDA-13 cub::CountingInputIterator build failure does not occur with the jtcuda nvcc 12.2 toolchain this runtime uses. Other configurations are outside this declared scope.; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-summarization-run-summarization-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-summarization-run-summarization-py-cuda) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; scope: Variant outside the declared representative scope: the summarization task declares the run_summarization.py workflow. This no-trainer script has no official test mapping (official_paths is empty) and needs an external summarization corpus that is not available offline. | Not applicable | — | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-translation"></a>

## Translation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/translation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/translation/run_translation.py; level: L2; scope: Declared representative scope: official node(s) tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-translation-run-translation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-translation-run-translation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/translation/run_translation.py; level: L2; scope: Declared representative scope: official node(s) tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-translation-run-translation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-translation-run-translation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-token-classification"></a>

## Token classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/token-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/token-classification/run_ner.py; level: L2; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-token-classification-run-ner-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-token-classification-run-ner-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/token-classification/run_ner.py; level: L2; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-token-classification-run-ner-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-token-classification-run-ner-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-image-classification"></a>

## Image classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-classification/run_image_classification.py; level: L2; scope: Declared representative scope: official node(s) tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/image-classification/run_image_classification.py; level: L2; scope: Declared representative scope: official node(s) tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-recognition"></a>

## Speech recognition

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; level: L2; scope: Declared representative scope: official node(s) tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; level: L2; scope: Declared representative scope: official node(s) tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-contrastive-image-text"></a>

## Contrastive image-text learning

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/contrastive-image-text)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/contrastive-image-text/run_clip.py; level: L2; scope: Declared representative scope: official node(s) tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/contrastive-image-text/run_clip.py; level: L2; scope: Declared representative scope: official node(s) tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-object-detection"></a>

## Object detection

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/object-detection)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/object-detection/run_object_detection.py; level: L2; scope: Declared representative scope: official node(s) tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/object-detection/run_object_detection.py; level: L2; scope: Declared representative scope: official node(s) tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-semantic-segmentation"></a>

## Semantic segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/semantic-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; level: L2; scope: Declared representative scope: official node(s) tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; level: L2; scope: Declared representative scope: official node(s) tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-instance-segmentation"></a>

## Instance segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/instance-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; level: L1; scope: Declared representative scope: official node(s) tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) · [L2 finding](#execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; level: L1; scope: Declared representative scope: official node(s) tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda) · [L2 finding](#execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-audio-classification"></a>

## Audio classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/audio-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/audio-classification/run_audio_classification.py; level: L2; scope: Declared representative scope: official node(s) tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/audio-classification/run_audio_classification.py; level: L2; scope: Declared representative scope: official node(s) tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-multiple-choice"></a>

## Multiple choice

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/multiple-choice)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/multiple-choice/run_swag.py; level: L2; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/multiple-choice/run_swag.py; level: L2; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-training"></a>

## Distributed training

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/training)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/training/distributed_training.py; scope: The official example uses NCCL point-to-point send/recv, which requires Jittor CUDA; the declared scope is the two-rank CUDA workflow. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/training/distributed_training.py; scope: Declared representative scope: official examples/training/distributed_training.py, two ranks under jittor.distributed.launch with NCCL point-to-point send/recv (torch.distributed bindings), exit 0. Runtime pin: integration fork uyzhang/jittor at 3b47a65fd3d7 (NCCL p2p). The NCCL point-to-point workflow requires Jittor CUDA, so the CPU cell is not applicable for this declared scope. Other configurations are outside this declared scope.; hardware: NVIDIA GeForce RTX 4090 — AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-distributed-training-example-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-context-parallel-py"></a>

## Context parallelism

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/context_parallel.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/context_parallel.py; scope: The official example hardcodes device="cuda" and initializes a CUDA device mesh (init_device_mesh("cuda", ...)); its declared scope is the CUDA workflow, so the CPU cell is not applicable. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/context_parallel.py; scope: Declared representative scope: official examples/pytorch/context_parallel.py with Qwen2.5-Coder-0.5B-Instruct, one rank (job 154849) and two ranks (job 154933) under jtrun/NCCL, DDP, shift_labels loss, backward and Adam step, exit 0; the two-rank run prints per-rank logits rank0.log: [1,64,151936,]; rank1.log: [1,64,151936,]. APPROXIMATE fidelity: Jittor implements context parallelism as sequence sharding with a differentiable all-gather of the K/V shards and an offset causal mask; values match full-sequence attention up to floating point, but the communication plan is all-gather rather than ring rotation, enable_load_balance is accepted without being applied, and explicit attention masks are refused. Not PyTorch ring attention. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7 (torch.distributed.tensor.experimental.context_parallel, get_node_local_rank, non-persistent buffer placement and DDP marker). Other configurations are outside this declared scope.; hardware: NVIDIA GeForce RTX 4090 — AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-context-parallel-example-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-3d-parallel-checks-py"></a>
<a id="examples-3d-parallel-py"></a>

## 3D parallelism

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/3D_parallel.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/3D_parallel.py; scope: Blocked: 3D parallelism needs multi-process torch.distributed across devices; Jittor's distributed frontend requires jittor.distributed.launch. | Blocked | — | Other configurations |
| CPU | official:example:examples/pytorch/3d_parallel_checks.py; scope: Blocked: 3D parallelism needs multi-process torch.distributed across devices; Jittor's distributed frontend requires jittor.distributed.launch. | Blocked | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/3D_parallel.py; scope: Blocked: 3D parallelism needs multi-process torch.distributed, DTensor/device-mesh and point-to-point support that the frontend does not provide. | Blocked | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/3d_parallel_checks.py; scope: Blocked: 3D parallelism needs multi-process torch.distributed, DTensor/device-mesh and point-to-point support that the frontend does not provide. | Blocked | — | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-image-pretraining"></a>

## Image pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-pretraining/run_mae.py; level: L2; scope: Declared representative scope: official node(s) tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/image-pretraining/run_mae.py; level: L2; scope: Declared representative scope: official node(s) tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-pretraining"></a>

## Speech pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; level: L1; test_nodes: tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu) · [L2 finding](#execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; level: L1; scope: Declared representative scope: official node(s) tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism, executed on Jittor CUDA (RTX 4090) under the guarded runner, exit 0. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, which contains the typed-constructor fix (Jittor/jittor#18084) that previously blocked this node. Other configurations are outside this declared scope.; test_nodes: tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda) · [L2 finding](#execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-scheduler"></a>

## Training with GreedyLR learning-rate scheduling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/scheduler)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/scheduler/run_greedy.py; level: L2; scope: Declared representative scope: official node(s) tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-scheduler-run-greedy-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-scheduler-run-greedy-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/scheduler/run_greedy.py; scope: Declared representative scope: official node(s) tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at 3b47a65fd3d7, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-scheduler-run-greedy-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-run-on-remote-py"></a>

## Remote execution

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/run_on_remote.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/run_on_remote.py; scope: Blocked: requires a configured remote execution service. | Blocked | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/run_on_remote.py; scope: Blocked: requires runhouse plus a configured remote execution service/cluster. | Blocked | — | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-xla-spawn-py"></a>

## XLA multiprocess launch

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/xla_spawn.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/xla_spawn.py; scope: Declared representative scope: official examples/pytorch/xla_spawn.py launcher with a local XLA-style training script, 1 emulated core on Jittor CPU, exit 0, rendezvous and mesh_reduce over filesystem exchanges. APPROXIMATE fidelity: Jittor torch_xla emulation, not TPU/XLA. Processes map to Jittor CUDA/CPU devices; execution is eager Jittor; collectives and rendezvous are filesystem exchanges; no SPMD, no XLA FSDP, no XLA metrics. Real torch_xla is not used: the official wheel requires libtorch and is incompatible with the frontend. Runtime pin: merged compat branch 2.0-refactor-zy at 3b47a65fd3d7 (contains the Jittor/jittor#18095 torch_xla emulation). Other configurations are outside this declared scope.; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-xla-spawn-example-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/xla_spawn.py; scope: Declared representative scope: official examples/pytorch/xla_spawn.py launcher with a local XLA-style training script, 1 and 2 emulated cores on Jittor CUDA, exit 0, rendezvous and mesh_reduce over filesystem exchanges. APPROXIMATE fidelity: Jittor torch_xla emulation, not TPU/XLA. Processes map to Jittor CUDA/CPU devices; execution is eager Jittor; collectives and rendezvous are filesystem exchanges; no SPMD, no XLA FSDP, no XLA metrics. Real torch_xla is not used: the official wheel requires libtorch and is incompatible with the frontend. Runtime pin: merged compat branch 2.0-refactor-zy at 3b47a65fd3d7 (contains the Jittor/jittor#18095 torch_xla emulation). Other configurations are outside this declared scope.; hardware: NVIDIA GeForce RTX 4090 — AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-xla-spawn-example-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="execution-results"></a>

## Execution summaries

<a id="execution-workflow-context-parallel-example-cuda"></a>

### workflow:context-parallel-example:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 — AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions | schema_version: 1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | — |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | — |
| fallback_after | — |
| placement_scope | — |
| command | jtrun, -n, 2, --backend, nccl, --standalone, --log-dir, /home/yizhang/.local/state/jittor-transformers/cp-logs-2gpu, --, python, upstream/transformers/examples/pytorch/context_parallel.py |
| error | — |

Original selected nodes:


<a id="execution-workflow-quantization-example-cpu"></a>

### workflow:quantization-example:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions | schema_version: 1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | — |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | — |
| fallback_after | — |
| placement_scope | — |
| command | timeout, 900, python, /home/yizhang/.local/state/jittor-transformers/quant_example_local.py |
| error | — |

Original selected nodes:


<a id="execution-workflow-continuous-batching-example-cpu"></a>

### workflow:continuous-batching-example:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions | schema_version: 1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | — |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | — |
| fallback_after | — |
| placement_scope | — |
| command | timeout, 1200, python, /home/yizhang/.local/state/jittor-transformers/cb_example_local.py, cpu |
| error | — |

Original selected nodes:


<a id="execution-workflow-xla-spawn-example-cpu"></a>

### workflow:xla-spawn-example:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions | schema_version: 1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | — |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | — |
| fallback_after | — |
| placement_scope | — |
| command | python, upstream/transformers/examples/pytorch/xla_spawn.py, --num_cores, 1, xla_train_smoke.py |
| error | — |

Original selected nodes:


<a id="execution-workflow-xla-spawn-example-cuda"></a>

### workflow:xla-spawn-example:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 — AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions | schema_version: 1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | — |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | — |
| fallback_after | — |
| placement_scope | — |
| command | python, upstream/transformers/examples/pytorch/xla_spawn.py, --num_cores, 1, /, --num_cores, 2, xla_train_smoke.py |
| error | — |

Original selected nodes:


<a id="execution-workflow-distributed-training-example-cuda"></a>

### workflow:distributed-training-example:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 — AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 0 |
| call_results |  |
| versions | schema_version: 1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | — |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | — |
| fallback_after | — |
| placement_scope | — |
| command | python, -m, jittor.distributed.launch, -n, 2, --backend, nccl, --standalone, --, bash, dist-official-wrapper.sh |
| error | — |

Original selected nodes:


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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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

<a id="execution-official-example-examples-pytorch-translation-run-translation-py-cpu"></a>

### official:example:examples/pytorch/translation/run_translation.py:cpu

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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism`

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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism`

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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu"></a>

### official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cpu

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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load`

<a id="execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu"></a>

### official:example:examples/pytorch/object-detection/run_object_detection.py:cpu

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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cuda"></a>

### official:example:examples/pytorch/language-modeling/run_mlm.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-text-classification-run-classification-py-cuda"></a>

### official:example:examples/pytorch/text-classification/run_classification.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-question-answering-run-qa-py-cuda"></a>

### official:example:examples/pytorch/question-answering/run_qa.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-token-classification-run-ner-py-cuda"></a>

### official:example:examples/pytorch/token-classification/run_ner.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda"></a>

### official:example:examples/pytorch/multiple-choice/run_swag.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-test-tests-utils-test-model-output-py-cuda"></a>

### official:test:tests/utils/test_model_output.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 9 |
| call_results | passed: 9 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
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

<a id="execution-official-example-examples-pytorch-translation-run-translation-py-cuda"></a>

### official:example:examples/pytorch/translation/run_translation.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda"></a>

### official:example:examples/pytorch/image-classification/run_image_classification.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda"></a>

### official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda"></a>

### official:example:examples/pytorch/contrastive-image-text/run_clip.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-text-generation-run-generation-py-cuda"></a>

### official:example:examples/pytorch/text-generation/run_generation.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor`

<a id="execution-official-example-examples-scheduler-run-greedy-py-cuda"></a>

### official:example:examples/scheduler/run_greedy.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params`

<a id="execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda"></a>

### official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda"></a>

### official:example:examples/pytorch/audio-classification/run_audio_classification.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda"></a>

### official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda"></a>

### official:example:examples/pytorch/image-pretraining/run_mae.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load`

<a id="execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda"></a>

### official:example:examples/pytorch/object-detection/run_object_detection.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu"></a>

### official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py:cpu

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
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-summarization-run-summarization-py-cuda"></a>

### official:example:examples/pytorch/summarization/run_summarization.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda"></a>

### official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| compat_source_commit | 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism`

<a id="execution-l2-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu"></a>

### l2:official:example:examples/pytorch/audio-classification/run_audio_classification.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/audio-classification |
| case_id | official:example:examples/pytorch/audio-classification/run_audio_classification.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 1.0058283805847168e-07 |
| max_rel_diff_outputs | 5.529331948685742e-06 |
| max_abs_diff_gradients | 0.0234375 |
| max_rel_diff_gradients | 14.551915228366852 |
| max_error_ratio_outputs | 0.0007417790344970707 |
| max_error_ratio_gradients | 0.01391461100777287 |
| compared_tensors | 46 |
| gradient_count | 43 |
| model_class | ASTForAudioClassification |
| parameters | 43 |
| digests | config_sha256: 9cf1d44637885cb3eff7e98b2f99f678e83ff691870ac9a581e56b19559ac4e0; weights_sha256: 06339e691c48e3e13985462fa22f795ef75e6797b53a68de759783d9a1886cf5; inputs_sha256: 0b1366196d7b5c6141eaa951e6141263402d003273c0aa4412778015206eafcf |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu"></a>

### l2:official:example:examples/pytorch/contrastive-image-text/run_clip.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/contrastive-image-text |
| case_id | official:example:examples/pytorch/contrastive-image-text/run_clip.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 1.3113021850585938e-06 |
| max_rel_diff_outputs | 4.056995149401091e-05 |
| max_abs_diff_gradients | 2.288818359375e-05 |
| max_rel_diff_gradients | 174.62298274040222 |
| max_error_ratio_outputs | 0.0011250779347371112 |
| max_error_ratio_gradients | 0.06042102711520489 |
| compared_tensors | 84 |
| gradient_count | 78 |
| model_class | CLIPModel |
| parameters | 80 |
| digests | config_sha256: b5891a7d8b0c2a692a1ddb8f82be10c57329c946f70baf95585cc44a01392109; weights_sha256: 76f3445171dc56f877646ca91bfe85357595243d679f61dd6dd407da30ed1921; inputs_sha256: 7fcaf0337bde2eed5fd70c8b45239cc9859a8fc8f5721c4309a8854c82ad4b53 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu"></a>

### l2:official:example:examples/pytorch/image-classification/run_image_classification.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/image-classification |
| case_id | official:example:examples/pytorch/image-classification/run_image_classification.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 4.470348358154297e-08 |
| max_rel_diff_outputs | 1.1875845164314193e-06 |
| max_abs_diff_gradients | 1.0728836059570312e-06 |
| max_rel_diff_gradients | 58.20766091346741 |
| max_error_ratio_outputs | 0.00032477998537710595 |
| max_error_ratio_gradients | 0.004306404719458717 |
| compared_tensors | 43 |
| gradient_count | 40 |
| model_class | ViTForImageClassification |
| parameters | 40 |
| digests | config_sha256: f8ffb21ffe1206b27ae0586f41df558a7c1c4cc091646e82fc841d95c13cd270; weights_sha256: f6298f2cc0fd703c271791119f03419846d62d56ff0327c1451d9b9ae7cd3559; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu"></a>

### l2:official:example:examples/pytorch/image-pretraining/run_mae.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/image-pretraining |
| case_id | official:example:examples/pytorch/image-pretraining/run_mae.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 1.6726553440093994e-06 |
| max_rel_diff_outputs | 0.0002871371635821138 |
| max_abs_diff_gradients | 0.40625 |
| max_rel_diff_gradients | 1164.1532182693481 |
| max_error_ratio_outputs | 0.013937003150299705 |
| max_error_ratio_gradients | 0.17561685681423847 |
| compared_tensors | 41 |
| gradient_count | 38 |
| model_class | ViTMAEModel |
| parameters | 38 |
| digests | config_sha256: f4ed06745d89a29376abd42b492822eaa572eac256f9114ef41eddfae0e67fd1; weights_sha256: 8216ffd0a5033372c8cd1564e4d04005c02923bb49f328943a99c363b64b785d; inputs_sha256: 5421ed4db0bc5571928171968457375267848601523d15ea64da3c00a107e046 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu"></a>

### l2:official:example:examples/pytorch/language-modeling/run_mlm.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/language-modeling |
| case_id | official:example:examples/pytorch/language-modeling/run_mlm.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 1.7881393432617188e-07 |
| max_rel_diff_outputs | 0.00018829706175449115 |
| max_abs_diff_gradients | 1.9073486328125e-05 |
| max_rel_diff_gradients | 145.51915228366852 |
| max_error_ratio_outputs | 0.0010915526654298427 |
| max_error_ratio_gradients | 0.04266153363094019 |
| compared_tensors | 44 |
| gradient_count | 42 |
| model_class | BertForMaskedLM |
| parameters | 44 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: e6880def273f3902854429ebc06f6722c0b23b35d350393c0d7ce4f69ae7102a; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu"></a>

### l2:official:example:examples/pytorch/multiple-choice/run_swag.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/multiple-choice |
| case_id | official:example:examples/pytorch/multiple-choice/run_swag.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 1.1175870895385742e-08 |
| max_rel_diff_outputs | 5.2921813313011355e-06 |
| max_abs_diff_gradients | 2.384185791015625e-07 |
| max_rel_diff_gradients | 2.748928877463582 |
| max_error_ratio_outputs | 9.56965375518987e-05 |
| max_error_ratio_gradients | 0.0007667672304700066 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForMultipleChoice |
| parameters | 43 |
| digests | config_sha256: e1903336a41d5afe1403b2e88728f084c3575be4f7959118c1c40c5a935f4307; weights_sha256: beffcd01024292e1571a9c6866e48853656880af3bdc1ebffb9e76f78ca09687; inputs_sha256: 62f7ee3e293cea3d08cb63db30704119e22a190a32b019873e7f10a08e633084 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu"></a>

### l2:official:example:examples/pytorch/object-detection/run_object_detection.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/object-detection |
| case_id | official:example:examples/pytorch/object-detection/run_object_detection.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 8.940696716308594e-08 |
| max_rel_diff_outputs | 2.3576030431214663e-05 |
| max_abs_diff_gradients | 0.01171875 |
| max_rel_diff_gradients | 343.91470113371776 |
| max_error_ratio_outputs | 0.0006738441600485688 |
| max_error_ratio_gradients | 0.08156407265727592 |
| compared_tensors | 115 |
| gradient_count | 111 |
| model_class | DetrForObjectDetection |
| parameters | 197 |
| digests | config_sha256: 62f00826ef79bfbc72c9b841614234e72acb5e6256e983993020cd7e08eb515d; weights_sha256: 851a90823c81790259ceae2aad1017efebc991d157a2bf06723ece4c0a3261fd; inputs_sha256: 2abc3065a01c1b58c9d12d926ee1fa5e3d4f1d7b828a43ecce6da1709ba8ff87 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-question-answering-run-qa-py-cpu"></a>

### l2:official:example:examples/pytorch/question-answering/run_qa.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/question-answering |
| case_id | official:example:examples/pytorch/question-answering/run_qa.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 4.470348358154297e-08 |
| max_rel_diff_outputs | 2.798790922321557e-06 |
| max_abs_diff_gradients | 1.430511474609375e-06 |
| max_rel_diff_gradients | 13.073825503355705 |
| max_error_ratio_outputs | 0.0002561412785130548 |
| max_error_ratio_gradients | 0.002061354622797742 |
| compared_tensors | 42 |
| gradient_count | 39 |
| model_class | BertForQuestionAnswering |
| parameters | 41 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: bc674e2a5b78cdc52853bfd14556e94212eefa6d7f7a9bed5ed08f27433d188d; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu"></a>

### l2:official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/semantic-segmentation |
| case_id | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 6.111804395914078e-10 |
| max_rel_diff_outputs | 5.097675766939177e-05 |
| max_abs_diff_gradients | 1.9073486328125e-06 |
| max_rel_diff_gradients | 0.2531915144486861 |
| max_error_ratio_outputs | 6.092373134496446e-06 |
| max_error_ratio_gradients | 0.0008932244717542202 |
| compared_tensors | 124 |
| gradient_count | 121 |
| model_class | SegformerForSemanticSegmentation |
| parameters | 124 |
| digests | config_sha256: f651b9c619a96552de8ffb84cef049bdb81905fe85fbbdf3b98dfd048565ff58; weights_sha256: ce15437b2c025f876b81bc45a08d114d3dfd4d5016d261f728ebac2af25fe6db; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu"></a>

### l2:official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/speech-recognition |
| case_id | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 2.384185791015625e-07 |
| max_rel_diff_outputs | 0.0009634133154177096 |
| max_abs_diff_gradients | 2.6702880859375e-05 |
| max_rel_diff_gradients | 0.7621315356819791 |
| max_error_ratio_outputs | 0.0017263959427244197 |
| max_error_ratio_gradients | 0.1171982569178276 |
| compared_tensors | 92 |
| gradient_count | 89 |
| model_class | WhisperForConditionalGeneration |
| parameters | 89 |
| digests | config_sha256: 6b9d4627a097a10eb0f2904e230eea717e313a9b7b9986ba482ddeb67350b9dc; weights_sha256: e7ec5d3920b9e3402c928865304d4224271b9b530fb1ca6ae9ad6f47fcca43b8; inputs_sha256: 256ed912914053778e91c3ef7ffa217687c781573b735d219dc572dddbe07697 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-summarization-run-summarization-py-cpu"></a>

### l2:official:example:examples/pytorch/summarization/run_summarization.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/summarization |
| case_id | official:example:examples/pytorch/summarization/run_summarization.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 1.6689300537109375e-06 |
| max_rel_diff_outputs | 0.0005541446713701585 |
| max_abs_diff_gradients | 2.288818359375e-05 |
| max_rel_diff_gradients | 0.25325030188461534 |
| max_error_ratio_outputs | 0.00638385004171846 |
| max_error_ratio_gradients | 0.15088213780903648 |
| compared_tensors | 49 |
| gradient_count | 47 |
| model_class | T5ForConditionalGeneration |
| parameters | 47 |
| digests | config_sha256: e235d461ad972920bca6d97b5912e3f40519132fc64c54ba54b29cf3274fdaa7; weights_sha256: 684e9ff5bf041525a2326bcf1f9635da8871e41f94422a298f0ff5a460db3d2f; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-text-classification-run-classification-py-cpu"></a>

### l2:official:example:examples/pytorch/text-classification/run_classification.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/text-classification |
| case_id | official:example:examples/pytorch/text-classification/run_classification.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 7.916241884231567e-09 |
| max_rel_diff_outputs | 2.3932605782117557e-05 |
| max_abs_diff_gradients | 1.7881393432617188e-07 |
| max_rel_diff_gradients | 5.002220859751105 |
| max_error_ratio_outputs | 7.637808754218094e-05 |
| max_error_ratio_gradients | 0.0005311507681071896 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForSequenceClassification |
| parameters | 43 |
| digests | config_sha256: 0a2a48d022ac0e531e4e9701dcff99594e09c8849388941a9badf5d719a573f7; weights_sha256: 6ffc443c840f72e82dac1ce11fcf6e0d32bf2596da856d367a46313aec54df9f; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-text-generation-run-generation-py-cpu"></a>

### l2:official:example:examples/pytorch/text-generation/run_generation.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/text-generation |
| case_id | official:example:examples/pytorch/text-generation/run_generation.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 2.086162567138672e-07 |
| max_rel_diff_outputs | 0.00033636895937410455 |
| max_abs_diff_gradients | 2.7179718017578125e-05 |
| max_rel_diff_gradients | 16.5 |
| max_error_ratio_outputs | 0.0014726137131005292 |
| max_error_ratio_gradients | 0.04132761986114204 |
| compared_tensors | 30 |
| gradient_count | 28 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: c7bdd20d7b75696b166ab9de430639f70eabc30ab6112f73ea3a1c149520b981; weights_sha256: 24a576b1d57abd332b5c7260ba0fb08b6316a5b68eeb0ee003f9a64284031e2d; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-token-classification-run-ner-py-cpu"></a>

### l2:official:example:examples/pytorch/token-classification/run_ner.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/token-classification |
| case_id | official:example:examples/pytorch/token-classification/run_ner.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 1.4901161193847656e-07 |
| max_rel_diff_outputs | 5.842129701660897e-05 |
| max_abs_diff_gradients | 1.9073486328125e-06 |
| max_rel_diff_gradients | 65.48361852765083 |
| max_error_ratio_outputs | 0.00035353190249262054 |
| max_error_ratio_gradients | 0.0052616563360144974 |
| compared_tensors | 41 |
| gradient_count | 39 |
| model_class | BertForTokenClassification |
| parameters | 41 |
| digests | config_sha256: 61aa00983b2ec7476bcf2e2891250d6c36fe8e47df8fe92905068918472262c7; weights_sha256: 4896d9c9cf004ce292b641c9efc3d643caa2bf24fae2aaf0ac19e00ee791b351; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-translation-run-translation-py-cpu"></a>

### l2:official:example:examples/pytorch/translation/run_translation.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/translation |
| case_id | official:example:examples/pytorch/translation/run_translation.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 2.086162567138672e-07 |
| max_rel_diff_outputs | 0.002361506055297311 |
| max_abs_diff_gradients | 2.384185791015625e-06 |
| max_rel_diff_gradients | 43.0 |
| max_error_ratio_outputs | 0.0007117799513405081 |
| max_error_ratio_gradients | 0.010632084794036047 |
| compared_tensors | 87 |
| gradient_count | 85 |
| model_class | MarianMTModel |
| parameters | 88 |
| digests | config_sha256: 7ee17db7e1be6f9d1a67ce767241389ee09d608b37f8b3db71e56df2364469f7; weights_sha256: 1724f5b2e7b3b05f26da01e4b55e7e5c8a32450b52ec608eb492a100bdd51209; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-quantization-custom-quantization-py-cpu"></a>

### l2:official:example:examples/quantization/custom_quantization.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/quantization |
| case_id | official:example:examples/quantization/custom_quantization.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | — |
| max_abs_diff_outputs | 2.086162567138672e-07 |
| max_rel_diff_outputs | 0.00033636895937410455 |
| max_abs_diff_gradients | 0.0 |
| max_rel_diff_gradients | 0.0 |
| max_error_ratio_outputs | 0.0014726137131005292 |
| max_error_ratio_gradients | 0.0 |
| compared_tensors | 1 |
| gradient_count | 0 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: 189a9fb785bca2db1aca3c7d1c533d19d467577612c0b896ee77fac7e1ba5393; weights_sha256: 1fa921a8f77a91b3f3b0895bc067454bfb625c8ed9cf85b0fc9f41723654f162; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-scheduler-run-greedy-py-cpu"></a>

### l2:official:example:examples/scheduler/run_greedy.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/scheduler |
| case_id | official:example:examples/scheduler/run_greedy.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | exact |
| precision | — |
| max_abs_diff_outputs | 0.0 |
| max_rel_diff_outputs | 0.0 |
| max_abs_diff_gradients | 0.0 |
| max_rel_diff_gradients | 0.0 |
| max_error_ratio_outputs | 0.0 |
| max_error_ratio_gradients | 0.0 |
| compared_tensors | 5 |
| gradient_count | — |
| model_class | — |
| parameters | — |
| digests | — |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-test-tests-utils-test-model-output-py-cpu"></a>

### l2:official:test:tests/utils/test_model_output.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | unit-tests |
| case_id | official:test:tests/utils/test_model_output.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 7543 32-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | exact |
| precision | — |
| max_abs_diff_outputs | 0.0 |
| max_rel_diff_outputs | 0.0 |
| max_abs_diff_gradients | 0.0 |
| max_rel_diff_gradients | 0.0 |
| max_error_ratio_outputs | 0.0 |
| max_error_ratio_gradients | 0.0 |
| compared_tensors | 4 |
| gradient_count | — |
| model_class | — |
| parameters | — |
| digests | — |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda"></a>

### l2:official:example:examples/pytorch/audio-classification/run_audio_classification.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/audio-classification |
| case_id | official:example:examples/pytorch/audio-classification/run_audio_classification.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 7.078051567077637e-08 |
| max_rel_diff_outputs | 2.7070860256372444e-06 |
| max_abs_diff_gradients | 0.01953125 |
| max_rel_diff_gradients | 320.14213502407074 |
| max_error_ratio_outputs | 1.281575992039983e-05 |
| max_error_ratio_gradients | 0.003260692353676431 |
| compared_tensors | 46 |
| gradient_count | 43 |
| model_class | ASTForAudioClassification |
| parameters | 43 |
| digests | config_sha256: 9cf1d44637885cb3eff7e98b2f99f678e83ff691870ac9a581e56b19559ac4e0; weights_sha256: 06339e691c48e3e13985462fa22f795ef75e6797b53a68de759783d9a1886cf5; inputs_sha256: 0b1366196d7b5c6141eaa951e6141263402d003273c0aa4412778015206eafcf |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda"></a>

### l2:official:example:examples/pytorch/contrastive-image-text/run_clip.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/contrastive-image-text |
| case_id | official:example:examples/pytorch/contrastive-image-text/run_clip.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 7.152557373046875e-07 |
| max_rel_diff_outputs | 3.6060248884666156e-05 |
| max_abs_diff_gradients | 1.71661376953125e-05 |
| max_rel_diff_gradients | 6053.59673500061 |
| max_error_ratio_outputs | 2.4305465254000617e-05 |
| max_error_ratio_gradients | 0.0008749836781890798 |
| compared_tensors | 84 |
| gradient_count | 78 |
| model_class | CLIPModel |
| parameters | 80 |
| digests | config_sha256: b5891a7d8b0c2a692a1ddb8f82be10c57329c946f70baf95585cc44a01392109; weights_sha256: 76f3445171dc56f877646ca91bfe85357595243d679f61dd6dd407da30ed1921; inputs_sha256: 7fcaf0337bde2eed5fd70c8b45239cc9859a8fc8f5721c4309a8854c82ad4b53 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda"></a>

### l2:official:example:examples/pytorch/image-classification/run_image_classification.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/image-classification |
| case_id | official:example:examples/pytorch/image-classification/run_image_classification.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 5.960464477539063e-08 |
| max_rel_diff_outputs | 1.3855152691699893e-06 |
| max_abs_diff_gradients | 9.5367431640625e-07 |
| max_rel_diff_gradients | 232.83064365386963 |
| max_error_ratio_outputs | 9.06578297903908e-06 |
| max_error_ratio_gradients | 0.00013515285111697075 |
| compared_tensors | 43 |
| gradient_count | 40 |
| model_class | ViTForImageClassification |
| parameters | 40 |
| digests | config_sha256: f8ffb21ffe1206b27ae0586f41df558a7c1c4cc091646e82fc841d95c13cd270; weights_sha256: f6298f2cc0fd703c271791119f03419846d62d56ff0327c1451d9b9ae7cd3559; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda"></a>

### l2:official:example:examples/pytorch/image-pretraining/run_mae.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/image-pretraining |
| case_id | official:example:examples/pytorch/image-pretraining/run_mae.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.5795230865478516e-06 |
| max_rel_diff_outputs | 0.00017224577726843545 |
| max_abs_diff_gradients | 0.46875 |
| max_rel_diff_gradients | 5122.274160385132 |
| max_error_ratio_outputs | 0.0002871877582425003 |
| max_error_ratio_gradients | 0.006716538898024411 |
| compared_tensors | 41 |
| gradient_count | 38 |
| model_class | ViTMAEModel |
| parameters | 38 |
| digests | config_sha256: f4ed06745d89a29376abd42b492822eaa572eac256f9114ef41eddfae0e67fd1; weights_sha256: 8216ffd0a5033372c8cd1564e4d04005c02923bb49f328943a99c363b64b785d; inputs_sha256: 5421ed4db0bc5571928171968457375267848601523d15ea64da3c00a107e046 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-language-modeling-run-mlm-py-cuda"></a>

### l2:official:example:examples/pytorch/language-modeling/run_mlm.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/language-modeling |
| case_id | official:example:examples/pytorch/language-modeling/run_mlm.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.4901161193847656e-07 |
| max_rel_diff_outputs | 0.00014858696234660223 |
| max_abs_diff_gradients | 1.2874603271484375e-05 |
| max_rel_diff_gradients | 494.76511776447296 |
| max_error_ratio_outputs | 2.2808713823651117e-05 |
| max_error_ratio_gradients | 0.0008355587046834736 |
| compared_tensors | 44 |
| gradient_count | 42 |
| model_class | BertForMaskedLM |
| parameters | 44 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: e6880def273f3902854429ebc06f6722c0b23b35d350393c0d7ce4f69ae7102a; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda"></a>

### l2:official:example:examples/pytorch/multiple-choice/run_swag.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/multiple-choice |
| case_id | official:example:examples/pytorch/multiple-choice/run_swag.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.1175870895385742e-08 |
| max_rel_diff_outputs | 6.2844694882391115e-06 |
| max_abs_diff_gradients | 1.1920928955078125e-07 |
| max_rel_diff_gradients | 3.5 |
| max_error_ratio_outputs | 2.057957940196483e-06 |
| max_error_ratio_gradients | 1.4927885118626587e-05 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForMultipleChoice |
| parameters | 43 |
| digests | config_sha256: e1903336a41d5afe1403b2e88728f084c3575be4f7959118c1c40c5a935f4307; weights_sha256: beffcd01024292e1571a9c6866e48853656880af3bdc1ebffb9e76f78ca09687; inputs_sha256: 62f7ee3e293cea3d08cb63db30704119e22a190a32b019873e7f10a08e633084 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda"></a>

### l2:official:example:examples/pytorch/object-detection/run_object_detection.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/object-detection |
| case_id | official:example:examples/pytorch/object-detection/run_object_detection.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.1548399925231934e-07 |
| max_rel_diff_outputs | 1.5726765195754455e-05 |
| max_abs_diff_gradients | 0.046875 |
| max_rel_diff_gradients | 314.22332185886404 |
| max_error_ratio_outputs | 2.0807279906113796e-05 |
| max_error_ratio_gradients | 0.06755682721347957 |
| compared_tensors | 115 |
| gradient_count | 111 |
| model_class | DetrForObjectDetection |
| parameters | 197 |
| digests | config_sha256: 62f00826ef79bfbc72c9b841614234e72acb5e6256e983993020cd7e08eb515d; weights_sha256: 851a90823c81790259ceae2aad1017efebc991d157a2bf06723ece4c0a3261fd; inputs_sha256: 2abc3065a01c1b58c9d12d926ee1fa5e3d4f1d7b828a43ecce6da1709ba8ff87 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-question-answering-run-qa-py-cuda"></a>

### l2:official:example:examples/pytorch/question-answering/run_qa.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/question-answering |
| case_id | official:example:examples/pytorch/question-answering/run_qa.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 5.960464477539063e-08 |
| max_rel_diff_outputs | 3.901746226523681e-06 |
| max_abs_diff_gradients | 8.344650268554688e-07 |
| max_rel_diff_gradients | 35.4702933691442 |
| max_error_ratio_outputs | 6.379418668456476e-06 |
| max_error_ratio_gradients | 6.566841913787872e-05 |
| compared_tensors | 42 |
| gradient_count | 39 |
| model_class | BertForQuestionAnswering |
| parameters | 41 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: bc674e2a5b78cdc52853bfd14556e94212eefa6d7f7a9bed5ed08f27433d188d; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda"></a>

### l2:official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/semantic-segmentation |
| case_id | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 8.149072527885437e-10 |
| max_rel_diff_outputs | 6.664419088769678e-05 |
| max_abs_diff_gradients | 9.5367431640625e-07 |
| max_rel_diff_gradients | 0.8666666666666667 |
| max_error_ratio_outputs | 1.6247261283593157e-07 |
| max_error_ratio_gradients | 1.0684043765262156e-05 |
| compared_tensors | 124 |
| gradient_count | 121 |
| model_class | SegformerForSemanticSegmentation |
| parameters | 124 |
| digests | config_sha256: f651b9c619a96552de8ffb84cef049bdb81905fe85fbbdf3b98dfd048565ff58; weights_sha256: ce15437b2c025f876b81bc45a08d114d3dfd4d5016d261f728ebac2af25fe6db; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda"></a>

### l2:official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/speech-recognition |
| case_id | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 3.5762786865234375e-07 |
| max_rel_diff_outputs | 0.0008734211233539371 |
| max_abs_diff_gradients | 1.71661376953125e-05 |
| max_rel_diff_gradients | 10.5 |
| max_error_ratio_outputs | 3.1193590556531795e-05 |
| max_error_ratio_gradients | 0.0008313422174052271 |
| compared_tensors | 92 |
| gradient_count | 89 |
| model_class | WhisperForConditionalGeneration |
| parameters | 89 |
| digests | config_sha256: 6b9d4627a097a10eb0f2904e230eea717e313a9b7b9986ba482ddeb67350b9dc; weights_sha256: e7ec5d3920b9e3402c928865304d4224271b9b530fb1ca6ae9ad6f47fcca43b8; inputs_sha256: 256ed912914053778e91c3ef7ffa217687c781573b735d219dc572dddbe07697 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-summarization-run-summarization-py-cuda"></a>

### l2:official:example:examples/pytorch/summarization/run_summarization.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/summarization |
| case_id | official:example:examples/pytorch/summarization/run_summarization.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 9.5367431640625e-07 |
| max_rel_diff_outputs | 0.0006834347235464356 |
| max_abs_diff_gradients | 1.71661376953125e-05 |
| max_rel_diff_gradients | 0.06666666666666667 |
| max_error_ratio_outputs | 0.0001273379783398099 |
| max_error_ratio_gradients | 0.0013523380674737037 |
| compared_tensors | 49 |
| gradient_count | 47 |
| model_class | T5ForConditionalGeneration |
| parameters | 47 |
| digests | config_sha256: e235d461ad972920bca6d97b5912e3f40519132fc64c54ba54b29cf3274fdaa7; weights_sha256: 684e9ff5bf041525a2326bcf1f9635da8871e41f94422a298f0ff5a460db3d2f; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-text-classification-run-classification-py-cuda"></a>

### l2:official:example:examples/pytorch/text-classification/run_classification.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/text-classification |
| case_id | official:example:examples/pytorch/text-classification/run_classification.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 7.450580596923828e-09 |
| max_rel_diff_outputs | 3.2986522095148655e-05 |
| max_abs_diff_gradients | 8.940696716308594e-08 |
| max_rel_diff_gradients | 4.334310688136611 |
| max_error_ratio_outputs | 1.2716707316893275e-06 |
| max_error_ratio_gradients | 9.13094313000257e-06 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForSequenceClassification |
| parameters | 43 |
| digests | config_sha256: 0a2a48d022ac0e531e4e9701dcff99594e09c8849388941a9badf5d719a573f7; weights_sha256: 6ffc443c840f72e82dac1ce11fcf6e0d32bf2596da856d367a46313aec54df9f; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-text-generation-run-generation-py-cuda"></a>

### l2:official:example:examples/pytorch/text-generation/run_generation.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/text-generation |
| case_id | official:example:examples/pytorch/text-generation/run_generation.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.341104507446289e-07 |
| max_rel_diff_outputs | 0.0008464449312885879 |
| max_abs_diff_gradients | 1.9073486328125e-05 |
| max_rel_diff_gradients | 18626.45149230957 |
| max_error_ratio_outputs | 1.947877090847791e-05 |
| max_error_ratio_gradients | 0.0009945366785127036 |
| compared_tensors | 30 |
| gradient_count | 28 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: c7bdd20d7b75696b166ab9de430639f70eabc30ab6112f73ea3a1c149520b981; weights_sha256: 24a576b1d57abd332b5c7260ba0fb08b6316a5b68eeb0ee003f9a64284031e2d; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-token-classification-run-ner-py-cuda"></a>

### l2:official:example:examples/pytorch/token-classification/run_ner.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/token-classification |
| case_id | official:example:examples/pytorch/token-classification/run_ner.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 5.960464477539063e-08 |
| max_rel_diff_outputs | 3.889499324199492e-05 |
| max_abs_diff_gradients | 3.814697265625e-06 |
| max_rel_diff_gradients | 221.9167072325945 |
| max_error_ratio_outputs | 6.798637142478964e-06 |
| max_error_ratio_gradients | 0.00015480560216142396 |
| compared_tensors | 41 |
| gradient_count | 39 |
| model_class | BertForTokenClassification |
| parameters | 41 |
| digests | config_sha256: 61aa00983b2ec7476bcf2e2891250d6c36fe8e47df8fe92905068918472262c7; weights_sha256: 4896d9c9cf004ce292b641c9efc3d643caa2bf24fae2aaf0ac19e00ee791b351; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-translation-run-translation-py-cuda"></a>

### l2:official:example:examples/pytorch/translation/run_translation.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/translation |
| case_id | official:example:examples/pytorch/translation/run_translation.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.1920928955078125e-07 |
| max_rel_diff_outputs | 0.0007736943907156673 |
| max_abs_diff_gradients | 4.76837158203125e-06 |
| max_rel_diff_gradients | 523.8689482212067 |
| max_error_ratio_outputs | 1.4921346210602164e-05 |
| max_error_ratio_gradients | 0.00021454068056022578 |
| compared_tensors | 87 |
| gradient_count | 85 |
| model_class | MarianMTModel |
| parameters | 88 |
| digests | config_sha256: 7ee17db7e1be6f9d1a67ce767241389ee09d608b37f8b3db71e56df2364469f7; weights_sha256: 1724f5b2e7b3b05f26da01e4b55e7e5c8a32450b52ec608eb492a100bdd51209; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu></a>

### l2:official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cpu

| Field | Recorded value |
|---|---|
| level | L1 |
| l2_result | fail |
| task | examples/pytorch/instance-segmentation |
| case_id | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py |
| backend_pair | torch, jittor |
| device | cpu |
| dtype | float32 |
| seed | 0 |
| error | provenance failed: same_gradient_inventory; 4 reference gradient(s) missing in candidate: model.pixel_level_module.encoder.swin.encoder.layers.0.blocks.0.attention.relative_position_bias.relative_position_bias_table, model.pixel_level_module.encoder.swin.encoder.layers.1.blocks.0.attention.relative_position_bias.relative_position_bias_table, model.pixel_level_module.encoder.swin.encoder.layers.2.blocks.0.attention.relative_position_bias.relative_position_bias_table; tensor key sets differ |
| finding | scaled_dot_product_attention backward returns no attn_mask gradient, so Swin's relative_position_bias_table parameters have grad=None (157 of 161 gradients compared). |
| fix_pr | https://github.com/uyzhang/jittor/pull/12 |
| fixed_in | af322e09b071f16dc975e248697771dc3630a224 |
| fix_status | verified fixed on CPU in the af322e0 preview build; cuda is blocked by the new in-place version guard (upstream commit 8ceccd97) rather than by this finding, so the CUDA L2 claim remains L1 |
| fix_verification | cpu: passed: True; preview_commit: af322e09b071f16dc975e248697771dc3630a224; tolerance: atol: 0.0001; rtol: 0.001; max_abs_diff_outputs: 2.2351741790771484e-07; max_rel_diff_outputs: 0.055456348928003024; max_abs_diff_gradients: 5.53131103515625e-05; max_rel_diff_gradients: 1527.9510989785194; max_error_ratio_outputs: 0.001585449910745583; max_error_ratio_gradients: 0.07570829464083717; compared_tensors: 165; gradient_count: 161; input_gradient_count: 1; hardware: AMD EPYC 7763 64-Core Processor; device: cpu; report: preview-af322e0-report-cpu.json; report_sha256: 04822a0da9d0f2d94c0cabb4e6f6ea6604c37abd09ccffbc016f05a53ce5da37; cuda: passed: False; preview_commit: af322e09b071f16dc975e248697771dc3630a224; tolerance: atol: 0.005; rtol: 0.02; max_abs_diff_outputs: —; max_rel_diff_outputs: —; max_abs_diff_gradients: —; max_rel_diff_gradients: —; max_error_ratio_outputs: —; max_error_ratio_gradients: —; compared_tensors: —; gradient_count: —; input_gradient_count: —; hardware: NVIDIA GeForce RTX 4090; device: cuda; report: preview-af322e0-report-cuda.json; report_sha256: 476929d36c0b26acf3de9504919599f310318cfe7b7afb6f3c00af0d5aa2d4f6; error: JittorError: one of the variables needed for gradient computation has been modified by an inplace operation; saved Var 69334 read by cublas_matmul (op.cc:67) |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu></a>

### l2:official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py:cpu

| Field | Recorded value |
|---|---|
| level | L1 |
| l2_result | fail |
| task | examples/pytorch/speech-pretraining |
| case_id | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py |
| backend_pair | torch, jittor |
| device | cpu |
| dtype | float32 |
| seed | 0 |
| error | TypeError: int() argument must be a string, a bytes-like object or a real number, not 'jittor_core.NanoVector' |
| finding | Tensor.expand rejects Jittor's own Var.shape (NanoVector) as a single size argument, so the Wav2Vec2 pretraining perplexity path raises TypeError before any comparison. |
| fix_pr | https://github.com/uyzhang/jittor/pull/11 |
| fixed_in | af322e09b071f16dc975e248697771dc3630a224 |
| fix_status | the Tensor.expand failure is fixed in af322e0: the forward pass now matches the oracle, but backward is blocked by a new integration-head regression in the in-place version guard (commit 8ceccd97); it remains a finding |
| fix_verification | cpu: passed: False; preview_commit: af322e09b071f16dc975e248697771dc3630a224; tolerance: atol: 0.0001; rtol: 0.001; max_abs_diff_outputs: —; max_rel_diff_outputs: —; max_abs_diff_gradients: —; max_rel_diff_gradients: —; max_error_ratio_outputs: —; max_error_ratio_gradients: —; compared_tensors: —; gradient_count: —; input_gradient_count: —; hardware: AMD EPYC 7763 64-Core Processor; device: cpu; report: preview-af322e0-report-cpu.json; report_sha256: 04822a0da9d0f2d94c0cabb4e6f6ea6604c37abd09ccffbc016f05a53ce5da37; error: JittorError: one of the variables needed for gradient computation has been modified by an inplace operation; saved Var 95780 read by binary (op.cc:67); forward_only: passed: True; tolerance: atol: 0.0001; rtol: 0.001; max_abs_diff: 1.1175870895385742e-06; max_error_ratio: 0.0055820451691477235; outputs: out::codevector_perplexity: max_abs_diff: 0.0; max_error_ratio: 0.0; out::contrastive_loss: max_abs_diff: 9.5367431640625e-07; max_error_ratio: 0.0003394831728545453; out::diversity_loss: max_abs_diff: 0.0; max_error_ratio: 0.0; out::loss: max_abs_diff: 9.5367431640625e-07; max_error_ratio: 0.00028878849285285304; out::projected_quantized_states: max_abs_diff: 0.0; max_error_ratio: 0.0; out::projected_states: max_abs_diff: 1.1175870895385742e-06; max_error_ratio: 0.0055820451691477235; reference_npz: /home/yizhang/.local/state/jittor-transformers/l2/work-af322e0/torch/examples__pytorch__speech-pretraining.npz; candidate_npz: /home/yizhang/.local/state/jittor-transformers/l2/work-af322e0-forward/jittor/examples__pytorch__speech-pretraining.npz; cuda: passed: False; preview_commit: af322e09b071f16dc975e248697771dc3630a224; tolerance: atol: 0.005; rtol: 0.02; max_abs_diff_outputs: —; max_rel_diff_outputs: —; max_abs_diff_gradients: —; max_rel_diff_gradients: —; max_error_ratio_outputs: —; max_error_ratio_gradients: —; compared_tensors: —; gradient_count: —; input_gradient_count: —; hardware: NVIDIA GeForce RTX 4090; device: cuda; report: preview-af322e0-report-cuda.json; report_sha256: 476929d36c0b26acf3de9504919599f310318cfe7b7afb6f3c00af0d5aa2d4f6; error: JittorError: one of the variables needed for gradient computation has been modified by an inplace operation; saved Var 82227 read by binary (op.cc:67) |
| oracle | backend: torch; torch: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7543 32-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e |
| candidate | backend: jittor; torch_api: 2.11.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: AMD EPYC 7543 32-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | a261beb736bad28ea5e09bda5c7228621e2044fd4fcdcdc992e3a1566a481686 |

<a id="execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda></a>

### l2:official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cuda

| Field | Recorded value |
|---|---|
| level | L1 |
| l2_result | fail |
| task | examples/pytorch/instance-segmentation |
| case_id | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py |
| backend_pair | torch, jittor |
| device | cuda |
| dtype | float32 |
| seed | 0 |
| error | provenance failed: same_gradient_inventory; 4 reference gradient(s) missing in candidate: model.pixel_level_module.encoder.swin.encoder.layers.0.blocks.0.attention.relative_position_bias.relative_position_bias_table, model.pixel_level_module.encoder.swin.encoder.layers.1.blocks.0.attention.relative_position_bias.relative_position_bias_table, model.pixel_level_module.encoder.swin.encoder.layers.2.blocks.0.attention.relative_position_bias.relative_position_bias_table; tensor key sets differ |
| finding | scaled_dot_product_attention backward returns no attn_mask gradient, so Swin's relative_position_bias_table parameters have grad=None (157 of 161 gradients compared). |
| fix_pr | https://github.com/uyzhang/jittor/pull/12 |
| fixed_in | af322e09b071f16dc975e248697771dc3630a224 |
| fix_status | verified fixed on CPU in the af322e0 preview build; cuda is blocked by the new in-place version guard (upstream commit 8ceccd97) rather than by this finding, so the CUDA L2 claim remains L1 |
| fix_verification | cpu: passed: True; preview_commit: af322e09b071f16dc975e248697771dc3630a224; tolerance: atol: 0.0001; rtol: 0.001; max_abs_diff_outputs: 2.2351741790771484e-07; max_rel_diff_outputs: 0.055456348928003024; max_abs_diff_gradients: 5.53131103515625e-05; max_rel_diff_gradients: 1527.9510989785194; max_error_ratio_outputs: 0.001585449910745583; max_error_ratio_gradients: 0.07570829464083717; compared_tensors: 165; gradient_count: 161; input_gradient_count: 1; hardware: AMD EPYC 7763 64-Core Processor; device: cpu; report: preview-af322e0-report-cpu.json; report_sha256: 04822a0da9d0f2d94c0cabb4e6f6ea6604c37abd09ccffbc016f05a53ce5da37; cuda: passed: False; preview_commit: af322e09b071f16dc975e248697771dc3630a224; tolerance: atol: 0.005; rtol: 0.02; max_abs_diff_outputs: —; max_rel_diff_outputs: —; max_abs_diff_gradients: —; max_rel_diff_gradients: —; max_error_ratio_outputs: —; max_error_ratio_gradients: —; compared_tensors: —; gradient_count: —; input_gradient_count: —; hardware: NVIDIA GeForce RTX 4090; device: cuda; report: preview-af322e0-report-cuda.json; report_sha256: 476929d36c0b26acf3de9504919599f310318cfe7b7afb6f3c00af0d5aa2d4f6; error: JittorError: one of the variables needed for gradient computation has been modified by an inplace operation; saved Var 69334 read by cublas_matmul (op.cc:67) |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; compat_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

<a id="execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda></a>

### l2:official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py:cuda

| Field | Recorded value |
|---|---|
| level | L1 |
| l2_result | fail |
| task | examples/pytorch/speech-pretraining |
| case_id | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py |
| backend_pair | torch, jittor |
| device | cuda |
| dtype | float32 |
| seed | 0 |
| error | TypeError: int() argument must be a string, a bytes-like object or a real number, not 'jittor_core.NanoVector' |
| finding | Tensor.expand rejects Jittor's own Var.shape (NanoVector) as a single size argument, so the Wav2Vec2 pretraining perplexity path raises TypeError before any comparison. |
| fix_pr | https://github.com/uyzhang/jittor/pull/11 |
| fixed_in | af322e09b071f16dc975e248697771dc3630a224 |
| fix_status | the Tensor.expand failure is fixed in af322e0: the forward pass now matches the oracle, but backward is blocked by a new integration-head regression in the in-place version guard (commit 8ceccd97); it remains a finding |
| fix_verification | cpu: passed: False; preview_commit: af322e09b071f16dc975e248697771dc3630a224; tolerance: atol: 0.0001; rtol: 0.001; max_abs_diff_outputs: —; max_rel_diff_outputs: —; max_abs_diff_gradients: —; max_rel_diff_gradients: —; max_error_ratio_outputs: —; max_error_ratio_gradients: —; compared_tensors: —; gradient_count: —; input_gradient_count: —; hardware: AMD EPYC 7763 64-Core Processor; device: cpu; report: preview-af322e0-report-cpu.json; report_sha256: 04822a0da9d0f2d94c0cabb4e6f6ea6604c37abd09ccffbc016f05a53ce5da37; error: JittorError: one of the variables needed for gradient computation has been modified by an inplace operation; saved Var 95780 read by binary (op.cc:67); forward_only: passed: True; tolerance: atol: 0.0001; rtol: 0.001; max_abs_diff: 1.1175870895385742e-06; max_error_ratio: 0.0055820451691477235; outputs: out::codevector_perplexity: max_abs_diff: 0.0; max_error_ratio: 0.0; out::contrastive_loss: max_abs_diff: 9.5367431640625e-07; max_error_ratio: 0.0003394831728545453; out::diversity_loss: max_abs_diff: 0.0; max_error_ratio: 0.0; out::loss: max_abs_diff: 9.5367431640625e-07; max_error_ratio: 0.00028878849285285304; out::projected_quantized_states: max_abs_diff: 0.0; max_error_ratio: 0.0; out::projected_states: max_abs_diff: 1.1175870895385742e-06; max_error_ratio: 0.0055820451691477235; reference_npz: /home/yizhang/.local/state/jittor-transformers/l2/work-af322e0/torch/examples__pytorch__speech-pretraining.npz; candidate_npz: /home/yizhang/.local/state/jittor-transformers/l2/work-af322e0-forward/jittor/examples__pytorch__speech-pretraining.npz; cuda: passed: False; preview_commit: af322e09b071f16dc975e248697771dc3630a224; tolerance: atol: 0.005; rtol: 0.02; max_abs_diff_outputs: —; max_rel_diff_outputs: —; max_abs_diff_gradients: —; max_rel_diff_gradients: —; max_error_ratio_outputs: —; max_error_ratio_gradients: —; compared_tensors: —; gradient_count: —; input_gradient_count: —; hardware: NVIDIA GeForce RTX 4090; device: cuda; report: preview-af322e0-report-cuda.json; report_sha256: 476929d36c0b26acf3de9504919599f310318cfe7b7afb6f3c00af0d5aa2d4f6; error: JittorError: one of the variables needed for gradient computation has been modified by an inplace operation; saved Var 82227 read by binary (op.cc:67) |
| oracle | backend: torch; torch: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e |
| candidate | backend: jittor; torch_api: 2.11.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 3b47a65fd3d761972c1fb445da8e8f1a0bc64c1c; framework_payload_sha256: jittor: ce76305fa319cb1aeb01fdd68e4c0b543f675a7ad935e98396c3b7f2eb845bba; jittor-compat: 6d03ae6f556ae6ba7461f63e8f52b8051d522cb9ace99493510b883e467a7987; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 6fc2c0f40fd1f2a6e4e518c4a63860095382ef1ab5321bb4958bf2b8a95a69ab |

## Unit tests and current acceptance

Recorded host: 132 passed, 0 skipped. Controlled fixtures, package/import boundaries and tool negative tests only; no numerical or device acceptance.

Official candidate records: 38; recorded node executions: 54.

Native reference only: 9 official nodes passed.

Run `python tools/run_host_tests.py`; use [testing and reproduction commands](testing.en.md) for official executions and their limits.
