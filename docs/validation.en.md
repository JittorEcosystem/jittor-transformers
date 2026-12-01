# Validation records

[中文](validation.md) · [English](validation.en.md)

Unit tests first; then common workflows, extensions, scaling and specialized tasks.

Generated from the same scope and evidence as the support matrix. Each task has a stable section.

[Support matrix](support.en.md) · [Testing](testing.en.md)

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:test:tests/models/bert/test_modeling_bert.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-models-bert-test-modeling-bert-py-cpu) | Other configurations |
| CPU | official:test:tests/models/clip/test_modeling_clip.py; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-models-clip-test-modeling-clip-py-cpu) | Other configurations |
| CPU | official:test:tests/models/t5/test_modeling_t5.py; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-models-t5-test-modeling-t5-py-cpu) | Other configurations |
| CPU | official:test:tests/models/vit/test_modeling_vit.py; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-models-vit-test-modeling-vit-py-cpu) | Other configurations |
| CPU | official:test:tests/models/whisper/test_modeling_whisper.py; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor | Verified | [Execution summary](#execution-official-test-tests-models-whisper-test-modeling-whisper-py-cpu) | Other configurations |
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
| CPU | official:example:examples/pytorch/text-generation/run_generation.py; level: L2; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: AMD EPYC 7763 64-Core Processor; workflow_hardware: AMD EPYC 7543 32-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-text-generation-run-generation-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-generation-run-generation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/text-generation/run_generation.py; level: L2; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-text-generation-run-generation-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-generation-run-generation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-language-modeling"></a>

## Language modeling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/language-modeling/run_mlm.py; level: L2; hardware: AMD EPYC 7543 32-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu) | Other configurations |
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
| CPU | official:example:examples/quantization/custom_quantization_int8_example.py; scope: Variant outside the declared representative scope; the quantization task declares the custom_quantization.py workflow. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-text-classification"></a>

## Text classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-classification/run_classification.py; level: L2; hardware: AMD EPYC 7543 32-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-text-classification-run-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-classification-run-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/text-classification/run_classification.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-text-classification-run-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-classification-run-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-question-answering"></a>

## Question answering

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/question-answering/run_qa.py; level: L2; hardware: AMD EPYC 7543 32-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-question-answering-run-qa-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-question-answering-run-qa-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/question-answering/run_qa.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-question-answering-run-qa-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-question-answering-run-qa-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-summarization"></a>

## Summarization

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/summarization)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/summarization/run_summarization.py; level: L2; hardware: AMD EPYC 7543 32-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-summarization-run-summarization-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-summarization-run-summarization-py-cpu) | Other configurations |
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
| CPU | official:example:examples/pytorch/translation/run_translation.py; level: L2; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor; workflow_hardware: AMD EPYC 7543 32-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-translation-run-translation-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-translation-run-translation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-translation-run-translation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/translation/run_translation.py; level: L2; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-translation-run-translation-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-translation-run-translation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-translation-run-translation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-token-classification"></a>

## Token classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/token-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/token-classification/run_ner.py; level: L2; hardware: AMD EPYC 7543 32-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-token-classification-run-ner-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-token-classification-run-ner-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/token-classification/run_ner.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-token-classification-run-ner-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-token-classification-run-ner-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-image-classification"></a>

## Image classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-classification/run_image_classification.py; level: L2; hardware: AMD EPYC 7543 32-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/image-classification/run_image_classification.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-recognition"></a>

## Speech recognition

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; level: L2; hardware: AMD EPYC 7543 32-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-contrastive-image-text"></a>

## Contrastive image-text learning

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/contrastive-image-text)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/contrastive-image-text/run_clip.py; level: L2; hardware: AMD EPYC 7543 32-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/contrastive-image-text/run_clip.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-object-detection"></a>

## Object detection

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/object-detection)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/object-detection/run_object_detection.py; level: L2; test_nodes: tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor; workflow_hardware: AMD EPYC 7543 32-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/object-detection/run_object_detection.py; level: L2; test_nodes: tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-semantic-segmentation"></a>

## Semantic segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/semantic-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; level: L2; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor; workflow_hardware: AMD EPYC 7543 32-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; level: L2; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-instance-segmentation"></a>

