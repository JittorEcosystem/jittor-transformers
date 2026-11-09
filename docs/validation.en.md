# Validation records

[中文](validation.md) · [English](validation.en.md)

Unit tests first; then common workflows, extensions, scaling and specialized tasks.

Generated from the same scope and evidence as the support matrix. Each task has a stable section.

[Support matrix](support.en.md) · [Testing](testing.en.md)

<a id="unit-tests"></a>

## Unit tests

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:test:tests/utils/test_model_output.py; level: L2; test_nodes: tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-test-tests-utils-test-model-output-py-cpu) · [L2 comparison](#execution-l2-official-test-tests-utils-test-model-output-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:test:tests/utils/test_model_output.py; level: L2; test_nodes: tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-test-tests-utils-test-model-output-py-cuda) · [L2 comparison](#execution-l2-official-test-tests-utils-test-model-output-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-text-generation"></a>

## Text generation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-generation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/text-generation/run_generation.py; level: L2; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-generation-run-generation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/text-generation/run_generation.py; level: L2; test_nodes: tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-generation-run-generation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-generation-run-generation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-language-modeling"></a>

## Language modeling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/language-modeling/run_mlm.py; level: L2; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/language-modeling/run_mlm.py; level: L2; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-language-modeling-run-mlm-py-cuda) | Other configurations |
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
| CPU | official:example:examples/pytorch/text-classification/run_classification.py; level: L2; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-classification-run-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-classification-run-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/text-classification/run_classification.py; level: L2; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-text-classification-run-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-text-classification-run-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-question-answering"></a>

## Question answering

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/question-answering/run_qa.py; level: L2; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-question-answering-run-qa-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-question-answering-run-qa-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/question-answering/run_qa.py; level: L2; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-question-answering-run-qa-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-question-answering-run-qa-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-summarization"></a>

## Summarization

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/summarization)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/summarization/run_summarization.py; level: L2; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-summarization-run-summarization-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-summarization-run-summarization-py-cpu) | Other configurations |
| CPU | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; scope: Variant outside the declared representative scope: the summarization task declares the run_summarization.py workflow. This no-trainer script has no official test mapping (official_paths is empty) and needs an external summarization corpus that is not available offline. | Not applicable | — | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization.py; level: L2; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-summarization-run-summarization-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-summarization-run-summarization-py-cuda) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; scope: Variant outside the declared representative scope: the summarization task declares the run_summarization.py workflow. This no-trainer script has no official test mapping (official_paths is empty) and needs an external summarization corpus that is not available offline. | Not applicable | — | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-translation"></a>

## Translation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/translation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/translation/run_translation.py; level: L2; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-translation-run-translation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-translation-run-translation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/translation/run_translation.py; level: L2; test_nodes: tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-translation-run-translation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-translation-run-translation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-token-classification"></a>

## Token classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/token-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/token-classification/run_ner.py; level: L2; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-token-classification-run-ner-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-token-classification-run-ner-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/token-classification/run_ner.py; level: L2; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-token-classification-run-ner-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-token-classification-run-ner-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-image-classification"></a>

## Image classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/image-classification/run_image_classification.py; level: L2; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/image-classification/run_image_classification.py; level: L2; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-recognition"></a>

## Speech recognition

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; level: L2; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py; level: L2; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-contrastive-image-text"></a>

## Contrastive image-text learning

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/contrastive-image-text)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/contrastive-image-text/run_clip.py; level: L2; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/contrastive-image-text/run_clip.py; level: L2; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-object-detection"></a>

## Object detection

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/object-detection)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/object-detection/run_object_detection.py; level: L2; test_nodes: tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/object-detection/run_object_detection.py; level: L2; test_nodes: tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-semantic-segmentation"></a>

## Semantic segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/semantic-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; level: L2; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py; level: L2; test_nodes: tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-instance-segmentation"></a>

## Instance segmentation

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/instance-segmentation)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; level: L2; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py; level: L2; test_nodes: tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-audio-classification"></a>

## Audio classification

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/audio-classification)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/audio-classification/run_audio_classification.py; level: L2; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/audio-classification/run_audio_classification.py; level: L2; test_nodes: tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-multiple-choice"></a>

## Multiple choice

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/multiple-choice)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/multiple-choice/run_swag.py; level: L2; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-multiple-choice-run-swag-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/multiple-choice/run_swag.py; level: L2; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-multiple-choice-run-swag-py-cuda) | Other configurations |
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
| CPU | official:example:examples/pytorch/image-pretraining/run_mae.py; level: L2; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/image-pretraining/run_mae.py; level: L2; test_nodes: tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-pytorch-speech-pretraining"></a>

## Speech pretraining

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-pretraining)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; level: L2; test_nodes: tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py; level: L2; test_nodes: tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda) | Other configurations |
| AMD / ROCm | No configuration recorded | Unverified | — | All configurations unverified |
| Ascend | No configuration recorded | Unverified | — | All configurations unverified |

<a id="examples-scheduler"></a>

## Training with GreedyLR learning-rate scheduling

[Official task](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/scheduler)

