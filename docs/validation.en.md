# Validation records

[中文](validation.md) · [English](validation.en.md)

Unit tests first; then common workflows, extensions, scaling and specialized tasks.

Generated from the same scope and evidence as the support matrix. Each task has a stable section.

[Support matrix](support.en.md) · [Testing](testing.en.md)

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:test:tests/models/bert/test_modeling_bert.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-models-bert-test-modeling-bert-py-cpu) | Other configurations |
| CPU | official:test:tests/models/clip/test_modeling_clip.py; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-models-clip-test-modeling-clip-py-cpu) | Other configurations |
| CPU | official:test:tests/models/t5/test_modeling_t5.py; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-models-t5-test-modeling-t5-py-cpu) | Other configurations |
| CPU | official:test:tests/models/vit/test_modeling_vit.py; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-models-vit-test-modeling-vit-py-cpu) | Other configurations |
| CPU | official:test:tests/models/whisper/test_modeling_whisper.py; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-models-whisper-test-modeling-whisper-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:test:tests/models/bert/test_modeling_bert.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-test-tests-models-bert-test-modeling-bert-py-cuda) | Other configurations |
| NVIDIA / CUDA | official:test:tests/models/clip/test_modeling_clip.py; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-test-tests-models-clip-test-modeling-clip-py-cuda) | Other configurations |
| NVIDIA / CUDA | official:test:tests/models/t5/test_modeling_t5.py; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-test-tests-models-t5-test-modeling-t5-py-cuda) | Other configurations |
| NVIDIA / CUDA | official:test:tests/models/vit/test_modeling_vit.py; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-test-tests-models-vit-test-modeling-vit-py-cuda) | Other configurations |
| NVIDIA / CUDA | official:test:tests/models/whisper/test_modeling_whisper.py; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-test-tests-models-whisper-test-modeling-whisper-py-cuda) | Other configurations |
| NVIDIA / CUDA | official:test:tests/utils/test_model_output.py; level: L2; test_nodes: tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-official-test-tests-utils-test-model-output-py-cuda) · [L2 comparison](#execution-l2-official-test-tests-utils-test-model-output-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-text-generation"></a>

## Text generation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-generation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-generation/run_generation.py; level: L2; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: AMD EPYC 9554 64-Core Processor; workflow_hardware: AMD EPYC 9554 64-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-text-generation-run-generation-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-generation-run-generation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/text-generation/run_generation.py; level: L2; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-text-generation-run-generation-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-generation-run-generation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-language-modeling"></a>

## Language modeling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/language-modeling/run_mlm.py; level: L2; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/language-modeling/run_mlm.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-language-modeling-run-mlm-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-language-modeling-run-mlm-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-continuous-batching-simple-py"></a>
<a id="examples-pytorch-transformers-serve-cb-eval-job-py"></a>
<a id="examples-pytorch-continuous-batching-py"></a>

## Continuous batching inference

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/continuous_batching.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/continuous_batching.py; scope: Upstream continuous_batching.py hardcodes .cuda() and gated checkpoints (google/gemma-2-2b-it / meta-llama/Llama-3.1-8B-Instruct); the task declares continuous_batching_simple.py on CUDA as its representative workflow. | Not applicable | — | Other configurations |
| CPU | official:example:examples/pytorch/continuous_batching_simple.py; scope: Upstream continuous_batching_simple.py falls back to the string 'cuda' when no accelerator is available and immediately accesses .type; its declared scope is the CUDA continuous-batching workflow. | Not applicable | — | Other configurations |
| CPU | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; scope: Variant outside the declared representative scope; the continuous-batching task declares the continuous_batching_simple.py generate_batch workflow on CUDA. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/continuous_batching.py; scope: Upstream continuous_batching.py hardcodes gated checkpoints (google/gemma-2-2b-it / meta-llama/Llama-3.1-8B-Instruct) with no CLI override; the continuous-batching task declares continuous_batching_simple.py on CUDA as its representative workflow. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/continuous_batching_simple.py; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-continuous-batching-simple-py-cuda) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; scope: Variant outside the declared representative scope; the continuous-batching task declares the continuous_batching_simple.py generate_batch workflow on CUDA. | Not applicable | — | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-quantization"></a>

## Quantization

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/quantization)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/quantization/custom_quantization.py; level: L2; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-quantization-custom-quantization-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-quantization-custom-quantization-py-cpu) | Other configurations |
| CPU | official:example:examples/quantization/custom_quantization_int8_example.py; scope: Variant outside the declared representative scope; the quantization task declares custom_quantization.py on CPU and CUDA L2 + BitsAndBytes 4-bit/8-bit tests on CUDA. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/quantization/custom_quantization.py; level: L2; scope: 5/5 official BitsAndBytes 4-bit (NF4) and mixed 8-bit quantization tests on bigscience/bloom-1b7 passed on CUDA alongside CUDA L2 custom-quantizer numerical parity; upstream examples/quantization/custom_quantization.py omits device_map/.to('cuda') and executes opt-350m on CPU, so unmodified workflow acceptance is recorded on CPU.; test_nodes: tests/quantization/bnb/test_4bit.py::Bnb4BitTest::test_generate_quality, tests/quantization/bnb/test_4bit.py::Bnb4BitTest::test_memory_footprint, tests/quantization/bnb/test_4bit.py::Bnb4BitTest::test_quantization_num_parameters, tests/quantization/bnb/test_mixed_int8.py::MixedInt8Test::test_generate_quality, tests/quantization/bnb/test_mixed_int8.py::MixedInt8Test::test_memory_footprint; hardware: NVIDIA GeForce RTX 4090 | Partially verified | [Execution summary](#execution-official-example-examples-quantization-custom-quantization-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-quantization-custom-quantization-py-cuda) | Official example script not executed (unit test + L2 parity only), Other configurations |
| NVIDIA / CUDA | official:example:examples/quantization/custom_quantization_int8_example.py; scope: Variant outside the declared representative scope; upstream script hardcodes device_map='cpu', gated meta-llama/Llama-3.2-1B, and Hugging Face Hub upload. | Not applicable | — | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-text-classification"></a>

## Text classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-classification/run_classification.py; level: L2; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-text-classification-run-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-classification-run-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/text-classification/run_classification.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-text-classification-run-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-classification-run-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-question-answering"></a>

## Question answering

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/question-answering/run_qa.py; level: L2; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-question-answering-run-qa-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-question-answering-run-qa-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/question-answering/run_qa.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-question-answering-run-qa-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-question-answering-run-qa-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-summarization"></a>

## Summarization

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/summarization)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/summarization/run_summarization.py; level: L2; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-summarization-run-summarization-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-summarization-run-summarization-py-cpu) | Other configurations |
| CPU | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; scope: Variant outside the declared representative scope: the summarization task declares the run_summarization.py workflow. This no-trainer script has no official test mapping (official_paths is empty) and needs an external summarization corpus that is not available offline. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-summarization-run-summarization-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-summarization-run-summarization-py-cuda) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; scope: Variant outside the declared representative scope: the summarization task declares the run_summarization.py workflow. This no-trainer script has no official test mapping (official_paths is empty) and needs an external summarization corpus that is not available offline. | Not applicable | — | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-translation"></a>

## Translation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/translation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/translation/run_translation.py; level: L2; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor; workflow_hardware: AMD EPYC 9554 64-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-translation-run-translation-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-translation-run-translation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-translation-run-translation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/translation/run_translation.py; level: L2; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-translation-run-translation-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-translation-run-translation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-translation-run-translation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-token-classification"></a>

## Token classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/token-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/token-classification/run_ner.py; level: L2; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-token-classification-run-ner-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-token-classification-run-ner-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/token-classification/run_ner.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-token-classification-run-ner-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-token-classification-run-ner-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-image-classification"></a>

## Image classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-classification/run_image_classification.py; level: L2; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/image-classification/run_image_classification.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-recognition"></a>

## Speech recognition

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; level: L2; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-contrastive-image-text"></a>

## Contrastive image-text learning

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/contrastive-image-text)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/contrastive-image-text/run_clip.py; level: L2; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/contrastive-image-text/run_clip.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-object-detection"></a>

## Object detection

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/object-detection)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/object-detection/run_object_detection.py; level: L2; test_nodes: tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor; workflow_hardware: AMD EPYC 9554 64-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/object-detection/run_object_detection.py; level: L2; test_nodes: tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-semantic-segmentation"></a>

## Semantic segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/semantic-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; level: L2; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor; workflow_hardware: AMD EPYC 9554 64-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; level: L2; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-instance-segmentation"></a>

## Instance segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/instance-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; level: L2; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor; workflow_hardware: AMD EPYC 9554 64-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; level: L2; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-audio-classification"></a>

## Audio classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/audio-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/audio-classification/run_audio_classification.py; level: L2; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor; workflow_hardware: AMD EPYC 9554 64-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/audio-classification/run_audio_classification.py; level: L2; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-multiple-choice"></a>

## Multiple choice

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/multiple-choice)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/multiple-choice/run_swag.py; level: L2; hardware: AMD EPYC 9554 64-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/multiple-choice/run_swag.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-training"></a>

## Distributed training

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/training)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/training/distributed_training.py; scope: The official example uses NCCL point-to-point send/recv, which requires Jittor CUDA; the declared scope is the two-rank CUDA workflow. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/training/distributed_training.py; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-training-distributed-training-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-context-parallel-py"></a>

