"""Declared cross-framework L2 cases: one tiny representative per task.

Each case is built twice from the *same* transformers release: once in the
native-Torch oracle and once under the Jittor torch frontend.  The oracle
stores every parameter and buffer plus the generated inputs; the candidate
loads those exact bytes before running, so a comparison isolates operator
semantics rather than initialization RNG.

Configurations follow the tiny testers shipped with the pinned upstream
tests/models/*/test_modeling_*.py where one exists, with dropout disabled so
the forward pass is deterministic.  ``examples/quantization`` loads a tiny
local checkpoint through the official example's custom-quantizer path;
``continuous_batching.py`` and ``xla_spawn.py`` have no standalone numeric
payload and are recorded as workflow-level (see ``NON_NUMERIC``).
"""

# kind: "model" (default), "structural" (ModelOutput contracts), "scheduler"
# (GreedyLR trajectory), "non_numeric" (workflow-level claim only).

CASES = {}


def _case(task, case_id, **fields):
    fields.update(task=task, case_id=case_id)
    fields.setdefault("kind", "model")
    fields.setdefault("backward", True)
    fields.setdefault("dtype", "float32")
    CASES[task] = fields


def _bert(tf, **overrides):
    config = dict(
        vocab_size=128,
        hidden_size=64,
        num_hidden_layers=2,
        num_attention_heads=2,
        intermediate_size=128,
        max_position_embeddings=64,
        type_vocab_size=2,
        hidden_dropout_prob=0.0,
        attention_probs_dropout_prob=0.0,
        hidden_act="gelu",
    )
    config.update(overrides)
    return tf.BertConfig(**config)


_BERT_INPUTS = {
    "input_ids": {"kind": "int64", "shape": (2, 8), "high": 128},
    "attention_mask": {"kind": "ones_int64", "shape": (2, 8)},
    "token_type_ids": {"kind": "int64", "shape": (2, 8), "high": 2},
}


def _gpt2_config(tf):
    return tf.GPT2Config(
        vocab_size=128,
        n_positions=64,
        n_embd=64,
        n_layer=2,
        n_head=2,
        n_inner=128,
        resid_pdrop=0.0,
        embd_pdrop=0.0,
        attn_pdrop=0.0,
        bos_token_id=0,
        eos_token_id=1,
    )


def _t5_config(tf):
    return tf.T5Config(
        vocab_size=128,
        d_model=64,
        d_ff=128,
        d_kv=32,
        num_layers=2,
        num_decoder_layers=2,
        num_heads=2,
        dropout_rate=0.0,
        pad_token_id=0,
        eos_token_id=1,
        decoder_start_token_id=0,
    )


def _marian_config(tf):
    return tf.MarianConfig(
        vocab_size=128,
        d_model=64,
        encoder_layers=2,
        decoder_layers=2,
        encoder_attention_heads=2,
        decoder_attention_heads=2,
        encoder_ffn_dim=128,
        decoder_ffn_dim=128,
        max_position_embeddings=64,
        pad_token_id=0,
        eos_token_id=1,
        bos_token_id=1,
        decoder_start_token_id=1,
        dropout=0.0,
        attention_dropout=0.0,
        activation_dropout=0.0,
    )


def _vit_config(tf, num_labels=3):
    return tf.ViTConfig(
        hidden_size=64,
        num_hidden_layers=2,
        num_attention_heads=2,
        intermediate_size=128,
        image_size=32,
        patch_size=8,
        num_channels=3,
        hidden_dropout_prob=0.0,
        attention_probs_dropout_prob=0.0,
        num_labels=num_labels,
    )


