"""Run integration-owned Trainer lifecycle or fresh-process resume checks."""
import json
from pathlib import Path
import runpy
import sys

from _runtime import runtime_context

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'tools/training'


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ('lifecycle', 'resume'):
        raise SystemExit('usage: run_trainer.py lifecycle|resume <command> [arguments]')
    profile = sys.argv.pop(1)
    script = SCRIPTS / ('_hf_trainer_e2e_runner.py' if profile == 'lifecycle'
                        else '_hf_trainer_resume_runner.py')
    sys.path.insert(0, str(SCRIPTS))
    if sys.argv[1] not in ('run', 'initialize'):
        runpy.run_path(str(script), run_name='__main__')
        return
    def option(name, default=None):
        return sys.argv[sys.argv.index(name)+1] if name in sys.argv else default
    runtime = option('--runtime')
    backend = 'jittor' if runtime == 'jittor' else 'torch'
    device = option('--device', 'cpu')
    with runtime_context(backend, device) as (_, _, identity):
        runpy.run_path(str(script), run_name='__main__')
    output = option('--output-dir')
    if output:
        path = Path(output) / 'report.json'
        report = json.loads(path.read_text())
        report['execution_identity'] = identity
        path.write_text(json.dumps(report, indent=2)+'\n')


if __name__ == '__main__':
    main()
