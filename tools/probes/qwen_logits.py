"""Dump complete CPU Qwen3 logits in separate installed Torch/Jittor environments."""
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True, type=Path)
    parser.add_argument("--backend", required=True, choices=("torch", "jittor"))
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    output = args.output.expanduser().resolve()
    root = Path(__file__).resolve().parents[2]
    if output == root or root in output.parents or output.exists():
        parser.error("output must be a new file outside this checkout")
    import os
    if args.backend == "jittor":
        os.environ["JITTOR_TORCH_SHIM"] = "1"
    import torch
    import transformers
    if transformers.__version__ != "4.56.2":
        raise RuntimeError("This legacy replay probe requires Transformers 4.56.2")
    candidate = hasattr(torch, "_torch_compat_install_context")
    if candidate != (args.backend == "jittor"):
        raise RuntimeError("runtime identity does not match --backend")
    from contextlib import ExitStack
    with ExitStack() as stack:
        before = None
        if candidate:
            import jittor as jt
            stack.enter_context(jt.runtime.scope(use_cuda=0, backend_fallback="error"))
            before = jt.core.backend_fallback_count()
        tokenizer = transformers.AutoTokenizer.from_pretrained(args.model, local_files_only=True)
        model = transformers.AutoModelForCausalLM.from_pretrained(
            args.model, torch_dtype=torch.float32, local_files_only=True).to("cpu").eval()
        ids = tokenizer("The capital of France is", return_tensors="pt")["input_ids"].to("cpu")
        with torch.no_grad():
            logits = model(input_ids=ids).logits[0, -1]
        if logits.device.type != "cpu":
            raise RuntimeError("CPU probe produced non-CPU logits")
        values = logits.detach().float().cpu().numpy()
        import numpy as np
        if not np.isfinite(values).all():
            raise RuntimeError("nonfinite logits")
        if candidate and jt.core.backend_fallback_count() != before:
            raise RuntimeError("backend fallback occurred")
        result = dict(backend=args.backend, device="cpu", model=str(args.model.resolve()),
                      transformers=transformers.__version__, torch=str(torch.__version__),
                      prompt="The capital of France is", logits=values.tolist(),
                      argmax=int(values.argmax()), fallback_count=0 if candidate else None)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(result, indent=2) + "\n")

if __name__ == "__main__":
    main()
