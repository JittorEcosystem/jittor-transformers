# 验证记录

[中文](validation.md) · [English](validation.en.md)

单测优先；其余按常用核心任务、扩展、规模化及专项场景排序。

与支持表由同一份范围和证据生成，每项任务有固定章节。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:test:tests/models/bert/test_modeling_bert.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor | 验证 | [执行摘要](#execution-official-test-tests-models-bert-test-modeling-bert-py-cpu) | 其他配置 |
| CPU | official:test:tests/models/clip/test_modeling_clip.py; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor | 验证 | [执行摘要](#execution-official-test-tests-models-clip-test-modeling-clip-py-cpu) | 其他配置 |
| CPU | official:test:tests/models/t5/test_modeling_t5.py; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor | 验证 | [执行摘要](#execution-official-test-tests-models-t5-test-modeling-t5-py-cpu) | 其他配置 |
| CPU | official:test:tests/models/vit/test_modeling_vit.py; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor | 验证 | [执行摘要](#execution-official-test-tests-models-vit-test-modeling-vit-py-cpu) | 其他配置 |
| CPU | official:test:tests/models/whisper/test_modeling_whisper.py; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: AMD EPYC 9554 64-Core Processor | 验证 | [执行摘要](#execution-official-test-tests-models-whisper-test-modeling-whisper-py-cpu) | 其他配置 |
| NVIDIA / CUDA | official:test:tests/models/bert/test_modeling_bert.py; test_nodes: tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | 验证 | [执行摘要](#execution-official-test-tests-models-bert-test-modeling-bert-py-cuda) | 其他配置 |
| NVIDIA / CUDA | official:test:tests/models/clip/test_modeling_clip.py; test_nodes: tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | 验证 | [执行摘要](#execution-official-test-tests-models-clip-test-modeling-clip-py-cuda) | 其他配置 |
| NVIDIA / CUDA | official:test:tests/models/t5/test_modeling_t5.py; test_nodes: tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | 验证 | [执行摘要](#execution-official-test-tests-models-t5-test-modeling-t5-py-cuda) | 其他配置 |
| NVIDIA / CUDA | official:test:tests/models/vit/test_modeling_vit.py; test_nodes: tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | 验证 | [执行摘要](#execution-official-test-tests-models-vit-test-modeling-vit-py-cuda) | 其他配置 |
| NVIDIA / CUDA | official:test:tests/models/whisper/test_modeling_whisper.py; test_nodes: tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism; hardware: NVIDIA GeForce RTX 4090 | 验证 | [执行摘要](#execution-official-test-tests-models-whisper-test-modeling-whisper-py-cuda) | 其他配置 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-text-generation"></a>

## 文本生成

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-generation)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-language-modeling"></a>

## 语言模型训练

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-continuous-batching-simple-py"></a>
<a id="examples-pytorch-transformers-serve-cb-eval-job-py"></a>
<a id="examples-pytorch-continuous-batching-py"></a>

## 连续批处理推理

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/continuous_batching.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/continuous_batching_simple.py; scope: Variant outside the declared representative scope; the continuous-batching task declares the continuous_batching.py generate_batch workflow. | 不适用 | — | 其他配置 |
| CPU | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; scope: Variant outside the declared representative scope; the continuous-batching task declares the continuous_batching.py generate_batch workflow. | 不适用 | — | 其他配置 |
| NVIDIA / CUDA | official:example:examples/pytorch/continuous_batching.py; scope: Blocked: the official continuous-batching workflow needs paged/flash-attention kernels and multi-device generation, which the offline frontend does not provide. | 阻塞 | — | 其他配置 |
| NVIDIA / CUDA | official:example:examples/pytorch/continuous_batching_simple.py; scope: Variant outside the declared representative scope; the continuous-batching task declares the continuous_batching.py generate_batch workflow. | 不适用 | — | 其他配置 |
| NVIDIA / CUDA | official:example:examples/pytorch/transformers_serve_cb_eval_job.py; scope: Variant outside the declared representative scope; the continuous-batching task declares the continuous_batching.py generate_batch workflow. | 不适用 | — | 其他配置 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-quantization"></a>

## 模型量化

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/quantization)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/quantization/custom_quantization_int8_example.py; scope: Variant outside the declared representative scope; the quantization task declares the custom_quantization.py workflow. | 不适用 | — | 其他配置 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-text-classification"></a>

## 文本分类

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-question-answering"></a>

## 问答

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-summarization"></a>

## 文本摘要

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/summarization)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; scope: Variant outside the declared representative scope: the summarization task declares the run_summarization.py workflow. This no-trainer script has no official test mapping (official_paths is empty) and needs an external summarization corpus that is not available offline. | 不适用 | — | 其他配置 |
| NVIDIA / CUDA | official:example:examples/pytorch/summarization/run_summarization_no_trainer.py; scope: Variant outside the declared representative scope: the summarization task declares the run_summarization.py workflow. This no-trainer script has no official test mapping (official_paths is empty) and needs an external summarization corpus that is not available offline. | 不适用 | — | 其他配置 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-translation"></a>

## 机器翻译

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/translation)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-token-classification"></a>

## 词元分类

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/token-classification)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-image-classification"></a>

## 图像分类

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-classification)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-speech-recognition"></a>

## 语音识别

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-contrastive-image-text"></a>

## 图文对比学习

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/contrastive-image-text)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-object-detection"></a>

## 目标检测

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/object-detection)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-semantic-segmentation"></a>

## 语义分割

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/semantic-segmentation)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-instance-segmentation"></a>

## 实例分割

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/instance-segmentation)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-audio-classification"></a>