def _whisper_config(tf):
    return tf.WhisperConfig(
        d_model=64,
        encoder_layers=2,
        decoder_layers=2,
        encoder_attention_heads=2,
        decoder_attention_heads=2,
        encoder_ffn_dim=128,
        decoder_ffn_dim=128,
        vocab_size=128,
        num_mel_bins=16,
        max_source_positions=32,
        max_target_positions=32,
        dropout=0.0,
        attention_dropout=0.0,
        activation_dropout=0.0,
        pad_token_id=0,
        bos_token_id=1,
        eos_token_id=2,
        decoder_start_token_id=1,
    )


def _clip_config(tf):
    text = tf.CLIPTextConfig(
        vocab_size=128,
        hidden_size=64,
        intermediate_size=128,
        num_hidden_layers=2,
        num_attention_heads=2,
        max_position_embeddings=32,
        hidden_dropout_prob=0.0,
        attention_dropout=0.0,
    )
    vision = tf.CLIPVisionConfig(
        hidden_size=64,
        intermediate_size=128,
        num_hidden_layers=2,
        num_attention_heads=2,
        image_size=32,
        patch_size=8,
        num_channels=3,
        hidden_dropout_prob=0.0,
        attention_dropout=0.0,
    )
    return tf.CLIPConfig(
        text_config=text.to_dict(),
        vision_config=vision.to_dict(),
        projection_dim=32,
    )


def _segformer_config(tf):
    return tf.SegformerConfig(
        image_size=32,
        num_channels=3,
        num_encoder_blocks=4,
        depths=[1, 1, 1, 1],
        sr_ratios=[8, 4, 2, 1],
        hidden_sizes=[8, 8, 16, 16],
        downsampling_rates=[1, 4, 8, 16],
        num_attention_heads=[1, 1, 2, 2],
        hidden_act="gelu",
        hidden_dropout_prob=0.0,
        attention_probs_dropout_prob=0.0,
        initializer_range=0.02,
        num_labels=3,
        decoder_hidden_size=16,
    )


def _detr_config(tf):
    resnet = tf.ResNetConfig(
        num_channels=3,
        embeddings_size=10,
        hidden_sizes=[10, 20, 30, 40],
        depths=[1, 1, 2, 1],
        hidden_act="relu",
        num_labels=3,
        out_features=["stage2", "stage3", "stage4"],
        out_indices=[2, 3, 4],
    )
    return tf.DetrConfig(
        d_model=32,
        encoder_layers=2,
        decoder_layers=2,
        encoder_attention_heads=8,
        decoder_attention_heads=8,
        encoder_ffn_dim=4,
        decoder_ffn_dim=4,
        dropout=0.0,
        attention_dropout=0.0,
        num_queries=12,
        num_labels=91,
        use_timm_backbone=False,
        backbone_config=resnet,
        backbone=None,
        use_pretrained_backbone=False,
    )


def _mask2former_config(tf):
    config = tf.Mask2FormerConfig(
        hidden_size=64,
        num_attention_heads=4,
        num_hidden_layers=2,
        encoder_feedforward_dim=16,
        dim_feedforward=32,
        num_queries=10,
        num_labels=4,
        decoder_layers=2,
        encoder_layers=2,
        feature_size=16,
    )
    config.num_queries = 10
    config.num_labels = 4
    config.backbone_config.embed_dim = 16
    config.backbone_config.depths = [1, 1, 1, 1]
    config.backbone_config.hidden_size = 16
    config.backbone_config.num_channels = 3
    config.backbone_config.num_heads = [1, 1, 2, 2]
    config.backbone = None
    config.hidden_dim = 64
    config.mask_feature_size = 64
    config.feature_size = 64
    return config


def _ast_config(tf):
    return tf.ASTConfig(
        patch_size=2,
        max_length=24,
        num_mel_bins=16,
        hidden_size=32,
        num_hidden_layers=2,
        num_attention_heads=4,
        intermediate_size=37,
        hidden_act="gelu",
        hidden_dropout_prob=0.0,
        attention_probs_dropout_prob=0.0,
        initializer_range=0.02,
        num_labels=10,
    )


