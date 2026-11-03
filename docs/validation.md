# 验证记录

[中文](validation.md) · [English](validation.en.md)

单测优先；其余按常用核心任务、扩展、规模化及专项场景排序。

与支持表由同一份范围和证据生成，每项任务有固定章节。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | official:test:tests/utils/test_model_output.py; test_nodes: tests/utils/test_model_output.py::ModelOutputTester::test_dict_like_properties, tests/utils/test_model_output.py::ModelOutputTester::test_get_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_ints_and_slices, tests/utils/test_model_output.py::ModelOutputTester::test_index_with_strings, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_dict, tests/utils/test_model_output.py::ModelOutputTester::test_instantiate_from_iterator, tests/utils/test_model_output.py::ModelOutputTester::test_set_attributes, tests/utils/test_model_output.py::ModelOutputTester::test_set_keys, tests/utils/test_model_output.py::ModelOutputTester::test_torch_pytree; hardware: AMD EPYC 9554 64-Core Processor | 部分验证 | [执行摘要](#execution-official-test-tests-utils-test-model-output-py-cpu) | 其他配置 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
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
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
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

<a id="examples-quantization"></a>

## 模型量化

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/quantization)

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
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-context-parallel-py"></a>

## 上下文并行

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/context_parallel.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-pytorch-3d-parallel-checks-py"></a>

## 三维并行校验

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/3d_parallel_checks.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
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

<a id="examples-training"></a>

## 分布式训练

[官方任务](https://github.com/huggingface/transformers/tree/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/training)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-3d-parallel-py"></a>

## 三维并行

[官方任务](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/3D_parallel.py)

| 设备 | 选定范围 | 结果 | 证据 | 未覆盖范围 |
|---|---|---|---|---|
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="examples-scheduler"></a>

## 任务调度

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
| CPU | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| NVIDIA / CUDA | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| AMD / ROCm | 尚未登记配置 | 未验证 | — | 全部配置未验证 |
| Ascend | 尚未登记配置 | 未验证 | — | 全部配置未验证 |

<a id="execution-results"></a>

## 执行摘要

<a id="execution-official-test-tests-utils-test-model-output-py-cpu"></a>

### official:test:tests/utils/test_model_output.py:cpu

| 字段 | 记录值 |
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

## 单测与当前验收

已记录 Host：125 项通过、0 项跳过。仅受控 fixtures、打包/导入边界与工具负向测试，不是数值或设备验收。

官方候选端记录：1 份；记录内节点执行数：9。

仅原生参考：9 个官方节点通过。

执行 `python tools/run_host_tests.py`；官方测试与复现命令及边界见[测试与验证](testing.md)。
