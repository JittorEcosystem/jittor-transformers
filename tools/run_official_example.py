"""Run one unmodified official upstream example script in the locked runtime."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import sys
import time

from upstream_inventory import check, ROOT
from _runtime import outside_output, runtime_context


def _native_torch_modules():
    mods = []
    for name, mod in sys.modules.items():
        if name == "torch" or name.startswith("torch."):
            path = str(getattr(mod, "__file__", "") or "")
            if path.endswith(".so") and "jittor" not in path.lower():
                mods.append(name)
    return sorted(mods)


def _canonical_digest(mapping):
    return hashlib.sha256(
        json.dumps(mapping, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def _redact_args(items, replacements):
    out = []
    for item in items:
        val = item
        for old, new in replacements:
            if old and old in val:
                val = val.replace(old, new)
        out.append(val)
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", required=True, help="official:example:... case id")
    parser.add_argument("--script", required=True, help="upstream relative script path, e.g. examples/pytorch/text-generation/run_generation.py")
    parser.add_argument("--backend", choices=["jittor"], default="jittor")
    parser.add_argument("--device", choices=["cpu", "cuda", "ascend"], default="cuda")
    parser.add_argument("--evidence", required=True, help="output JSON path outside checkout")
    parser.add_argument("--notes", default="", help="concise summary of representative model/input configuration")
    parser.add_argument("--redact", action="append", default=[], help="OLD=PLACEHOLDER replacement for recorded command")
    parser.add_argument("script_args", nargs=argparse.REMAINDER, help="arguments after -- passed verbatim to the official script")
    args = parser.parse_args(argv)

    script_args = list(args.script_args)
    if script_args and script_args[0] == "--":
        script_args = script_args[1:]
    replacements = [item.split("=", 1) for item in args.redact if "=" in item]

    output = outside_output(args.evidence)
    lock, _ = check()
    script_rel = args.script.lstrip("./")
    if script_rel not in lock["files"]:
        raise ValueError("script is not in upstream/lock.json: " + script_rel)
    script_path = ROOT / "upstream" / lock["snapshot"] / script_rel
    if not script_path.is_file():
        raise FileNotFoundError(script_path)
    actual_sha = hashlib.sha256(script_path.read_bytes()).hexdigest()
    if actual_sha != lock["files"][script_rel]:
        raise ValueError("official script bytes differ from upstream/lock.json")

    os.environ["JITTOR_TORCH_SHIM"] = "1"
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    sys.dont_write_bytecode = True

    command = ["python", script_rel, *_redact_args(script_args, replacements)]
    record = dict(
        schema_version=1,
        kind="workflow",
        case=args.case,
        script=script_rel,
        script_sha256=actual_sha,
        command=command,
        requested_backend=args.backend,
        requested_device=args.device,
        upstream_commit=lock["commit"],
        notes=args.notes or None,
    )
    t0 = time.perf_counter()
    exit_code = 0
    error = None
    try:
        with runtime_context(args.backend, args.device) as (torch, _, identity):
            import jittor as jt
            native_mods = _native_torch_modules()
            owned = issubclass(torch.Tensor, jt.Var) and not native_mods
            if not owned:
                raise RuntimeError("torch namespace is not owned by Jittor: " + str(native_mods))
            record.update(identity)
            if "upstream_runtime_files_sha256" in record:
                record["upstream_payload_sha256"] = _canonical_digest(record.pop("upstream_runtime_files_sha256"))
            record["torch_namespace_owned"] = True
            record["native_torch_modules"] = native_mods
            saved_argv = list(sys.argv)
            script_dir = str(script_path.parent)
            added_path = False
            if script_dir not in sys.path:
                sys.path.insert(0, script_dir)
                added_path = True
            try:
                sys.argv = [str(script_path), *script_args]
                runpy.run_path(str(script_path), run_name="__main__")
            except SystemExit as exc:
                code = exc.code
                if code not in (None, 0):
                    exit_code = int(code) if isinstance(code, int) else 1
                    error = f"SystemExit({code!r})"
            finally:
                sys.argv = saved_argv
                if added_path and script_dir in sys.path:
                    sys.path.remove(script_dir)
        record.update(identity)
        if "upstream_runtime_files_sha256" in record:
            record["upstream_payload_sha256"] = _canonical_digest(record.pop("upstream_runtime_files_sha256"))
        record["exit_code"] = exit_code
        record["error"] = error
        record["duration_sec"] = round(time.perf_counter() - t0, 3)
        return exit_code
    except Exception as exc:
        record["exit_code"] = 1
        record["error"] = type(exc).__name__ + ": " + str(exc)
        record["duration_sec"] = round(time.perf_counter() - t0, 3)
        raise
    finally:
        with output.open("x") as handle:
            handle.write(json.dumps(record, indent=2) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())
