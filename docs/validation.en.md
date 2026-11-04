# Validation records

[中文](validation.md) · [English](validation.en.md)

Unit tests first; then common workflows, extensions, scaling and specialized tasks.

Generated from the same scope and evidence as the support matrix. Each task has a stable section.

[Support matrix](support.en.md) · [Testing](testing.en.md)

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:test:tests/utils/test_model_output.py; scope: Declared representative scope: the 9 selected official node(s) tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238. Other corpus modules are outside this declared scope and are not claimed.; test_nodes: tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-utils-test-model-output-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:test:tests/utils/test_model_output.py; scope: Declared representative scope: the 9 selected official node(s) tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-test-tests-utils-test-model-output-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-text-generation"></a>

## Text generation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-generation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-generation/run_generation.py; scope: Declared representative scope: official node(s) tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/text-generation/run_generation.py; scope: Declared representative scope: official node(s) tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-language-modeling"></a>

## Language modeling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/language-modeling/run_mlm.py; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/language-modeling/run_mlm.py; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-continuous-batching-simple-py"></a>
<a id="examples-pytorch-transformers-serve-cb-eval-job-py"></a>
<a id="examples-pytorch-continuous-batching-py"></a>

## Continuous batching inference

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/continuous_batching.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/continuous_batching.py; scope: Declared representative scope: the documented continuous_batching.py generate_batch workflow (model.generate_batch + ContinuousBatchingConfig + GenerationConfig) with Qwen3-0.6B and two fixed prompts, exit 0, 8 tokens per request, executed under Slurm on cscg-qh04. Runtime pin: merged compat branch 2.0-refactor-zy at c1817bfd2238 (Jittor/jittor#18064, #18071, #18072, #18078). Other configurations are outside this declared scope. Fallback counters were not instrumented for this manual run.; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-continuous-batching-example-cpu) | Other configurations |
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
| CPU | official:example:examples/quantization/custom_quantization.py; scope: L1 workflow acceptance: official example examples/quantization/custom_quantization.py with a custom quantizer + from_pretrained(quantization_config=CustomConfig()) + generate(), model checkpoint Qwen3-0.6B (Hub id substituted), exit 0. Official hqq unit nodes need RUN_SLOW/accelerator and are outside this declared scope. Out-of-scope observation: the bitsandbytes backend cannot import under the frontend (module torch.library has no attribute define). Framework pin integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238. Fallback counters were not instrumented for this manual run.; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-quantization-example-cpu) | Other configurations |
| CPU | official:example:examples/quantization/custom_quantization_int8_example.py; scope: Variant outside the declared representative scope; the quantization task declares the custom_quantization.py workflow. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-text-classification"></a>

## Text classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-classification/run_classification.py; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-classification-run-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/text-classification/run_classification.py; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-classification-run-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-question-answering"></a>

## Question answering

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/question-answering/run_qa.py; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-question-answering-run-qa-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/question-answering/run_qa.py; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-question-answering-run-qa-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-summarization"></a>

## Summarization

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/summarization)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/summarization/run_summarization.py; scope: Declared representative scope: official node(s) tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-summarization-run-summarization-py-cpu) | Other configurations |
| CPU | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; scope: Variant outside the declared representative scope: the summarization task declares the run_summarization.py workflow. This no-trainer script has no official test mapping (official_paths is empty) and needs an external summarization corpus that is not available offline. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization.py; scope: Declared representative scope: official node(s) tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism, executed on Jittor CUDA (RTX 4090) under the guarded runner, exit 0. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238. The earlier CUDA-13 cub::CountingInputIterator build failure does not occur with the jtcuda nvcc 12.2 toolchain this runtime uses. Other configurations are outside this declared scope.; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-summarization-run-summarization-py-cuda) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; scope: Variant outside the declared representative scope: the summarization task declares the run_summarization.py workflow. This no-trainer script has no official test mapping (official_paths is empty) and needs an external summarization corpus that is not available offline. | Not applicable | — | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-translation"></a>