## 音频分类

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/audio-classification)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-multiple-choice"></a>

## 多项选择

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/multiple-choice)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-training"></a>

## 分布式训练

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/training)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/training/distributed_training.py; scope: The official example uses NCCL point-to-point send/recv, which requires Jittor CUDA; the declared scope is the two-rank CUDA workflow. | 不适用 | — | 其他配置 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-context-parallel-py"></a>

## 上下文并行

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/context_parallel.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/pytorch/context_parallel.py; scope: The official example hardcodes device="cuda" and initializes a CUDA device mesh (init_device_mesh("cuda", ...)); its declared scope is the CUDA workflow, so the CPU cell is not applicable. | 不适用 | — | 其他配置 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-3d-parallel-checks-py"></a>
<a id="examples-3d-parallel-py"></a>

## 三维并行

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/3D_parallel.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/3D_parallel.py; scope: The official example hardcodes CUDA device meshes (init_device_mesh("cuda", ...)) and multi-process torch.distributed; its declared scope is the CUDA workflow, so the CPU cell is not applicable. | 不适用 | — | 其他配置 |
| CPU | official:example:examples/pytorch/3d_parallel_checks.py; scope: Blocked: 3D parallelism needs multi-process torch.distributed across devices; Jittor's distributed frontend requires jittor.distributed.launch. | 阻塞 | — | 其他配置 |
| NVIDIA / CUDA | official:example:examples/pytorch/3d_parallel_checks.py; scope: Blocked: 3D parallelism needs multi-process torch.distributed, DTensor/device-mesh and point-to-point support that the frontend does not provide. | 阻塞 | — | 其他配置 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-image-pretraining"></a>

## 图像预训练

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-pretraining)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-speech-pretraining"></a>

## 语音预训练

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-pretraining)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-scheduler"></a>

## GreedyLR 学习率调度训练

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/scheduler)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-run-on-remote-py"></a>

## 远程任务执行

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/run_on_remote.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:example:examples/run_on_remote.py; scope: Blocked: requires a configured remote execution service. | 阻塞 | — | 其他配置 |
| NVIDIA / CUDA | official:example:examples/run_on_remote.py; scope: Blocked: requires runhouse plus a configured remote execution service/cluster. | 阻塞 | — | 其他配置 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-xla-spawn-py"></a>

## XLA 多进程启动

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/xla_spawn.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="execution-results"></a>

## 执行摘要

<a id="execution-official-test-tests-models-t5-test-modeling-t5-py-cpu"></a>

### official:test:tests/models/t5/test_modeling_t5.py:cpu

| 字段 | 记录值 |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| compat_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

原始选定节点：

- `tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism`

<a id="execution-official-test-tests-models-whisper-test-modeling-whisper-py-cpu"></a>

### official:test:tests/models/whisper/test_modeling_whisper.py:cpu

| 字段 | 记录值 |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| compat_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

原始选定节点：

- `tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism`

<a id="execution-official-test-tests-models-clip-test-modeling-clip-py-cpu"></a>

### official:test:tests/models/clip/test_modeling_clip.py:cpu

| 字段 | 记录值 |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| compat_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

原始选定节点：

- `tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism`

<a id="execution-official-test-tests-models-bert-test-modeling-bert-py-cpu"></a>

### official:test:tests/models/bert/test_modeling_bert.py:cpu

| 字段 | 记录值 |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| compat_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

原始选定节点：

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-test-tests-models-vit-test-modeling-vit-py-cpu"></a>

### official:test:tests/models/vit/test_modeling_vit.py:cpu

| 字段 | 记录值 |
|---|---|
| backend | jittor |
| device | cpu |
| hardware | AMD EPYC 9554 64-Core Processor |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| compat_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

原始选定节点：

- `tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism`

<a id="execution-official-test-tests-models-t5-test-modeling-t5-py-cuda"></a>

