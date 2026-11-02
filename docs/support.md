# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

## 单测与当前验收

Host：78 项通过、0 项跳过。仅受控 fixtures、打包/导入边界与工具负向测试，不是数值或设备验收。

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

## 单测与示例

单测汇总仅依据官方候选端证据，host/原生参考运行不计入。验收范围仍限于记录的节点及断言；细节和命令见测试指南。

| 项目 | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [单测](testing.md) | 未验证 | 未验证 | 未验证 | 未验证 |
| [3D_parallel — examples/3D_parallel.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/3D_parallel.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [3d_parallel_checks — examples/pytorch/3d_parallel_checks.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/3d_parallel_checks.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_audio_classification — examples/pytorch/audio-classification/run_audio_classification.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/audio-classification/run_audio_classification.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [continuous_batching — examples/pytorch/continuous_batching.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/continuous_batching.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [continuous_batching_simple — examples/pytorch/continuous_batching_simple.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/continuous_batching_simple.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_clip — examples/pytorch/contrastive-image-text/run_clip.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/contrastive-image-text/run_clip.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_image_classification — examples/pytorch/image-classification/run_image_classification.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-classification/run_image_classification.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_image_classification_no_trainer — examples/pytorch/image-classification/run_image_classification_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-classification/run_image_classification_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_mae — examples/pytorch/image-pretraining/run_mae.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-pretraining/run_mae.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_mim — examples/pytorch/image-pretraining/run_mim.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-pretraining/run_mim.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_mim_no_trainer — examples/pytorch/image-pretraining/run_mim_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/image-pretraining/run_mim_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_instance_segmentation — examples/pytorch/instance-segmentation/run_instance_segmentation.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/instance-segmentation/run_instance_segmentation.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_instance_segmentation_no_trainer — examples/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_clm — examples/pytorch/language-modeling/run_clm.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling/run_clm.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_clm_no_trainer — examples/pytorch/language-modeling/run_clm_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling/run_clm_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_fim — examples/pytorch/language-modeling/run_fim.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling/run_fim.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_fim_no_trainer — examples/pytorch/language-modeling/run_fim_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling/run_fim_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_mlm — examples/pytorch/language-modeling/run_mlm.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling/run_mlm.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_mlm_no_trainer — examples/pytorch/language-modeling/run_mlm_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling/run_mlm_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_plm — examples/pytorch/language-modeling/run_plm.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/language-modeling/run_plm.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_swag — examples/pytorch/multiple-choice/run_swag.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/multiple-choice/run_swag.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_swag_no_trainer — examples/pytorch/multiple-choice/run_swag_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/multiple-choice/run_swag_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_object_detection — examples/pytorch/object-detection/run_object_detection.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/object-detection/run_object_detection.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_object_detection_no_trainer — examples/pytorch/object-detection/run_object_detection_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/object-detection/run_object_detection_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_qa — examples/pytorch/question-answering/run_qa.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering/run_qa.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_qa_beam_search — examples/pytorch/question-answering/run_qa_beam_search.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering/run_qa_beam_search.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_qa_beam_search_no_trainer — examples/pytorch/question-answering/run_qa_beam_search_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering/run_qa_beam_search_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_qa_no_trainer — examples/pytorch/question-answering/run_qa_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering/run_qa_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_seq2seq_qa — examples/pytorch/question-answering/run_seq2seq_qa.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/question-answering/run_seq2seq_qa.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_semantic_segmentation — examples/pytorch/semantic-segmentation/run_semantic_segmentation.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/semantic-segmentation/run_semantic_segmentation.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_semantic_segmentation_no_trainer — examples/pytorch/semantic-segmentation/run_semantic_segmentation_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/semantic-segmentation/run_semantic_segmentation_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_wav2vec2_pretraining_no_trainer — examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_speech_recognition_ctc — examples/pytorch/speech-recognition/run_speech_recognition_ctc.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition/run_speech_recognition_ctc.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_speech_recognition_ctc_adapter — examples/pytorch/speech-recognition/run_speech_recognition_ctc_adapter.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition/run_speech_recognition_ctc_adapter.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_speech_recognition_seq2seq — examples/pytorch/speech-recognition/run_speech_recognition_seq2seq.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/speech-recognition/run_speech_recognition_seq2seq.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_summarization — examples/pytorch/summarization/run_summarization.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/summarization/run_summarization.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_summarization_no_trainer — examples/pytorch/summarization/run_summarization_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/summarization/run_summarization_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_classification — examples/pytorch/text-classification/run_classification.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification/run_classification.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_glue — examples/pytorch/text-classification/run_glue.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification/run_glue.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_glue_no_trainer — examples/pytorch/text-classification/run_glue_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification/run_glue_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_xnli — examples/pytorch/text-classification/run_xnli.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-classification/run_xnli.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_generation — examples/pytorch/text-generation/run_generation.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/text-generation/run_generation.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_ner — examples/pytorch/token-classification/run_ner.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/token-classification/run_ner.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_ner_no_trainer — examples/pytorch/token-classification/run_ner_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/token-classification/run_ner_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [transformers_serve_cb_eval_job — examples/pytorch/transformers_serve_cb_eval_job.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/transformers_serve_cb_eval_job.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_translation — examples/pytorch/translation/run_translation.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/translation/run_translation.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_translation_no_trainer — examples/pytorch/translation/run_translation_no_trainer.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/translation/run_translation_no_trainer.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [xla_spawn — examples/pytorch/xla_spawn.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/pytorch/xla_spawn.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [custom_quantization_int8_example — examples/quantization/custom_quantization_int8_example.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/quantization/custom_quantization_int8_example.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_on_remote — examples/run_on_remote.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/run_on_remote.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [run_greedy — examples/scheduler/run_greedy.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/scheduler/run_greedy.py) | 未验证 | 未验证 | 未验证 | 未验证 |
| [distributed_training — examples/training/distributed_training.py](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/examples/training/distributed_training.py) | 未验证 | 未验证 | 未验证 | 未验证 |
