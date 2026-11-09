"""Check the public, host-only frontend without importing Jittor's runtime."""
import hashlib
from importlib import metadata
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def validate(profile, runtime_commit, source):
    if profile['purpose'] != 'host-contracts-only':
        raise ValueError('Expected a host-only frontend profile')
    if profile['runtime_commit'] != runtime_commit:
        raise ValueError('Runtime pin changed; review host frontend equivalence')
    for name, expected in profile['files_sha256'].items():
        path = source / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError('Host frontend source mismatch: ' + name)


def main():
    profile = json.loads((ROOT / 'support/host-frontend.json').read_text())
    runtime_commit = json.loads((ROOT / 'compatibility.json').read_text())['framework_source']['commit']
    source = Path(metadata.distribution('jittor-compat').locate_file('jittor/compat'))
    validate(profile, runtime_commit, source)
    print('Verified public host-only frontend', profile['commit'])
    print('Numerical runtime pin remains', runtime_commit)


if __name__ == '__main__':
    main()
