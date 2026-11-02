# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

## 单测与当前验收

Host：76 项通过、0 项跳过。仅受控 fixtures、打包/导入边界与工具负向测试，不是数值或设备验收。

官方候选端记录：0 份；记录内节点执行数：0。计数保留每份记录的原始范围，不等于 L2/L3 验收。

执行 `python tools/run_host_tests.py`；官方测试与复现命令及边界见[测试与验证](testing.md)。

## 验收标准与状态含义

**未验证**表示没有匹配证据，或证据尚未达到所需深度，不等于不支持。**失败**表示实际执行违反了声明的断言；**阻塞**表示前置条件阻止执行；**不适用**必须写明场景理由（例如纯推理声明不要求反向）。这些定义不新增已达成等级或存储状态。

| 深度 | 所需证据 |
|---|---|
| Host | 仅工具、fixture、元数据与打包契约，不是数值或设备验收。 |
| L1：可执行 | 在声明设备上真实调用官方 API，完成且无错误。仅导入或收集测试不足；能运行不代表数值一致。 |
| L2：数值一致 | 独立原生 PyTorch 参考使用相同上游版本、checkpoint、全部参数与 buffers、输入、seed、dtype 和设备。按场景比较前向输出/logits/loss；指标库比较输出与累积状态。可微或训练声明还必须比较全部相关输入梯度与参数梯度，包括 None/零/NaN/Inf 语义一致。逐 dtype 声明 atol/rtol，不要求逐位相等；纯推理的反向可注明理由后标为不适用。 |
| L3：可训练 | 在 L2 基础上比较多步 loss、参数与优化器状态轨迹；声明保存/恢复能力时，还需验证 save/reload 后继续训练。单次前向反向或仅 loss 下降不足。 |
| L4：性能验收 | 满足所需正确性深度，再用真实规模任务、同步预热测量、峰值内存、独立基线和预先声明的阈值验收；只有计时结果不足。 |

**真实设备 placement 与零 fallback 是各适用等级的共同要求**，不是最后才补的标签。CPU 对比原生 CPU；CUDA、ROCm、Ascend 分别绑定具体实测硬件。父进程探针不能证明每个测试节点或子进程的设备；host 检查不能获得设备等级。

`bounded_pass` 只表示记录中的节点通过其官方断言，不自动代表 L2/L3、完整模型族或所有配置支持。旧证据保持原有范围，不因补充上述标准而升级。

## Adapter 与工具契约检查

以下本仓场景不是上游能力全集。

| 场景 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| 模型输出对象契约 | 未验证 | 未验证 | 未验证 | 未验证 |
| 生成与 logits 策略 | 未验证 | 未验证 | 未验证 | 未验证 |
| 因果模型生成 | 未验证 | 未验证 | 未验证 | 未验证 |
| 序列分类 | 未验证 | 未验证 | 未验证 | 未验证 |
| 权重加载 | 未验证 | 未验证 | 未验证 | 未验证 |
| 训练与反向传播 | 未验证 | 未验证 | 未验证 | 未验证 |

## 官方能力范围

22 类、812 个官方来源验收条目。存在交叉，不是支持率分母，也不是所有行为的完整规格。

官方注册表（如有）、指南与测试模块是不同的发现维度。待验收表示尚无 Jittor 证据，不代表上游没有该功能。展开分组可查看完整目录和固定来源。