## Translation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/translation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/translation/run_translation.py; scope: Declared representative scope: official node(s) tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-translation-run-translation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/translation/run_translation.py; scope: Declared representative scope: official node(s) tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-translation-run-translation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-token-classification"></a>

## Token classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/token-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/token-classification/run_ner.py; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-token-classification-run-ner-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/token-classification/run_ner.py; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-token-classification-run-ner-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-image-classification"></a>

## Image classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-classification/run_image_classification.py; scope: Declared representative scope: official node(s) tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/image-classification/run_image_classification.py; scope: Declared representative scope: official node(s) tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-recognition"></a>

## Speech recognition

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; scope: Declared representative scope: official node(s) tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; scope: Declared representative scope: official node(s) tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-contrastive-image-text"></a>

## Contrastive image-text learning

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/contrastive-image-text)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/contrastive-image-text/run_clip.py; scope: Declared representative scope: official node(s) tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/contrastive-image-text/run_clip.py; scope: Declared representative scope: official node(s) tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-object-detection"></a>

## Object detection

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/object-detection)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/object-detection/run_object_detection.py; scope: Declared representative scope: official node(s) tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/object-detection/run_object_detection.py; scope: Declared representative scope: official node(s) tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-semantic-segmentation"></a>

## Semantic segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/semantic-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; scope: Declared representative scope: official node(s) tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; scope: Declared representative scope: official node(s) tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-instance-segmentation"></a>

## Instance segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/instance-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; scope: Declared representative scope: official node(s) tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; scope: Declared representative scope: official node(s) tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-audio-classification"></a>

## Audio classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/audio-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/audio-classification/run_audio_classification.py; scope: Declared representative scope: official node(s) tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/audio-classification/run_audio_classification.py; scope: Declared representative scope: official node(s) tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-multiple-choice"></a>

## Multiple choice

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/multiple-choice)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/multiple-choice/run_swag.py; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/multiple-choice/run_swag.py; scope: Declared representative scope: official node(s) tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-training"></a>

## Distributed training

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/training)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/training/distributed_training.py; scope: The official example uses NCCL point-to-point send/recv, which requires Jittor CUDA; the declared scope is the two-rank CUDA workflow. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/training/distributed_training.py; scope: Declared representative scope: official examples/training/distributed_training.py, two ranks under jittor.distributed.launch with NCCL point-to-point send/recv (torch.distributed bindings), exit 0. Runtime pin: integration fork uyzhang/jittor at c1817bfd2238 (NCCL p2p). The NCCL point-to-point workflow requires Jittor CUDA, so the CPU cell is not applicable for this declared scope. Other configurations are outside this declared scope.; hardware: NVIDIA GeForce RTX 4090 — AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-distributed-training-example-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-context-parallel-py"></a>

## Context parallelism

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/context_parallel.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/context_parallel.py; scope: The official example hardcodes device="cuda" and initializes a CUDA device mesh (init_device_mesh("cuda", ...)); its declared scope is the CUDA workflow, so the CPU cell is not applicable. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/context_parallel.py; scope: Declared representative scope: official examples/pytorch/context_parallel.py with Qwen2.5-Coder-0.5B-Instruct, one rank (job 154590) under jtrun/NCCL, DDP, shift_labels loss, backward and Adam step, exit 0. APPROXIMATE fidelity: Jittor implements context parallelism as sequence sharding with a differentiable all-gather of the K/V shards and an offset causal mask; values match full-sequence attention up to floating point, but the communication plan is all-gather rather than ring rotation, enable_load_balance is accepted without being applied, and explicit attention masks are refused. Not PyTorch ring attention. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238 (torch.distributed.tensor.experimental.context_parallel, get_node_local_rank and NCCL point-to-point). Out-of-scope observation: the two-rank variant (job 154591) stops at DDP construction because model.rotary_emb.inv_freq and original_inv_freq stay on CPU under device_map="cuda", so the rank-0 buffer broadcast reaches nccl_broadcast with a CPU tensor; the context-parallel kernels themselves are exercised by the two-rank compat tests. Other configurations are outside this declared scope.; hardware: NVIDIA GeForce RTX 4090 — AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-context-parallel-example-cuda) | Other configurations |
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
| CPU | official:example:examples/pytorch/image-pretraining/run_mae.py; scope: Declared representative scope: official node(s) tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/image-pretraining/run_mae.py; scope: Declared representative scope: official node(s) tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-pretraining"></a>

