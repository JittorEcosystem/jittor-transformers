# Feature and hardware support

[中文](support.md) · [English](support.en.md)

## Unit tests and current acceptance

Host: 76 passed, 0 skipped. Controlled fixtures, package/import boundaries and tool negative tests only; no numerical or device acceptance.

Official candidate records: 0; recorded node executions: 0. Counts retain each record’s original scope, not L2/L3 acceptance.

Run `python tools/run_host_tests.py`; use [testing and reproduction commands](testing.en.md) for official executions and their limits.

## Acceptance criteria and status meanings

**Unverified** means matching evidence is absent or does not reach the required depth; it does not mean unsupported. **Failure** means an executed check violated its stated assertion. **Blocked** means a prerequisite prevented execution. **Not applicable** requires a scenario-specific reason (for example, no backward requirement for a pure inference claim). These definitions do not add achieved levels or new stored statuses.

| Depth | Required evidence |
|---|---|
| Host | Tool, fixture, metadata and package contracts only; no numerical or device acceptance. |
| L1: execution | The actual official API completes without errors on the claimed device. Import/collection alone is insufficient; successful execution does not establish numerical agreement. |
| L2: numerical agreement | An independent native PyTorch reference uses the same upstream version, checkpoint, all parameters and buffers, inputs, seed, dtype and device. Compare forward outputs/logits/loss as applicable; metrics require outputs and accumulated state. Differentiable/training claims also compare all relevant input and parameter gradients, including matching None/zero/NaN/Inf semantics. Declare per-dtype atol/rtol; agreement need not be bitwise equality. Inference-only backward may be not applicable with a reason. |
| L3: training | L2 plus multi-step loss, parameter and optimizer-state trajectories; include save/reload continuation wherever claimed. A single forward/backward or decreasing loss alone is insufficient. |
| L4: performance | Correctness at the required depth plus realistic workload sizes, synchronized warm measurements, peak memory, independent baselines and declared acceptance thresholds. Merely recording timings is insufficient. |

**Device placement and zero fallback are mandatory at every applicable level**, not a final badge. Compare CPU with native CPU; CUDA, ROCm and Ascend each need separate evidence on exact recorded hardware. A parent-process device probe cannot prove every node or subprocess placement. Host-only checks cannot claim any device level.

`bounded_pass` means only the recorded nodes passed their official assertions. It is not automatically L2/L3, full model-family coverage or support for every configuration. Existing evidence keeps its original scope; the criteria above do not upgrade past results.

## Adapter and tool contract checks

These local scenarios are not the full upstream capability inventory.

| Scenario | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| Model output contracts | Unverified | Unverified | Unverified | Unverified |
| Generation/logits policy | Unverified | Unverified | Unverified | Unverified |
| Causal model generation | Unverified | Unverified | Unverified | Unverified |
| Sequence classification | Unverified | Unverified | Unverified | Unverified |
| Checkpoint loading | Unverified | Unverified | Unverified | Unverified |
| Training/backward | Unverified | Unverified | Unverified | Unverified |

## Official capability inventory

22 groups / 812 source-backed review entries. Counts overlap and are not a support percentage or an exhaustive behavioral specification.

Official registries (where available), guides and test modules are separate discovery dimensions. A pending row means no Jittor acceptance; it does not mean upstream lacks that feature. Expand each group for the complete inventory and source links.