## Context parallelism

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/context_parallel.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/context_parallel.py; scope: The official example hardcodes device="cuda" and initializes a CUDA device mesh (init_device_mesh("cuda", ...)); its declared scope is the CUDA workflow, so the CPU cell is not applicable. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/context_parallel.py; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-context-parallel-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-3d-parallel-checks-py"></a>
<a id="examples-3d-parallel-py"></a>

## 3D parallelism

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/3D_parallel.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/3D_parallel.py; scope: The official example hardcodes CUDA device meshes (init_device_mesh("cuda", ...)) and multi-process torch.distributed; its declared scope is the CUDA workflow, so the CPU cell is not applicable. | Not applicable | — | Other configurations |
| CPU | official:example:examples/pytorch/3d_parallel_checks.py; scope: Variant outside the declared representative scope; upstream script hardcodes CUDA device meshes and num_train_steps=10000. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/3D_parallel.py; scope: 18/18 official tensor-parallel tests passed on CUDA; multi-GPU SmolLM2-1.7B bf16 FlashAttention-2 + FSDP(NO_SHARD) + context_parallel + dcp.save bounded training verified across 2-GPU (dp2, cp2, tp2) and 4-GPU (dp2_cp2, tp2_cp2, tp2_dp2); upstream examples/3D_parallel.py hardcodes num_train_steps=10000 with no CLI override.; test_nodes: tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_colwise_get_expected_sharded_shape, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_colwise_update_module_attributes, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_embedding_get_expected_sharded_shape, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_embedding_update_module_attributes, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_grouped_gemm_get_expected_sharded_shape, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_grouped_gemm_update_module_attributes, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_packed_colwise_shard_tensor, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_packed_rowwise_shard_tensor, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_rowwise_get_expected_sharded_shape, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_rowwise_update_module_attributes, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_shard_tensor_shape_consistency, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_update_module_attributes_missing_attribute, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelProperties::test_tp_plan_none_handling, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelProperties::test_tp_plan_property_setter_getter, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelProperties::test_tp_plan_valid_layer_patterns, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelProperties::test_tp_plan_validation_invalid_style, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelProperties::test_tp_plan_validation_nonexistent_layer_warning, tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelUtils::test_packed_unpacked_conversion; hardware: NVIDIA GeForce RTX 4090 | Partially verified | [Execution summary](#execution-official-example-examples-3d-parallel-py-cuda) | Official example script not executed (unit test + L2 parity only), Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/3d_parallel_checks.py; scope: Variant outside the declared representative scope; the 3D-parallel task declares examples/3D_parallel.py and official tensor-parallel tests on CUDA. | Not applicable | — | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-image-pretraining"></a>

## Image pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-pretraining/run_mae.py; level: L2; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: AMD EPYC 9554 64-Core Processor; workflow_hardware: AMD EPYC 9554 64-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/image-pretraining/run_mae.py; level: L2; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-pretraining"></a>

## Speech pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; level: L2; test_nodes: tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor; workflow_hardware: AMD EPYC 9554 64-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; level: L2; test_nodes: tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-scheduler"></a>

## Training with GreedyLR learning-rate scheduling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/scheduler)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/scheduler/run_greedy.py; level: L2; test_nodes: tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params; hardware: AMD EPYC 9554 64-Core Processor; workflow_hardware: AMD EPYC 9554 64-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-scheduler-run-greedy-py-cpu) · [Execution summary](#execution-official-example-examples-scheduler-run-greedy-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-scheduler-run-greedy-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/scheduler/run_greedy.py; level: L2; test_nodes: tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-scheduler-run-greedy-py-cuda) · [Execution summary](#execution-official-example-examples-scheduler-run-greedy-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-scheduler-run-greedy-py-cuda) | Other configurations |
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
| CPU | No configuration recorded | Unverified | — | All configurations unverified |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="execution-results"></a>

## Execution summaries

<a id="execution-workflow-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu"></a>

### workflow:official:example:examples/pytorch/audio-classification/run_audio_classification.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/audio-classification/run_audio_classification.py |
| script_sha256 | 9248ff40881bc764c8c1be75eb377ac959b78fddce3e55bcda5fc776a67f64fa |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 13.322 |
| command | python, examples/pytorch/audio-classification/run_audio_classification.py, --model_name_or_path, &lt;FIXTURES>/tiny-wav2vec2-cls, --dataset_name, &lt;FIXTURES>/audio_cls_ds, --train_split_name, train, --eval_split_name, validation, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --max_length_seconds, 0.5, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu"></a>

### workflow:official:example:examples/pytorch/contrastive-image-text/run_clip.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/contrastive-image-text/run_clip.py |
| script_sha256 | ff7fe625ea6bccd6e286d78b51b5fe82d8a9210408fab98442c0ef5421719ae2 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 44.243 |
| command | python, examples/pytorch/contrastive-image-text/run_clip.py, --model_name_or_path, &lt;FIXTURES>/tiny-clip, --train_file, &lt;FIXTURES>/clip_ds/train.json, --validation_file, &lt;FIXTURES>/clip_ds/validation.json, --image_column, image_path, --caption_column, caption, --max_seq_length, 16, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu"></a>

### workflow:official:example:examples/pytorch/image-classification/run_image_classification.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/image-classification/run_image_classification.py |
| script_sha256 | d42293ecbd432747092f4661decd2b9c40a38ea389057550209f4cfde5b53a88 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 29.611 |
| command | python, examples/pytorch/image-classification/run_image_classification.py, --model_name_or_path, &lt;FIXTURES>/tiny-vit-cls, --train_dir, &lt;FIXTURES>/img_cls_ds/train, --validation_dir, &lt;FIXTURES>/img_cls_ds/validation, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu"></a>

### workflow:official:example:examples/pytorch/image-pretraining/run_mae.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/image-pretraining/run_mae.py |
| script_sha256 | 5df20fb5e1ef5fc7a16c1fe28a561986e74d7939a0a981ca178b803b3be1317c |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 33.97 |
| command | python, examples/pytorch/image-pretraining/run_mae.py, --model_name_or_path, &lt;FIXTURES>/tiny-vit-mae, --dataset_name, imagefolder, --train_dir, &lt;FIXTURES>/mae_ds/train/**, --train_val_split, 0.25, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu"></a>

### workflow:official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/instance-segmentation/run_instance_segmentation.py |
| script_sha256 | 3d6ad13f5ad8c24011d3bb17d711c1497d783d7075e0e9968eeda8ebcf8b9490 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 35.878 |
| command | python, examples/pytorch/instance-segmentation/run_instance_segmentation.py, --model_name_or_path, &lt;FIXTURES>/tiny-mask2former, --dataset_name, &lt;FIXTURES>/iseg_ds, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --image_height, 64, --image_width, 64, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu"></a>

### workflow:official:example:examples/pytorch/language-modeling/run_mlm.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/language-modeling/run_mlm.py |
| script_sha256 | 22faa031f0d823c2ddac6969aee2dc419ed6f7e148ad3a7ad445cc595643c515 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 44.064 |
| command | python, examples/pytorch/language-modeling/run_mlm.py, --model_name_or_path, &lt;FIXTURES>/tiny-bert-mc, --train_file, &lt;FIXTURES>/mlm.txt, --validation_file, &lt;FIXTURES>/mlm.txt, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --max_seq_length, 32, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu"></a>

### workflow:official:example:examples/pytorch/multiple-choice/run_swag.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/multiple-choice/run_swag.py |
| script_sha256 | 75a1c2bf880a4607bd71417a11ab6bdc078c2ce339109080f6d9eec05ca3e846 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 171.23 |
| command | python, examples/pytorch/multiple-choice/run_swag.py, --model_name_or_path, &lt;FIXTURES>/tiny-bert-mc, --train_file, &lt;FIXTURES>/swag.csv, --do_train, --max_steps, 2, --per_device_train_batch_size, 2, --max_seq_length, 32, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu"></a>

### workflow:official:example:examples/pytorch/object-detection/run_object_detection.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/object-detection/run_object_detection.py |
| script_sha256 | 7304a250cfd630b28b43e4576bf5314298ad9a82a70a8aacfcdc46c0d6ce779d |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 119.5 |
| command | python, examples/pytorch/object-detection/run_object_detection.py, --model_name_or_path, &lt;FIXTURES>/tiny-detr, --dataset_name, &lt;FIXTURES>/od_ds, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --image_square_size, 64, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --eval_do_concat_batches, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-question-answering-run-qa-py-cpu"></a>

### workflow:official:example:examples/pytorch/question-answering/run_qa.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/question-answering/run_qa.py |
| script_sha256 | f733c117645d0af88878c0feb69681133fffdb055c4e448abb6fa17f774c65ec |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 34.071 |
| command | python, examples/pytorch/question-answering/run_qa.py, --model_name_or_path, hf-internal-testing/tiny-random-bert, --train_file, &lt;FIXTURES>/qa.json, --validation_file, &lt;FIXTURES>/qa.json, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --max_seq_length, 64, --doc_stride, 8, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-scheduler-run-greedy-py-cpu"></a>

### workflow:official:example:examples/scheduler/run_greedy.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/scheduler/run_greedy.py |
| script_sha256 | 69f2f7f890740ae2cd986d69ca0eb3db668611afb51458b46b28364ae89f0358 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 119.521 |
| command | python, examples/scheduler/run_greedy.py, --model_name_or_path, hf-internal-testing/tiny-random-gpt2, --dataset_name, &lt;FIXTURES>/greedy_ds, --dataset_config_name, default, --lr_scheduler_type, greedy, --max_steps, 2, --per_device_train_batch_size, 2, --gradient_accumulation_steps, 1, --block_size, 32, --finetune, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu"></a>

### workflow:official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/semantic-segmentation/run_semantic_segmentation.py |
| script_sha256 | 9bae6ac092b07ae9d1515cb7c143e6f767ee09c7d7c4724e70c5017d2396dd75 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 48.546 |
| command | python, examples/pytorch/semantic-segmentation/run_semantic_segmentation.py, --model_name_or_path, &lt;FIXTURES>/tiny-segformer, --dataset_name, local-fixture/tiny-semseg, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu"></a>

### workflow:official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py |
| script_sha256 | 4640e3c0d1973d665f5afe5a05b0094ca9dbaee18182d8f021278b02905887f8 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 55.828 |
| command | python, examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py, --model_name_or_path, &lt;FIXTURES>/tiny-wav2vec2-pretrain, --dataset_name, &lt;FIXTURES>/speech_pretrain_ds, --dataset_config_names, default, --dataset_split_names, train, --validation_split_percentage, 20, --max_duration_in_seconds, 0.8, --min_duration_in_seconds, 0.1, --max_train_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --num_warmup_steps, 1, --saving_steps, 100, --logging_steps, 1, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu"></a>

### workflow:official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/speech-recognition/run_speech_recognition_ctc.py |
| script_sha256 | 38cf41656cb3f13fd4322f5ebbe16422c3bf06674770ebc69d4aaaee7e85d7d1 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 17.0 |
| command | python, examples/pytorch/speech-recognition/run_speech_recognition_ctc.py, --model_name_or_path, local-fixture/tiny-wav2vec2-ctc, --tokenizer_name_or_path, local-fixture/tiny-wav2vec2-ctc, --dataset_name, &lt;FIXTURES>/asr_ds, --train_split_name, train, --eval_split_name, validation, --audio_column_name, audio, --text_column_name, text, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-summarization-run-summarization-py-cpu"></a>

### workflow:official:example:examples/pytorch/summarization/run_summarization.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/summarization/run_summarization.py |
| script_sha256 | d2daf841a3540b8738ba690e1b2ba0a0035e5a81da267e11bb150d5eb9a17512 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 23.789 |
| command | python, examples/pytorch/summarization/run_summarization.py, --model_name_or_path, &lt;FIXTURES>/tiny-bart, --text_column, text, --summary_column, summary, --train_file, &lt;FIXTURES>/summ.json, --validation_file, &lt;FIXTURES>/summ.json, --do_train, --do_eval, --predict_with_generate, --max_steps, 2, --per_device_train_batch_size, 2, --max_source_length, 32, --max_target_length, 16, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-text-classification-run-classification-py-cpu"></a>

### workflow:official:example:examples/pytorch/text-classification/run_classification.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/text-classification/run_classification.py |
| script_sha256 | e2294347269cf7db6c9b2b84e9ecabca17a04b221291f5873a87e78c7c6622fc |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 17.765 |
| command | python, examples/pytorch/text-classification/run_classification.py, --model_name_or_path, hf-internal-testing/tiny-random-bert, --train_file, &lt;FIXTURES>/cls.csv, --validation_file, &lt;FIXTURES>/cls.csv, --text_column_names, text, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --max_seq_length, 32, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-text-generation-run-generation-py-cpu"></a>

### workflow:official:example:examples/pytorch/text-generation/run_generation.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/text-generation/run_generation.py |
| script_sha256 | 3afb382607f3eac645d67f4af1f182b34c9964f2cc00c1bf8ed3aa8e45bdccca |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 14.015 |
| command | python, examples/pytorch/text-generation/run_generation.py, --model_type, gpt2, --model_name_or_path, hf-internal-testing/tiny-random-gpt2, --prompt, Hello world, --length, 8, --use_cpu |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-token-classification-run-ner-py-cpu"></a>

### workflow:official:example:examples/pytorch/token-classification/run_ner.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/token-classification/run_ner.py |
| script_sha256 | b7c03aea70210dc17fe5e787b3ae305002d0d723defc730d3e012f3ca5cd9ec2 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 7.484 |
| command | python, examples/pytorch/token-classification/run_ner.py, --model_name_or_path, hf-internal-testing/tiny-random-bert, --train_file, &lt;FIXTURES>/ner.json, --validation_file, &lt;FIXTURES>/ner.json, --do_train, --do_eval, --ignore_mismatched_sizes, true, --max_steps, 2, --per_device_train_batch_size, 2, --max_seq_length, 32, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-translation-run-translation-py-cpu"></a>

### workflow:official:example:examples/pytorch/translation/run_translation.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/translation/run_translation.py |
| script_sha256 | 0870bb80937011dc10e7fd985a199c8b488bbf5969800764ab24ba55ece58fe7 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 65.139 |
| command | python, examples/pytorch/translation/run_translation.py, --model_name_or_path, &lt;FIXTURES>/tiny-bart, --source_lang, en, --target_lang, ro, --train_file, &lt;FIXTURES>/trans.json, --validation_file, &lt;FIXTURES>/trans.json, --do_train, --do_eval, --predict_with_generate, --max_steps, 2, --per_device_train_batch_size, 2, --max_source_length, 24, --max_target_length, 24, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda"></a>

### workflow:official:example:examples/pytorch/audio-classification/run_audio_classification.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/audio-classification/run_audio_classification.py |
| script_sha256 | 9248ff40881bc764c8c1be75eb377ac959b78fddce3e55bcda5fc776a67f64fa |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 34.383 |
| command | python, examples/pytorch/audio-classification/run_audio_classification.py, --model_name_or_path, &lt;FIXTURES>/tiny-wav2vec2-cls, --dataset_name, &lt;FIXTURES>/audio_cls_ds, --train_split_name, train, --eval_split_name, validation, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --max_length_seconds, 0.5, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda"></a>

### workflow:official:example:examples/pytorch/contrastive-image-text/run_clip.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/contrastive-image-text/run_clip.py |
| script_sha256 | ff7fe625ea6bccd6e286d78b51b5fe82d8a9210408fab98442c0ef5421719ae2 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 21.49 |
| command | python, examples/pytorch/contrastive-image-text/run_clip.py, --model_name_or_path, &lt;FIXTURES>/tiny-clip, --train_file, &lt;FIXTURES>/clip_ds/train.json, --validation_file, &lt;FIXTURES>/clip_ds/validation.json, --image_column, image_path, --caption_column, caption, --max_seq_length, 16, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda"></a>

### workflow:official:example:examples/pytorch/image-classification/run_image_classification.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/image-classification/run_image_classification.py |
| script_sha256 | d42293ecbd432747092f4661decd2b9c40a38ea389057550209f4cfde5b53a88 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 20.869 |
| command | python, examples/pytorch/image-classification/run_image_classification.py, --model_name_or_path, &lt;FIXTURES>/tiny-vit-cls, --train_dir, &lt;FIXTURES>/img_cls_ds/train, --validation_dir, &lt;FIXTURES>/img_cls_ds/validation, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda"></a>

### workflow:official:example:examples/pytorch/image-pretraining/run_mae.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/image-pretraining/run_mae.py |
| script_sha256 | 5df20fb5e1ef5fc7a16c1fe28a561986e74d7939a0a981ca178b803b3be1317c |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 15.18 |
| command | python, examples/pytorch/image-pretraining/run_mae.py, --model_name_or_path, &lt;FIXTURES>/tiny-vit-mae, --dataset_name, imagefolder, --train_dir, &lt;FIXTURES>/mae_ds/train/**, --train_val_split, 0.25, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda"></a>

### workflow:official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/instance-segmentation/run_instance_segmentation.py |
| script_sha256 | 3d6ad13f5ad8c24011d3bb17d711c1497d783d7075e0e9968eeda8ebcf8b9490 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 81.828 |
| command | python, examples/pytorch/instance-segmentation/run_instance_segmentation.py, --model_name_or_path, &lt;FIXTURES>/tiny-mask2former, --dataset_name, &lt;FIXTURES>/iseg_ds, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --image_height, 64, --image_width, 64, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-language-modeling-run-mlm-py-cuda"></a>

### workflow:official:example:examples/pytorch/language-modeling/run_mlm.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/language-modeling/run_mlm.py |
| script_sha256 | 22faa031f0d823c2ddac6969aee2dc419ed6f7e148ad3a7ad445cc595643c515 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 14.336 |
| command | python, examples/pytorch/language-modeling/run_mlm.py, --model_name_or_path, &lt;FIXTURES>/tiny-bert-mc, --train_file, &lt;FIXTURES>/mlm.txt, --validation_file, &lt;FIXTURES>/mlm.txt, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --max_seq_length, 32, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda"></a>

### workflow:official:example:examples/pytorch/multiple-choice/run_swag.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/multiple-choice/run_swag.py |
| script_sha256 | 75a1c2bf880a4607bd71417a11ab6bdc078c2ce339109080f6d9eec05ca3e846 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 19.74 |
| command | python, examples/pytorch/multiple-choice/run_swag.py, --model_name_or_path, &lt;FIXTURES>/tiny-bert-mc, --train_file, &lt;FIXTURES>/swag.csv, --do_train, --max_steps, 2, --per_device_train_batch_size, 2, --max_seq_length, 32, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda"></a>

### workflow:official:example:examples/pytorch/object-detection/run_object_detection.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/object-detection/run_object_detection.py |
| script_sha256 | 7304a250cfd630b28b43e4576bf5314298ad9a82a70a8aacfcdc46c0d6ce779d |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 63.087 |
| command | python, examples/pytorch/object-detection/run_object_detection.py, --model_name_or_path, &lt;FIXTURES>/tiny-detr, --dataset_name, &lt;FIXTURES>/od_ds, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --image_square_size, 64, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --eval_do_concat_batches, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-question-answering-run-qa-py-cuda"></a>

### workflow:official:example:examples/pytorch/question-answering/run_qa.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/question-answering/run_qa.py |
| script_sha256 | f733c117645d0af88878c0feb69681133fffdb055c4e448abb6fa17f774c65ec |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 23.828 |
| command | python, examples/pytorch/question-answering/run_qa.py, --model_name_or_path, hf-internal-testing/tiny-random-bert, --train_file, &lt;FIXTURES>/qa.json, --validation_file, &lt;FIXTURES>/qa.json, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --max_seq_length, 64, --doc_stride, 8, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-scheduler-run-greedy-py-cuda"></a>

### workflow:official:example:examples/scheduler/run_greedy.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/scheduler/run_greedy.py |
| script_sha256 | 69f2f7f890740ae2cd986d69ca0eb3db668611afb51458b46b28364ae89f0358 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 23.847 |
| command | python, examples/scheduler/run_greedy.py, --model_name_or_path, hf-internal-testing/tiny-random-gpt2, --dataset_name, &lt;FIXTURES>/greedy_ds, --dataset_config_name, default, --lr_scheduler_type, greedy, --max_steps, 2, --per_device_train_batch_size, 2, --gradient_accumulation_steps, 1, --block_size, 32, --finetune, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda"></a>

### workflow:official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/semantic-segmentation/run_semantic_segmentation.py |
| script_sha256 | 9bae6ac092b07ae9d1515cb7c143e6f767ee09c7d7c4724e70c5017d2396dd75 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 23.18 |
| command | python, examples/pytorch/semantic-segmentation/run_semantic_segmentation.py, --model_name_or_path, &lt;FIXTURES>/tiny-segformer, --dataset_name, local-fixture/tiny-semseg, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --remove_unused_columns, False, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda"></a>

### workflow:official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py |
| script_sha256 | 4640e3c0d1973d665f5afe5a05b0094ca9dbaee18182d8f021278b02905887f8 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 33.507 |
| command | python, examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py, --model_name_or_path, &lt;FIXTURES>/tiny-wav2vec2-pretrain, --dataset_name, &lt;FIXTURES>/speech_pretrain_ds, --dataset_config_names, default, --dataset_split_names, train, --validation_split_percentage, 20, --max_duration_in_seconds, 0.8, --min_duration_in_seconds, 0.1, --max_train_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --num_warmup_steps, 1, --saving_steps, 100, --logging_steps, 1, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda"></a>

### workflow:official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/speech-recognition/run_speech_recognition_ctc.py |
| script_sha256 | 38cf41656cb3f13fd4322f5ebbe16422c3bf06674770ebc69d4aaaee7e85d7d1 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 37.37 |
| command | python, examples/pytorch/speech-recognition/run_speech_recognition_ctc.py, --model_name_or_path, local-fixture/tiny-wav2vec2-ctc, --tokenizer_name_or_path, local-fixture/tiny-wav2vec2-ctc, --dataset_name, &lt;FIXTURES>/asr_ds, --train_split_name, train, --eval_split_name, validation, --audio_column_name, audio, --text_column_name, text, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --per_device_eval_batch_size, 2, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-summarization-run-summarization-py-cuda"></a>

### workflow:official:example:examples/pytorch/summarization/run_summarization.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/summarization/run_summarization.py |
| script_sha256 | d2daf841a3540b8738ba690e1b2ba0a0035e5a81da267e11bb150d5eb9a17512 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 31.566 |
| command | python, examples/pytorch/summarization/run_summarization.py, --model_name_or_path, &lt;FIXTURES>/tiny-bart, --text_column, text, --summary_column, summary, --train_file, &lt;FIXTURES>/summ.json, --validation_file, &lt;FIXTURES>/summ.json, --do_train, --do_eval, --predict_with_generate, --max_steps, 2, --per_device_train_batch_size, 2, --max_source_length, 32, --max_target_length, 16, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-text-classification-run-classification-py-cuda"></a>

### workflow:official:example:examples/pytorch/text-classification/run_classification.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/text-classification/run_classification.py |
| script_sha256 | e2294347269cf7db6c9b2b84e9ecabca17a04b221291f5873a87e78c7c6622fc |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 17.503 |
| command | python, examples/pytorch/text-classification/run_classification.py, --model_name_or_path, hf-internal-testing/tiny-random-bert, --train_file, &lt;FIXTURES>/cls.csv, --validation_file, &lt;FIXTURES>/cls.csv, --text_column_names, text, --do_train, --do_eval, --max_steps, 2, --per_device_train_batch_size, 2, --max_seq_length, 32, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-text-generation-run-generation-py-cuda"></a>

### workflow:official:example:examples/pytorch/text-generation/run_generation.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/text-generation/run_generation.py |
| script_sha256 | 3afb382607f3eac645d67f4af1f182b34c9964f2cc00c1bf8ed3aa8e45bdccca |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 17.673 |
| command | python, examples/pytorch/text-generation/run_generation.py, --model_type, gpt2, --model_name_or_path, hf-internal-testing/tiny-random-gpt2, --prompt, Hello world, --length, 8 |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-token-classification-run-ner-py-cuda"></a>

### workflow:official:example:examples/pytorch/token-classification/run_ner.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/token-classification/run_ner.py |
| script_sha256 | b7c03aea70210dc17fe5e787b3ae305002d0d723defc730d3e012f3ca5cd9ec2 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 14.927 |
| command | python, examples/pytorch/token-classification/run_ner.py, --model_name_or_path, hf-internal-testing/tiny-random-bert, --train_file, &lt;FIXTURES>/ner.json, --validation_file, &lt;FIXTURES>/ner.json, --do_train, --do_eval, --ignore_mismatched_sizes, true, --max_steps, 2, --per_device_train_batch_size, 2, --max_seq_length, 32, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-pytorch-translation-run-translation-py-cuda"></a>

### workflow:official:example:examples/pytorch/translation/run_translation.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/translation/run_translation.py |
| script_sha256 | 0870bb80937011dc10e7fd985a199c8b488bbf5969800764ab24ba55ece58fe7 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 33.612 |
| command | python, examples/pytorch/translation/run_translation.py, --model_name_or_path, &lt;FIXTURES>/tiny-bart, --source_lang, en, --target_lang, ro, --train_file, &lt;FIXTURES>/trans.json, --validation_file, &lt;FIXTURES>/trans.json, --do_train, --do_eval, --predict_with_generate, --max_steps, 2, --per_device_train_batch_size, 2, --max_source_length, 24, --max_target_length, 24, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

<a id="execution-workflow-official-example-examples-training-distributed-training-py-cuda"></a>

### workflow:official:example:examples/training/distributed_training.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/training/distributed_training.py |
| script_sha256 | 6e163758bbb8a1d3eb3c30a73fc1a776b078a69b10f55ecde650c90ce96bb090 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 11.238 |
| command | python, -m, jittor.distributed.launch, --backend, nccl, --nproc-per-node, 2, --standalone, --keep-visible-devices, examples/training/distributed_training.py, --backend, nccl |
| notes | 2-rank NCCL point-to-point send/recv via jittor.distributed.launch |
| error | — |
| world_size | 2 |
| launcher | jittor |
| per_rank_devices | cuda:0, cuda:1 |

<a id="execution-workflow-official-example-examples-pytorch-context-parallel-py-cuda"></a>

### workflow:official:example:examples/pytorch/context_parallel.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/context_parallel.py |
| script_sha256 | d7f5d3992d88597eaef8733b2e3fc2220ff5b159ad915e9008f49063a37a4fee |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 425.192 |
| command | torchrun, --nproc_per_node, 2, --standalone, examples/pytorch/context_parallel.py |
| notes | 2-rank Qwen/Qwen2.5-Coder-0.5B-Instruct bf16 DDP + FlashAttention-2 context_parallel |
| error | — |
| world_size | 2 |
| launcher | torchrun |
| per_rank_devices | cuda:0, cuda:1 |

<a id="execution-workflow-official-example-examples-pytorch-continuous-batching-simple-py-cuda"></a>

### workflow:official:example:examples/pytorch/continuous_batching_simple.py:cuda

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/pytorch/continuous_batching_simple.py |
| script_sha256 | 6520533201364f12f1ac98594c61cbbf2cba19ac0cb287af12a95fd1cbd65bb8 |
| backend | jittor |
| device | cuda |
| tensor_device | cuda:0 |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 1482.412 |
| command | python, examples/pytorch/continuous_batching_simple.py, --attn, sdpa, --samples, 3, --max-new-tokens, 16 |
| notes | Qwen/Qwen3-4B-Instruct-2507 bf16 SDPA continuous batching on openai/gsm8k (3 samples, 16 new tokens) |
| error | — |

<a id="execution-workflow-official-example-examples-quantization-custom-quantization-py-cpu"></a>

### workflow:official:example:examples/quantization/custom_quantization.py:cpu

| Field | Recorded value |
|---|---|
| kind | workflow |
| script | examples/quantization/custom_quantization.py |
| script_sha256 | 2fbedcb37b699e834531073e8c50fe03b4d14e100cc5ac74f618d98b51859fd5 |
| backend | jittor |
| device | cpu |
| tensor_device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 88.775 |
| command | python, examples/quantization/custom_quantization.py |
| notes | Unmodified facebook/opt-350m custom quantizer registration & 100-token generation on CPU |
| error | — |

<a id="execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu"></a>

### official:example:examples/pytorch/audio-classification/run_audio_classification.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu"></a>

### official:example:examples/pytorch/image-pretraining/run_mae.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load`

<a id="execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu"></a>

### official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu"></a>

### official:example:examples/pytorch/object-detection/run_object_detection.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu"></a>

### official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu"></a>

### official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-text-generation-run-generation-py-cpu"></a>

### official:example:examples/pytorch/text-generation/run_generation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor`

<a id="execution-official-example-examples-pytorch-translation-run-translation-py-cpu"></a>

### official:example:examples/pytorch/translation/run_translation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism`

<a id="execution-official-example-examples-scheduler-run-greedy-py-cpu"></a>

### official:example:examples/scheduler/run_greedy.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params`

<a id="execution-official-test-tests-models-bert-test-modeling-bert-py-cpu"></a>

### official:test:tests/models/bert/test_modeling_bert.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-test-tests-models-clip-test-modeling-clip-py-cpu"></a>

### official:test:tests/models/clip/test_modeling_clip.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism`

<a id="execution-official-test-tests-models-t5-test-modeling-t5-py-cpu"></a>

### official:test:tests/models/t5/test_modeling_t5.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism`

<a id="execution-official-test-tests-models-vit-test-modeling-vit-py-cpu"></a>

### official:test:tests/models/vit/test_modeling_vit.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism`

<a id="execution-official-test-tests-models-whisper-test-modeling-whisper-py-cpu"></a>

### official:test:tests/models/whisper/test_modeling_whisper.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism`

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism`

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load`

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism`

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism`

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism`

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism`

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor`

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism`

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params`

<a id="execution-official-test-tests-models-bert-test-modeling-bert-py-cuda"></a>

### official:test:tests/models/bert/test_modeling_bert.py:cuda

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-test-tests-models-clip-test-modeling-clip-py-cuda"></a>

### official:test:tests/models/clip/test_modeling_clip.py:cuda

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism`

<a id="execution-official-test-tests-models-t5-test-modeling-t5-py-cuda"></a>

### official:test:tests/models/t5/test_modeling_t5.py:cuda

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism`

<a id="execution-official-test-tests-models-vit-test-modeling-vit-py-cuda"></a>

### official:test:tests/models/vit/test_modeling_vit.py:cuda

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism`

<a id="execution-official-test-tests-models-whisper-test-modeling-whisper-py-cuda"></a>

### official:test:tests/models/whisper/test_modeling_whisper.py:cuda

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism`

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
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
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

<a id="execution-official-example-examples-3d-parallel-py-cuda"></a>

### official:example:examples/3D_parallel.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 18 |
| call_results | passed: 18 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelUtils::test_packed_unpacked_conversion`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelProperties::test_tp_plan_none_handling`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelProperties::test_tp_plan_property_setter_getter`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelProperties::test_tp_plan_valid_layer_patterns`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelProperties::test_tp_plan_validation_invalid_style`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelProperties::test_tp_plan_validation_nonexistent_layer_warning`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_colwise_get_expected_sharded_shape`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_colwise_update_module_attributes`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_embedding_get_expected_sharded_shape`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_embedding_update_module_attributes`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_grouped_gemm_get_expected_sharded_shape`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_grouped_gemm_update_module_attributes`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_packed_colwise_shard_tensor`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_packed_rowwise_shard_tensor`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_rowwise_get_expected_sharded_shape`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_rowwise_update_module_attributes`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_shard_tensor_shape_consistency`
- `tests/tensor_parallel/test_tensor_parallel.py::TestTensorParallelLayer::test_update_module_attributes_missing_attribute`

<a id="execution-official-example-examples-quantization-custom-quantization-py-cuda"></a>

### official:example:examples/quantization/custom_quantization.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 5 |
| call_results | passed: 5 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| compat_source_commit | aee29b0da2e67b298d9d17cf8bfd56db192bf84f |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/quantization/bnb/test_4bit.py::Bnb4BitTest::test_quantization_num_parameters`
- `tests/quantization/bnb/test_4bit.py::Bnb4BitTest::test_memory_footprint`
- `tests/quantization/bnb/test_4bit.py::Bnb4BitTest::test_generate_quality`
- `tests/quantization/bnb/test_mixed_int8.py::MixedInt8Test::test_memory_footprint`
- `tests/quantization/bnb/test_mixed_int8.py::MixedInt8Test::test_generate_quality`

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.4156103134155273e-07 |
| max_rel_diff_outputs | 1.0608636098449686e-05 |
| max_abs_diff_gradients | 0.03125 |
| max_rel_diff_gradients | 58.20766091346741 |
| max_error_ratio_outputs | 0.0007855723014946446 |
| max_error_ratio_gradients | 0.05438672441811644 |
| compared_tensors | 46 |
| gradient_count | 43 |
| model_class | ASTForAudioClassification |
| parameters | 43 |
| digests | config_sha256: 9cf1d44637885cb3eff7e98b2f99f678e83ff691870ac9a581e56b19559ac4e0; weights_sha256: 06339e691c48e3e13985462fa22f795ef75e6797b53a68de759783d9a1886cf5; inputs_sha256: 0b1366196d7b5c6141eaa951e6141263402d003273c0aa4412778015206eafcf |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.6689300537109375e-06 |
| max_rel_diff_outputs | 4.55493620395535e-05 |
| max_abs_diff_gradients | 3.0517578125e-05 |
| max_rel_diff_gradients | 203.72681319713593 |
| max_error_ratio_outputs | 0.0012631659709925714 |
| max_error_ratio_gradients | 0.07778535394477175 |
| compared_tensors | 84 |
| gradient_count | 78 |
| model_class | CLIPModel |
| parameters | 80 |
| digests | config_sha256: b5891a7d8b0c2a692a1ddb8f82be10c57329c946f70baf95585cc44a01392109; weights_sha256: 76f3445171dc56f877646ca91bfe85357595243d679f61dd6dd407da30ed1921; inputs_sha256: 7fcaf0337bde2eed5fd70c8b45239cc9859a8fc8f5721c4309a8854c82ad4b53 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 8.568167686462402e-08 |
| max_rel_diff_outputs | 2.2762095134077646e-06 |
| max_abs_diff_gradients | 9.5367431640625e-07 |
| max_rel_diff_gradients | 43.655745685100555 |
| max_error_ratio_outputs | 0.0006224954100165618 |
| max_error_ratio_gradients | 0.008231884503367664 |
| compared_tensors | 43 |
| gradient_count | 40 |
| model_class | ViTForImageClassification |
| parameters | 40 |
| digests | config_sha256: f8ffb21ffe1206b27ae0586f41df558a7c1c4cc091646e82fc841d95c13cd270; weights_sha256: f6298f2cc0fd703c271791119f03419846d62d56ff0327c1451d9b9ae7cd3559; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.0132789611816406e-06 |
| max_rel_diff_outputs | 0.0001532439194481275 |
| max_abs_diff_gradients | 0.4375 |
| max_rel_diff_gradients | 8381.903171539307 |
| max_error_ratio_outputs | 0.007033545311176279 |
| max_error_ratio_gradients | 0.1004673742248942 |
| compared_tensors | 41 |
| gradient_count | 38 |
| model_class | ViTMAEModel |
| parameters | 38 |
| digests | config_sha256: f4ed06745d89a29376abd42b492822eaa572eac256f9114ef41eddfae0e67fd1; weights_sha256: 8216ffd0a5033372c8cd1564e4d04005c02923bb49f328943a99c363b64b785d; inputs_sha256: 5421ed4db0bc5571928171968457375267848601523d15ea64da3c00a107e046 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

<a id="execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu"></a>

### l2:official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/instance-segmentation |
| case_id | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.9371509552001953e-07 |
| max_rel_diff_outputs | 0.07753875645949025 |
| max_abs_diff_gradients | 5.7220458984375e-05 |
| max_rel_diff_gradients | 1862.645149230957 |
| max_error_ratio_outputs | 0.001567635699249034 |
| max_error_ratio_gradients | 0.06268523073278705 |
| compared_tensors | 165 |
| gradient_count | 161 |
| model_class | Mask2FormerForUniversalSegmentation |
| parameters | 184 |
| digests | config_sha256: 5f79efc1bcd4327f1b1a169ad73ff48d91e968fdab5de9d41c64b4d628fa9719; weights_sha256: 04509d9797a99a12793ec10e2deafc0ddf0d44b699ebb8435e1ad4973321b923; inputs_sha256: 4c1f0969250b7f982a26521d43a4c1812d5666c2033ddd531303857427a61de8 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.4901161193847656e-07 |
| max_rel_diff_outputs | 0.00017717738583363323 |
| max_abs_diff_gradients | 1.71661376953125e-05 |
| max_rel_diff_gradients | 291.03830456733704 |
| max_error_ratio_outputs | 0.0008683485764140728 |
| max_error_ratio_gradients | 0.047071068446478494 |
| compared_tensors | 44 |
| gradient_count | 42 |
| model_class | BertForMaskedLM |
| parameters | 44 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: e6880def273f3902854429ebc06f6722c0b23b35d350393c0d7ce4f69ae7102a; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 4.6566128730773926e-09 |
| max_rel_diff_outputs | 4.924380232277106e-07 |
| max_abs_diff_gradients | 2.384185791015625e-07 |
| max_rel_diff_gradients | 3.225864020350855 |
| max_error_ratio_outputs | 4.25431460930854e-05 |
| max_error_ratio_gradients | 0.0006236436507876944 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForMultipleChoice |
| parameters | 43 |
| digests | config_sha256: e1903336a41d5afe1403b2e88728f084c3575be4f7959118c1c40c5a935f4307; weights_sha256: beffcd01024292e1571a9c6866e48853656880af3bdc1ebffb9e76f78ca09687; inputs_sha256: 62f7ee3e293cea3d08cb63db30704119e22a190a32b019873e7f10a08e633084 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.1920928955078125e-07 |
| max_rel_diff_outputs | 2.4525069763651788e-05 |
| max_abs_diff_gradients | 0.0078125 |
| max_rel_diff_gradients | 223.57640153815018 |
| max_error_ratio_outputs | 0.0007678999491935453 |
| max_error_ratio_gradients | 0.6117804442341732 |
| compared_tensors | 115 |
| gradient_count | 111 |
| model_class | DetrForObjectDetection |
| parameters | 197 |
| digests | config_sha256: 62f00826ef79bfbc72c9b841614234e72acb5e6256e983993020cd7e08eb515d; weights_sha256: 851a90823c81790259ceae2aad1017efebc991d157a2bf06723ece4c0a3261fd; inputs_sha256: 2abc3065a01c1b58c9d12d926ee1fa5e3d4f1d7b828a43ecce6da1709ba8ff87 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.1920928955078125e-07 |
| max_rel_diff_outputs | 4.4504292896285734e-06 |
| max_abs_diff_gradients | 1.430511474609375e-06 |
| max_rel_diff_gradients | 12.732925824820995 |
| max_error_ratio_outputs | 0.0003388405884807144 |
| max_error_ratio_gradients | 0.0027284532696398296 |
| compared_tensors | 42 |
| gradient_count | 39 |
| model_class | BertForQuestionAnswering |
| parameters | 41 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: bc674e2a5b78cdc52853bfd14556e94212eefa6d7f7a9bed5ed08f27433d188d; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 8.149072527885437e-10 |
| max_rel_diff_outputs | 5.995694922153079e-05 |
| max_abs_diff_gradients | 1.9073486328125e-06 |
| max_rel_diff_gradients | 0.12224169430603143 |
| max_error_ratio_outputs | 8.110947822655377e-06 |
| max_error_ratio_gradients | 0.0007037524807680958 |
| compared_tensors | 124 |
| gradient_count | 121 |
| model_class | SegformerForSemanticSegmentation |
| parameters | 124 |
| digests | config_sha256: f651b9c619a96552de8ffb84cef049bdb81905fe85fbbdf3b98dfd048565ff58; weights_sha256: ce15437b2c025f876b81bc45a08d114d3dfd4d5016d261f728ebac2af25fe6db; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

<a id="execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu"></a>

### l2:official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py:cpu

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/speech-pretraining |
| case_id | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py |
| backend_pair | torch, jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 9.685754776000977e-07 |
| max_rel_diff_outputs | 3.0822263418000104e-05 |
| max_abs_diff_gradients | 5.029141902923584e-08 |
| max_rel_diff_gradients | 1.8189894035458565 |
| max_error_ratio_outputs | 0.007232554810748297 |
| max_error_ratio_gradients | 0.00038598531246973497 |
| compared_tensors | 60 |
| gradient_count | 52 |
| model_class | Wav2Vec2ForPreTraining |
| parameters | 54 |
| digests | config_sha256: ddb5b052c1753511bcbc045c9a6d75b06c70b094034df783bb7d773ef476d255; weights_sha256: 88bf2aa0800835f0ef0aa28311a54cd9b388709bc2173e6819554ace05b77539; inputs_sha256: 6aa51b2319b3e5f0eeaef4f14eace84c6106fd69772789c0e457a3b11a2a9af5 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 2.0116567611694336e-07 |
| max_rel_diff_outputs | 0.0003733458473109625 |
| max_abs_diff_gradients | 2.09808349609375e-05 |
| max_rel_diff_gradients | 0.4819628063092711 |
| max_error_ratio_outputs | 0.0013466845913604267 |
| max_error_ratio_gradients | 0.04462654407842511 |
| compared_tensors | 92 |
| gradient_count | 89 |
| model_class | WhisperForConditionalGeneration |
| parameters | 89 |
| digests | config_sha256: 6b9d4627a097a10eb0f2904e230eea717e313a9b7b9986ba482ddeb67350b9dc; weights_sha256: e7ec5d3920b9e3402c928865304d4224271b9b530fb1ca6ae9ad6f47fcca43b8; inputs_sha256: 256ed912914053778e91c3ef7ffa217687c781573b735d219dc572dddbe07697 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.9073486328125e-06 |
| max_rel_diff_outputs | 0.0002875441118807999 |
| max_abs_diff_gradients | 2.759695053100586e-05 |
| max_rel_diff_gradients | 0.14892378737316236 |
| max_error_ratio_outputs | 0.009240532785694212 |
| max_error_ratio_gradients | 0.08767996433339931 |
| compared_tensors | 49 |
| gradient_count | 47 |
| model_class | T5ForConditionalGeneration |
| parameters | 47 |
| digests | config_sha256: e235d461ad972920bca6d97b5912e3f40519132fc64c54ba54b29cf3274fdaa7; weights_sha256: 684e9ff5bf041525a2326bcf1f9635da8871e41f94422a298f0ff5a460db3d2f; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.1175870895385742e-08 |
| max_rel_diff_outputs | 4.179947635038989e-05 |
| max_abs_diff_gradients | 1.4901161193847656e-07 |
| max_rel_diff_gradients | 2.7284841053187847 |
| max_error_ratio_outputs | 7.818325548383348e-05 |
| max_error_ratio_gradients | 0.00044728491987335153 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForSequenceClassification |
| parameters | 43 |
| digests | config_sha256: 0a2a48d022ac0e531e4e9701dcff99594e09c8849388941a9badf5d719a573f7; weights_sha256: 6ffc443c840f72e82dac1ce11fcf6e0d32bf2596da856d367a46313aec54df9f; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 2.086162567138672e-07 |
| max_rel_diff_outputs | 0.0002914722386822196 |
| max_abs_diff_gradients | 2.6702880859375e-05 |
| max_rel_diff_gradients | 77.75 |
| max_error_ratio_outputs | 0.0013918778666144624 |
| max_error_ratio_gradients | 0.04503288227853621 |
| compared_tensors | 30 |
| gradient_count | 28 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: c7bdd20d7b75696b166ab9de430639f70eabc30ab6112f73ea3a1c149520b981; weights_sha256: 24a576b1d57abd332b5c7260ba0fb08b6316a5b68eeb0ee003f9a64284031e2d; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 8.940696716308594e-08 |
| max_rel_diff_outputs | 5.8343057176196036e-05 |
| max_abs_diff_gradients | 4.76837158203125e-06 |
| max_rel_diff_gradients | 29.103830456733704 |
| max_error_ratio_outputs | 0.00038003326025758225 |
| max_error_ratio_gradients | 0.005886500447537378 |
| compared_tensors | 41 |
| gradient_count | 39 |
| model_class | BertForTokenClassification |
| parameters | 41 |
| digests | config_sha256: 61aa00983b2ec7476bcf2e2891250d6c36fe8e47df8fe92905068918472262c7; weights_sha256: 4896d9c9cf004ce292b641c9efc3d643caa2bf24fae2aaf0ac19e00ee791b351; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.2665987014770508e-07 |
| max_rel_diff_outputs | 0.0003124212514807908 |
| max_abs_diff_gradients | 3.814697265625e-06 |
| max_rel_diff_gradients | 465.66128730773926 |
| max_error_ratio_outputs | 0.0007261219186942996 |
| max_error_ratio_gradients | 0.010017225558462671 |
| compared_tensors | 87 |
| gradient_count | 85 |
| model_class | MarianMTModel |
| parameters | 88 |
| digests | config_sha256: 7ee17db7e1be6f9d1a67ce767241389ee09d608b37f8b3db71e56df2364469f7; weights_sha256: 1724f5b2e7b3b05f26da01e4b55e7e5c8a32450b52ec608eb492a100bdd51209; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 2.086162567138672e-07 |
| max_rel_diff_outputs | 0.0002914722386822196 |
| max_abs_diff_gradients | 0.0 |
| max_rel_diff_gradients | 0.0 |
| max_error_ratio_outputs | 0.0013918778666144624 |
| max_error_ratio_gradients | 0.0 |
| compared_tensors | 1 |
| gradient_count | 0 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: 189a9fb785bca2db1aca3c7d1c533d19d467577612c0b896ee77fac7e1ba5393; weights_sha256: 1fa921a8f77a91b3f3b0895bc067454bfb625c8ed9cf85b0fc9f41723654f162; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | exact |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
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
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| hardware | AMD EPYC 9554 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | exact |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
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
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: AMD EPYC 9554 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: AMD EPYC 9554 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 1cf8135feea66510b4f5a3db0e5b138f99d413b5882a9fcf6c0930b7c562a6a4 |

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
| max_abs_diff_outputs | 7.450580596923828e-08 |
| max_rel_diff_outputs | 4.629245049858255e-06 |
| max_abs_diff_gradients | 0.02734375 |
| max_rel_diff_gradients | 58.20766091346741 |
| max_error_ratio_outputs | 1.281575992039983e-05 |
| max_error_ratio_gradients | 0.0038041410792891694 |
| compared_tensors | 46 |
| gradient_count | 43 |
| model_class | ASTForAudioClassification |
| parameters | 43 |
| digests | config_sha256: 9cf1d44637885cb3eff7e98b2f99f678e83ff691870ac9a581e56b19559ac4e0; weights_sha256: 06339e691c48e3e13985462fa22f795ef75e6797b53a68de759783d9a1886cf5; inputs_sha256: 0b1366196d7b5c6141eaa951e6141263402d003273c0aa4412778015206eafcf |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_abs_diff_outputs | 5.960464477539062e-07 |
| max_rel_diff_outputs | 1.1238662654303218e-05 |
| max_abs_diff_gradients | 1.4781951904296875e-05 |
| max_rel_diff_gradients | 4656.612873077393 |
| max_error_ratio_outputs | 2.0254554378333847e-05 |
| max_error_ratio_gradients | 0.0011890803831800317 |
| compared_tensors | 84 |
| gradient_count | 78 |
| model_class | CLIPModel |
| parameters | 80 |
| digests | config_sha256: b5891a7d8b0c2a692a1ddb8f82be10c57329c946f70baf95585cc44a01392109; weights_sha256: 76f3445171dc56f877646ca91bfe85357595243d679f61dd6dd407da30ed1921; inputs_sha256: 7fcaf0337bde2eed5fd70c8b45239cc9859a8fc8f5721c4309a8854c82ad4b53 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_rel_diff_outputs | 1.4604698790605757e-06 |
| max_abs_diff_gradients | 9.5367431640625e-07 |
| max_rel_diff_gradients | 160.07106751203537 |
| max_error_ratio_outputs | 9.127083158940852e-06 |
| max_error_ratio_gradients | 0.0001063880227229213 |
| compared_tensors | 43 |
| gradient_count | 40 |
| model_class | ViTForImageClassification |
| parameters | 40 |
| digests | config_sha256: f8ffb21ffe1206b27ae0586f41df558a7c1c4cc091646e82fc841d95c13cd270; weights_sha256: f6298f2cc0fd703c271791119f03419846d62d56ff0327c1451d9b9ae7cd3559; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_abs_diff_outputs | 1.0151416063308716e-06 |
| max_rel_diff_outputs | 0.00031643486152507577 |
| max_abs_diff_gradients | 0.5625 |
| max_rel_diff_gradients | 5820.766091346741 |
| max_error_ratio_outputs | 0.00018457232104028616 |
| max_error_ratio_gradients | 0.0037519975913101883 |
| compared_tensors | 41 |
| gradient_count | 38 |
| model_class | ViTMAEModel |
| parameters | 38 |
| digests | config_sha256: f4ed06745d89a29376abd42b492822eaa572eac256f9114ef41eddfae0e67fd1; weights_sha256: 8216ffd0a5033372c8cd1564e4d04005c02923bb49f328943a99c363b64b785d; inputs_sha256: 5421ed4db0bc5571928171968457375267848601523d15ea64da3c00a107e046 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

<a id="execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda"></a>

### l2:official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/instance-segmentation |
| case_id | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 4.4330954551696777e-07 |
| max_rel_diff_outputs | 0.062191722067338626 |
| max_abs_diff_gradients | 3.62396240234375e-05 |
| max_rel_diff_gradients | 9313.225746154785 |
| max_error_ratio_outputs | 7.583205994948743e-05 |
| max_error_ratio_gradients | 0.0018686602734097155 |
| compared_tensors | 165 |
| gradient_count | 161 |
| model_class | Mask2FormerForUniversalSegmentation |
| parameters | 184 |
| digests | config_sha256: 5f79efc1bcd4327f1b1a169ad73ff48d91e968fdab5de9d41c64b4d628fa9719; weights_sha256: 04509d9797a99a12793ec10e2deafc0ddf0d44b699ebb8435e1ad4973321b923; inputs_sha256: 4c1f0969250b7f982a26521d43a4c1812d5666c2033ddd531303857427a61de8 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_abs_diff_outputs | 1.341104507446289e-07 |
| max_rel_diff_outputs | 0.0001014938267394824 |
| max_abs_diff_gradients | 1.1444091796875e-05 |
| max_rel_diff_gradients | 356.52192309498787 |
| max_error_ratio_outputs | 2.3012987609687403e-05 |
| max_error_ratio_gradients | 0.0006684469637467788 |
| compared_tensors | 44 |
| gradient_count | 42 |
| model_class | BertForMaskedLM |
| parameters | 44 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: e6880def273f3902854429ebc06f6722c0b23b35d350393c0d7ce4f69ae7102a; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_abs_diff_outputs | 7.450580596923828e-09 |
| max_rel_diff_outputs | 6.2844694882391115e-06 |
| max_abs_diff_gradients | 1.1920928955078125e-07 |
| max_rel_diff_gradients | 3.467448550509289 |
| max_error_ratio_outputs | 1.3719719601309887e-06 |
| max_error_ratio_gradients | 1.7913462142351906e-05 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForMultipleChoice |
| parameters | 43 |
| digests | config_sha256: e1903336a41d5afe1403b2e88728f084c3575be4f7959118c1c40c5a935f4307; weights_sha256: beffcd01024292e1571a9c6866e48853656880af3bdc1ebffb9e76f78ca09687; inputs_sha256: 62f7ee3e293cea3d08cb63db30704119e22a190a32b019873e7f10a08e633084 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_abs_diff_outputs | 1.2665987014770508e-07 |
| max_rel_diff_outputs | 1.517178537041348e-05 |
| max_abs_diff_gradients | 0.0625 |
| max_rel_diff_gradients | 276.72839931153186 |
| max_error_ratio_outputs | 1.8971949347930754e-05 |
| max_error_ratio_gradients | 0.04371324113813384 |
| compared_tensors | 115 |
| gradient_count | 111 |
| model_class | DetrForObjectDetection |
| parameters | 197 |
| digests | config_sha256: 62f00826ef79bfbc72c9b841614234e72acb5e6256e983993020cd7e08eb515d; weights_sha256: 851a90823c81790259ceae2aad1017efebc991d157a2bf06723ece4c0a3261fd; inputs_sha256: 2abc3065a01c1b58c9d12d926ee1fa5e3d4f1d7b828a43ecce6da1709ba8ff87 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_rel_diff_outputs | 2.79879316038924e-06 |
| max_abs_diff_gradients | 9.5367431640625e-07 |
| max_rel_diff_gradients | 20.75 |
| max_error_ratio_outputs | 6.379418668456476e-06 |
| max_error_ratio_gradients | 7.661315566085852e-05 |
| compared_tensors | 42 |
| gradient_count | 39 |
| model_class | BertForQuestionAnswering |
| parameters | 41 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: bc674e2a5b78cdc52853bfd14556e94212eefa6d7f7a9bed5ed08f27433d188d; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_abs_diff_outputs | 4.94765117764473e-10 |
| max_rel_diff_outputs | 7.946628752162001e-05 |
| max_abs_diff_gradients | 9.5367431640625e-07 |
| max_rel_diff_gradients | 2.466666666666667 |
| max_error_ratio_outputs | 9.876300500473116e-08 |
| max_error_ratio_gradients | 1.0684043765262156e-05 |
| compared_tensors | 124 |
| gradient_count | 121 |
| model_class | SegformerForSemanticSegmentation |
| parameters | 124 |
| digests | config_sha256: f651b9c619a96552de8ffb84cef049bdb81905fe85fbbdf3b98dfd048565ff58; weights_sha256: ce15437b2c025f876b81bc45a08d114d3dfd4d5016d261f728ebac2af25fe6db; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

<a id="execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda"></a>

### l2:official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/pytorch/speech-pretraining |
| case_id | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 5.960464477539062e-07 |
| max_rel_diff_outputs | 8.275557680637034e-05 |
| max_abs_diff_gradients | 5.960464477539063e-08 |
| max_rel_diff_gradients | 3.637978807091713 |
| max_error_ratio_outputs | 6.915615264372341e-05 |
| max_error_ratio_gradients | 1.0555177867835494e-05 |
| compared_tensors | 60 |
| gradient_count | 52 |
| model_class | Wav2Vec2ForPreTraining |
| parameters | 54 |
| digests | config_sha256: ddb5b052c1753511bcbc045c9a6d75b06c70b094034df783bb7d773ef476d255; weights_sha256: 88bf2aa0800835f0ef0aa28311a54cd9b388709bc2173e6819554ace05b77539; inputs_sha256: 6aa51b2319b3e5f0eeaef4f14eace84c6106fd69772789c0e457a3b11a2a9af5 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_abs_diff_outputs | 2.384185791015625e-07 |
| max_rel_diff_outputs | 0.0003279584585952446 |
| max_abs_diff_gradients | 1.52587890625e-05 |
| max_rel_diff_gradients | 1.95 |
| max_error_ratio_outputs | 2.8730481316848297e-05 |
| max_error_ratio_gradients | 0.0009237135748946967 |
| compared_tensors | 92 |
| gradient_count | 89 |
| model_class | WhisperForConditionalGeneration |
| parameters | 89 |
| digests | config_sha256: 6b9d4627a097a10eb0f2904e230eea717e313a9b7b9986ba482ddeb67350b9dc; weights_sha256: e7ec5d3920b9e3402c928865304d4224271b9b530fb1ca6ae9ad6f47fcca43b8; inputs_sha256: 256ed912914053778e91c3ef7ffa217687c781573b735d219dc572dddbe07697 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_abs_diff_outputs | 1.1920928955078125e-06 |
| max_rel_diff_outputs | 0.0005315603405361166 |
| max_abs_diff_gradients | 1.621246337890625e-05 |
| max_rel_diff_gradients | 0.12666666666666668 |
| max_error_ratio_outputs | 0.00013794947653479405 |
| max_error_ratio_gradients | 0.0012291467242064094 |
| compared_tensors | 49 |
| gradient_count | 47 |
| model_class | T5ForConditionalGeneration |
| parameters | 47 |
| digests | config_sha256: e235d461ad972920bca6d97b5912e3f40519132fc64c54ba54b29cf3274fdaa7; weights_sha256: 684e9ff5bf041525a2326bcf1f9635da8871e41f94422a298f0ff5a460db3d2f; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_rel_diff_outputs | 4.6569207663739273e-05 |
| max_abs_diff_gradients | 8.940696716308594e-08 |
| max_rel_diff_gradients | 2.7000623958883807 |
| max_error_ratio_outputs | 1.434540634123768e-06 |
| max_error_ratio_gradients | 8.586806806406835e-06 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForSequenceClassification |
| parameters | 43 |
| digests | config_sha256: 0a2a48d022ac0e531e4e9701dcff99594e09c8849388941a9badf5d719a573f7; weights_sha256: 6ffc443c840f72e82dac1ce11fcf6e0d32bf2596da856d367a46313aec54df9f; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_rel_diff_outputs | 0.00019916351324437363 |
| max_abs_diff_gradients | 2.288818359375e-05 |
| max_rel_diff_gradients | 20489.096641540527 |
| max_error_ratio_outputs | 1.947877090847791e-05 |
| max_error_ratio_gradients | 0.0022733128229998636 |
| compared_tensors | 30 |
| gradient_count | 28 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: c7bdd20d7b75696b166ab9de430639f70eabc30ab6112f73ea3a1c149520b981; weights_sha256: 24a576b1d57abd332b5c7260ba0fb08b6316a5b68eeb0ee003f9a64284031e2d; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_rel_diff_outputs | 1.944749662099746e-05 |
| max_abs_diff_gradients | 1.9073486328125e-06 |
| max_rel_diff_gradients | 80.03553375601768 |
| max_error_ratio_outputs | 6.557451696630461e-06 |
| max_error_ratio_gradients | 0.00018647038442171524 |
| compared_tensors | 41 |
| gradient_count | 39 |
| model_class | BertForTokenClassification |
| parameters | 41 |
| digests | config_sha256: 61aa00983b2ec7476bcf2e2891250d6c36fe8e47df8fe92905068918472262c7; weights_sha256: 4896d9c9cf004ce292b641c9efc3d643caa2bf24fae2aaf0ac19e00ee791b351; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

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
| max_rel_diff_outputs | 0.0015473887814313346 |
| max_abs_diff_gradients | 3.814697265625e-06 |
| max_rel_diff_gradients | 240.10660126805305 |
| max_error_ratio_outputs | 1.5570100393671822e-05 |
| max_error_ratio_gradients | 0.0002616192136370424 |
| compared_tensors | 87 |
| gradient_count | 85 |
| model_class | MarianMTModel |
| parameters | 88 |
| digests | config_sha256: 7ee17db7e1be6f9d1a67ce767241389ee09d608b37f8b3db71e56df2364469f7; weights_sha256: 1724f5b2e7b3b05f26da01e4b55e7e5c8a32450b52ec608eb492a100bdd51209; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

<a id="execution-l2-official-example-examples-quantization-custom-quantization-py-cuda"></a>

### l2:official:example:examples/quantization/custom_quantization.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/quantization |
| case_id | official:example:examples/quantization/custom_quantization.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.341104507446289e-07 |
| max_rel_diff_outputs | 0.00019916351324437363 |
| max_abs_diff_gradients | 0.0 |
| max_rel_diff_gradients | 0.0 |
| max_error_ratio_outputs | 1.947877090847791e-05 |
| max_error_ratio_gradients | 0.0 |
| compared_tensors | 1 |
| gradient_count | 0 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: 189a9fb785bca2db1aca3c7d1c533d19d467577612c0b896ee77fac7e1ba5393; weights_sha256: 1fa921a8f77a91b3f3b0895bc067454bfb625c8ed9cf85b0fc9f41723654f162; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

<a id="execution-l2-official-example-examples-scheduler-run-greedy-py-cuda"></a>

### l2:official:example:examples/scheduler/run_greedy.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | examples/scheduler |
| case_id | official:example:examples/scheduler/run_greedy.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | exact |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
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
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

<a id="execution-l2-official-test-tests-utils-test-model-output-py-cuda"></a>

### l2:official:test:tests/utils/test_model_output.py:cuda

| Field | Recorded value |
|---|---|
| level | L2 |
| result | pass |
| task | unit-tests |
| case_id | official:test:tests/utils/test_model_output.py |
| backend_pair | torch, jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| dtype | float32 |
| seed | 0 |
| tolerance | exact |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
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
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; compat_source_commit: aee29b0da2e67b298d9d17cf8bfd56db192bf84f; framework_payload_sha256: jittor: c2031c3caef0fe72fc95a6539f1e8423b56d939fcf4d4dbca5ac77d204f079b4; jittor-compat: b81a9bf2525cd698b7ec697a746c3cac39b12738610ade849e9b268f2b2545fb; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | caeec2576858b5291693792f33d2d1781e52a1257809d63a834cd42b371a1927 |

<a id="resolved-findings"></a>

## Resolved L2 findings

| Finding | PR | Fixed in | Status | Verification |
|---|---|---|---|---|
| Tensor.expand rejects Jittor's own Var.shape (NanoVector) as a single size argument, so the Wav2Vec2 pretraining perplexity path raises TypeError before any comparison. | https://github.com/uyzhang/jittor/pull/11 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | verified fixed at 8ba6624 (uniform re-pin): the expand failure and the lazy saved-version guard both no longer block backward | CPU: 60 tensors, max abs 1.12e-06 forward / 7.45e-08 gradients; CUDA: 60 tensors, max abs 8.34e-07 forward / 5.40e-08 gradients |
| scaled_dot_product_attention backward returns no attn_mask gradient, so Swin's relative_position_bias_table parameters have grad=None (157 of 161 gradients compared). | https://github.com/uyzhang/jittor/pull/12 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | verified fixed at 8ba6624 (uniform re-pin): attn_mask gradients and lazy saved-version guard | CPU: 165 tensors, max abs 2.24e-07 forward / 5.53e-05 gradients; CUDA: 165 tensors, max abs 2.68e-07 forward / 3.05e-05 gradients |
| the saved-storage version guard added by upstream 8ceccd97 reported an in-place modification when a lazy setitem/getitem graph optimization adopted its input storage; native Torch accepts the pattern | https://github.com/uyzhang/jittor/pull/13 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | fixed and verified at 8ba6624 (uniform re-pin) | full 22-case CPU and 17-case CUDA L2 matrices pass; the previously guard-blocked cases (speech-pretraining, semantic-segmentation, image-pretraining, instance-segmentation) all pass; 66 compat tests pass on CPU and CUDA at the fix commit |

## Unit tests and current acceptance

Recorded host: 226 passed, 0 skipped. Controlled fixtures, package/import boundaries and tool negative tests only; no numerical or device acceptance.

Official candidate records: 31; recorded node executions: 60.

Run `python tools/run_host_tests.py`; use [testing and reproduction commands](testing.en.md) for official executions and their limits.