## Instance segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/instance-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; level: L2; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor; workflow_hardware: AMD EPYC 7543 32-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; level: L2; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-audio-classification"></a>

## Audio classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/audio-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/audio-classification/run_audio_classification.py; level: L2; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor; workflow_hardware: AMD EPYC 7543 32-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/audio-classification/run_audio_classification.py; level: L2; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-multiple-choice"></a>

## Multiple choice

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/multiple-choice)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/multiple-choice/run_swag.py; level: L2; hardware: AMD EPYC 7543 32-Core Processor | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/multiple-choice/run_swag.py; level: L2; hardware: NVIDIA GeForce RTX 4090 | Verified | [Execution summary](#execution-workflow-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-training"></a>

## Distributed training

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/training)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/training/distributed_training.py; scope: The official example uses NCCL point-to-point send/recv, which requires Jittor CUDA; the declared scope is the two-rank CUDA workflow. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-context-parallel-py"></a>

## Context parallelism

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/context_parallel.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/context_parallel.py; scope: The official example hardcodes device="cuda" and initializes a CUDA device mesh (init_device_mesh("cuda", ...)); its declared scope is the CUDA workflow, so the CPU cell is not applicable. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | No configuration recorded | Unverified | — | All configurations unverified |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-3d-parallel-checks-py"></a>
<a id="examples-3d-parallel-py"></a>

## 3D parallelism

[Official task](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/3D_parallel.py)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/3D_parallel.py; scope: The official example hardcodes CUDA device meshes (init_device_mesh("cuda", ...)) and multi-process torch.distributed; its declared scope is the CUDA workflow, so the CPU cell is not applicable. | Not applicable | — | Other configurations |
| CPU | official:example:examples/pytorch/3d_parallel_checks.py; scope: Blocked: 3D parallelism needs multi-process torch.distributed across devices; Jittor's distributed frontend requires jittor.distributed.launch. | Blocked | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/3d_parallel_checks.py; scope: Blocked: 3D parallelism needs multi-process torch.distributed, DTensor/device-mesh and point-to-point support that the frontend does not provide. | Blocked | — | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-image-pretraining"></a>

## Image pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-pretraining/run_mae.py; level: L2; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: AMD EPYC 7763 64-Core Processor; workflow_hardware: AMD EPYC 7543 32-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/image-pretraining/run_mae.py; level: L2; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-pretraining"></a>

## Speech pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; level: L2; test_nodes: tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism; hardware: AMD EPYC 7763 64-Core Processor; workflow_hardware: AMD EPYC 7543 32-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu) · [Execution summary](#execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; level: L2; test_nodes: tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090; workflow_hardware: NVIDIA GeForce RTX 4090 | Verified | [Workflow run](#execution-workflow-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda) · [Execution summary](#execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-scheduler"></a>