| Group / entries | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| auto-model-tasks (47) | 0 bounded / 47 entries | 0 bounded / 47 entries | 0 bounded / 47 entries | 0 bounded / 47 entries |
| cli (4) | 0 bounded / 4 entries | 0 bounded / 4 entries | 0 bounded / 4 entries | 0 bounded / 4 entries |
| distributed (6) | 0 bounded / 6 entries | 0 bounded / 6 entries | 0 bounded / 6 entries | 0 bounded / 6 entries |
| generation (19) | 0 bounded / 19 entries | 0 bounded / 19 entries | 0 bounded / 19 entries | 0 bounded / 19 entries |
| infrastructure (18) | 0 bounded / 18 entries | 0 bounded / 18 entries | 0 bounded / 18 entries | 0 bounded / 18 entries |
| kernels (1) | 0 bounded / 1 entries | 0 bounded / 1 entries | 0 bounded / 1 entries | 0 bounded / 1 entries |
| loading-and-serialization (2) | 0 bounded / 2 entries | 0 bounded / 2 entries | 0 bounded / 2 entries | 0 bounded / 2 entries |
| model-families (474) | 0 bounded / 474 entries | 0 bounded / 474 entries | 0 bounded / 474 entries | 0 bounded / 474 entries |
| optimization (2) | 0 bounded / 2 entries | 0 bounded / 2 entries | 0 bounded / 2 entries | 0 bounded / 2 entries |
| peft_integration (1) | 0 bounded / 1 entries | 0 bounded / 1 entries | 0 bounded / 1 entries | 0 bounded / 1 entries |
| pipeline-tasks (47) | 0 bounded / 47 entries | 0 bounded / 47 entries | 0 bounded / 47 entries | 0 bounded / 47 entries |
| pipelines (26) | 0 bounded / 26 entries | 0 bounded / 26 entries | 0 bounded / 26 entries | 0 bounded / 26 entries |
| preprocessing (8) | 0 bounded / 8 entries | 0 bounded / 8 entries | 0 bounded / 8 entries | 0 bounded / 8 entries |
| quantization (25) | 0 bounded / 25 entries | 0 bounded / 25 entries | 0 bounded / 25 entries | 0 bounded / 25 entries |
| repo_utils (9) | 0 bounded / 9 entries | 0 bounded / 9 entries | 0 bounded / 9 entries | 0 bounded / 9 entries |
| sagemaker (3) | 0 bounded / 3 entries | 0 bounded / 3 entries | 0 bounded / 3 entries | 0 bounded / 3 entries |
| tensor_parallel (1) | 0 bounded / 1 entries | 0 bounded / 1 entries | 0 bounded / 1 entries | 0 bounded / 1 entries |
| tokenization (2) | 0 bounded / 2 entries | 0 bounded / 2 entries | 0 bounded / 2 entries | 0 bounded / 2 entries |
| trainer (15) | 0 bounded / 15 entries | 0 bounded / 15 entries | 0 bounded / 15 entries | 0 bounded / 15 entries |
| training (14) | 0 bounded / 14 entries | 0 bounded / 14 entries | 0 bounded / 14 entries | 0 bounded / 14 entries |
| usage-and-extension (50) | 0 bounded / 50 entries | 0 bounded / 50 entries | 0 bounded / 50 entries | 0 bounded / 50 entries |
| utils (38) | 0 bounded / 38 entries | 0 bounded / 38 entries | 0 bounded / 38 entries | 0 bounded / 38 entries |