def _vit_mae_config(tf):
    return tf.ViTMAEConfig(
        image_size=32,
        patch_size=4,
        num_channels=3,
        hidden_size=32,
        num_hidden_layers=2,
        num_attention_heads=4,
        intermediate_size=37,
        hidden_act="gelu",
        hidden_dropout_prob=0.0,
        attention_probs_dropout_prob=0.0,
        initializer_range=0.02,
        mask_ratio=0.5,
        decoder_hidden_size=32,
        decoder_intermediate_size=37,
        decoder_num_attention_heads=4,
        decoder_num_hidden_layers=2,
    )


def _wav2vec2_pretraining_config(tf):
    return tf.Wav2Vec2Config(
        hidden_size=32,
        num_hidden_layers=2,
        num_attention_heads=2,
        intermediate_size=64,
        conv_dim=(32, 32, 32),
        conv_stride=(4, 4, 4),
        conv_kernel=(8, 8, 8),
        conv_bias=False,
        num_conv_pos_embeddings=16,
        num_conv_pos_embedding_groups=2,
        feat_extract_norm="group",
        feat_extract_activation="gelu",
        feat_extract_dropout=0.0,
        do_stable_layer_norm=False,
        hidden_dropout=0.0,
        activation_dropout=0.0,
        attention_dropout=0.0,
        layer_norm_eps=1e-5,
        vocab_size=32,
        num_negatives=2,
        contrastive_logits_temperature=0.1,
        codevector_dim=16,
        proj_codevector_dim=16,
        mask_time_prob=0.3,
        mask_time_length=2,
        num_adapter_layers=1,
        adapter_stride=2,
        tdnn_dim=(32, 32),
        tdnn_kernel=(5, 3),
        tdnn_dilation=(1, 2),
        xvector_output_dim=32,
    )


_case(
    "examples/pytorch/text-generation",
    "official:example:examples/pytorch/text-generation/run_generation.py",
    model_class="GPT2LMHeadModel",
    config=_gpt2_config,
    inputs={
        "input_ids": {"kind": "int64", "shape": (2, 8), "high": 128},
        "attention_mask": {"kind": "ones_int64", "shape": (2, 8)},
    },
    outputs=["logits"],
    backward_output="logits",
)

_case(
    "examples/pytorch/language-modeling",
    "official:example:examples/pytorch/language-modeling/run_mlm.py",
    model_class="BertForMaskedLM",
    config=_bert,
    inputs=dict(_BERT_INPUTS),
    outputs=["logits"],
    backward_output="logits",
)

_case(
    "examples/quantization",
    "official:example:examples/quantization/custom_quantization.py",
    model_class="GPT2LMHeadModel",
    config=_gpt2_config,
    loader="quantized_pretrained",
    backward=False,
    inputs={
        "input_ids": {"kind": "int64", "shape": (2, 8), "high": 128},
        "attention_mask": {"kind": "ones_int64", "shape": (2, 8)},
    },
    outputs=["logits"],
)

_case(
    "examples/pytorch/text-classification",
    "official:example:examples/pytorch/text-classification/run_classification.py",
    model_class="BertForSequenceClassification",
    config=lambda tf: _bert(tf, num_labels=3),
    inputs=dict(_BERT_INPUTS),
    outputs=["logits"],
    backward_output="logits",
)

_case(
    "examples/pytorch/question-answering",
    "official:example:examples/pytorch/question-answering/run_qa.py",
    model_class="BertForQuestionAnswering",
    config=_bert,
    inputs=dict(_BERT_INPUTS),
    outputs=["start_logits", "end_logits"],
    backward_output="start_logits",
)

_case(
    "examples/pytorch/token-classification",
    "official:example:examples/pytorch/token-classification/run_ner.py",
    model_class="BertForTokenClassification",
    config=lambda tf: _bert(tf, num_labels=5),
    inputs=dict(_BERT_INPUTS),
    outputs=["logits"],
    backward_output="logits",
)

