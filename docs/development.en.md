# Development and maintenance

[中文](development.md) · [English](development.en.md)

Runtime/private library policies belong here; generic math and Torch semantics belong in Jittor/compat. Keep version/source guards and ownership rollback. Use the official API.

```bash
python tools/upstream_inventory.py
python tools/support_matrix.py
python tools/run_host_tests.py
python -m build --outdir "$ARTIFACT_DIR"
python tools/check_package.py "$ARTIFACT_DIR"
```

The host runner uses installed `jittor-compat`, or an explicit `JITTOR_COMPAT_SOURCE`, without native initialization. New tools have negative tests for snapshot corruption, wrong runtime/device, fallback, missing test execution and invalid evidence. CI checks these tools and built wheel/sdist boundaries.

Upgrade upstream by importing original files from an exact commit, preserving license headers and fixtures, rebuilding the SHA-256 lock and discovery catalog, then invalidating affected support records. `python tools/upstream_inventory.py --update` only rebuilds the catalog after byte verification. Reports and benchmark artifacts stay outside this checkout.

`upstream/runtime-wheel.json` pins the official wheel URL, SHA-256 and complete package inventory. Refresh it alongside the upstream source when upgrading, then rerun affected acceptance records.

`support/framework-runtime.json` pins the source-verified installed file inventories of Jittor core and jittor-compat separately. Runtime checks reject added, removed or changed files before and after execution.

After installing the pinned wheels, run `python tools/lock_framework.py --source-repository "$JITTOR_SOURCE" --write`. It reads the exact pinned Git objects, compares every installed runtime file byte-for-byte and regenerates the framework lock. Omit `--write` to verify it.

Example discovery covers main-guard and module-level workloads plus shell launchers. Group variants under the same task directory. Modular source-conversion fixtures and definition-only helpers are not runtime tasks.