<details>
<summary>auto-model-tasks (47)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [model_for_audio_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_audio_frame_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_audio_xvector](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_backbone](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_causal_image_modeling](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_causal_lm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_ctc](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_depth_estimation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_document_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_image](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_image_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_image_segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_image_text_to_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_image_to_image](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_instance_segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_keypoint_detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_keypoint_matching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_mask_generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_masked_image_modeling](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_masked_lm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_multimodal_lm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_multiple_choice](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_next_sentence_prediction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_object_detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_pretraining](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_retrieval](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_semantic_segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_seq_to_seq_causal_lm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_sequence_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_speech_seq_2_seq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_table_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_table_recognition](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_tdt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_text_encoding](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_text_recognition](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_text_to_spectrogram](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_text_to_waveform](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_time_series_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_time_series_prediction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_time_series_regression](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_token_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_universal_segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_video_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_visual_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_zero_shot_image_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [model_for_zero_shot_object_detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>cli (4)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [chat](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/cli/test_chat.py) | Unverified | Unverified | Unverified | Unverified |
| [download](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/cli/test_download.py) | Unverified | Unverified | Unverified | Unverified |
| [serve](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/cli/test_serve.py) | Unverified | Unverified | Unverified | Unverified |
| [system](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/cli/test_system.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>distributed (6)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [accelerate](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/accelerate.md) | Unverified | Unverified | Unverified | Unverified |
| [deepspeed](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/deepspeed.md) | Unverified | Unverified | Unverified | Unverified |
| [deepspeed_alst](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/deepspeed_alst.md) | Unverified | Unverified | Unverified | Unverified |
| [expert_parallelism](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/expert_parallelism.md) | Unverified | Unverified | Unverified | Unverified |
| [fsdp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/fsdp.md) | Unverified | Unverified | Unverified | Unverified |
| [tensor_parallelism](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/tensor_parallelism.md) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>generation (19)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [candidate_generator](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_candidate_generator.py) | Unverified | Unverified | Unverified | Unverified |
| [chat_content_patterns](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_content_patterns.md) | Unverified | Unverified | Unverified | Unverified |
| [chat_extras](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_extras.md) | Unverified | Unverified | Unverified | Unverified |
| [chat_response_parsing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_response_parsing.md) | Unverified | Unverified | Unverified | Unverified |
| [chat_templating](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_templating.md) | Unverified | Unverified | Unverified | Unverified |
| [chat_templating_multimodal](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_templating_multimodal.md) | Unverified | Unverified | Unverified | Unverified |
| [chat_templating_writing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/chat_templating_writing.md) | Unverified | Unverified | Unverified | Unverified |
| [configuration_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_configuration_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [continuous_batching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_continuous_batching.py) | Unverified | Unverified | Unverified | Unverified |
| [flash_attention_parity](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_flash_attention_parity.py) | Unverified | Unverified | Unverified | Unverified |
| [generation_features](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/generation_features.md) | Unverified | Unverified | Unverified | Unverified |
| [generation_strategies](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/generation_strategies.md) | Unverified | Unverified | Unverified | Unverified |
| [llm_tutorial](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/llm_tutorial.md) | Unverified | Unverified | Unverified | Unverified |
| [llm_tutorial_optimization](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/llm_tutorial_optimization.md) | Unverified | Unverified | Unverified | Unverified |
| [logits_process](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_logits_process.py) | Unverified | Unverified | Unverified | Unverified |
| [paged_attention](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_paged_attention.py) | Unverified | Unverified | Unverified | Unverified |
| [stopping_criteria](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_stopping_criteria.py) | Unverified | Unverified | Unverified | Unverified |
| [streamers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_streamers.py) | Unverified | Unverified | Unverified | Unverified |
| [utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/generation/test_utils.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>infrastructure (18)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [backbone_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_backbone_common.py) | Unverified | Unverified | Unverified | Unverified |
| [configuration_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_configuration_common.py) | Unverified | Unverified | Unverified | Unverified |
| [executorch](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_executorch.py) | Unverified | Unverified | Unverified | Unverified |
| [feature_extraction_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_feature_extraction_common.py) | Unverified | Unverified | Unverified | Unverified |
| [image_processing_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_image_processing_common.py) | Unverified | Unverified | Unverified | Unverified |
| [image_transforms](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_image_transforms.py) | Unverified | Unverified | Unverified | Unverified |
| [modeling_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_modeling_common.py) | Unverified | Unverified | Unverified | Unverified |
| [monkey_patching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_monkey_patching.py) | Unverified | Unverified | Unverified | Unverified |
| [pipeline_mixin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_pipeline_mixin.py) | Unverified | Unverified | Unverified | Unverified |
| [processing_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_processing_common.py) | Unverified | Unverified | Unverified | Unverified |
| [sentencepiece_backend_mixin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_sentencepiece_backend_mixin.py) | Unverified | Unverified | Unverified | Unverified |
| [sequence_feature_extraction_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_sequence_feature_extraction_common.py) | Unverified | Unverified | Unverified | Unverified |
| [tensor_parallel_mixin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_tensor_parallel_mixin.py) | Unverified | Unverified | Unverified | Unverified |
| [tokenization_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_tokenization_common.py) | Unverified | Unverified | Unverified | Unverified |
| [tokenization_mistral_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_tokenization_mistral_common.py) | Unverified | Unverified | Unverified | Unverified |
| [tokenizers_backend_mixin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_tokenizers_backend_mixin.py) | Unverified | Unverified | Unverified | Unverified |
| [training_mixin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_training_mixin.py) | Unverified | Unverified | Unverified | Unverified |
| [video_processing_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/test_video_processing_common.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>kernels (1)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [kernels](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/kernels/test_kernels.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>loading-and-serialization (2)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [gguf](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/gguf.md) | Unverified | Unverified | Unverified | Unverified |
| [model_sharing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/model_sharing.md) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>model-families (474)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [FunnelModel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [afmoe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [aimv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [aimv2_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [albert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [align](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [altclip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [apertus](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [arcee](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [aria](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [aria_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [audio-spectrogram-transformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [audioflamingo3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [audioflamingo3_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [autoformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [aya_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [bamba](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [bark](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [bart](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [beit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [bert-generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [big_bird](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [bigbird_pegasus](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [biogpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [bit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [bitnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [blenderbot](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [blenderbot-small](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [blip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [blip-2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [blip_2_qformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [bloom](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [blt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [bridgetower](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [bros](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [camembert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [canine](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [chameleon](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [chinese_clip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [chinese_clip_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [clap](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [clip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [clip_text_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [clip_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [clipseg](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [clvp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [codegen](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [cohere](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [cohere2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [cohere2_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [cohere2_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [cohere_asr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [conditional_detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [convbert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [convnext](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [convnextv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [cpmant](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [csm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [ctrl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [cvt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [cwm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [d_fine](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dab-detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dac](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [data2vec-audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [data2vec-text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [data2vec-vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dbrx](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [deberta](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [deberta-v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [decision_transformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [deepseek_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [deepseek_v3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [deepseek_v4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [deepseek_vl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [deepseek_vl_hybrid](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [deformable_detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [deimv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [deit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [depth_pro](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dia](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [diffllama](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dinat](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dinov2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dinov2_with_registers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dinov3_convnext](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dinov3_vit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [distilbert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [doge](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [donut-swin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dots1](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dpr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [dpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [edgetam](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [edgetam_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [edgetam_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [efficientloftr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [efficientnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [electra](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [emu3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [encodec](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [ernie](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [ernie4_5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [ernie4_5_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [ernie4_5_vl_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [esm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [eurobert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [evolla](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [exaone4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [exaone4_5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [exaone4_5_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [exaone_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [falcon](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [falcon_h1](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [falcon_mamba](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [fast_vlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [fastspeech2_conformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [fastspeech2_conformer_with_hifigan](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [flaubert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [flava](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [flex_olmo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [florence2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [fnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [focalnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [fsmt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [funnel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [fuyu](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma3_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma3n](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma3n_audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma3n_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma3n_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma4_audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma4_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gemma4_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [git](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm46v](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm4_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm4_moe_lite](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm4v](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm4v_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm4v_moe_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm4v_moe_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm4v_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm4v_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm_image](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm_image_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm_image_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm_image_vqmodel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm_moe_dsa](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm_ocr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm_ocr_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glm_ocr_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glmasr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glmasr_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [glpn](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [got_ocr2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gpt-sw3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gpt2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gpt_bigcode](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gpt_neo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gpt_neox](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gpt_neox_japanese](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gpt_oss](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [gptj](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [granite](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [granite4_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [granite_speech](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [granitemoe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [granitemoehybrid](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [granitemoeshared](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [grounding-dino](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [groupvit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [helium](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [hgnet_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [hiera](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [higgs_audio_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [higgs_audio_v2_tokenizer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [hrm_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [hubert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [hunyuan_v1_dense](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [hunyuan_v1_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [hy_v3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [hyperclovax](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [ibert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [idefics](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [idefics2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [idefics3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [idefics3_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [ijepa](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [imagegpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [informer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [instructblip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [instructblipvideo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [internvl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [internvl_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [jais2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [jamba](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [janus](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [jetmoe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [jina_embeddings_v3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [kosmos-2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [kosmos-2.5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [kyutai_speech_to_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [laguna](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [lasr_ctc](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [lasr_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [layoutlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [layoutlmv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [layoutlmv3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [led](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [levit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [lfm2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [lfm2_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [lfm2_vl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [lightglue](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [lighton_ocr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [lilt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [llama](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [llama4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [llama4_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [llava](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [llava_next](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [llava_next_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [llava_onevision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [longcat_flash](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [longformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [longt5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [luke](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [lw_detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [lxmert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [m2m_100](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mamba](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mamba2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [marian](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [markuplm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mask2former](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [maskformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [maskformer-swin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mbart](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [megatron-bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [metaclip_2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mgp-str](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mimi](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [minicpmv4_6](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [minimax](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [minimax_m2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [ministral](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [ministral3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mistral](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mistral3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mistral4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mixtral](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mlcd](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mlcd_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mllama](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mm-grounding-dino](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mobilebert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mobilenet_v1](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mobilenet_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mobilevit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mobilevitv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [modernbert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [modernbert-decoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [modernvbert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [moonshine](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [moonshine_streaming](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [moshi](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mpnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mra](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mt5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [musicflamingo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [musicgen](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [musicgen_melody](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [mvp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [nanochat](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [nemotron](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [nemotron_h](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [nllb-moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [nomic_bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [nystromformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [olmo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [olmo2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [olmo3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [olmo_hybrid](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [olmoe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [omdet-turbo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [oneformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [openai-gpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [openai_privacy_filter](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [opt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [ovis2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [owlv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [owlvit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [paligemma](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [parakeet_ctc](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [parakeet_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [parakeet_tdt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [patchtsmixer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [patchtst](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pe_audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pe_audio_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pe_audio_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pe_audio_video_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pe_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pe_video_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pegasus](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pegasus_x](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [perceiver](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [perception_lm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [persimmon](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [phi](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [phi3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [phi4_multimodal](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [phimoe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pi0](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pixio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pixtral](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [plbart](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [poolformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pp_doclayout_v3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pp_ocrv5_mobile_rec](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pp_ocrv5_server_rec](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [prophetnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pvt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [pvt_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qianfan_ocr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qianfan_ocr_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen2_5_vl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen2_5_vl_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen2_audio_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen2_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen2_vl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen2_vl_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen3_5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen3_5_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen3_5_moe_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen3_5_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen3_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen3_next](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen3_vl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen3_vl_moe](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen3_vl_moe_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [qwen3_vl_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [recurrent_gemma](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [reformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [regnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [rembert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [resnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [rf_detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [roberta](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [roberta-prelayernorm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [roc_bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [roformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [rt_detr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [rt_detr_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [rwkv](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam2_hiera_det_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam2_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam2_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam3_lite_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam3_lite_text_text_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam3_tracker](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam3_tracker_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam3_video](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam3_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam3_vit_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam_hq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam_hq_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sam_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [seamless_m4t](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [seamless_m4t_v2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [seed_oss](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [segformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [seggpt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sew](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [sew-d](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [siglip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [siglip2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [siglip2_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [siglip_vision_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [smollm3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [smolvlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [smolvlm_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [solar_open](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [speech_to_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [speecht5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [splinter](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [squeezebert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [stablelm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [starcoder2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [swiftformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [swin](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [swin2sr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [swinv2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [switch_transformers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [t5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [t5gemma](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [t5gemma2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [t5gemma2_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [table-transformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [tapas](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [textnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [time_series_transformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [timesfm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [timesfm2_5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [timesformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [timm_backbone](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [timm_wrapper](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [tvp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [udop](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [umt5](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [unispeech](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [unispeech-sat](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [univnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [uvdoc](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vaultgemma](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vibevoice_acoustic_tokenizer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vibevoice_acoustic_tokenizer_decoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vibevoice_acoustic_tokenizer_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vibevoice_asr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [video_llama_3](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [video_llama_3_vision](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [video_llava](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [videomae](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vilt](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vipllava](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vision-text-dual-encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [visual_bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vit_mae](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vit_msn](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vitdet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vits](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vivit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [vjepa2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [voxtral](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [voxtral_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [voxtral_realtime](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [voxtral_realtime_encoder](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [voxtral_realtime_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [wav2vec2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [wav2vec2-bert](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [wav2vec2-conformer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [wavlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [whisper](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [xclip](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [xcodec](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [xglm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [xlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [xlm-roberta](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [xlm-roberta-xl](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [xlnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [xlstm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [xmod](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [yolos](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [yoso](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [youtu](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [zamba](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [zamba2](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/models/auto/modeling_auto.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>optimization (2)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [greedy_lr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/optimization/test_greedy_lr.py) | Unverified | Unverified | Unverified | Unverified |
| [optimization](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/optimization/test_optimization.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>peft_integration (1)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [peft_integration](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/peft_integration/test_peft_integration.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>pipeline-tasks (47)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [HuggingFaceTB/SmolLM3-3B](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [Intel/dpt-large](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [MCG-NJU/videomae-base-finetuned-kinetics](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [Qwen/Qwen3-VL-2B-Instruct](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [any-to-any](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [audio-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [automatic-speech-recognition](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [dbmdz/bert-large-cased-finetuned-conll03-english](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [depth-estimation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [distilbert/distilbert-base-cased](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [distilbert/distilbert-base-uncased-finetuned-sst-2-english](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [distilbert/distilroberta-base](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [document-question-answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [facebook/bart-large-mnli](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [facebook/detr-resnet-50](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [facebook/detr-resnet-50-panoptic](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [facebook/sam-vit-huge](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [facebook/wav2vec2-base-960h](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [feature-extraction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [fill-mask](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [google/gemma-3n-E4B-it](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [google/owlvit-base-patch32](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [google/tapas-base-finetuned-wtq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [google/vit-base-patch16-224](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [image-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [image-feature-extraction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [image-segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [image-text-to-text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [impira/layoutlm-document-qa](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [keypoint-matching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [laion/clap-htsat-fused](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [magic-leap-community/superglue_outdoor](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [mask-generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [object-detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [openai/clip-vit-base-patch32](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [suno/bark-small](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [superb/wav2vec2-base-superb-ks](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [table-question-answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [text-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [text-generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [text-to-audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [token-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [video-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [zero-shot-audio-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [zero-shot-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [zero-shot-image-classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |
| [zero-shot-object-detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/src/transformers/pipelines/__init__.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>pipelines (26)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [pipelines_any_to_any](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_any_to_any.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_audio_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_audio_classification.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_automatic_speech_recognition](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_automatic_speech_recognition.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_common](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_common.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_depth_estimation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_depth_estimation.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_document_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_document_question_answering.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_feature_extraction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_feature_extraction.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_fill_mask](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_fill_mask.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_image_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_image_classification.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_image_feature_extraction](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_image_feature_extraction.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_image_segmentation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_image_segmentation.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_image_text_to_text](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_image_text_to_text.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_keypoint_matching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_keypoint_matching.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_mask_generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_mask_generation.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_object_detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_object_detection.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_question_answering.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_table_question_answering](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_table_question_answering.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_text_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_text_classification.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_text_generation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_text_generation.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_text_to_audio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_text_to_audio.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_token_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_token_classification.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_video_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_video_classification.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_zero_shot](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_zero_shot.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_zero_shot_audio_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_zero_shot_audio_classification.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_zero_shot_image_classification](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_zero_shot_image_classification.py) | Unverified | Unverified | Unverified | Unverified |
| [pipelines_zero_shot_object_detection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/pipelines/test_pipelines_zero_shot_object_detection.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>preprocessing (8)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [add_audio_processing_components](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/add_audio_processing_components.md) | Unverified | Unverified | Unverified | Unverified |
| [add_vision_processing_components](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/add_vision_processing_components.md) | Unverified | Unverified | Unverified | Unverified |
| [custom_tokenizers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/custom_tokenizers.md) | Unverified | Unverified | Unverified | Unverified |
| [fast_tokenizers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/fast_tokenizers.md) | Unverified | Unverified | Unverified | Unverified |
| [image_processors](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/image_processors.md) | Unverified | Unverified | Unverified | Unverified |
| [processors](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/processors.md) | Unverified | Unverified | Unverified | Unverified |
| [tokenizer_summary](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/tokenizer_summary.md) | Unverified | Unverified | Unverified | Unverified |
| [video_processors](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/video_processors.md) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>quantization (25)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [4bit](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/bnb/test_4bit.py) | Unverified | Unverified | Unverified | Unverified |
| [aqlm](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/aqlm_integration/test_aqlm.py) | Unverified | Unverified | Unverified | Unverified |
| [auto_round](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/autoround/test_auto_round.py) | Unverified | Unverified | Unverified | Unverified |
| [awq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/autoawq/test_awq.py) | Unverified | Unverified | Unverified | Unverified |
| [bitnet](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/bitnet_integration/test_bitnet.py) | Unverified | Unverified | Unverified | Unverified |
| [compressed_models](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/compressed_tensors_integration/test_compressed_models.py) | Unverified | Unverified | Unverified | Unverified |
| [compressed_tensors](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/compressed_tensors_integration/test_compressed_tensors.py) | Unverified | Unverified | Unverified | Unverified |
| [eetq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/eetq_integration/test_eetq.py) | Unverified | Unverified | Unverified | Unverified |
| [fbgemm_fp8](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/fbgemm_fp8/test_fbgemm_fp8.py) | Unverified | Unverified | Unverified | Unverified |
| [fouroversix](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/fouroversix_integration/test_fouroversix.py) | Unverified | Unverified | Unverified | Unverified |
| [fp8](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/finegrained_fp8/test_fp8.py) | Unverified | Unverified | Unverified | Unverified |
| [fp_quant](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/fp_quant_integration/test_fp_quant.py) | Unverified | Unverified | Unverified | Unverified |
| [ggml](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/ggml/test_ggml.py) | Unverified | Unverified | Unverified | Unverified |
| [gptq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/gptq/test_gptq.py) | Unverified | Unverified | Unverified | Unverified |
| [higgs](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/higgs/test_higgs.py) | Unverified | Unverified | Unverified | Unverified |
| [hqq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/hqq/test_hqq.py) | Unverified | Unverified | Unverified | Unverified |
| [metal](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/metal/test_metal.py) | Unverified | Unverified | Unverified | Unverified |
| [mixed_int8](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/bnb/test_mixed_int8.py) | Unverified | Unverified | Unverified | Unverified |
| [mxfp4](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/mxfp4/test_mxfp4.py) | Unverified | Unverified | Unverified | Unverified |
| [quanto](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/quanto_integration/test_quanto.py) | Unverified | Unverified | Unverified | Unverified |
| [quark](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/quark_integration/test_quark.py) | Unverified | Unverified | Unverified | Unverified |
| [sinq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/sinq/test_sinq.py) | Unverified | Unverified | Unverified | Unverified |
| [spqr](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/spqr_integration/test_spqr.py) | Unverified | Unverified | Unverified | Unverified |
| [torchao](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/torchao_integration/test_torchao.py) | Unverified | Unverified | Unverified | Unverified |
| [vptq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/quantization/vptq_integration/test_vptq.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>repo_utils (9)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [check_auto](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_check_auto.py) | Unverified | Unverified | Unverified | Unverified |
| [check_copies](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_check_copies.py) | Unverified | Unverified | Unverified | Unverified |
| [check_docstrings](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_check_docstrings.py) | Unverified | Unverified | Unverified | Unverified |
| [check_modular_conversion](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_check_modular_conversion.py) | Unverified | Unverified | Unverified | Unverified |
| [check_repo](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_check_repo.py) | Unverified | Unverified | Unverified | Unverified |
| [checkers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_checkers.py) | Unverified | Unverified | Unverified | Unverified |
| [conversion_order](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/modular/test_conversion_order.py) | Unverified | Unverified | Unverified | Unverified |
| [get_test_info](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_get_test_info.py) | Unverified | Unverified | Unverified | Unverified |
| [tests_fetcher](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/repo_utils/test_tests_fetcher.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>sagemaker (3)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [multi_node_data_parallel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/sagemaker/test_multi_node_data_parallel.py) | Unverified | Unverified | Unverified | Unverified |
| [multi_node_model_parallel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/sagemaker/test_multi_node_model_parallel.py) | Unverified | Unverified | Unverified | Unverified |
| [single_node_gpu](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/sagemaker/test_single_node_gpu.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>tensor_parallel (1)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [tensor_parallel](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/tensor_parallel/test_tensor_parallel.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>tokenization (2)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [tokenization_fast](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/tokenization/test_tokenization_fast.py) | Unverified | Unverified | Unverified | Unverified |
| [tokenization_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/tokenization/test_tokenization_utils.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>trainer (15)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [data_collator](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_data_collator.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_accelerator](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_accelerator.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_callback](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_callback.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_checkpointing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_checkpointing.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_data](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_data.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_distributed](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/distributed/test_trainer_distributed.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_distributed_ddp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/distributed/test_trainer_distributed_ddp.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_distributed_deepspeed](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/distributed/test_trainer_distributed_deepspeed.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_distributed_fsdp](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/distributed/test_trainer_distributed_fsdp.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_evaluation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_evaluation.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_hyperparameter](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_hyperparameter.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_optimizers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_optimizers.py) | Unverified | Unverified | Unverified | Unverified |
| [trainer_seq2seq](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_trainer_seq2seq.py) | Unverified | Unverified | Unverified | Unverified |
| [training_args](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/trainer/test_training_args.py) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>training (14)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [hpo_train](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/hpo_train.md) | Unverified | Unverified | Unverified | Unverified |
| [mixed_precision_training](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/mixed_precision_training.md) | Unverified | Unverified | Unverified | Unverified |
| [optimization_overview](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/optimization_overview.md) | Unverified | Unverified | Unverified | Unverified |
| [optimizers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/optimizers.md) | Unverified | Unverified | Unverified | Unverified |
| [peft](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/peft.md) | Unverified | Unverified | Unverified | Unverified |
| [perf_train_cpu](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_train_cpu.md) | Unverified | Unverified | Unverified | Unverified |
| [perf_train_gaudi](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_train_gaudi.md) | Unverified | Unverified | Unverified | Unverified |
| [perf_train_gpu_many](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_train_gpu_many.md) | Unverified | Unverified | Unverified | Unverified |
| [perf_train_special](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_train_special.md) | Unverified | Unverified | Unverified | Unverified |
| [trainer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/trainer.md) | Unverified | Unverified | Unverified | Unverified |
| [trainer_callbacks](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/trainer_callbacks.md) | Unverified | Unverified | Unverified | Unverified |
| [trainer_customize](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/trainer_customize.md) | Unverified | Unverified | Unverified | Unverified |
| [trainer_recipes](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/trainer_recipes.md) | Unverified | Unverified | Unverified | Unverified |
| [training](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/training.md) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>usage-and-extension (50)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [accelerator_selection](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/accelerator_selection.md) | Unverified | Unverified | Unverified | Unverified |
| [add_new_model](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/add_new_model.md) | Unverified | Unverified | Unverified | Unverified |
| [add_new_pipeline](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/add_new_pipeline.md) | Unverified | Unverified | Unverified | Unverified |
| [assisted_decoding](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/assisted_decoding.md) | Unverified | Unverified | Unverified | Unverified |
| [attention_interface](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/attention_interface.md) | Unverified | Unverified | Unverified | Unverified |
| [auto_docstring](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/auto_docstring.md) | Unverified | Unverified | Unverified | Unverified |
| [backbones](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/backbones.md) | Unverified | Unverified | Unverified | Unverified |
| [cache_explanation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/cache_explanation.md) | Unverified | Unverified | Unverified | Unverified |
| [community](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/community.md) | Unverified | Unverified | Unverified | Unverified |
| [continuous_batching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/continuous_batching.md) | Unverified | Unverified | Unverified | Unverified |
| [continuous_batching_architecture](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/continuous_batching_architecture.md) | Unverified | Unverified | Unverified | Unverified |
| [conversations](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/conversations.md) | Unverified | Unverified | Unverified | Unverified |
| [custom_models](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/custom_models.md) | Unverified | Unverified | Unverified | Unverified |
| [data_collators](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/data_collators.md) | Unverified | Unverified | Unverified | Unverified |
| [debugging](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/debugging.md) | Unverified | Unverified | Unverified | Unverified |
| [experts_interface](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/experts_interface.md) | Unverified | Unverified | Unverified | Unverified |
| [feature_extractors](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/feature_extractors.md) | Unverified | Unverified | Unverified | Unverified |
| [fusion_mapping](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/fusion_mapping.md) | Unverified | Unverified | Unverified | Unverified |
| [glossary](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/glossary.md) | Unverified | Unverified | Unverified | Unverified |
| [grad_accumulation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/grad_accumulation.md) | Unverified | Unverified | Unverified | Unverified |
| [grad_checkpointing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/grad_checkpointing.md) | Unverified | Unverified | Unverified | Unverified |
| [how_to_hack_models](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/how_to_hack_models.md) | Unverified | Unverified | Unverified | Unverified |
| [index](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/index.md) | Unverified | Unverified | Unverified | Unverified |
| [installation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/installation.md) | Unverified | Unverified | Unverified | Unverified |
| [kernels](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/kernels.md) | Unverified | Unverified | Unverified | Unverified |
| [kv_cache](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/kv_cache.md) | Unverified | Unverified | Unverified | Unverified |
| [model_memory_anatomy](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/model_memory_anatomy.md) | Unverified | Unverified | Unverified | Unverified |
| [model_output_tracing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/model_output_tracing.md) | Unverified | Unverified | Unverified | Unverified |
| [modeling_rules](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/modeling_rules.md) | Unverified | Unverified | Unverified | Unverified |
| [models](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/models.md) | Unverified | Unverified | Unverified | Unverified |
| [models_timeline](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/models_timeline.md) | Unverified | Unverified | Unverified | Unverified |
| [modular_transformers](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/modular_transformers.md) | Unverified | Unverified | Unverified | Unverified |
| [monkey_patching](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/monkey_patching.md) | Unverified | Unverified | Unverified | Unverified |
| [paged_attention](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/paged_attention.md) | Unverified | Unverified | Unverified | Unverified |
| [perf_hardware](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_hardware.md) | Unverified | Unverified | Unverified | Unverified |
| [perf_infer_gpu_multi](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_infer_gpu_multi.md) | Unverified | Unverified | Unverified | Unverified |
| [perf_torch_compile](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perf_torch_compile.md) | Unverified | Unverified | Unverified | Unverified |
| [perplexity](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/perplexity.md) | Unverified | Unverified | Unverified | Unverified |
| [philosophy](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/philosophy.md) | Unverified | Unverified | Unverified | Unverified |
| [pipeline_gradio](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/pipeline_gradio.md) | Unverified | Unverified | Unverified | Unverified |
| [pipeline_tutorial](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/pipeline_tutorial.md) | Unverified | Unverified | Unverified | Unverified |
| [pipeline_webserver](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/pipeline_webserver.md) | Unverified | Unverified | Unverified | Unverified |
| [pr_checks](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/pr_checks.md) | Unverified | Unverified | Unverified | Unverified |
| [quicktour](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/quicktour.md) | Unverified | Unverified | Unverified | Unverified |
| [run_scripts](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/run_scripts.md) | Unverified | Unverified | Unverified | Unverified |
| [serialization](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/serialization.md) | Unverified | Unverified | Unverified | Unverified |
| [testing](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/testing.md) | Unverified | Unverified | Unverified | Unverified |
| [torch_compile](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/torch_compile.md) | Unverified | Unverified | Unverified | Unverified |
| [troubleshooting](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/troubleshooting.md) | Unverified | Unverified | Unverified | Unverified |
| [weightconverter](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/docs/source/en/weightconverter.md) | Unverified | Unverified | Unverified | Unverified |

</details>


<details>
<summary>utils (38)</summary>

| Capability / fixed official source | CPU | CUDA | ROCm | Ascend |
|---|---|---|---|---|
| [activations](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_activations.py) | Unverified | Unverified | Unverified | Unverified |
| [add_new_model_like](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_add_new_model_like.py) | Unverified | Unverified | Unverified | Unverified |
| [attention_visualizer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_attention_visualizer.py) | Unverified | Unverified | Unverified | Unverified |
| [audio_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_audio_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [auto_docstring](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_auto_docstring.py) | Unverified | Unverified | Unverified | Unverified |
| [backbone_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_backbone_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [cache_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_cache_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [chat_parsing_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_chat_parsing_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [chat_template_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_chat_template_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [configuration_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_configuration_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [convert_slow_tokenizer](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_convert_slow_tokenizer.py) | Unverified | Unverified | Unverified | Unverified |
| [core_model_loading](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_core_model_loading.py) | Unverified | Unverified | Unverified | Unverified |
| [deprecation](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_deprecation.py) | Unverified | Unverified | Unverified | Unverified |
| [doc_samples](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_doc_samples.py) | Unverified | Unverified | Unverified | Unverified |
| [dynamic_module_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_dynamic_module_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [expectations](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_expectations.py) | Unverified | Unverified | Unverified | Unverified |
| [feature_extraction_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_feature_extraction_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [file_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_file_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [fusion_mapping](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_fusion_mapping.py) | Unverified | Unverified | Unverified | Unverified |
| [generic](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_generic.py) | Unverified | Unverified | Unverified | Unverified |
| [hf_argparser](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_hf_argparser.py) | Unverified | Unverified | Unverified | Unverified |
| [hub_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_hub_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [image_processing_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_image_processing_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [image_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_image_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [import_structure](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_import_structure.py) | Unverified | Unverified | Unverified | Unverified |
| [import_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_import_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [logging](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_logging.py) | Unverified | Unverified | Unverified | Unverified |
| [masking_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_masking_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [model_debugging_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_model_debugging_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [model_output](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_model_output.py) | Unverified | Unverified | Unverified | Unverified |
| [modeling_rope_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_modeling_rope_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [modeling_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_modeling_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [network_logging](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_network_logging.py) | Unverified | Unverified | Unverified | Unverified |
| [offline](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_offline.py) | Unverified | Unverified | Unverified | Unverified |
| [skip_decorators](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_skip_decorators.py) | Unverified | Unverified | Unverified | Unverified |
| [tokenization_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_tokenization_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [versions_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_versions_utils.py) | Unverified | Unverified | Unverified | Unverified |
| [video_utils](https://github.com/huggingface/transformers/blob/0a2757da521a7a49b8143d9e0c938f08747d682e/tests/utils/test_video_utils.py) | Unverified | Unverified | Unverified | Unverified |

</details>

## Discovery and maintenance

Pinned upstream discovery: documentation=1261, static_registry=1589, test_module=954

The [catalog](../upstream/catalog.json) contains overlapping source declarations, documents and test modules, not executed pytest nodes or a support percentage.

CPU/CUDA execution tools exist; ROCm/Ascend runners are not implemented and remain unverified. Tool availability alone is not device acceptance.

Maintain scope/evidence under [support](../support/README.en.md), then regenerate this page. Performance claims need separate acceptance.
