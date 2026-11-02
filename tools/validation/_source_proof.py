"""Fixed upstream identity and wheel/source equivalence for the historical replay."""
from email.parser import BytesParser
import hashlib
import importlib.metadata as md
from pathlib import Path
import subprocess
import zipfile
PINS = {'transformers': ('4.56.2', 'cd74917ffc3e8f84e4a886052c5ab32b7ac623cc',
 'huggingface/transformers', '79c03d0e85b26cb573c109ff9eafa96f3c8d4febfd8a0774e8bba32702dd6dde')}
def require(value, message):
    if not value:
        raise ValueError(message)

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def git(checkout, *args):
    return subprocess.check_output(['git', '-C', str(checkout), *args], text=True).strip()

def installed_payload(source, module):
    """Inspect the package that this actual tensor process imported."""
    repo = source['repo']
    package = Path(module.__file__).resolve().parent
    require({Path(p).resolve() for p in module.__path__} == {package}, 'Additional package search root')
    actual = {p.relative_to(package).as_posix(): digest(p) for p in sorted(package.rglob('*'))
              if p.is_file() and '__pycache__' not in p.parts and p.suffix not in ('.pyc', '.pyo')}
    expected = source['wheel']['package_files_sha256']
    require(actual == expected, 'Actual installed package differs from official wheel: ' + repo)
    distribution = md.distribution(repo)
    require(md.version(repo) == str(module.__version__) == source['upstream']['version'],
            'Selected distribution/imported version mismatch: ' + repo)
    require(Path(distribution.locate_file(repo)).resolve() == package,
            'Selected distribution metadata belongs to another package: ' + repo)
    metadata = Path(distribution._path) / 'METADATA'
    record = Path(distribution._path) / 'RECORD'
    with zipfile.ZipFile(source['wheel']['path']) as wheel:
        prefix = next(n.rsplit('/', 1)[0] for n in wheel.namelist() if n.endswith('.dist-info/METADATA'))
        require(metadata.read_bytes() == wheel.read(prefix + '/METADATA')
                and record.read_bytes() == wheel.read(prefix + '/RECORD'), 'Installed wheel metadata/RECORD differs')
    return {'repo': repo, 'version': str(module.__version__), 'package': str(package),
            'source_sha256': {r['path']: r['sha256'] for r in source['package_sources']},
            'wheel_sha256': source['wheel']['sha256'], 'installed_files_sha256': actual,
            'metadata': str(metadata), 'metadata_sha256': digest(metadata),
            'record': str(record), 'record_sha256': digest(record)}
