"""Provision and execute the fixed Transformers 4.56.2 full CPU replay."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools/validation'))
from _source_proof import PINS, digest, git, require
from _transformers_scorecard import source_descriptor

COMMON = tuple(line.strip() for line in (ROOT / 'requirements/replay-4.56.2.txt').read_text().splitlines()
               if line.strip() and not line.lstrip().startswith('#'))
TORCH = '2.11.0+cpu'


def official_wheel(folder):
    version, _, _, expected_hash = PINS['transformers']
    with urllib.request.urlopen('https://pypi.org/pypi/transformers/%s/json' % version, timeout=60) as stream:
        release = json.load(stream)
    candidates = [item for item in release['urls'] if item['packagetype'] == 'bdist_wheel'
                  and item['digests']['sha256'] == expected_hash]
    require(len(candidates) == 1, 'Missing exact pinned official wheel')
    item = candidates[0]
    require(item['url'].startswith('https://files.pythonhosted.org/'), 'Unexpected wheel host')
    wheel = folder / item['filename']
    with urllib.request.urlopen(item['url'], timeout=120) as stream, wheel.open('wb') as out:
        shutil.copyfileobj(stream, out)
    require(digest(wheel) == expected_hash, 'Official wheel digest mismatch')
    return wheel


def restore_wheel_receipt(wheel, site):
    # This fixed purelib upstream receipt is part of the original strict source proof.
    with zipfile.ZipFile(wheel) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)), 'Duplicate wheel member')
        for name in names:
            p = Path(name)
            require(not p.is_absolute() and '..' not in p.parts and '\\' not in name
                    and not any(part.endswith('.data') for part in p.parts), 'Unsafe purelib archive')
            require((archive.getinfo(name).external_attr >> 16) & 0o170000 != 0o120000,
                    'Symlink in official purelib archive')
        archive.extractall(site)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--state', type=Path, required=True)
    args = parser.parse_args()
    require(sys.version_info[:2] == (3, 11), 'Provisioning requires Python 3.11')
    state = args.state.resolve()
    require(state != ROOT and ROOT not in state.parents, 'State must be outside checkout')
    require(not state.exists() or not any(state.iterdir()), 'Use an empty state directory')
    require(not git(ROOT, 'status', '--porcelain'), 'Replay requires a clean validation checkout')
    state.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONPATH='', JITTOR_TORCH_SHIM='0', PYTHONDONTWRITEBYTECODE='1')
    for key in ('JITTOR_SOURCE_ROOT', 'JITTOR_ECOSYSTEM_PACKAGE_SITE', 'PYTHONHOME'):
        env.pop(key, None)
    def run(*cmd):
        subprocess.run([str(v) for v in cmd], cwd=state, env=env, check=True)
    version, sha, remote, _ = PINS['transformers']
    checkout = state / 'transformers'
    run('git', 'clone', '--no-checkout', 'https://github.com/' + remote + '.git', checkout)
    run('git', '-C', checkout, 'checkout', '--detach', sha)
    wheel = official_wheel(state)
    sources = source_descriptor(checkout, wheel)
    (state / 'upstream-proof.json').write_text(json.dumps(sources, indent=2) + '\n')
    interpreters = {}
    for side in ('candidate', 'oracle'):
        run(sys.executable, '-m', 'venv', state / side)
        python = state / side / 'bin/python'
        interpreters[side] = python
        run(python, '-m', 'pip', 'install', '--index-url', 'https://download.pytorch.org/whl/cpu', 'torch==' + TORCH)
        run(python, '-m', 'pip', 'install', wheel, *COMMON, 'setuptools==80.9.0', 'wheel==0.45.1')
        site = Path(subprocess.check_output([str(python), '-c', 'import sysconfig;print(sysconfig.get_path("purelib"))'], env=env, text=True).strip())
        restore_wheel_receipt(wheel, site)
    config = json.loads((ROOT / 'compatibility.json').read_text())
    revision = config['framework_source']['commit']
    archive = 'https://codeload.github.com/Jittor/jittor/tar.gz/' + revision
    candidate = interpreters['candidate']
    run(candidate, '-m', 'pip', 'install', '--no-deps', 'jittor @ ' + archive,
        'jittor-compat @ ' + archive + '#subdirectory=compat')
    # Build this integration from an external copy so setuptools cannot dirty
    # the measured validation repository or inject checkout paths into runtime.
    build = state / 'integration-source'
    shutil.copytree(ROOT, build, ignore=shutil.ignore_patterns('.git', '__pycache__', '*.egg-info'))
    run(candidate, '-m', 'pip', 'install', '--no-deps', build)
    # pyproject's default upstream is 5.9.0. This explicitly admitted historical
    # 4.56.2 profile intentionally overrides it; all other dependency receipts remain real.
    for side, python in interpreters.items():
        run(python, '-c', 'import importlib.metadata as m; assert m.version("torch")=="' + TORCH + '"; assert m.version("transformers")=="' + version + '"')
    run(sys.executable, '-m', 'pip', 'install', 'numpy==1.26.4')
    run(sys.executable, ROOT / 'tools/run_transformers_gate.py',
        '--candidate-python', candidate, '--oracle-python', interpreters['oracle'],
        '--transformers-checkout', checkout, '--transformers-wheel', wheel,
        '--device', 'cpu', '--output', state / 'results', '--cache-root', state / 'runtime')


if __name__ == '__main__':
    main()