| 能力分组 / 条目数 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| auto-model-tasks (47) | 0 项有节点证据 / 47 项 | 0 项有节点证据 / 47 项 | 0 项有节点证据 / 47 项 | 0 项有节点证据 / 47 项 |
| cli (4) | 0 项有节点证据 / 4 项 | 0 项有节点证据 / 4 项 | 0 项有节点证据 / 4 项 | 0 项有节点证据 / 4 项 |
| distributed (6) | 0 项有节点证据 / 6 项 | 0 项有节点证据 / 6 项 | 0 项有节点证据 / 6 项 | 0 项有节点证据 / 6 项 |
| generation (19) | 0 项有节点证据 / 19 项 | 0 项有节点证据 / 19 项 | 0 项有节点证据 / 19 项 | 0 项有节点证据 / 19 项 |
| infrastructure (18) | 0 项有节点证据 / 18 项 | 0 项有节点证据 / 18 项 | 0 项有节点证据 / 18 项 | 0 项有节点证据 / 18 项 |
| kernels (1) | 0 项有节点证据 / 1 项 | 0 项有节点证据 / 1 项 | 0 项有节点证据 / 1 项 | 0 项有节点证据 / 1 项 |
| loading-and-serialization (2) | 0 项有节点证据 / 2 项 | 0 项有节点证据 / 2 项 | 0 项有节点证据 / 2 项 | 0 项有节点证据 / 2 项 |
| model-families (474) | 0 项有节点证据 / 474 项 | 0 项有节点证据 / 474 项 | 0 项有节点证据 / 474 项 | 0 项有节点证据 / 474 项 |
| optimization (2) | 0 项有节点证据 / 2 项 | 0 项有节点证据 / 2 项 | 0 项有节点证据 / 2 项 | 0 项有节点证据 / 2 项 |
| peft_integration (1) | 0 项有节点证据 / 1 项 | 0 项有节点证据 / 1 项 | 0 项有节点证据 / 1 项 | 0 项有节点证据 / 1 项 |
| pipeline-tasks (47) | 0 项有节点证据 / 47 项 | 0 项有节点证据 / 47 项 | 0 项有节点证据 / 47 项 | 0 项有节点证据 / 47 项 |
| pipelines (26) | 0 项有节点证据 / 26 项 | 0 项有节点证据 / 26 项 | 0 项有节点证据 / 26 项 | 0 项有节点证据 / 26 项 |
| preprocessing (8) | 0 项有节点证据 / 8 项 | 0 项有节点证据 / 8 项 | 0 项有节点证据 / 8 项 | 0 项有节点证据 / 8 项 |
| quantization (25) | 0 项有节点证据 / 25 项 | 0 项有节点证据 / 25 项 | 0 项有节点证据 / 25 项 | 0 项有节点证据 / 25 项 |
| repo_utils (9) | 0 项有节点证据 / 9 项 | 0 项有节点证据 / 9 项 | 0 项有节点证据 / 9 项 | 0 项有节点证据 / 9 项 |
| sagemaker (3) | 0 项有节点证据 / 3 项 | 0 项有节点证据 / 3 项 | 0 项有节点证据 / 3 项 | 0 项有节点证据 / 3 项 |
| tensor_parallel (1) | 0 项有节点证据 / 1 项 | 0 项有节点证据 / 1 项 | 0 项有节点证据 / 1 项 | 0 项有节点证据 / 1 项 |
| tokenization (2) | 0 项有节点证据 / 2 项 | 0 项有节点证据 / 2 项 | 0 项有节点证据 / 2 项 | 0 项有节点证据 / 2 项 |
| trainer (15) | 0 项有节点证据 / 15 项 | 0 项有节点证据 / 15 项 | 0 项有节点证据 / 15 项 | 0 项有节点证据 / 15 项 |
| training (14) | 0 项有节点证据 / 14 项 | 0 项有节点证据 / 14 项 | 0 项有节点证据 / 14 项 | 0 项有节点证据 / 14 项 |
| usage-and-extension (50) | 0 项有节点证据 / 50 项 | 0 项有节点证据 / 50 项 | 0 项有节点证据 / 50 项 | 0 项有节点证据 / 50 项 |
| utils (38) | 0 项有节点证据 / 38 项 | 0 项有节点证据 / 38 项 | 0 项有节点证据 / 38 项 | 0 项有节点证据 / 38 项 |