| Device | Selected scope | Result | Evidence | Not covered |
|---|---|---|---|---|
| CPU | official:example:examples/scheduler/run_greedy.py; level: L2; test_nodes: tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz | Verified | [Execution summary](#execution-official-example-examples-scheduler-run-greedy-py-cpu) · [L2 comparison](#execution-l2-official-example-examples-scheduler-run-greedy-py-cpu) | Other configurations |
| NVIDIA / CUDA | official:example:examples/scheduler/run_greedy.py; level: L2; test_nodes: tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params; hardware: NVIDIA A800 80GB PCIe | Verified | [Execution summary](#execution-official-example-examples-scheduler-run-greedy-py-cuda) · [L2 comparison](#execution-l2-official-example-examples-scheduler-run-greedy-py-cuda) | Other configurations |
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

<a id="execution-official-example-examples-pytorch-text-generation-run-generation-py-cpu"></a>

### official:example:examples/pytorch/text-generation/run_generation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor`

<a id="execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cpu"></a>

### official:example:examples/pytorch/audio-classification/run_audio_classification.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cpu"></a>

### official:example:examples/pytorch/language-modeling/run_mlm.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cpu"></a>

### official:example:examples/pytorch/contrastive-image-text/run_clip.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cpu"></a>

### official:example:examples/pytorch/object-detection/run_object_detection.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-translation-run-translation-py-cpu"></a>

### official:example:examples/pytorch/translation/run_translation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cpu"></a>

### official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cpu"></a>

### official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-summarization-run-summarization-py-cpu"></a>

### official:example:examples/pytorch/summarization/run_summarization.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cpu"></a>

### official:example:examples/pytorch/image-classification/run_image_classification.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cpu"></a>

### official:example:examples/pytorch/image-pretraining/run_mae.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load`

<a id="execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cpu"></a>

### official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cpu"></a>

### official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism`

<a id="execution-official-example-examples-scheduler-run-greedy-py-cpu"></a>

### official:example:examples/scheduler/run_greedy.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params`

<a id="execution-official-test-tests-utils-test-model-output-py-cpu"></a>

### official:test:tests/utils/test_model_output.py:cpu

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| exit_code | 0 |
| collected_nodes | 9 |
| call_results | passed: 9 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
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

<a id="execution-official-example-examples-pytorch-text-generation-run-generation-py-cuda"></a>

### official:example:examples/pytorch/text-generation/run_generation.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/generation/test_logits_process.py::LogitsProcessorTest::test_min_length_dist_processor`

<a id="execution-official-example-examples-pytorch-audio-classification-run-audio-classification-py-cuda"></a>

### official:example:examples/pytorch/audio-classification/run_audio_classification.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py::ASTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-language-modeling-run-mlm-py-cuda"></a>

### official:example:examples/pytorch/language-modeling/run_mlm.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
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
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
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
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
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
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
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
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-contrastive-image-text-run-clip-py-cuda"></a>

### official:example:examples/pytorch/contrastive-image-text/run_clip.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-translation-run-translation-py-cuda"></a>

### official:example:examples/pytorch/translation/run_translation.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/marian/test_modeling_marian.py::MarianModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-instance-segmentation-run-instance-segmentation-py-cuda"></a>

### official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/mask2former/test_modeling_mask2former.py::Mask2FormerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-semantic-segmentation-run-semantic-segmentation-py-cuda"></a>

### official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/segformer/test_modeling_segformer.py::SegformerModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-summarization-run-summarization-py-cuda"></a>

### official:example:examples/pytorch/summarization/run_summarization.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-image-classification-run-image-classification-py-cuda"></a>

### official:example:examples/pytorch/image-classification/run_image_classification.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-image-pretraining-run-mae-py-cuda"></a>

### official:example:examples/pytorch/image-pretraining/run_mae.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/vit_mae/test_modeling_vit_mae.py::ViTMAEModelTest::test_save_load`

<a id="execution-official-example-examples-pytorch-speech-pretraining-run-wav2vec2-pretraining-no-trainer-py-cuda"></a>

### official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/wav2vec2/test_modeling_wav2vec2.py::Wav2Vec2ModelTest::test_determinism`

<a id="execution-official-example-examples-pytorch-speech-recognition-run-speech-recognition-ctc-py-cuda"></a>

### official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism`

<a id="execution-official-example-examples-scheduler-run-greedy-py-cuda"></a>

### official:example:examples/scheduler/run_greedy.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/optimization/test_greedy_lr.py::GreedyLRTest::test_initialization_valid_params`

<a id="execution-official-test-tests-utils-test-model-output-py-cuda"></a>

### official:test:tests/utils/test_model_output.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 9 |
| call_results | passed: 9 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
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

<a id="execution-official-example-examples-pytorch-object-detection-run-object-detection-py-cuda"></a>

### official:example:examples/pytorch/object-detection/run_object_detection.py:cuda

| Field | Recorded value |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA A800 80GB PCIe |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.2.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.10.1; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| compat_source_commit | e9f936937565ecf5608eabaa86b82f91385fcd60 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

Original selected nodes:

- `tests/models/detr/test_modeling_detr.py::DetrModelTest::test_determinism`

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 8.195638656616211e-08 |
| max_rel_diff_outputs | 6.810416704880672e-06 |
| max_abs_diff_gradients | 0.02734375 |
| max_rel_diff_gradients | 109.13936421275139 |
| max_error_ratio_outputs | 0.0006335169790372204 |
| max_error_ratio_gradients | 0.021755636341485172 |
| compared_tensors | 46 |
| gradient_count | 43 |
| model_class | ASTForAudioClassification |
| parameters | 43 |
| digests | config_sha256: 9cf1d44637885cb3eff7e98b2f99f678e83ff691870ac9a581e56b19559ac4e0; weights_sha256: 868a6b3f515bb4aa8aaba773a03798abbf9527cba8213e87100e79a67dade3b9; inputs_sha256: 0b1366196d7b5c6141eaa951e6141263402d003273c0aa4412778015206eafcf |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.1920928955078125e-06 |
| max_rel_diff_outputs | 3.771261712338932e-05 |
| max_abs_diff_gradients | 2.47955322265625e-05 |
| max_rel_diff_gradients | 4656.612873077393 |
| max_error_ratio_outputs | 0.0012749120910264284 |
| max_error_ratio_gradients | 0.10024523414349389 |
| compared_tensors | 84 |
| gradient_count | 78 |
| model_class | CLIPModel |
| parameters | 80 |
| digests | config_sha256: b5891a7d8b0c2a692a1ddb8f82be10c57329c946f70baf95585cc44a01392109; weights_sha256: f718ae2aa03bf9e0cc433a9b532fbb771ef7487fe8e6764042377158def95199; inputs_sha256: 7fcaf0337bde2eed5fd70c8b45239cc9859a8fc8f5721c4309a8854c82ad4b53 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 5.960464477539063e-08 |
| max_rel_diff_outputs | 9.646786141041158e-07 |
| max_abs_diff_gradients | 1.1920928955078125e-06 |
| max_rel_diff_gradients | 225.5546860396862 |
| max_error_ratio_outputs | 0.00035383395699005774 |
| max_error_ratio_gradients | 0.0051990917071252285 |
| compared_tensors | 43 |
| gradient_count | 40 |
| model_class | ViTForImageClassification |
| parameters | 40 |
| digests | config_sha256: f8ffb21ffe1206b27ae0586f41df558a7c1c4cc091646e82fc841d95c13cd270; weights_sha256: 97f75d898c765b741bb3725fe4dc00a8cd4ddb06e392900fe4dc4b3a61688db0; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 8.940696716308594e-07 |
| max_rel_diff_outputs | 0.0004117634638804643 |
| max_abs_diff_gradients | 0.53125 |
| max_rel_diff_gradients | 3725.290298461914 |
| max_error_ratio_outputs | 0.005929703950344286 |
| max_error_ratio_gradients | 0.184464980327997 |
| compared_tensors | 41 |
| gradient_count | 38 |
| model_class | ViTMAEModel |
| parameters | 38 |
| digests | config_sha256: f4ed06745d89a29376abd42b492822eaa572eac256f9114ef41eddfae0e67fd1; weights_sha256: 89b30e513908a42b9dff042da814802a4cdbecf7b6533b9171a1a485caa5f5bf; inputs_sha256: 5421ed4db0bc5571928171968457375267848601523d15ea64da3c00a107e046 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 3.2782554626464844e-07 |
| max_rel_diff_outputs | 0.07845156865169813 |
| max_abs_diff_gradients | 4.1961669921875e-05 |
| max_rel_diff_gradients | 349.24596548080444 |
| max_error_ratio_outputs | 0.0024727655533730137 |
| max_error_ratio_gradients | 0.12131051934256867 |
| compared_tensors | 165 |
| gradient_count | 161 |
| model_class | Mask2FormerForUniversalSegmentation |
| parameters | 184 |
| digests | config_sha256: 5f79efc1bcd4327f1b1a169ad73ff48d91e968fdab5de9d41c64b4d628fa9719; weights_sha256: 7c0ea12551318e8724d7ae5d4cae4b683bb80f91988e5d68db2477715c4b9d7a; inputs_sha256: 4c1f0969250b7f982a26521d43a4c1812d5666c2033ddd531303857427a61de8 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.4901161193847656e-07 |
| max_rel_diff_outputs | 0.00017717738583363323 |
| max_abs_diff_gradients | 2.288818359375e-05 |
| max_rel_diff_gradients | 58.20766091346741 |
| max_error_ratio_outputs | 0.0009724361069636872 |
| max_error_ratio_gradients | 0.027536572823448915 |
| compared_tensors | 44 |
| gradient_count | 42 |
| model_class | BertForMaskedLM |
| parameters | 44 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: 26dffbc56319cfcfeb35bd38f0c3e0e3ff68536d608da7b28d50f7d6a1611556; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 5.587935447692871e-09 |
| max_rel_diff_outputs | 8.820325558216354e-07 |
| max_abs_diff_gradients | 2.384185791015625e-07 |
| max_rel_diff_gradients | 3.345549738219895 |
| max_error_ratio_outputs | 4.7848264960188284e-05 |
| max_error_ratio_gradients | 0.0004772706009237295 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForMultipleChoice |
| parameters | 43 |
| digests | config_sha256: e1903336a41d5afe1403b2e88728f084c3575be4f7959118c1c40c5a935f4307; weights_sha256: bbdac90340d8edef242857916a7cefa798afaf8bde625c24158729b01c83a705; inputs_sha256: 62f7ee3e293cea3d08cb63db30704119e22a190a32b019873e7f10a08e633084 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.043081283569336e-07 |
| max_rel_diff_outputs | 2.2564210881858213e-05 |
| max_abs_diff_gradients | 0.0078125 |
| max_rel_diff_gradients | 108.93547945211441 |
| max_error_ratio_outputs | 0.0007634856739599037 |
| max_error_ratio_gradients | 0.5710416615680803 |
| compared_tensors | 115 |
| gradient_count | 111 |
| model_class | DetrForObjectDetection |
| parameters | 197 |
| digests | config_sha256: 62f00826ef79bfbc72c9b841614234e72acb5e6256e983993020cd7e08eb515d; weights_sha256: 6f18acee0369d0d62e4484588e7ae5106a90ea607e3d5b51b5a5df67a75e5a5a; inputs_sha256: 2abc3065a01c1b58c9d12d926ee1fa5e3d4f1d7b828a43ecce6da1709ba8ff87 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 8.940696716308594e-08 |
| max_rel_diff_outputs | 2.598878843666842e-06 |
| max_abs_diff_gradients | 9.5367431640625e-07 |
| max_rel_diff_gradients | 27.284841053187847 |
| max_error_ratio_outputs | 0.00022150564879786617 |
| max_error_ratio_gradients | 0.0022532731712871035 |
| compared_tensors | 42 |
| gradient_count | 39 |
| model_class | BertForQuestionAnswering |
| parameters | 41 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: e34c6bb85958b2bfda9f0cc87ca0470e27e29c8330b5a0da373a2699733e9b09; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 8.149072527885437e-10 |
| max_rel_diff_outputs | 5.815277703740677e-05 |
| max_abs_diff_gradients | 1.9073486328125e-06 |
| max_rel_diff_gradients | 0.7115381876627604 |
| max_error_ratio_outputs | 8.083512054549822e-06 |
| max_error_ratio_gradients | 0.0006466759157552917 |
| compared_tensors | 124 |
| gradient_count | 121 |
| model_class | SegformerForSemanticSegmentation |
| parameters | 124 |
| digests | config_sha256: f651b9c619a96552de8ffb84cef049bdb81905fe85fbbdf3b98dfd048565ff58; weights_sha256: 4704e0edd9b49c4a31cb6392b42ec7c104bd58f4bde1aebf6bf27bb131cbe186; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 7.450580596923828e-07 |
| max_rel_diff_outputs | 3.743286710806803e-05 |
| max_abs_diff_gradients | 5.21540641784668e-08 |
| max_rel_diff_gradients | 1.4 |
| max_error_ratio_outputs | 0.005563503700575613 |
| max_error_ratio_gradients | 0.0004072119738129038 |
| compared_tensors | 60 |
| gradient_count | 52 |
| model_class | Wav2Vec2ForPreTraining |
| parameters | 54 |
| digests | config_sha256: ddb5b052c1753511bcbc045c9a6d75b06c70b094034df783bb7d773ef476d255; weights_sha256: 470d9648fb96737c7790c21707f92931407e913445d9d5cfa9e64c314fc6620d; inputs_sha256: 6aa51b2319b3e5f0eeaef4f14eace84c6106fd69772789c0e457a3b11a2a9af5 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 2.980232238769531e-07 |
| max_rel_diff_outputs | 0.0008681673432297511 |
| max_abs_diff_gradients | 2.47955322265625e-05 |
| max_rel_diff_gradients | 1.116086927417344 |
| max_error_ratio_outputs | 0.001513882445922019 |
| max_error_ratio_gradients | 0.04372290214928334 |
| compared_tensors | 92 |
| gradient_count | 89 |
| model_class | WhisperForConditionalGeneration |
| parameters | 89 |
| digests | config_sha256: 6b9d4627a097a10eb0f2904e230eea717e313a9b7b9986ba482ddeb67350b9dc; weights_sha256: aa356e7d89da4f0cf11b409386b5d3bb030a396e8b16f248309e1b2e18fd57f3; inputs_sha256: 256ed912914053778e91c3ef7ffa217687c781573b735d219dc572dddbe07697 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.6689300537109375e-06 |
| max_rel_diff_outputs | 0.0009345258419151269 |
| max_abs_diff_gradients | 2.8014183044433594e-05 |
| max_rel_diff_gradients | 0.12441141733997724 |
| max_error_ratio_outputs | 0.008274901254686889 |
| max_error_ratio_gradients | 0.1037029702767744 |
| compared_tensors | 49 |
| gradient_count | 47 |
| model_class | T5ForConditionalGeneration |
| parameters | 47 |
| digests | config_sha256: e235d461ad972920bca6d97b5912e3f40519132fc64c54ba54b29cf3274fdaa7; weights_sha256: c2feaef481d80edeed5d08f5eb7d2f9d6a008335d8b1cfca1fac18eacb99b35a; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 7.450580596923828e-09 |
| max_rel_diff_outputs | 3.5331700798544945e-05 |
| max_abs_diff_gradients | 8.940696716308594e-08 |
| max_rel_diff_gradients | 2.4 |
| max_error_ratio_outputs | 5.2122167605835156e-05 |
| max_error_ratio_gradients | 0.00028939009159790964 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForSequenceClassification |
| parameters | 43 |
| digests | config_sha256: 0a2a48d022ac0e531e4e9701dcff99594e09c8849388941a9badf5d719a573f7; weights_sha256: 79fad4ae12456f83cfc7b3f5d82f8fcb7c8974c58b282dec6008e5462078a87e; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 2.384185791015625e-07 |
| max_rel_diff_outputs | 0.0013509054801939826 |
| max_abs_diff_gradients | 2.288818359375e-05 |
| max_rel_diff_gradients | 140.11764705882354 |
| max_error_ratio_outputs | 0.0013102447248892252 |
| max_error_ratio_gradients | 0.05420416540943116 |
| compared_tensors | 30 |
| gradient_count | 28 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: c7bdd20d7b75696b166ab9de430639f70eabc30ab6112f73ea3a1c149520b981; weights_sha256: 3ae61c1608582f0fb89c323e0c9e4bb62e052ec4cbac346a67b6c2d5d86dc50b; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 8.940696716308594e-08 |
| max_rel_diff_outputs | 2.696721872488203e-05 |
| max_abs_diff_gradients | 1.9073486328125e-06 |
| max_rel_diff_gradients | 29.103830456733704 |
| max_error_ratio_outputs | 0.00023222322180385817 |
| max_error_ratio_gradients | 0.005069199936966962 |
| compared_tensors | 41 |
| gradient_count | 39 |
| model_class | BertForTokenClassification |
| parameters | 41 |
| digests | config_sha256: 61aa00983b2ec7476bcf2e2891250d6c36fe8e47df8fe92905068918472262c7; weights_sha256: f922863609806ce143b0b8939165f5460927f61ec61385fba2cac819dabf2d99; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 1.7881393432617188e-07 |
| max_rel_diff_outputs | 0.000601461058206826 |
| max_abs_diff_gradients | 3.814697265625e-06 |
| max_rel_diff_gradients | 138.2431946694851 |
| max_error_ratio_outputs | 0.0006759575407255418 |
| max_error_ratio_gradients | 0.011201359511676707 |
| compared_tensors | 87 |
| gradient_count | 85 |
| model_class | MarianMTModel |
| parameters | 88 |
| digests | config_sha256: 7ee17db7e1be6f9d1a67ce767241389ee09d608b37f8b3db71e56df2364469f7; weights_sha256: f8905f5d31521181aee3ee38955256a4537b6e2f76c30b9afd8aee914541714c; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.0001 rtol=0.001 |
| precision | device: cpu; matmul_allow_tf32: False; cudnn_allow_tf32: True; matmul_precision: highest |
| max_abs_diff_outputs | 2.384185791015625e-07 |
| max_rel_diff_outputs | 0.0013509054801939826 |
| max_abs_diff_gradients | 0.0 |
| max_rel_diff_gradients | 0.0 |
| max_error_ratio_outputs | 0.0013102447248892252 |
| max_error_ratio_gradients | 0.0 |
| compared_tensors | 1 |
| gradient_count | 0 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: 189a9fb785bca2db1aca3c7d1c533d19d467577612c0b896ee77fac7e1ba5393; weights_sha256: 1fa921a8f77a91b3f3b0895bc067454bfb625c8ed9cf85b0fc9f41723654f162; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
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
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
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
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: Intel(R) Xeon(R) Gold 6348 CPU @ 2.60GHz |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 4d150519b69fe4182f5005fc48e2292977874cd6822d576e156b36c4a051ba5d |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 8.940696716308594e-08 |
| max_rel_diff_outputs | 9.837134978800975e-06 |
| max_abs_diff_gradients | 0.02734375 |
| max_rel_diff_gradients | 232.83064365386963 |
| max_error_ratio_outputs | 1.3848053197508153e-05 |
| max_error_ratio_gradients | 0.0021737712757863618 |
| compared_tensors | 46 |
| gradient_count | 43 |
| model_class | ASTForAudioClassification |
| parameters | 43 |
| digests | config_sha256: 9cf1d44637885cb3eff7e98b2f99f678e83ff691870ac9a581e56b19559ac4e0; weights_sha256: 868a6b3f515bb4aa8aaba773a03798abbf9527cba8213e87100e79a67dade3b9; inputs_sha256: 0b1366196d7b5c6141eaa951e6141263402d003273c0aa4412778015206eafcf |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 8.344650268554688e-07 |
| max_rel_diff_outputs | 1.1427742101001814e-05 |
| max_abs_diff_gradients | 1.430511474609375e-05 |
| max_rel_diff_gradients | 5587.935447692871 |
| max_error_ratio_outputs | 2.142780177691577e-05 |
| max_error_ratio_gradients | 0.0011521221848941796 |
| compared_tensors | 84 |
| gradient_count | 78 |
| model_class | CLIPModel |
| parameters | 80 |
| digests | config_sha256: b5891a7d8b0c2a692a1ddb8f82be10c57329c946f70baf95585cc44a01392109; weights_sha256: f718ae2aa03bf9e0cc433a9b532fbb771ef7487fe8e6764042377158def95199; inputs_sha256: 7fcaf0337bde2eed5fd70c8b45239cc9859a8fc8f5721c4309a8854c82ad4b53 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 5.960464477539063e-08 |
| max_rel_diff_outputs | 8.906897976827814e-07 |
| max_abs_diff_gradients | 7.152557373046875e-07 |
| max_rel_diff_gradients | 2.142857142857143 |
| max_error_ratio_outputs | 6.5832533358332136e-06 |
| max_error_ratio_gradients | 7.092517241820758e-05 |
| compared_tensors | 43 |
| gradient_count | 40 |
| model_class | ViTForImageClassification |
| parameters | 40 |
| digests | config_sha256: f8ffb21ffe1206b27ae0586f41df558a7c1c4cc091646e82fc841d95c13cd270; weights_sha256: 97f75d898c765b741bb3725fe4dc00a8cd4ddb06e392900fe4dc4b3a61688db0; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 7.897615432739258e-07 |
| max_rel_diff_outputs | 0.0005006384335820609 |
| max_abs_diff_gradients | 0.25 |
| max_rel_diff_gradients | 1862.645149230957 |
| max_error_ratio_outputs | 0.00014536851079753618 |
| max_error_ratio_gradients | 0.0033994180196350384 |
| compared_tensors | 41 |
| gradient_count | 38 |
| model_class | ViTMAEModel |
| parameters | 38 |
| digests | config_sha256: f4ed06745d89a29376abd42b492822eaa572eac256f9114ef41eddfae0e67fd1; weights_sha256: 89b30e513908a42b9dff042da814802a4cdbecf7b6533b9171a1a485caa5f5bf; inputs_sha256: 5421ed4db0bc5571928171968457375267848601523d15ea64da3c00a107e046 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 2.980232238769531e-07 |
| max_rel_diff_outputs | 0.06097560975609756 |
| max_abs_diff_gradients | 2.288818359375e-05 |
| max_rel_diff_gradients | 3725.290298461914 |
| max_error_ratio_outputs | 3.13749588480503e-05 |
| max_error_ratio_gradients | 0.0017887632507575678 |
| compared_tensors | 165 |
| gradient_count | 161 |
| model_class | Mask2FormerForUniversalSegmentation |
| parameters | 184 |
| digests | config_sha256: 5f79efc1bcd4327f1b1a169ad73ff48d91e968fdab5de9d41c64b4d628fa9719; weights_sha256: 7c0ea12551318e8724d7ae5d4cae4b683bb80f91988e5d68db2477715c4b9d7a; inputs_sha256: 4c1f0969250b7f982a26521d43a4c1812d5666c2033ddd531303857427a61de8 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.4901161193847656e-07 |
| max_rel_diff_outputs | 0.00014858696234660223 |
| max_abs_diff_gradients | 1.1444091796875e-05 |
| max_rel_diff_gradients | 494.76511776447296 |
| max_error_ratio_outputs | 2.2808713823651117e-05 |
| max_error_ratio_gradients | 0.0008355587046834736 |
| compared_tensors | 44 |
| gradient_count | 42 |
| model_class | BertForMaskedLM |
| parameters | 44 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: 26dffbc56319cfcfeb35bd38f0c3e0e3ff68536d608da7b28d50f7d6a1611556; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 5.587935447692871e-09 |
| max_rel_diff_outputs | 4.410141384722653e-06 |
| max_abs_diff_gradients | 1.1920928955078125e-07 |
| max_rel_diff_gradients | 8.185452315956354 |
| max_error_ratio_outputs | 1.0289789489222875e-06 |
| max_error_ratio_gradients | 1.756280693932261e-05 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForMultipleChoice |
| parameters | 43 |
| digests | config_sha256: e1903336a41d5afe1403b2e88728f084c3575be4f7959118c1c40c5a935f4307; weights_sha256: bbdac90340d8edef242857916a7cefa798afaf8bde625c24158729b01c83a705; inputs_sha256: 62f7ee3e293cea3d08cb63db30704119e22a190a32b019873e7f10a08e633084 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 8.940696716308594e-08 |
| max_rel_diff_outputs | 1.627457008010705e-05 |
| max_abs_diff_gradients | 0.046875 |
| max_rel_diff_gradients | 109.89753905988064 |
| max_error_ratio_outputs | 1.5094149759122527e-05 |
| max_error_ratio_gradients | 0.03575685339690107 |
| compared_tensors | 115 |
| gradient_count | 111 |
| model_class | DetrForObjectDetection |
| parameters | 197 |
| digests | config_sha256: 62f00826ef79bfbc72c9b841614234e72acb5e6256e983993020cd7e08eb515d; weights_sha256: 6f18acee0369d0d62e4484588e7ae5106a90ea607e3d5b51b5a5df67a75e5a5a; inputs_sha256: 2abc3065a01c1b58c9d12d926ee1fa5e3d4f1d7b828a43ecce6da1709ba8ff87 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 5.960464477539063e-08 |
| max_rel_diff_outputs | 4.697967659190634e-06 |
| max_abs_diff_gradients | 7.152557373046875e-07 |
| max_rel_diff_gradients | 35.925040720030665 |
| max_error_ratio_outputs | 8.439885935552125e-06 |
| max_error_ratio_gradients | 0.00010944726940007574 |
| compared_tensors | 42 |
| gradient_count | 39 |
| model_class | BertForQuestionAnswering |
| parameters | 41 |
| digests | config_sha256: a034cbfc1a0365f085d78e5d6d0c8145ff303c5eb34afda9a2663135ea7d74a8; weights_sha256: e34c6bb85958b2bfda9f0cc87ca0470e27e29c8330b5a0da373a2699733e9b09; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 7.566995918750763e-10 |
| max_rel_diff_outputs | 6.372572692819654e-05 |
| max_abs_diff_gradients | 9.5367431640625e-07 |
| max_rel_diff_gradients | 4.0 |
| max_error_ratio_outputs | 1.512549163210082e-07 |
| max_error_ratio_gradients | 1.0684043765262156e-05 |
| compared_tensors | 124 |
| gradient_count | 121 |
| model_class | SegformerForSemanticSegmentation |
| parameters | 124 |
| digests | config_sha256: f651b9c619a96552de8ffb84cef049bdb81905fe85fbbdf3b98dfd048565ff58; weights_sha256: 4704e0edd9b49c4a31cb6392b42ec7c104bd58f4bde1aebf6bf27bb131cbe186; inputs_sha256: 06f9c3c25d7d639fe9263eb8bc18e6017e63d390d78966332daeae8d94aaa875 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 8.493661880493164e-07 |
| max_rel_diff_outputs | 3.7830822662764484e-05 |
| max_abs_diff_gradients | 5.960464477539063e-08 |
| max_rel_diff_gradients | 2.7284841053187847 |
| max_error_ratio_outputs | 0.00011945154890099125 |
| max_error_ratio_gradients | 8.532435402584726e-06 |
| compared_tensors | 60 |
| gradient_count | 52 |
| model_class | Wav2Vec2ForPreTraining |
| parameters | 54 |
| digests | config_sha256: ddb5b052c1753511bcbc045c9a6d75b06c70b094034df783bb7d773ef476d255; weights_sha256: 470d9648fb96737c7790c21707f92931407e913445d9d5cfa9e64c314fc6620d; inputs_sha256: 6aa51b2319b3e5f0eeaef4f14eace84c6106fd69772789c0e457a3b11a2a9af5 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 2.384185791015625e-07 |
| max_rel_diff_outputs | 0.00039410910599460693 |
| max_abs_diff_gradients | 1.9073486328125e-05 |
| max_rel_diff_gradients | 0.7272727272727273 |
| max_error_ratio_outputs | 2.9687880917159577e-05 |
| max_error_ratio_gradients | 0.0006004114897051945 |
| compared_tensors | 92 |
| gradient_count | 89 |
| model_class | WhisperForConditionalGeneration |
| parameters | 89 |
| digests | config_sha256: 6b9d4627a097a10eb0f2904e230eea717e313a9b7b9986ba482ddeb67350b9dc; weights_sha256: aa356e7d89da4f0cf11b409386b5d3bb030a396e8b16f248309e1b2e18fd57f3; inputs_sha256: 256ed912914053778e91c3ef7ffa217687c781573b735d219dc572dddbe07697 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.0728836059570312e-06 |
| max_rel_diff_outputs | 0.00048396321879537154 |
| max_abs_diff_gradients | 1.71661376953125e-05 |
| max_rel_diff_gradients | 0.060077896320730975 |
| max_error_ratio_outputs | 0.00010072847536138155 |
| max_error_ratio_gradients | 0.0015231652718318022 |
| compared_tensors | 49 |
| gradient_count | 47 |
| model_class | T5ForConditionalGeneration |
| parameters | 47 |
| digests | config_sha256: e235d461ad972920bca6d97b5912e3f40519132fc64c54ba54b29cf3274fdaa7; weights_sha256: c2feaef481d80edeed5d08f5eb7d2f9d6a008335d8b1cfca1fac18eacb99b35a; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.1175870895385742e-08 |
| max_rel_diff_outputs | 2.0212904953423e-06 |
| max_abs_diff_gradients | 8.940696716308594e-08 |
| max_rel_diff_gradients | 3.637978807091713 |
| max_error_ratio_outputs | 1.907506097533991e-06 |
| max_error_ratio_gradients | 8.17245608359102e-06 |
| compared_tensors | 43 |
| gradient_count | 41 |
| model_class | BertForSequenceClassification |
| parameters | 43 |
| digests | config_sha256: 0a2a48d022ac0e531e4e9701dcff99594e09c8849388941a9badf5d719a573f7; weights_sha256: 79fad4ae12456f83cfc7b3f5d82f8fcb7c8974c58b282dec6008e5462078a87e; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.7881393432617188e-07 |
| max_rel_diff_outputs | 0.0010458167330677291 |
| max_abs_diff_gradients | 2.288818359375e-05 |
| max_rel_diff_gradients | 31.0 |
| max_error_ratio_outputs | 2.1017143110440374e-05 |
| max_error_ratio_gradients | 0.001008288128415576 |
| compared_tensors | 30 |
| gradient_count | 28 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: c7bdd20d7b75696b166ab9de430639f70eabc30ab6112f73ea3a1c149520b981; weights_sha256: 3ae61c1608582f0fb89c323e0c9e4bb62e052ec4cbac346a67b6c2d5d86dc50b; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 8.940696716308594e-08 |
| max_rel_diff_outputs | 7.211350629377472e-06 |
| max_abs_diff_gradients | 3.814697265625e-06 |
| max_rel_diff_gradients | 232.83064365386963 |
| max_error_ratio_outputs | 8.392282591205648e-06 |
| max_error_ratio_gradients | 0.00019350700270177995 |
| compared_tensors | 41 |
| gradient_count | 39 |
| model_class | BertForTokenClassification |
| parameters | 41 |
| digests | config_sha256: 61aa00983b2ec7476bcf2e2891250d6c36fe8e47df8fe92905068918472262c7; weights_sha256: f922863609806ce143b0b8939165f5460927f61ec61385fba2cac819dabf2d99; inputs_sha256: b36b5d690552d2d445f45faaee7e593e88a487b638d788bc50305d45f5a7c911 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.1920928955078125e-07 |
| max_rel_diff_outputs | 0.0007736943907156673 |
| max_abs_diff_gradients | 3.814697265625e-06 |
| max_rel_diff_gradients | 523.8689482212067 |
| max_error_ratio_outputs | 1.4921346210602164e-05 |
| max_error_ratio_gradients | 0.0002505349750953767 |
| compared_tensors | 87 |
| gradient_count | 85 |
| model_class | MarianMTModel |
| parameters | 88 |
| digests | config_sha256: 7ee17db7e1be6f9d1a67ce767241389ee09d608b37f8b3db71e56df2364469f7; weights_sha256: f8905f5d31521181aee3ee38955256a4537b6e2f76c30b9afd8aee914541714c; inputs_sha256: bfbcd2fe160749feef8faf0392050177a72848f204436cf808d9a7e7999dfb32 |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
| dtype | float32 |
| seed | 0 |
| tolerance | atol=0.005 rtol=0.02 |
| precision | device: cuda; matmul_allow_tf32: False; cudnn_allow_tf32: False; matmul_precision: highest |
| max_abs_diff_outputs | 1.7881393432617188e-07 |
| max_rel_diff_outputs | 0.0010458167330677291 |
| max_abs_diff_gradients | 0.0 |
| max_rel_diff_gradients | 0.0 |
| max_error_ratio_outputs | 2.1017143110440374e-05 |
| max_error_ratio_gradients | 0.0 |
| compared_tensors | 1 |
| gradient_count | 0 |
| model_class | GPT2LMHeadModel |
| parameters | 28 |
| digests | config_sha256: 189a9fb785bca2db1aca3c7d1c533d19d467577612c0b896ee77fac7e1ba5393; weights_sha256: 1fa921a8f77a91b3f3b0895bc067454bfb625c8ed9cf85b0fc9f41723654f162; inputs_sha256: e37727c1e79f44fb8333405f7a6741d1855b2855c0f9cef97dc033fb5d1ec0db |
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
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
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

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
| hardware | NVIDIA A800 80GB PCIe |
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
| oracle | backend: torch; torch: 2.11.0+cu126; torch_api: 2.11.0+cu126; transformers: 5.9.0; hardware: NVIDIA A800 80GB PCIe; upstream_commit: 0a2757da521a7a49b8143d9e0c938f08747d682e; upstream_payload_sha256: ae41b335472a8f7285d2c76653e2961083a7ff6eb5709ccd1b64f55ed3769470 |
| candidate | backend: jittor; torch_api: 2.11.0; transformers: 5.9.0; jittor: 2.0.2; jittor_compat: 2.0.2; jittor_transformers: 2.0.0.dev1; framework_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; compat_source_commit: e9f936937565ecf5608eabaa86b82f91385fcd60; framework_payload_sha256: jittor: 9d3aad6ec2435dd5739226cd45872978da3ea7204c408abbffd36b33ebcf944a; jittor-compat: 32f4ed667b9c06c65f0826ae0341f56e642924b90755499774cf2833a50cfae6; hardware: NVIDIA A800 80GB PCIe |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| report_sha256 | 7a3708369fbaa8a293c49d3c40811d7ca9644fb298153e889f0eb1be80fb30b4 |

<a id="resolved-findings"></a>

## Resolved L2 findings

| Finding | PR | Fixed in | Status | Verification |
|---|---|---|---|---|
| Tensor.expand rejects Jittor's own Var.shape (NanoVector) as a single size argument, so the Wav2Vec2 pretraining perplexity path raises TypeError before any comparison. | https://github.com/uyzhang/jittor/pull/11 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | verified fixed at 8ba6624 (uniform re-pin): the expand failure and the lazy saved-version guard both no longer block backward | CPU: 60 tensors, max abs 1.12e-06 forward / 7.45e-08 gradients; CUDA: 60 tensors, max abs 8.34e-07 forward / 5.40e-08 gradients |
| scaled_dot_product_attention backward returns no attn_mask gradient, so Swin's relative_position_bias_table parameters have grad=None (157 of 161 gradients compared). | https://github.com/uyzhang/jittor/pull/12 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | verified fixed at 8ba6624 (uniform re-pin): attn_mask gradients and lazy saved-version guard | CPU: 165 tensors, max abs 2.24e-07 forward / 5.53e-05 gradients; CUDA: 165 tensors, max abs 2.68e-07 forward / 3.05e-05 gradients |
| the saved-storage version guard added by upstream 8ceccd97 reported an in-place modification when a lazy setitem/getitem graph optimization adopted its input storage; native Torch accepts the pattern | https://github.com/uyzhang/jittor/pull/13 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | fixed and verified at 8ba6624 (uniform re-pin) | full 22-case CPU and 17-case CUDA L2 matrices pass; the previously guard-blocked cases (speech-pretraining, semantic-segmentation, image-pretraining, instance-segmentation) all pass; 66 compat tests pass on CPU and CUDA at the fix commit |

## Unit tests and current acceptance

Recorded host: 185 passed, 0 skipped. Controlled fixtures, package/import boundaries and tool negative tests only; no numerical or device acceptance.

Official candidate records: 38; recorded node executions: 54.

Run `python tools/run_host_tests.py`; use [testing and reproduction commands](testing.en.md) for official executions and their limits.