## Speech pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; test_nodes: tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; scope: Declared representative scope: official node(s) tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism, executed on Jittor CUDA (RTX 4090) under the guarded runner, exit 0. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, which contains the typed-constructor fix (Jittor/jittor#18084) that previously blocked this node. Other configurations are outside this declared scope.; test_nodes: tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-scheduler"></a>

## Training with GreedyLR learning-rate scheduling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/scheduler)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/scheduler/run_greedy.py; scope: Declared representative scope: official node(s) tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, Jittor/jittor#18071, Jittor/jittor#18072, Jittor/jittor#18078 (torch.randint signatures) and Jittor/jittor#18084 (typed constructors). Other configurations are outside this declared scope and are not claimed.; test_nodes: tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-example-examples-scheduler-run-greedy-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/scheduler/run_greedy.py; scope: Declared representative scope: official node(s) tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params. Runtime pin: integration fork uyzhang/jittor 2.0-refactor-zy at c1817bfd2238, containing Jittor/jittor#18064, #18071, #18072 and #18078 (torch.randint signatures). Device: NVIDIA GeForce RTX 4090 via Slurm s2.; test_nodes: tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-example-examples-scheduler-run-greedy-py-cuda) | Other configurations |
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
| CPU | official:example:examples/pytorch/xla_spawn.py; scope: Declared representative scope: official examples/pytorch/xla_spawn.py launcher with a local XLA-style training script, 1 emulated core on Jittor CPU, exit 0, rendezvous and mesh_reduce over filesystem exchanges. APPROXIMATE fidelity: Jittor torch_xla emulation, not TPU/XLA. Processes map to Jittor CUDA/CPU devices; execution is eager Jittor; collectives and rendezvous are filesystem exchanges; no SPMD, no XLA FSDP, no XLA metrics. Real torch_xla is not used: the official wheel requires libtorch and is incompatible with the frontend. Runtime pin: merged compat branch 2.0-refactor-zy at c1817bfd2238 (contains the Jittor/jittor#18095 torch_xla emulation). Other configurations are outside this declared scope.; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-xla-spawn-example-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/xla_spawn.py; scope: Declared representative scope: official examples/pytorch/xla_spawn.py launcher with a local XLA-style training script, 1 and 2 emulated cores on Jittor CUDA, exit 0, rendezvous and mesh_reduce over filesystem exchanges. APPROXIMATE fidelity: Jittor torch_xla emulation, not TPU/XLA. Processes map to Jittor CUDA/CPU devices; execution is eager Jittor; collectives and rendezvous are filesystem exchanges; no SPMD, no XLA FSDP, no XLA metrics. Real torch_xla is not used: the official wheel requires libtorch and is incompatible with the frontend. Runtime pin: merged compat branch 2.0-refactor-zy at c1817bfd2238 (contains the Jittor/jittor#18095 torch_xla emulation). Other configurations are outside this declared scope.; hardware: NVIDIA GeForce RTX 4090 — AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-workflow-xla-spawn-example-cuda) | Other configurations |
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
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| fallback_before | — |
| fallback_after | — |
| placement_scope | — |
| command | jtrun, -n, 1, --backend, nccl, --standalone, --log-dir, /home/yizhang/.local/state/jittor-transformers/cp-logs-1gpu, --, python, upstream/transformers/examples/pytorch/context_parallel.py |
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
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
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
| framework_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| compat_source_commit | c1817bfd22381729027c1d048f8dcf10041ef15b |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism`

## Unit tests and current acceptance

Recorded host: 132 passed, 0 skipped. Controlled fixtures, package/import boundaries and tool negative tests only; no numerical or device acceptance.

Official candidate records: 38; recorded node executions: 54.

Native reference only: 9 official nodes passed.

Run `python tools/run_host_tests.py`; use [testing and reproduction commands](testing.en.md) for official executions and their limits.
