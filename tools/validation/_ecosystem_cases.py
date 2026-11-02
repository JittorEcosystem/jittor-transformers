"""Original ten Transformers scenarios, owned by this downstream repository."""
from _ecosystem_longformer_cases import longformer_32768
from _ecosystem_transformers_cases import clip_multimodal, llama_rope_2048, mixtral_moe, with_pooler_output

def _tiny_gpt2(torch):
    from transformers import AutoConfig, AutoModelForCausalLM

    config = AutoConfig.for_model(
        "gpt2",
        n_layer=2,
        n_embd=64,
        n_head=2,
        vocab_size=128,
        n_positions=64,
        resid_pdrop=0.0,
        embd_pdrop=0.0,
        attn_pdrop=0.0,
    )
    model = AutoModelForCausalLM.from_config(config)
    inputs = {"input_ids": ("int64", (2, 8), 128)}
    return model, inputs

def _tiny_llama(torch):
    from transformers import AutoConfig, AutoModelForCausalLM

    config = AutoConfig.for_model(
        "llama",
        hidden_size=64,
        intermediate_size=128,
        num_hidden_layers=2,
        num_attention_heads=2,
        num_key_value_heads=2,
        vocab_size=128,
        max_position_embeddings=64,
        attention_dropout=0.0,
    )
    model = AutoModelForCausalLM.from_config(config)
    inputs = {"input_ids": ("int64", (2, 8), 128)}
    return model, inputs

def _tiny_bert(torch):
    from transformers import AutoConfig, AutoModel

    config = AutoConfig.for_model(
        "bert",
        hidden_size=64,
        num_hidden_layers=2,
        num_attention_heads=2,
        intermediate_size=128,
        vocab_size=128,
        max_position_embeddings=64,
        hidden_dropout_prob=0.0,
        attention_probs_dropout_prob=0.0,
    )
    model = AutoModel.from_config(config)
    inputs = {"input_ids": ("int64", (2, 8), 128)}
    return with_pooler_output(torch, model), inputs

def _tiny_vit(torch):
    from transformers import AutoConfig, AutoModel

    config = AutoConfig.for_model(
        "vit",
        hidden_size=64,
        num_hidden_layers=2,
        num_attention_heads=2,
        intermediate_size=128,
        image_size=32,
        patch_size=8,
        num_channels=3,
        hidden_dropout_prob=0.0,
        attention_probs_dropout_prob=0.0,
    )
    model = AutoModel.from_config(config)
    inputs = {"pixel_values": ("float32", (2, 3, 32, 32), None)}
    return with_pooler_output(torch, model), inputs

def _transformers_t5(torch):
    from transformers import AutoConfig, AutoModel

    config = AutoConfig.for_model(
        "t5",
        d_model=64,
        d_ff=128,
        d_kv=16,
        num_layers=2,
        num_decoder_layers=2,
        num_heads=2,
        vocab_size=128,
        dropout_rate=0.0,
    )
    model = AutoModel.from_config(config)
    inputs = {
        "input_ids": ("int64", (2, 8), 128),
        "decoder_input_ids": ("int64", (2, 8), 128),
    }
    return model, inputs

def _transformers_whisper(torch):
    from transformers import AutoConfig, AutoModel

    config = AutoConfig.for_model(
        "whisper",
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
        # Whisper's defaults point at its 51865-token vocabulary; the shrunken
        # config needs special ids that exist inside the smaller embedding.
        pad_token_id=0,
        bos_token_id=1,
        eos_token_id=2,
        decoder_start_token_id=1,
    )
    model = AutoModel.from_config(config)
    inputs = {
        "input_features": ("float32", (2, 16, 64), None),
        "decoder_input_ids": ("int64", (2, 8), 128),
    }
    return model, inputs


CASES = {'transformers_gpt2': (_tiny_gpt2, ('transformers',)), 'transformers_llama': (_tiny_llama, ('transformers',)), 'transformers_bert': (_tiny_bert, ('transformers',)), 'transformers_vit': (_tiny_vit, ('transformers',)), 'transformers_t5': (_transformers_t5, ('transformers',)), 'transformers_whisper': (_transformers_whisper, ('transformers',)), 'transformers_clip_multimodal': (clip_multimodal, ('transformers',)), 'transformers_mixtral_moe': (mixtral_moe, ('transformers',)), 'transformers_llama_rope_2048': (llama_rope_2048, ('transformers',)), 'transformers_longformer_32768': (longformer_32768, ('transformers',))}