### official:test:tests/models/t5/test_modeling_t5.py:cuda

| 字段 | 记录值 |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| compat_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

原始选定节点：

- `tests/models/t5/test_modeling_t5.py::T5ModelTest::test_determinism`

<a id="execution-official-test-tests-models-whisper-test-modeling-whisper-py-cuda"></a>

### official:test:tests/models/whisper/test_modeling_whisper.py:cuda

| 字段 | 记录值 |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| compat_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

原始选定节点：

- `tests/models/whisper/test_modeling_whisper.py::WhisperModelTest::test_determinism`

<a id="execution-official-test-tests-models-clip-test-modeling-clip-py-cuda"></a>

### official:test:tests/models/clip/test_modeling_clip.py:cuda

| 字段 | 记录值 |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| compat_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

原始选定节点：

- `tests/models/clip/test_modeling_clip.py::CLIPModelTest::test_determinism`

<a id="execution-official-test-tests-models-bert-test-modeling-bert-py-cuda"></a>

### official:test:tests/models/bert/test_modeling_bert.py:cuda

| 字段 | 记录值 |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| compat_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

原始选定节点：

- `tests/models/bert/test_modeling_bert.py::BertModelTest::test_determinism`

<a id="execution-official-test-tests-models-vit-test-modeling-vit-py-cuda"></a>

### official:test:tests/models/vit/test_modeling_vit.py:cuda

| 字段 | 记录值 |
|---|---|
| backend | jittor |
| device | cuda |
| hardware | NVIDIA GeForce RTX 4090 |
| exit_code | 0 |
| collected_nodes | 1 |
| call_results | passed: 1 |
| versions | transformers: 5.9.0; torch: 2.0.2; numpy: 2.4.6; safetensors: 0.8.0; tokenizers: 0.22.2; huggingface-hub: 1.33.0; accelerate: 1.15.0; pytest: 7.4.4; pytest-xdist: 3.6.1; pytest-env: 1.1.3; jittor: 2.0.2; jittor-compat: 2.0.2; jittor-transformers: 2.0.0.dev1 |
| upstream_commit | 0a2757da521a7a49b8143d9e0c938f08747d682e |
| framework_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| compat_source_commit | 37231dc6da832351971df348ac9e056fd28113e9 |
| fallback_before | 0 |
| fallback_after | 0 |
| placement_scope | Probe/workload and parent fallback counters; not all official tests or subprocesses. |
| command | — |
| error | — |

原始选定节点：

- `tests/models/vit/test_modeling_vit.py::ViTModelTest::test_determinism`

<a id="resolved-findings"></a>

## 已解决的 L2 发现

| 发现 | PR | 修复提交 | 状态 | 验证 |
|---|---|---|---|---|
| Tensor.expand rejects Jittor's own Var.shape (NanoVector) as a single size argument, so the Wav2Vec2 pretraining perplexity path raises TypeError before any comparison. | https://github.com/uyzhang/jittor/pull/11 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | verified fixed at 8ba6624 (uniform re-pin): the expand failure and the lazy saved-version guard both no longer block backward | CPU: 60 tensors, max abs 1.12e-06 forward / 7.45e-08 gradients; CUDA: 60 tensors, max abs 8.34e-07 forward / 5.40e-08 gradients |
| scaled_dot_product_attention backward returns no attn_mask gradient, so Swin's relative_position_bias_table parameters have grad=None (157 of 161 gradients compared). | https://github.com/uyzhang/jittor/pull/12 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | verified fixed at 8ba6624 (uniform re-pin): attn_mask gradients and lazy saved-version guard | CPU: 165 tensors, max abs 2.24e-07 forward / 5.53e-05 gradients; CUDA: 165 tensors, max abs 2.68e-07 forward / 3.05e-05 gradients |
| the saved-storage version guard added by upstream 8ceccd97 reported an in-place modification when a lazy setitem/getitem graph optimization adopted its input storage; native Torch accepts the pattern | https://github.com/uyzhang/jittor/pull/13 | 8ba6624df0f3372d4375a8d418f985c93cca9c45 | fixed and verified at 8ba6624 (uniform re-pin) | full 22-case CPU and 17-case CUDA L2 matrices pass; the previously guard-blocked cases (speech-pretraining, semantic-segmentation, image-pretraining, instance-segmentation) all pass; 66 compat tests pass on CPU and CUDA at the fix commit |

## 单测与当前验收

已记录 Host：222 项通过、0 项跳过。仅受控 fixtures、打包/导入边界与工具负向测试，不是数值或设备验收。

官方候选端记录：10 份；记录内节点执行数：10。

执行 `python tools/run_host_tests.py`；官方测试与复现命令及边界见[测试与验证](testing.md)。
