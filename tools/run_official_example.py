"""Run one unmodified official upstream example script in the locked runtime."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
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


def validate_multi_rank_args(nproc, launcher):
    if nproc < 1:
        raise ValueError("--nproc must be >= 1")
    if nproc == 1 and launcher != "single":
        raise ValueError("--launcher requires --nproc > 1")
    if nproc > 1 and launcher == "single":
        raise ValueError("--nproc > 1 requires --launcher torchrun or jittor")


def build_launcher_command(launcher, nproc, device, runner_path, worker_args, log_dir=None):
    validate_multi_rank_args(nproc, launcher)
    if launcher == "torchrun":
        return [
            sys.executable,
            "-m",
            "torch.distributed.run",
            "--nproc-per-node",
            str(nproc),
            "--standalone",
            str(runner_path),
            *worker_args,
        ]
    if launcher == "jittor":
        dist_backend = "nccl" if device == "cuda" else "gloo"
        cmd = [
            sys.executable,
            "-m",
            "jittor.distributed.launch",
            "--backend",
            dist_backend,
            "--nproc-per-node",
            str(nproc),
            "--standalone",
            "--keep-visible-devices",
        ]
        if log_dir is not None:
            cmd.extend(["--log-dir", str(log_dir)])
        cmd.extend([str(runner_path), *worker_args])
        return cmd
    raise ValueError("Unsupported multi-rank launcher: " + str(launcher))


def recorded_command(launcher, nproc, device, script_rel, redacted_script_args):
    if nproc == 1:
        return ["python", script_rel, *redacted_script_args]
    if launcher == "torchrun":
        return [
            "torchrun",
            "--nproc_per_node",
            str(nproc),
            "--standalone",
            script_rel,
            *redacted_script_args,
        ]
    dist_backend = "nccl" if device == "cuda" else "gloo"
    return [
        "python",
        "-m",
        "jittor.distributed.launch",
        "--backend",
        dist_backend,
        "--nproc-per-node",
        str(nproc),
        "--standalone",
        "--keep-visible-devices",
        script_rel,
        *redacted_script_args,
    ]


def aggregate_rank_records(rank_records, nproc, launcher, base_record):
    if len(rank_records) != nproc:
        raise RuntimeError(f"Expected {nproc} rank evidence files, found {len(rank_records)}")
    ordered = sorted(rank_records, key=lambda r: int(r.get("rank", -1)))
    ranks = [int(r.get("rank", -1)) for r in ordered]
    if ranks != list(range(nproc)):
        raise RuntimeError(f"Rank evidence mismatch: expected 0..{nproc - 1}, got {ranks}")
    ref = ordered[0]
    match_keys = (
        "backend",
        "device",
        "script",
        "script_sha256",
        "upstream_commit",
        "upstream_payload_sha256",
        "framework_source_commit",
        "compat_source_commit",
        "framework_payload_sha256",
        "runtime_files_sha256",
        "versions",
    )
    for rec in ordered:
        rank = rec.get("rank")
        if rec.get("exit_code") != 0:
            raise RuntimeError(f"Rank {rank} failed with exit_code={rec.get('exit_code')}: {rec.get('error')}")
        if rec.get("torch_namespace_owned") is not True or rec.get("native_torch_modules"):
            raise RuntimeError(f"Rank {rank} did not maintain Jittor torch namespace ownership")
        fb_before = rec.get("fallback_before")
        fb_after = rec.get("fallback_after")
        if fb_before is None or fb_after != fb_before:
            raise RuntimeError(f"Rank {rank} recorded backend fallback ({fb_before} -> {fb_after})")
        for key in match_keys:
            if rec.get(key) != ref.get(key):
                raise RuntimeError(f"Rank {rank} field {key!r} differs from rank 0")
    merged = dict(base_record)
    for key in (
        "hardware",
        "runtime_files_sha256",
        "backend",
        "device",
        "tensor_device",
        "versions",
        "upstream_commit",
        "upstream_payload_sha256",
        "framework_source_commit",
        "compat_source_commit",
        "framework_payload_sha256",
        "placement_scope",
    ):
        if key in ref:
            merged[key] = ref[key]
    merged["torch_namespace_owned"] = True
    merged["native_torch_modules"] = []
    merged["fallback_before"] = sum(int(r["fallback_before"]) for r in ordered)
    merged["fallback_after"] = sum(int(r["fallback_after"]) for r in ordered)
    merged["world_size"] = nproc
    merged["launcher"] = launcher
    merged["per_rank_devices"] = [r.get("tensor_device") for r in ordered]
    merged["per_rank_hardware"] = [r.get("hardware") for r in ordered]
    merged["exit_code"] = 0
    merged["error"] = None
    return merged


def _run_multi_rank_coordinator(args, script_rel, actual_sha, script_args, replacements, output, lock):
    t0 = time.perf_counter()
    command = recorded_command(
        args.launcher, args.nproc, args.device, script_rel, _redact_args(script_args, replacements)
    )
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
        world_size=args.nproc,
        launcher=args.launcher,
        notes=args.notes or None,
    )
    rank_dir = output.parent / f".{output.stem}_ranks_{os.getpid()}"
    rank_dir.mkdir(parents=True, exist_ok=False)
    worker_config = rank_dir / "worker_config.json"
    worker_config.write_text(
        json.dumps(
            dict(
                case=args.case,
                script=script_rel,
                backend=args.backend,
                device=args.device,
                nproc=args.nproc,
                launcher=args.launcher,
                notes=args.notes,
                redact=args.redact,
                script_args=script_args,
                rank_dir=str(rank_dir),
            ),
            indent=2,
        )
        + "\n"
    )
    worker_args = ["--_worker-config", str(worker_config)]
    launcher_cmd = build_launcher_command(
        args.launcher,
        args.nproc,
        args.device,
        Path(__file__).resolve(),
        worker_args,
        log_dir=rank_dir / "jtrun_logs",
    )
    env = dict(os.environ)
    env["JITTOR_TORCH_SHIM"] = "1"
    env.setdefault("HF_HUB_OFFLINE", "1")
    env.setdefault("TRANSFORMERS_OFFLINE", "1")
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        proc = subprocess.run(launcher_cmd, env=env)
        rank_files = sorted(rank_dir.glob("rank_*.json"))
        rank_records = [json.loads(p.read_text()) for p in rank_files]
        if proc.returncode != 0:
            record["exit_code"] = proc.returncode
            record["error"] = f"Multi-rank launcher exited with code {proc.returncode}"
            record["duration_sec"] = round(time.perf_counter() - t0, 3)
            return proc.returncode
        merged = aggregate_rank_records(rank_records, args.nproc, args.launcher, record)
        merged["duration_sec"] = round(time.perf_counter() - t0, 3)
        record = merged
        return 0
    except Exception as exc:
        record["exit_code"] = 1
        record["error"] = type(exc).__name__ + ": " + str(exc)
        record["duration_sec"] = round(time.perf_counter() - t0, 3)
        raise
    finally:
        shutil.rmtree(rank_dir, ignore_errors=True)
        with output.open("x") as handle:
            handle.write(json.dumps(record, indent=2) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--_worker-config", default=None, help=argparse.SUPPRESS)
    parser.add_argument("--case", default=None, help="official:example:... case id")
    parser.add_argument("--script", default=None, help="upstream relative script path, e.g. examples/pytorch/text-generation/run_generation.py")
    parser.add_argument("--backend", choices=["jittor"], default="jittor")
    parser.add_argument("--device", choices=["cpu", "cuda", "ascend"], default="cuda")
    parser.add_argument("--evidence", default=None, help="output JSON path outside checkout")
    parser.add_argument("--notes", default="", help="concise summary of representative model/input configuration")
    parser.add_argument("--redact", action="append", default=[], help="OLD=PLACEHOLDER replacement for recorded command")
    parser.add_argument("--nproc", type=int, default=1, help="number of ranks for distributed official examples")
    parser.add_argument("--launcher", choices=["single", "torchrun", "jittor"], default="single", help="multi-rank launcher when --nproc > 1")
    parser.add_argument("script_args", nargs=argparse.REMAINDER, help="arguments after -- passed verbatim to the official script")
    args = parser.parse_args(argv)

    worker_rank_dir = None
    if args._worker_config:
        cfg = json.loads(Path(args._worker_config).read_text())
        args.case = cfg["case"]
        args.script = cfg["script"]
        args.backend = cfg["backend"]
        args.device = cfg["device"]
        args.nproc = int(cfg["nproc"])
        args.launcher = cfg["launcher"]
        args.notes = cfg.get("notes", "")
        args.redact = list(cfg.get("redact", []))
        script_args = list(cfg.get("script_args", []))
        worker_rank_dir = cfg["rank_dir"]
    else:
        if not args.case or not args.script or not args.evidence:
            parser.error("--case, --script and --evidence are required")
        script_args = list(args.script_args)
        if script_args and script_args[0] == "--":
            script_args = script_args[1:]

    validate_multi_rank_args(args.nproc, args.launcher)
    replacements = [item.split("=", 1) for item in args.redact if "=" in item]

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

    if args.nproc > 1 and not worker_rank_dir:
        output = outside_output(args.evidence)
        return _run_multi_rank_coordinator(args, script_rel, actual_sha, script_args, replacements, output, lock)

    if worker_rank_dir:
        if args.launcher == "jittor":
            for src, dst in (
                ("LOCAL_RANK", "OMPI_COMM_WORLD_LOCAL_RANK"),
                ("RANK", "OMPI_COMM_WORLD_RANK"),
                ("WORLD_SIZE", "OMPI_COMM_WORLD_SIZE"),
            ):
                if src in os.environ:
                    os.environ.setdefault(dst, os.environ[src])
        rank = int(os.environ.get("RANK", os.environ.get("OMPI_COMM_WORLD_RANK", "0")))
        local_rank = int(os.environ.get("LOCAL_RANK", os.environ.get("OMPI_COMM_WORLD_LOCAL_RANK", str(rank))))
        output = outside_output(Path(worker_rank_dir) / f"rank_{rank}.json")
    else:
        rank = None
        local_rank = None
        output = outside_output(args.evidence)

    os.environ["JITTOR_TORCH_SHIM"] = "1"
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    sys.dont_write_bytecode = True

    command = recorded_command(
        args.launcher, args.nproc, args.device, script_rel, _redact_args(script_args, replacements)
    )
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
    if rank is not None:
        record["rank"] = rank
        record["local_rank"] = local_rank
        record["world_size"] = args.nproc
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
            if rank is not None and args.device == "cuda":
                rank_device = f"cuda:{local_rank}"
                rank_probe = torch.ones(4, device=rank_device)
                if rank_probe.device.type != "cuda" or (rank_probe + rank_probe).sum().item() != 8:
                    raise RuntimeError(f"rank {rank} CUDA probe failed on {rank_device}")
                identity["tensor_device"] = str(rank_probe.device)
                identity["hardware"] = torch.cuda.get_device_name(local_rank)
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
