"""Bind candidate computations to installed, non-editable core/compat wheels."""
import base64
import hashlib
from importlib import metadata
from pathlib import Path
import json
from urllib.parse import unquote, urlparse


def source_bound(direct, expected):
    """Accept source archives or a byte-verified locally built wheel."""
    config = json.loads((Path(__file__).resolve().parents[2] / 'compatibility.json').read_text())
    repository = config['framework_source']['repository'].removesuffix('.git')
    owner_repo = urlparse(repository).path.strip('/')
    archives = {'https://codeload.github.com/' + owner_repo + '/tar.gz/' + expected,
                repository + '/archive/' + expected + '.tar.gz'}
    if direct.get('url') in archives:
        return True
    parsed = urlparse(direct.get('url', ''))
    if parsed.scheme != 'file' or parsed.netloc or expected not in unquote(parsed.path):
        return False
    wheel = Path(unquote(parsed.path))
    receipt = direct.get('archive_info', {}).get('hashes', {}).get('sha256')
    if wheel.suffix != '.whl' or not wheel.is_file() or not receipt:
        return False
    if hashlib.sha256(wheel.read_bytes()).hexdigest() != receipt:
        return False
    # The path alone is no source proof. Check every installed framework byte
    # against the Git-derived locks as well as its unchanged wheel RECORD.
    import framework_identity
    source = config['framework_source']
    framework_identity.verify({'jittor': source['commit'],
                               'jittor-compat': source.get('compat_commit', source['commit'])})
    return True

def verify_record(dist):
    files = list(dist.files or ())
    if not files or any('__editable__' in str(p) for p in files):
        raise ValueError('Validation requires a complete non-editable wheel receipt')
    paths = {}
    for entry in files:
        name = str(entry)
        if name.endswith(('.pyc', '.pyo')):
            continue
        path = Path(dist.locate_file(entry)).resolve()
        if not path.is_file():
            raise ValueError('Installed wheel file is missing: ' + name)
        recorded = entry.hash
        if recorded is None:
            # RECORD cannot contain its own digest. No other payload is exempt.
            if not name.endswith('.dist-info/RECORD'):
                raise ValueError('Unhashed installed wheel payload: ' + name)
        else:
            if recorded.mode != 'sha256':
                raise ValueError('Unsupported installed RECORD hash: ' + name)
            actual = base64.urlsafe_b64encode(hashlib.sha256(path.read_bytes()).digest()).rstrip(b'=').decode('ascii')
            if actual != recorded.value:
                raise ValueError('Installed file differs from wheel RECORD: ' + name)
        paths[name] = path
    return paths


def capture():
    import jittor
    import jittor.compat
    proof = {}
    for name, module in (("jittor", jittor), ("jittor-compat", jittor.compat)):
        dist = metadata.distribution(name)
        paths = verify_record(dist)
        origin = Path(module.__file__).resolve()
        if origin not in paths.values():
            raise ValueError("Imported module is not owned by installed distribution: " + name)
        payload = {p: hashlib.sha256(location.read_bytes()).hexdigest() for p, location in paths.items()}
        proof[name] = {"version": dist.version, "origin": str(origin), "files_sha256": payload,
                       "files": {p: str(location) for p, location in paths.items()}}
    expected = json.loads((Path(__file__).resolve().parents[2] / 'compatibility.json').read_text())['framework_source']['commit']
    for name in ('jittor', 'jittor-compat'):
        direct = json.loads(metadata.distribution(name).read_text('direct_url.json') or '{}')
        if not source_bound(direct, expected):
            raise ValueError('Installed framework is not bound to the configured full source SHA: ' + name)
        proof[name]['source_commit'] = expected
        proof[name]['direct_url'] = direct
    validate(proof)
    return proof

def validate(proof):
    if not isinstance(proof, dict) or set(proof) != {"jittor", "jittor-compat"}:
        raise ValueError("Missing complete installed core/compat identity")
    expected = json.loads((Path(__file__).resolve().parents[2] / 'compatibility.json').read_text())['framework_source']['commit']
    for name, row in proof.items():
        if not row.get("version") or not row.get("files_sha256") or not row.get("origin"):
            raise ValueError("Incomplete installed framework payload: " + name)
        if row.get('source_commit') != expected or not source_bound(row.get('direct_url', {}), expected):
            raise ValueError('Unbound installed framework source: ' + name)
        files = row.get('files', {})
        if set(files) != set(row['files_sha256']) or row['origin'] not in files.values():
            raise ValueError('Incomplete framework file ownership: ' + name)
        for relative, path in files.items():
            location = Path(path)
            if not location.is_absolute() or not location.is_file() or hashlib.sha256(location.read_bytes()).hexdigest() != row['files_sha256'][relative]:
                raise ValueError('Installed framework bytes changed: ' + name + '/' + relative)


def capture_integration():
    import jittor_transformers
    dist = metadata.distribution('jittor-transformers')
    paths = verify_record(dist)
    proof = {'origin': str(Path(jittor_transformers.__file__).resolve()),
             'files': {name: str(path) for name, path in paths.items()},
             'files_sha256': {name: hashlib.sha256(path.read_bytes()).hexdigest() for name, path in paths.items()}}
    validate_integration(proof)
    return proof


def validate_integration(proof):
    root = Path(__file__).resolve().parents[2]
    expected = {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in (root / 'jittor_transformers').rglob('*.py')}
    if not isinstance(proof, dict):
        raise ValueError('Missing installed integration proof')
    files, hashes = proof.get('files', {}), proof.get('files_sha256', {})
    installed = {name: value for name, value in hashes.items() if name.startswith('jittor_transformers/') and name.endswith('.py')}
    if installed != expected or set(files) != set(hashes) or proof.get('origin') != files.get('jittor_transformers/__init__.py'):
        raise ValueError('Installed integration differs from validation checkout')
    for name, location in files.items():
        path = Path(location)
        if not path.is_absolute() or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != hashes[name]:
            raise ValueError('Installed integration bytes changed: ' + name)