_case(
    "examples/pytorch/multiple-choice",
    "official:example:examples/pytorch/multiple-choice/run_swag.py",
    model_class="BertForMultipleChoice",
    config=lambda tf: _bert(tf, num_labels=1),
    inputs={
        "input_ids": {"kind": "int64", "shape": (2, 3, 8), "high": 128},
        "attention_mask": {"kind": "ones_int64", "shape": (2, 3, 8)},
        "token_type_ids": {"kind": "int64", "shape": (2, 3, 8), "high": 2},
    },
    outputs=["logits"],
    backward_output="logits",
)

_case(
    "examples/pytorch/summarization",
    "official:example:examples/pytorch/summarization/run_summarization.py",
    model_class="T5ForConditionalGeneration",
    config=_t5_config,
    inputs={
        "input_ids": {"kind": "int64", "shape": (2, 8), "high": 128},
        "attention_mask": {"kind": "ones_int64", "shape": (2, 8)},
        "decoder_input_ids": {"kind": "int64", "shape": (2, 8), "high": 128},
    },
    outputs=["logits"],
    backward_output="logits",
)

_case(
    "examples/pytorch/translation",
    "official:example:examples/pytorch/translation/run_translation.py",
    model_class="MarianMTModel",
    config=_marian_config,
    inputs={
        "input_ids": {"kind": "int64", "shape": (2, 8), "high": 128},
        "attention_mask": {"kind": "ones_int64", "shape": (2, 8)},
        "decoder_input_ids": {"kind": "int64", "shape": (2, 8), "high": 128},
    },
    outputs=["logits"],
    backward_output="logits",
)

_case(
    "examples/pytorch/image-classification",
    "official:example:examples/pytorch/image-classification/run_image_classification.py",
    model_class="ViTForImageClassification",
    config=lambda tf: _vit_config(tf, num_labels=3),
    inputs={"pixel_values": {"kind": "float32", "shape": (2, 3, 32, 32)}},
    outputs=["logits"],
    backward_output="logits",
)

_case(
    "examples/pytorch/speech-recognition",
    "official:example:examples/pytorch/speech-recognition/run_speech_recognition_ctc.py",
    model_class="WhisperForConditionalGeneration",
    config=_whisper_config,
    inputs={
        "input_features": {"kind": "float32", "shape": (2, 16, 64)},
        "decoder_input_ids": {"kind": "int64", "shape": (2, 8), "high": 128},
    },
    outputs=["logits"],
    backward_output="logits",
)

_case(
    "examples/pytorch/contrastive-image-text",
    "official:example:examples/pytorch/contrastive-image-text/run_clip.py",
    model_class="CLIPModel",
    config=_clip_config,
    inputs={
        "input_ids": {"kind": "int64", "shape": (2, 8), "high": 128},
        "attention_mask": {"kind": "ones_int64", "shape": (2, 8)},
        "pixel_values": {"kind": "float32", "shape": (2, 3, 32, 32)},
    },
    outputs=["logits_per_image", "logits_per_text", "image_embeds", "text_embeds"],
    backward_output="logits_per_image",
)

_case(
    "examples/pytorch/object-detection",
    "official:example:examples/pytorch/object-detection/run_object_detection.py",
    model_class="DetrForObjectDetection",
    config=_detr_config,
    inputs={
        "pixel_values": {"kind": "float32", "shape": (2, 3, 200, 200)},
        "pixel_mask": {"kind": "ones_int64", "shape": (2, 200, 200)},
    },
    outputs=["logits", "pred_boxes"],
    backward_output="logits",
)

_case(
    "examples/pytorch/semantic-segmentation",
    "official:example:examples/pytorch/semantic-segmentation/run_semantic_segmentation.py",
    model_class="SegformerForSemanticSegmentation",
    config=_segformer_config,
    inputs={"pixel_values": {"kind": "float32", "shape": (2, 3, 32, 32)}},
    outputs=["logits"],
    backward_output="logits",
)