<details>
<summary>auto-model-tasks (47)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [model_for_audio_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_audio_frame_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_audio_xvector](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_backbone](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_causal_image_modeling](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_causal_lm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_ctc](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_depth_estimation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_document_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_image](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_image_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_image_segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_image_text_to_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_image_to_image](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_instance_segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_keypoint_detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_keypoint_matching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_mask_generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_masked_image_modeling](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_masked_lm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_multimodal_lm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_multiple_choice](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_next_sentence_prediction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_object_detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_pretraining](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_retrieval](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_semantic_segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_seq_to_seq_causal_lm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_sequence_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_speech_seq_2_seq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_table_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_table_recognition](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_tdt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_text_encoding](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_text_recognition](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_text_to_spectrogram](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_text_to_waveform](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_time_series_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_time_series_prediction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_time_series_regression](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_token_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_universal_segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_video_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_visual_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_zero_shot_image_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_for_zero_shot_object_detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>cli (4)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [chat](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/cli/test_chat.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [download](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/cli/test_download.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [serve](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/cli/test_serve.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [system](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/cli/test_system.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>distributed (6)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [accelerate](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/accelerate.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deepspeed](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/deepspeed.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deepspeed_alst](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/deepspeed_alst.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [expert_parallelism](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/expert_parallelism.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fsdp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/fsdp.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tensor_parallelism](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/tensor_parallelism.md) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>generation (19)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [candidate_generator](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_candidate_generator.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [chat_content_patterns](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_content_patterns.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [chat_extras](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_extras.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [chat_response_parsing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_response_parsing.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [chat_templating](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_templating.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [chat_templating_multimodal](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_templating_multimodal.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [chat_templating_writing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_templating_writing.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [configuration_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_configuration_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [continuous_batching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_continuous_batching.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [flash_attention_parity](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_flash_attention_parity.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [generation_features](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/generation_features.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [generation_strategies](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/generation_strategies.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [llm_tutorial](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/llm_tutorial.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [llm_tutorial_optimization](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/llm_tutorial_optimization.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [logits_process](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_logits_process.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [paged_attention](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_paged_attention.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [stopping_criteria](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_stopping_criteria.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [streamers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_streamers.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>infrastructure (18)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [backbone_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_backbone_common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [configuration_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_configuration_common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [executorch](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_executorch.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [feature_extraction_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_feature_extraction_common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [image_processing_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_image_processing_common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [image_transforms](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_image_transforms.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [modeling_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_modeling_common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [monkey_patching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_monkey_patching.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipeline_mixin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_pipeline_mixin.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [processing_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_processing_common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sentencepiece_backend_mixin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_sentencepiece_backend_mixin.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sequence_feature_extraction_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_sequence_feature_extraction_common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tensor_parallel_mixin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_tensor_parallel_mixin.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tokenization_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_tokenization_common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tokenization_mistral_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_tokenization_mistral_common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tokenizers_backend_mixin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_tokenizers_backend_mixin.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [training_mixin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_training_mixin.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [video_processing_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_video_processing_common.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>kernels (1)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [kernels](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/kernels/test_kernels.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>loading-and-serialization (2)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [gguf](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/gguf.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_sharing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/model_sharing.md) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>model-families (474)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [FunnelModel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [afmoe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [aimv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [aimv2_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [albert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [align](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [altclip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [apertus](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [arcee](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [aria](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [aria_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [audio-spectrogram-transformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [audioflamingo3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [audioflamingo3_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [autoformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [aya_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bamba](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bark](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bart](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [beit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bert-generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [big_bird](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bigbird_pegasus](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [biogpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bitnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [blenderbot](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [blenderbot-small](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [blip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [blip-2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [blip_2_qformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bloom](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [blt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bridgetower](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bros](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [camembert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [canine](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [chameleon](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [chinese_clip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [chinese_clip_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [clap](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [clip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [clip_text_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [clip_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [clipseg](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [clvp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [codegen](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [cohere](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [cohere2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [cohere2_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [cohere2_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [cohere_asr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [conditional_detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [convbert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [convnext](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [convnextv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [cpmant](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [csm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ctrl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [cvt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [cwm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [d_fine](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dab-detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dac](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [data2vec-audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [data2vec-text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [data2vec-vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dbrx](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deberta](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deberta-v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [decision_transformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deepseek_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deepseek_v3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deepseek_v4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deepseek_vl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deepseek_vl_hybrid](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deformable_detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deimv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [depth_pro](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dia](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [diffllama](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dinat](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dinov2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dinov2_with_registers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dinov3_convnext](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dinov3_vit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [distilbert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [doge](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [donut-swin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dots1](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dpr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [edgetam](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [edgetam_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [edgetam_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [efficientloftr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [efficientnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [electra](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [emu3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [encodec](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ernie](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ernie4_5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ernie4_5_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ernie4_5_vl_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [esm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [eurobert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [evolla](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [exaone4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [exaone4_5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [exaone4_5_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [exaone_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [falcon](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [falcon_h1](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [falcon_mamba](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fast_vlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fastspeech2_conformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fastspeech2_conformer_with_hifigan](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [flaubert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [flava](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [flex_olmo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [florence2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [focalnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fsmt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [funnel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fuyu](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma3_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma3n](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma3n_audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma3n_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma3n_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma4_audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma4_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gemma4_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [git](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm46v](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm4_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm4_moe_lite](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm4v](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm4v_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm4v_moe_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm4v_moe_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm4v_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm4v_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm_image](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm_image_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm_image_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm_image_vqmodel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm_moe_dsa](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm_ocr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm_ocr_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glm_ocr_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glmasr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glmasr_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glpn](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [got_ocr2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gpt-sw3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gpt2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gpt_bigcode](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gpt_neo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gpt_neox](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gpt_neox_japanese](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gpt_oss](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gptj](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [granite](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [granite4_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [granite_speech](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [granitemoe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [granitemoehybrid](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [granitemoeshared](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [grounding-dino](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [groupvit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [helium](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [hgnet_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [hiera](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [higgs_audio_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [higgs_audio_v2_tokenizer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [hrm_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [hubert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [hunyuan_v1_dense](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [hunyuan_v1_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [hy_v3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [hyperclovax](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ibert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [idefics](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [idefics2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [idefics3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [idefics3_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ijepa](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [imagegpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [informer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [instructblip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [instructblipvideo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [internvl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [internvl_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [jais2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [jamba](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [janus](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [jetmoe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [jina_embeddings_v3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [kosmos-2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [kosmos-2.5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [kyutai_speech_to_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [laguna](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lasr_ctc](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lasr_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [layoutlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [layoutlmv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [layoutlmv3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [led](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [levit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lfm2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lfm2_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lfm2_vl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lightglue](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lighton_ocr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lilt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [llama](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [llama4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [llama4_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [llava](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [llava_next](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [llava_next_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [llava_onevision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [longcat_flash](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [longformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [longt5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [luke](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lw_detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [lxmert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [m2m_100](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mamba](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mamba2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [marian](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [markuplm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mask2former](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [maskformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [maskformer-swin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mbart](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [megatron-bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [metaclip_2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mgp-str](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mimi](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [minicpmv4_6](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [minimax](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [minimax_m2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ministral](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ministral3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mistral](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mistral3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mistral4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mixtral](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mlcd](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mlcd_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mllama](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mm-grounding-dino](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mobilebert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mobilenet_v1](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mobilenet_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mobilevit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mobilevitv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [modernbert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [modernbert-decoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [modernvbert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [moonshine](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [moonshine_streaming](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [moshi](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mpnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mra](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mt5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [musicflamingo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [musicgen](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [musicgen_melody](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mvp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [nanochat](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [nemotron](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [nemotron_h](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [nllb-moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [nomic_bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [nystromformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [olmo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [olmo2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [olmo3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [olmo_hybrid](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [olmoe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [omdet-turbo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [oneformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [openai-gpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [openai_privacy_filter](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [opt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ovis2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [owlv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [owlvit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [paligemma](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [parakeet_ctc](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [parakeet_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [parakeet_tdt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [patchtsmixer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [patchtst](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pe_audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pe_audio_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pe_audio_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pe_audio_video_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pe_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pe_video_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pegasus](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pegasus_x](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [perceiver](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [perception_lm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [persimmon](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [phi](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [phi3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [phi4_multimodal](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [phimoe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pi0](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pixio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pixtral](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [plbart](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [poolformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pp_doclayout_v3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pp_ocrv5_mobile_rec](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pp_ocrv5_server_rec](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [prophetnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pvt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pvt_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qianfan_ocr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qianfan_ocr_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen2_5_vl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen2_5_vl_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen2_audio_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen2_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen2_vl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen2_vl_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen3_5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen3_5_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen3_5_moe_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen3_5_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen3_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen3_next](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen3_vl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen3_vl_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen3_vl_moe_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [qwen3_vl_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [recurrent_gemma](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [reformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [regnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [rembert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [resnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [rf_detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [roberta](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [roberta-prelayernorm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [roc_bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [roformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [rt_detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [rt_detr_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [rwkv](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam2_hiera_det_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam2_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam2_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam3_lite_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam3_lite_text_text_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam3_tracker](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam3_tracker_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam3_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam3_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam3_vit_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam_hq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam_hq_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sam_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [seamless_m4t](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [seamless_m4t_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [seed_oss](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [segformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [seggpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sew](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sew-d](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [siglip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [siglip2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [siglip2_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [siglip_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [smollm3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [smolvlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [smolvlm_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [solar_open](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [speech_to_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [speecht5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [splinter](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [squeezebert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [stablelm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [starcoder2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [swiftformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [swin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [swin2sr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [swinv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [switch_transformers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [t5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [t5gemma](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [t5gemma2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [t5gemma2_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [table-transformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tapas](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [textnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [time_series_transformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [timesfm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [timesfm2_5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [timesformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [timm_backbone](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [timm_wrapper](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tvp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [udop](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [umt5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [unispeech](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [unispeech-sat](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [univnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [uvdoc](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vaultgemma](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vibevoice_acoustic_tokenizer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vibevoice_acoustic_tokenizer_decoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vibevoice_acoustic_tokenizer_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vibevoice_asr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [video_llama_3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [video_llama_3_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [video_llava](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [videomae](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vilt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vipllava](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vision-text-dual-encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [visual_bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vit_mae](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vit_msn](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vitdet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vits](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vivit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vjepa2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [voxtral](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [voxtral_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [voxtral_realtime](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [voxtral_realtime_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [voxtral_realtime_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [wav2vec2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [wav2vec2-bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [wav2vec2-conformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [wavlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [whisper](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [xclip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [xcodec](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [xglm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [xlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [xlm-roberta](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [xlm-roberta-xl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [xlnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [xlstm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [xmod](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [yolos](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [yoso](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [youtu](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [zamba](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [zamba2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>optimization (2)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [greedy_lr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/optimization/test_greedy_lr.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [optimization](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/optimization/test_optimization.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>peft_integration (1)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [peft_integration](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/peft_integration/test_peft_integration.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>pipeline-tasks (47)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [HuggingFaceTB/SmolLM3-3B](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [Intel/dpt-large](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [MCG-NJU/videomae-base-finetuned-kinetics](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [Qwen/Qwen3-VL-2B-Instruct](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [any-to-any](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [audio-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [automatic-speech-recognition](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dbmdz/bert-large-cased-finetuned-conll03-english](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [depth-estimation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [distilbert/distilbert-base-cased](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [distilbert/distilbert-base-uncased-finetuned-sst-2-english](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [distilbert/distilroberta-base](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [document-question-answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [facebook/bart-large-mnli](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [facebook/detr-resnet-50](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [facebook/detr-resnet-50-panoptic](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [facebook/sam-vit-huge](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [facebook/wav2vec2-base-960h](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [feature-extraction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fill-mask](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [google/gemma-3n-E4B-it](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [google/owlvit-base-patch32](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [google/tapas-base-finetuned-wtq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [google/vit-base-patch16-224](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [image-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [image-feature-extraction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [image-segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [image-text-to-text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [impira/layoutlm-document-qa](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [keypoint-matching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [laion/clap-htsat-fused](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [magic-leap-community/superglue_outdoor](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mask-generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [object-detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [openai/clip-vit-base-patch32](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [suno/bark-small](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [superb/wav2vec2-base-superb-ks](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [table-question-answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [text-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [text-generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [text-to-audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [token-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [video-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [zero-shot-audio-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [zero-shot-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [zero-shot-image-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [zero-shot-object-detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>pipelines (26)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [pipelines_any_to_any](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_any_to_any.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_audio_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_audio_classification.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_automatic_speech_recognition](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_automatic_speech_recognition.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_common.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_depth_estimation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_depth_estimation.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_document_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_document_question_answering.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_feature_extraction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_feature_extraction.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_fill_mask](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_fill_mask.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_image_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_image_classification.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_image_feature_extraction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_image_feature_extraction.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_image_segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_image_segmentation.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_image_text_to_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_image_text_to_text.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_keypoint_matching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_keypoint_matching.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_mask_generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_mask_generation.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_object_detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_object_detection.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_question_answering.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_table_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_table_question_answering.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_text_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_text_classification.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_text_generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_text_generation.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_text_to_audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_text_to_audio.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_token_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_token_classification.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_video_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_video_classification.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_zero_shot](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_zero_shot.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_zero_shot_audio_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_zero_shot_audio_classification.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_zero_shot_image_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_zero_shot_image_classification.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipelines_zero_shot_object_detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_zero_shot_object_detection.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>preprocessing (8)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [add_audio_processing_components](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/add_audio_processing_components.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [add_vision_processing_components](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/add_vision_processing_components.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [custom_tokenizers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/custom_tokenizers.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fast_tokenizers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/fast_tokenizers.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [image_processors](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/image_processors.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [processors](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/processors.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tokenizer_summary](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/tokenizer_summary.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [video_processors](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/video_processors.md) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>quantization (25)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [4bit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/bnb/test_4bit.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [aqlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/aqlm_integration/test_aqlm.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [auto_round](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/autoround/test_auto_round.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [awq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/autoawq/test_awq.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [bitnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/bitnet_integration/test_bitnet.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [compressed_models](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/compressed_tensors_integration/test_compressed_models.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [compressed_tensors](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/compressed_tensors_integration/test_compressed_tensors.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [eetq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/eetq_integration/test_eetq.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fbgemm_fp8](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/fbgemm_fp8/test_fbgemm_fp8.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fouroversix](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/fouroversix_integration/test_fouroversix.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fp8](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/finegrained_fp8/test_fp8.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fp_quant](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/fp_quant_integration/test_fp_quant.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [ggml](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/ggml/test_ggml.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [gptq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/gptq/test_gptq.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [higgs](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/higgs/test_higgs.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [hqq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/hqq/test_hqq.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [metal](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/metal/test_metal.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mixed_int8](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/bnb/test_mixed_int8.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mxfp4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/mxfp4/test_mxfp4.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [quanto](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/quanto_integration/test_quanto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [quark](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/quark_integration/test_quark.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [sinq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/sinq/test_sinq.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [spqr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/spqr_integration/test_spqr.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [torchao](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/torchao_integration/test_torchao.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [vptq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/vptq_integration/test_vptq.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>repo_utils (9)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [check_auto](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_check_auto.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [check_copies](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_check_copies.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [check_docstrings](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_check_docstrings.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [check_modular_conversion](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_check_modular_conversion.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [check_repo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_check_repo.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [checkers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_checkers.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [conversion_order](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/modular/test_conversion_order.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [get_test_info](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_get_test_info.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tests_fetcher](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_tests_fetcher.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>sagemaker (3)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [multi_node_data_parallel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/sagemaker/test_multi_node_data_parallel.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [multi_node_model_parallel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/sagemaker/test_multi_node_model_parallel.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [single_node_gpu](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/sagemaker/test_single_node_gpu.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>tensor_parallel (1)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [tensor_parallel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/tensor_parallel/test_tensor_parallel.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>tokenization (2)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [tokenization_fast](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/tokenization/test_tokenization_fast.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tokenization_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/tokenization/test_tokenization_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>trainer (15)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [data_collator](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_data_collator.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_accelerator](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_accelerator.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_callback](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_callback.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_checkpointing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_checkpointing.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_data](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_data.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_distributed](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/distributed/test_trainer_distributed.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_distributed_ddp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/distributed/test_trainer_distributed_ddp.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_distributed_deepspeed](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/distributed/test_trainer_distributed_deepspeed.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_distributed_fsdp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/distributed/test_trainer_distributed_fsdp.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_evaluation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_evaluation.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_hyperparameter](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_hyperparameter.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_optimizers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_optimizers.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_seq2seq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_seq2seq.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [training_args](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_training_args.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>training (14)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [hpo_train](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/hpo_train.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [mixed_precision_training](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/mixed_precision_training.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [optimization_overview](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/optimization_overview.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [optimizers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/optimizers.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [peft](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/peft.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [perf_train_cpu](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_train_cpu.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [perf_train_gaudi](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_train_gaudi.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [perf_train_gpu_many](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_train_gpu_many.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [perf_train_special](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_train_special.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/trainer.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_callbacks](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/trainer_callbacks.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_customize](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/trainer_customize.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [trainer_recipes](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/trainer_recipes.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [training](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/training.md) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>usage-and-extension (50)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [accelerator_selection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/accelerator_selection.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [add_new_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/add_new_model.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [add_new_pipeline](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/add_new_pipeline.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [assisted_decoding](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/assisted_decoding.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [attention_interface](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/attention_interface.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [auto_docstring](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/auto_docstring.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [backbones](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/backbones.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [cache_explanation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/cache_explanation.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [community](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/community.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [continuous_batching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/continuous_batching.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [continuous_batching_architecture](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/continuous_batching_architecture.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [conversations](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/conversations.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [custom_models](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/custom_models.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [data_collators](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/data_collators.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [debugging](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/debugging.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [experts_interface](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/experts_interface.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [feature_extractors](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/feature_extractors.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fusion_mapping](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/fusion_mapping.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [glossary](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/glossary.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [grad_accumulation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/grad_accumulation.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [grad_checkpointing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/grad_checkpointing.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [how_to_hack_models](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/how_to_hack_models.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [index](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/index.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [installation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/installation.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [kernels](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/kernels.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [kv_cache](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/kv_cache.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_memory_anatomy](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/model_memory_anatomy.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_output_tracing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/model_output_tracing.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [modeling_rules](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/modeling_rules.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [models](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/models.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [models_timeline](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/models_timeline.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [modular_transformers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/modular_transformers.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [monkey_patching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/monkey_patching.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [paged_attention](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/paged_attention.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [perf_hardware](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_hardware.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [perf_infer_gpu_multi](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_infer_gpu_multi.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [perf_torch_compile](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_torch_compile.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [perplexity](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perplexity.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [philosophy](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/philosophy.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipeline_gradio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/pipeline_gradio.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipeline_tutorial](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/pipeline_tutorial.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pipeline_webserver](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/pipeline_webserver.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [pr_checks](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/pr_checks.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [quicktour](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/quicktour.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [run_scripts](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/run_scripts.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [serialization](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/serialization.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [testing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/testing.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [torch_compile](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/torch_compile.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [troubleshooting](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/troubleshooting.md) | 待验收 | 待验收 | 待验收 | 待验收 |
| [weightconverter](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/weightconverter.md) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>


<details>
<summary>utils (38)</summary>

| 能力 / 固定官方依据 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [activations](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_activations.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [add_new_model_like](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_add_new_model_like.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [attention_visualizer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_attention_visualizer.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [audio_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_audio_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [auto_docstring](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_auto_docstring.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [backbone_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_backbone_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [cache_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_cache_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [chat_parsing_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_chat_parsing_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [chat_template_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_chat_template_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [configuration_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_configuration_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [convert_slow_tokenizer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_convert_slow_tokenizer.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [core_model_loading](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_core_model_loading.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [deprecation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_deprecation.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [doc_samples](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_doc_samples.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [dynamic_module_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_dynamic_module_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [expectations](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_expectations.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [feature_extraction_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_feature_extraction_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [file_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_file_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [fusion_mapping](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_fusion_mapping.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [generic](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_generic.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [hf_argparser](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_hf_argparser.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [hub_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_hub_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [image_processing_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_image_processing_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [image_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_image_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [import_structure](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_import_structure.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [import_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_import_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [logging](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_logging.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [masking_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_masking_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_debugging_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_model_debugging_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [model_output](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_model_output.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [modeling_rope_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_modeling_rope_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [modeling_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_modeling_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [network_logging](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_network_logging.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [offline](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_offline.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [skip_decorators](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_skip_decorators.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [tokenization_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_tokenization_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [versions_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_versions_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |
| [video_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_video_utils.py) | 待验收 | 待验收 | 待验收 | 待验收 |

</details>

## 发现目录与维护

固定上游自动发现：documentation=1261, static_registry=1589, test_module=954

[目录](../upstream/catalog.json) 包含可能重叠的源码声明、文档与测试模块，不是已执行 pytest 节点或支持率。

目前有 CPU/CUDA 执行工具；ROCm/Ascend 执行器尚未实现，保持未验证。工具可用不等于设备验收。

在 [support](../support/README.md) 维护范围与证据，再生成本页。性能声明需要单独验收。
