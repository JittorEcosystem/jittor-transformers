# Repository rules

- Own only this downstream integration. General tensor semantics belong in Jittor or jittor-compat.
- Synchronize before editing; preserve local changes and record the source baseline.
- Retain source/version guards and rollback/ownership negative tests.
- Run tools/run_host_tests.py and tools/check_package.py for integration or packaging edits.
- Host contracts do not establish numerical/device support; device claims need real execution.
- Keep Chinese and English user documentation paired. Raw logs, caches and models stay outside this checkout.
- Stage explicit task paths. Do not publish credentials.

- Keep the fixed support template: concise matrix only, unit tests first, named task rows, per-device links to stable validation anchors. Generate paired support and validation pages together with `tools/support_matrix.py`; retain underlying scope/evidence and task names. New claims still require the existing source/device/evidence gates. Never hand-edit generated statuses.

- Validation pages start with the unit-test task and example tasks. Place host/tooling summaries after task tables in the execution-summary section; do not prepend them to the reader template. Preserve original execution evidence and stable anchors.

- `support/tasks.json` key insertion order is the sole manual task priority. Keep unit tests first, then core workflows, extensions, scaling and specialized tasks; render both languages and both support/validation pages in that order. Explicitly place new tasks; never alphabetize or sort by validation status.

- Group examples by semantic scenario, never a collection parent such as `examples/pytorch`. Keep existing task directories; when upstream provides flat scripts, use a real representative script link for each scenario and group only variants of that same scenario. Both report paths must use the same grouping function.

## Git identity and integration

- Before each task, fetch origin/main and integrate it in a clean task worktree; preserve existing changes. Recheck main before merging.
- New commits use user.name=changgaoqin and user.email=120615472+changgaoqin@users.noreply.github.com. Preserve existing authors and commit identities.
- Use codex/ task branches. After the applicable tests and required checks pass, merge into main through a PR and push as changgaoqin; follow branch protections and do not force-push. The user has authorized this normal integration flow.
- Do not push any branch or tag to Jittor/jittor. Keep unpublished core work local unless the user explicitly authorizes a separate publication target.