_case(
    "examples/pytorch/instance-segmentation",
    "official:example:examples/pytorch/instance-segmentation/run_instance_segmentation.py",
    model_class="Mask2FormerForUniversalSegmentation",
    config=_mask2former_config,
    inputs={
        "pixel_values": {"kind": "float32", "shape": (2, 3, 256, 256)},
        "pixel_mask": {"kind": "ones_int64", "shape": (2, 256, 256)},
    },
    outputs=["class_queries_logits", "masks_queries_logits"],
    backward_output="class_queries_logits",
)

_case(
    "examples/pytorch/audio-classification",
    "official:example:examples/pytorch/audio-classification/run_audio_classification.py",
    model_class="ASTForAudioClassification",
    config=_ast_config,
    inputs={"input_values": {"kind": "float32", "shape": (2, 24, 16)}},
    outputs=["logits"],
    backward_output="logits",
)

_case(
    "examples/pytorch/image-pretraining",
    "official:example:examples/pytorch/image-pretraining/run_mae.py",
    model_class="ViTMAEModel",
    config=_vit_mae_config,
    inputs={
        "pixel_values": {"kind": "float32", "shape": (2, 3, 32, 32)},
        "noise": {"kind": "float32", "shape": (2, 64)},
    },
    outputs=["last_hidden_state"],
    backward_output="last_hidden_state",
)

_case(
    "examples/pytorch/speech-pretraining",
    "official:example:examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py",
    model_class="Wav2Vec2ForPreTraining",
    config=_wav2vec2_pretraining_config,
    inputs={
        "input_values": {"kind": "float32", "shape": (2, 512)},
        "attention_mask": {"kind": "ones_int64", "shape": (2, 512)},
        "mask_time_indices": {"kind": "bool_masked", "shape": (2, 6), "p": 0.4},
        "sampled_negative_indices": {"kind": "bool_masked", "shape": (2, 6, 2), "p": 0.5},
    },
    outputs=["loss", "contrastive_loss", "diversity_loss", "projected_states",
             "projected_quantized_states", "codevector_perplexity"],
    backward_output="loss",
)

# Non-numeric claims: no standalone numeric payload of their own.
_case(
    "examples/pytorch/continuous_batching.py",
    "official:example:examples/pytorch/continuous_batching.py",
    kind="non_numeric",
    reason=(
        "The continuous-batching example is a generation/scheduling workflow: its "
        "observable result is a token stream produced by a paged-attention batch "
        "scheduler across requests, not a standalone tensor this repository owns. "
        "Its L1 workflow execution remains the claim; a scheduler-level comparison "
        "is outside a per-model numerical parity check."
    ),
)
_case(
    "examples/pytorch/xla_spawn.py",
    "official:example:examples/pytorch/xla_spawn.py",
    kind="non_numeric",
    reason=(
        "xla_spawn.py is a process launcher that spawns an external training script; "
        "it has no model forward or numerical output of its own. The recorded L1 "
        "workflow execution (launcher exit and child process behaviour) remains the claim."
    ),
)

_case(
    "unit-tests",
    "official:test:tests/utils/test_model_output.py",
    kind="structural",
    outputs=["structural"],
    backward=False,
)

_case(
    "examples/scheduler",
    "official:example:examples/scheduler/run_greedy.py",
    kind="scheduler",
    outputs=["lr_trajectory", "metric_trajectory", "loss_trajectory"],
    exact_outputs=["lr_trajectory", "metric_trajectory", "training_lr_trajectory"],
    backward=False,
)


def build_config(tf, case):
    return case["config"](tf)


def build_model(tf, case, config):
    return getattr(tf, case["model_class"])(config)


NON_NUMERIC = {key: value for key, value in CASES.items() if value["kind"] == "non_numeric"}