## Training with GreedyLR learning-rate scheduling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/scheduler)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/scheduler/run_greedy.py; level: L2; test_nodes: tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params; hardware: AMD EPYC 7763 64-Core Processor; workflow_hardware: AMD EPYC 7543 32-Core Processor | Verified | [Workflow run](#execution-workflow-official-example-examples-scheduler-run-greedy-py-cpu) · [Execution summary](#execution-official-example-examples-scheduler-run-greedy-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-scheduler-run-greedy-py-cpu) | Other configurations |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 23.662 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 23.027 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 13.733 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 12.922 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 53.138 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 17.185 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 35.512 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 53.19 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 10.476 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 22.199 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 20.168 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 40.069 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 18.552 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 12.4 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 16.432 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 10.702 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 9.298 |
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
| hardware | AMD EPYC 7543 32-Core Processor |
| exit_code | 0 |
| torch_namespace_owned | True |
| native_torch_modules | — |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| upstream_payload_sha256 | ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 24.269 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 43.097 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 28.89 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 28.945 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 25.753 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 118.983 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 17.223 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 35.538 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 93.169 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 33.987 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 42.825 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 48.605 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 17.759 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 66.109 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 43.168 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 27.326 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 47.075 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 22.232 |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| duration_sec | 42.786 |
| command | python, examples/pytorch/translation/run_translation.py, --model_name_or_path, &lt;FIXTURES>/tiny-bart, --source_lang, en, --target_lang, ro, --train_file, &lt;FIXTURES>/trans.json, --validation_file, &lt;FIXTURES>/trans.json, --do_train, --do_eval, --predict_with_generate, --max_steps, 2, --per_device_train_batch_size, 2, --max_source_length, 24, --max_target_length, 24, --dataloader_num_workers, 0, --save_strategy, no, --report_to, none, --output_dir, &lt;OUTPUT_DIR> |
| notes | — |
| error | — |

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism`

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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| framework_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
| compat_source_commit | 9c418cc7333512a197df6c07e0d0a01c6951a1bf |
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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.30385160446167e-07 |
| max_rel_diff_outputs | 1.568787204045722e-05 |
| max_abs_diff_gradients | 0.03125 |
| max_rel_diff_gradients | 14.551915228366852 |
| max_error_ratio_outputs | 0.0010594794323883056 |
| max_error_ratio_gradients | 0.097899298605914 |
| compared_tensors | 46 |
| gradient_count | 43 |
| model_class | ASTForAudioClassification |
| parameters | 43 |
| digests | config_sha256: 9cf1d44637885cb3eff7e98b2f99f678e83ff691870ac9a581e56b19559ac4e0; weights_sha256: 06339e691c48e3e13985462fa22f795ef75e6797b53a68de759783d9a1886cf5; inputs_sha256: 0b1366196d7b5c6141eaa951e6141263402d003273c0aa4412778015206eafcf |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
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
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 4.0978193283081055e-08 |
| max_rel_diff_outputs | 7.074308471876698e-07 |
| max_abs_diff_gradients | 1.3113021850585938e-06 |
| max_rel_diff_gradients | 203.72681319713593 |
| max_error_ratio_outputs | 0.0002594782167636015 |
| max_error_ratio_gradients | 0.004257375443715354 |
| compared_tensors | 43 |
| gradient_count | 40 |
| model_class | ViTForImageClassification |
| parameters | 40 |
| digests | config_sha256: f8ffb21ffe1206b27ae0586f41df558a7c1c4cc091646e82fc841d95c13cd270; weights_sha256: f6298f2cc0fd703c271791119f03419846d62d56ff0327c1451d9b9ae7cd3559; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.6521662473678589e-06 |
| max_rel_diff_outputs | 0.00025119520943958445 |
| max_abs_diff_gradients | 0.4375 |
| max_rel_diff_gradients | 698.4919309616089 |
| max_error_ratio_outputs | 0.013766282621732559 |
| max_error_ratio_gradients | 0.19857904592168246 |
| compared_tensors | 41 |
| gradient_count | 38 |
| model_class | ViTMAEModel |
| parameters | 38 |
| digests | config_sha256: f4ed06745d89a29376abd42b492822eaa572eac256f9114ef41eddfae0e67fd1; weights_sha256: 8216ffd0a5033372c8cd1564e4d04005c02923bb49f328943a99c363b64b785d; inputs_sha256: 5421ed4db0bc5571928171968457375267848601523d15ea64da3c00a107e046 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 4.6193599700927734e-07 |
| max_rel_diff_outputs | 0.06423292588189392 |
| max_abs_diff_gradients | 5.7220458984375e-05 |
| max_rel_diff_gradients | 2517.4813345074654 |
| max_error_ratio_outputs | 0.002315825712325009 |
| max_error_ratio_gradients | 0.10066245124526091 |
| compared_tensors | 165 |
| gradient_count | 161 |
| model_class | Mask2FormerForUniversalSegmentation |
| parameters | 184 |
| digests | config_sha256: 5f79efc1bcd4327f1b1a169ad73ff48d91e968fdab5de9d41c64b4d628fa9719; weights_sha256: 04509d9797a99a12793ec10e2deafc0ddf0d44b699ebb8435e1ad4973321b923; inputs_sha256: 4c1f0969250b7f982a26521d43a4c1812d5666c2033ddd531303857427a61de8 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 2.086162567138672e-07 |
| max_rel_diff_outputs | 0.0002715122450500019 |
| max_abs_diff_gradients | 1.9073486328125e-05 |
| max_rel_diff_gradients | 116.41532182693481 |
| max_error_ratio_outputs | 0.0012361890434578135 |
| max_error_ratio_gradients | 0.050475266698690416 |
| compared_tensors | 44 |
| gradient_count | 42 |
| model_class | BertForMaskedLM |
| parameters | 44 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: e6880def273f3902854429ebc06f6722c0b23b35d350393c0d7ce4f69ae7102a; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.1175870895385742e-08 |
| max_rel_diff_outputs | 4.299897331682173e-06 |
| max_abs_diff_gradients | 2.384185791015625e-07 |
| max_rel_diff_gradients | 4.070265638389031 |
| max_error_ratio_outputs | 9.56965375518987e-05 |
| max_error_ratio_gradients | 0.0006760743322423715 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForMultipleChoice |
| parameters | 43 |
| digests | config_sha256: e1903336a41d5afe1403b2e88728f084c3575be4f7959118c1c40c5a935f4307; weights_sha256: beffcd01024292e1571a9c6866e48853656880af3bdc1ebffb9e76f78ca09687; inputs_sha256: 62f7ee3e293cea3d08cb63db30704119e22a190a32b019873e7f10a08e633084 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.043081283569336e-07 |
| max_rel_diff_outputs | 2.7429804636317063e-05 |
| max_abs_diff_gradients | 0.01220703125 |
| max_rel_diff_gradients | 101.31985582560038 |
| max_error_ratio_outputs | 0.0007034463010964528 |
| max_error_ratio_gradients | 0.4486023996150175 |
| compared_tensors | 115 |
| gradient_count | 111 |
| model_class | DetrForObjectDetection |
| parameters | 197 |
| digests | config_sha256: 62f00826ef79bfbc72c9b841614234e72acb5e6256e983993020cd7e08eb515d; weights_sha256: 851a90823c81790259ceae2aad1017efebc991d157a2bf06723ece4c0a3261fd; inputs_sha256: 2abc3065a01c1b58c9d12d926ee1fa5e3d4f1d7b828a43ecce6da1709ba8ff87 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.1920928955078125e-07 |
| max_rel_diff_outputs | 3.1896342355289714e-06 |
| max_abs_diff_gradients | 1.430511474609375e-06 |
| max_rel_diff_gradients | 12.732925824820995 |
| max_error_ratio_outputs | 0.0004482472373978459 |
| max_error_ratio_gradients | 0.001932519958872883 |
| compared_tensors | 42 |
| gradient_count | 39 |
| model_class | BertForQuestionAnswering |
| parameters | 41 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: bc674e2a5b78cdc52853bfd14556e94212eefa6d7f7a9bed5ed08f27433d188d; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 8.149072527885437e-10 |
| max_rel_diff_outputs | 6.587616280892323e-05 |
| max_abs_diff_gradients | 1.9073486328125e-06 |
| max_rel_diff_gradients | 0.4165210723876953 |
| max_error_ratio_outputs | 8.08351206388456e-06 |
| max_error_ratio_gradients | 0.0007849186114752087 |
| compared_tensors | 124 |
| gradient_count | 121 |
| model_class | SegformerForSemanticSegmentation |
| parameters | 124 |
| digests | config_sha256: f651b9c619a96552de8ffb84cef049bdb81905fe85fbbdf3b98dfd048565ff58; weights_sha256: ce15437b2c025f876b81bc45a08d114d3dfd4d5016d261f728ebac2af25fe6db; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.1175870895385742e-06 |
| max_rel_diff_outputs | 5.517647275201854e-05 |
| max_abs_diff_gradients | 4.470348358154297e-08 |
| max_rel_diff_gradients | 2.9558577807620168 |
| max_error_ratio_outputs | 0.0061198601992488505 |
| max_error_ratio_gradients | 0.00036861664527977465 |
| compared_tensors | 60 |
| gradient_count | 52 |
| model_class | Wav2Vec2ForPreTraining |
| parameters | 54 |
| digests | config_sha256: ddb5b052c1753511bcbc045c9a6d75b06c70b094034df783bb7d773ef476d255; weights_sha256: 88bf2aa0800835f0ef0aa28311a54cd9b388709bc2173e6819554ace05b77539; inputs_sha256: 6aa51b2319b3e5f0eeaef4f14eace84c6106fd69772789c0e457a3b11a2a9af5 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 2.682209014892578e-07 |
| max_rel_diff_outputs | 0.0007755132678671626 |
| max_abs_diff_gradients | 2.288818359375e-05 |
| max_rel_diff_gradients | 0.8158437695602418 |
| max_error_ratio_outputs | 0.0014893801815115308 |
| max_error_ratio_gradients | 0.09624227720404387 |
| compared_tensors | 92 |
| gradient_count | 89 |
| model_class | WhisperForConditionalGeneration |
| parameters | 89 |
| digests | config_sha256: 6b9d4627a097a10eb0f2904e230eea717e313a9b7b9986ba482ddeb67350b9dc; weights_sha256: e7ec5d3920b9e3402c928865304d4224271b9b530fb1ca6ae9ad6f47fcca43b8; inputs_sha256: 256ed912914053778e91c3ef7ffa217687c781573b735d219dc572dddbe07697 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.6689300537109375e-06 |
| max_rel_diff_outputs | 0.0005541446713701585 |
| max_abs_diff_gradients | 2.7179718017578125e-05 |
| max_rel_diff_gradients | 0.23738538128562983 |
| max_error_ratio_outputs | 0.00638385004171846 |
| max_error_ratio_gradients | 0.09561908283073518 |
| compared_tensors | 49 |
| gradient_count | 47 |
| model_class | T5ForConditionalGeneration |
| parameters | 47 |
| digests | config_sha256: e235d461ad972920bca6d97b5912e3f40519132fc64c54ba54b29cf3274fdaa7; weights_sha256: 684e9ff5bf041525a2326bcf1f9635da8871e41f94422a298f0ff5a460db3d2f; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 7.450580596923828e-09 |
| max_rel_diff_outputs | 2.6519914515319454e-05 |
| max_abs_diff_gradients | 1.7881393432617188e-07 |
| max_rel_diff_gradients | 5.002220859751105 |
| max_error_ratio_outputs | 7.188525886322912e-05 |
| max_error_ratio_gradients | 0.0005311507681071896 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForSequenceClassification |
| parameters | 43 |
| digests | config_sha256: 0a2a48d022ac0e531e4e9701dcff99594e09c8849388941a9badf5d719a573f7; weights_sha256: 6ffc443c840f72e82dac1ce11fcf6e0d32bf2596da856d367a46313aec54df9f; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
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
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.4901161193847656e-07 |
| max_rel_diff_outputs | 7.786973919639037e-05 |
| max_abs_diff_gradients | 2.384185791015625e-06 |
| max_rel_diff_gradients | 65.48361852765083 |
| max_error_ratio_outputs | 0.00035353190249262054 |
| max_error_ratio_gradients | 0.005032888669231258 |
| compared_tensors | 41 |
| gradient_count | 39 |
| model_class | BertForTokenClassification |
| parameters | 41 |
| digests | config_sha256: 61aa00983b2ec7476bcf2e2891250d6c36fe8e47df8fe92905068918472262c7; weights_sha256: 4896d9c9cf004ce292b641c9efc3d643caa2bf24fae2aaf0ac19e00ee791b351; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 2.384185791015625e-07 |
| max_rel_diff_outputs | 0.001395624045142156 |
| max_abs_diff_gradients | 2.86102294921875e-06 |
| max_rel_diff_gradients | 57.0 |
| max_error_ratio_outputs | 0.0006305471846694811 |
| max_error_ratio_gradients | 0.012488088241689423 |
| compared_tensors | 87 |
| gradient_count | 85 |
| model_class | MarianMTModel |
| parameters | 88 |
| digests | config_sha256: 7ee17db7e1be6f9d1a67ce767241389ee09d608b37f8b3db71e56df2364469f7; weights_sha256: 1724f5b2e7b3b05f26da01e4b55e7e5c8a32450b52ec608eb492a100bdd51209; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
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
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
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
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| hardware | AMD EPYC 7763 64-Core Processor |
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
| oracle | backend: torch; torch: 2.11.0+cpu; torch_api: 2.11.0+cpu; transformers: 5.9.0; hardware: AMD EPYC 7763 64-Core Processor; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: AMD EPYC 7763 64-Core Processor |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 86f9f00929f7556ea4028d9bc9246b7a204d297b4636843c16a9bb3f6c8eb78a |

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
| max_rel_diff_gradients | 203.72681319713593 |
| max_error_ratio_outputs | 1.281575992039983e-05 |
| max_error_ratio_gradients | 0.0038041410792891694 |
| compared_tensors | 46 |
| gradient_count | 43 |
| model_class | ASTForAudioClassification |
| parameters | 43 |
| digests | config_sha256: 9cf1d44637885cb3eff7e98b2f99f678e83ff691870ac9a581e56b19559ac4e0; weights_sha256: 06339e691c48e3e13985462fa22f795ef75e6797b53a68de759783d9a1886cf5; inputs_sha256: 0b1366196d7b5c6141eaa951e6141263402d003273c0aa4412778015206eafcf |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_rel_diff_gradients | 4889.443516731262 |
| max_error_ratio_outputs | 2.0254554378333847e-05 |
| max_error_ratio_gradients | 0.0011890803831800317 |
| compared_tensors | 84 |
| gradient_count | 78 |
| model_class | CLIPModel |
| parameters | 80 |
| digests | config_sha256: b5891a7d8b0c2a692a1ddb8f82be10c57329c946f70baf95585cc44a01392109; weights_sha256: 76f3445171dc56f877646ca91bfe85357595243d679f61dd6dd407da30ed1921; inputs_sha256: 7fcaf0337bde2eed5fd70c8b45239cc9859a8fc8f5721c4309a8854c82ad4b53 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_rel_diff_gradients | 334.6940502524376 |
| max_error_ratio_outputs | 9.127083158940852e-06 |
| max_error_ratio_gradients | 0.00010284175529882392 |
| compared_tensors | 43 |
| gradient_count | 40 |
| model_class | ViTForImageClassification |
| parameters | 40 |
| digests | config_sha256: f8ffb21ffe1206b27ae0586f41df558a7c1c4cc091646e82fc841d95c13cd270; weights_sha256: f6298f2cc0fd703c271791119f03419846d62d56ff0327c1451d9b9ae7cd3559; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_rel_diff_gradients | 11641.532182693481 |
| max_error_ratio_outputs | 0.00018457232104028616 |
| max_error_ratio_gradients | 0.0037519975913101883 |
| compared_tensors | 41 |
| gradient_count | 38 |
| model_class | ViTMAEModel |
| parameters | 38 |
| digests | config_sha256: f4ed06745d89a29376abd42b492822eaa572eac256f9114ef41eddfae0e67fd1; weights_sha256: 8216ffd0a5033372c8cd1564e4d04005c02923bb49f328943a99c363b64b785d; inputs_sha256: 5421ed4db0bc5571928171968457375267848601523d15ea64da3c00a107e046 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_abs_diff_outputs | 3.2316893339157104e-07 |
| max_rel_diff_outputs | 0.027974636329727715 |
| max_abs_diff_gradients | 1.9073486328125e-05 |
| max_rel_diff_gradients | 9313.225746154785 |
| max_error_ratio_outputs | 6.423103138621398e-05 |
| max_error_ratio_gradients | 0.0011545060296567148 |
| compared_tensors | 165 |
| gradient_count | 161 |
| model_class | Mask2FormerForUniversalSegmentation |
| parameters | 184 |
| digests | config_sha256: 5f79efc1bcd4327f1b1a169ad73ff48d91e968fdab5de9d41c64b4d628fa9719; weights_sha256: 04509d9797a99a12793ec10e2deafc0ddf0d44b699ebb8435e1ad4973321b923; inputs_sha256: 4c1f0969250b7f982a26521d43a4c1812d5666c2033ddd531303857427a61de8 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_rel_diff_gradients | 472.9372449219227 |
| max_error_ratio_outputs | 2.3012987609687403e-05 |
| max_error_ratio_gradients | 0.0006684469637467788 |
| compared_tensors | 44 |
| gradient_count | 42 |
| model_class | BertForMaskedLM |
| parameters | 44 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: e6880def273f3902854429ebc06f6722c0b23b35d350393c0d7ce4f69ae7102a; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_rel_diff_gradients | 3.581135388230905 |
| max_error_ratio_outputs | 1.3719719601309887e-06 |
| max_error_ratio_gradients | 1.7913462142351906e-05 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForMultipleChoice |
| parameters | 43 |
| digests | config_sha256: e1903336a41d5afe1403b2e88728f084c3575be4f7959118c1c40c5a935f4307; weights_sha256: beffcd01024292e1571a9c6866e48853656880af3bdc1ebffb9e76f78ca09687; inputs_sha256: 62f7ee3e293cea3d08cb63db30704119e22a190a32b019873e7f10a08e633084 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_abs_diff_gradients | 0.0546875 |
| max_rel_diff_gradients | 276.72839931153186 |
| max_error_ratio_outputs | 1.8971949347930754e-05 |
| max_error_ratio_gradients | 0.04172627563185503 |
| compared_tensors | 115 |
| gradient_count | 111 |
| model_class | DetrForObjectDetection |
| parameters | 197 |
| digests | config_sha256: 62f00826ef79bfbc72c9b841614234e72acb5e6256e983993020cd7e08eb515d; weights_sha256: 851a90823c81790259ceae2aad1017efebc991d157a2bf06723ece4c0a3261fd; inputs_sha256: 2abc3065a01c1b58c9d12d926ee1fa5e3d4f1d7b828a43ecce6da1709ba8ff87 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_rel_diff_gradients | 17.280399333685637 |
| max_error_ratio_outputs | 6.379418668456476e-06 |
| max_error_ratio_gradients | 7.661315566085852e-05 |
| compared_tensors | 42 |
| gradient_count | 39 |
| model_class | BertForQuestionAnswering |
| parameters | 41 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: bc674e2a5b78cdc52853bfd14556e94212eefa6d7f7a9bed5ed08f27433d188d; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_rel_diff_gradients | 2.1818181818181817 |
| max_error_ratio_outputs | 9.876300500473116e-08 |
| max_error_ratio_gradients | 1.0684043765262156e-05 |
| compared_tensors | 124 |
| gradient_count | 121 |
| model_class | SegformerForSemanticSegmentation |
| parameters | 124 |
| digests | config_sha256: f651b9c619a96552de8ffb84cef049bdb81905fe85fbbdf3b98dfd048565ff58; weights_sha256: ce15437b2c025f876b81bc45a08d114d3dfd4d5016d261f728ebac2af25fe6db; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_abs_diff_outputs | 5.364418029785156e-07 |
| max_rel_diff_outputs | 5.884841017341891e-05 |
| max_abs_diff_gradients | 6.705522537231445e-08 |
| max_rel_diff_gradients | 4.092726157978177 |
| max_error_ratio_outputs | 7.125179363292716e-05 |
| max_error_ratio_gradients | 1.2666213441402592e-05 |
| compared_tensors | 60 |
| gradient_count | 52 |
| model_class | Wav2Vec2ForPreTraining |
| parameters | 54 |
| digests | config_sha256: ddb5b052c1753511bcbc045c9a6d75b06c70b094034df783bb7d773ef476d255; weights_sha256: 88bf2aa0800835f0ef0aa28311a54cd9b388709bc2173e6819554ace05b77539; inputs_sha256: 6aa51b2319b3e5f0eeaef4f14eace84c6106fd69772789c0e457a3b11a2a9af5 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_rel_diff_gradients | 8.3 |
| max_error_ratio_outputs | 2.8730481316848297e-05 |
| max_error_ratio_gradients | 0.0009237135748946967 |
| compared_tensors | 92 |
| gradient_count | 89 |
| model_class | WhisperForConditionalGeneration |
| parameters | 89 |
| digests | config_sha256: 6b9d4627a097a10eb0f2904e230eea717e313a9b7b9986ba482ddeb67350b9dc; weights_sha256: e7ec5d3920b9e3402c928865304d4224271b9b530fb1ca6ae9ad6f47fcca43b8; inputs_sha256: 256ed912914053778e91c3ef7ffa217687c781573b735d219dc572dddbe07697 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_rel_diff_gradients | 3.4781066915456904 |
| max_error_ratio_outputs | 1.434540634123768e-06 |
| max_error_ratio_gradients | 8.586806806406835e-06 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForSequenceClassification |
| parameters | 43 |
| digests | config_sha256: 0a2a48d022ac0e531e4e9701dcff99594e09c8849388941a9badf5d719a573f7; weights_sha256: 6ffc443c840f72e82dac1ce11fcf6e0d32bf2596da856d367a46313aec54df9f; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_abs_diff_gradients | 1.71661376953125e-05 |
| max_rel_diff_gradients | 9778.887033462524 |
| max_error_ratio_outputs | 1.947877090847791e-05 |
| max_error_ratio_gradients | 0.0018944273524998862 |
| compared_tensors | 30 |
| gradient_count | 28 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: c7bdd20d7b75696b166ab9de430639f70eabc30ab6112f73ea3a1c149520b981; weights_sha256: 24a576b1d57abd332b5c7260ba0fb08b6316a5b68eeb0ee003f9a64284031e2d; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_rel_diff_gradients | 105.50138540565968 |
| max_error_ratio_outputs | 6.557451696630461e-06 |
| max_error_ratio_gradients | 0.00017239714786158576 |
| compared_tensors | 41 |
| gradient_count | 39 |
| model_class | BertForTokenClassification |
| parameters | 41 |
| digests | config_sha256: 61aa00983b2ec7476bcf2e2891250d6c36fe8e47df8fe92905068918472262c7; weights_sha256: 4896d9c9cf004ce292b641c9efc3d643caa2bf24fae2aaf0ac19e00ee791b351; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| max_rel_diff_gradients | 276.4863893389702 |
| max_error_ratio_outputs | 1.5570100393671822e-05 |
| max_error_ratio_gradients | 0.0002616192136370424 |
| compared_tensors | 87 |
| gradient_count | 85 |
| model_class | MarianMTModel |
| parameters | 88 |
| digests | config_sha256: 7ee17db7e1be6f9d1a67ce767241389ee09d608b37f8b3db71e56df2364469f7; weights_sha256: 1724f5b2e7b3b05f26da01e4b55e7e5c8a32450b52ec608eb492a100bdd51209; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA GeForce RTX 4090; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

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
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; compat_source_commit: 9c418cc7333512a197df6c07e0d0a01c6951a1bf; framework_payload_sha256: jittor: 5c66b985dbc48d3f3696fad0acd64f680401b41c7515ddf0c2b46048736385e9; jittor-compat: b8855723cb4c9ada0490a96b99f7c968f560bf177969fac19654b66d145fcb03; hardware: NVIDIA GeForce RTX 4090 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 2150e71c12161236f6e25c11ff0fa6c8d8636995d3b2a9b9f34ed05f58171246 |

<a id="resolved-findings"></a>

## Resolved L2 findings

| Finding | PR | Fixed in | Status | Verification |
|---|---|---|---|---|
| Tensor.expand rejects Jittor's own Var.shape (NanoVector) as a single size argument, so the Wav2Vec2 pretraining perplexity path raises TypeError before any comparison. | https://github.com/uyzhang/jittor/pull/11 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | verified fixed at 8ba6624 (uniform re-pin): the expand failure and the lazy saved-version guard both no longer block backward | CPU: 60 tensors, max abs 1.12e-06 forward / 7.45e-08 gradients; CUDA: 60 tensors, max abs 8.34e-07 forward / 5.40e-08 gradients |
| scaled_dot_product_attention backward returns no attn_mask gradient, so Swin's relative_position_bias_table parameters have grad=None (157 of 161 gradients compared). | https://github.com/uyzhang/jittor/pull/12 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | verified fixed at 8ba6624 (uniform re-pin): attn_mask gradients and lazy saved-version guard | CPU: 165 tensors, max abs 2.24e-07 forward / 5.53e-05 gradients; CUDA: 165 tensors, max abs 2.68e-07 forward / 3.05e-05 gradients |
| the saved-storage version guard added by upstream 8ceccd97 reported an in-place modification when a lazy setitem/getitem graph optimization adopted its input storage; native Torch accepts the pattern | https://github.com/uyzhang/jittor/pull/13 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | fixed and verified at 8ba6624 (uniform re-pin) | full 22-case CPU and 17-case CUDA L2 matrices pass; the previously guard-blocked cases (speech-pretraining, semantic-segmentation, image-pretraining, instance-segmentation) all pass; 66 compat tests pass on CPU and CUDA at the fix commit |

## Unit tests and current acceptance

Recorded host: 225 passed, 0 skipped. Controlled fixtures, package/import boundaries and tool negative tests only; no numerical or device acceptance.

Official candidate records: 29; recorded node executions: 37.

Run `python tools/run_host_tests.py`; use [testing and reproduction commands](testing.en.md) for official executions and their limits.
