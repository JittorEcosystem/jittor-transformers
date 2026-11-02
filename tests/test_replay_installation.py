"""Negative source-ownership and tamper contracts for relocated replay evidence."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools/validation'))
from _framework_installation import validate, verify_record
from _transformers_scorecard import source_files


class ReplayInstallationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.sha = json.loads((ROOT / 'compatibility.json').read_text())['framework_source']['commit']
        self.proof = {}
        for name in ('jittor', 'jittor-compat'):
            file = self.root / name
            file.write_text('installed payload')
            self.proof[name] = {
                'version': 'fixture', 'origin': str(file), 'source_commit': self.sha,
                'direct_url': {'url': 'https://codeload.github.com/Jittor/jittor/tar.gz/' + self.sha},
                'files': {'__init__.py': str(file)},
                'files_sha256': {'__init__.py': hashlib.sha256(file.read_bytes()).hexdigest()}}

    def test_payload_rechecked_after_capture(self):
        validate(self.proof)
        (self.root / 'jittor').write_text('changed')
        with self.assertRaisesRegex(ValueError, 'bytes changed'):
            validate(self.proof)

    def test_other_source_commit_never_passes(self):
        self.proof['jittor']['source_commit'] = '0' * 40
        with self.assertRaisesRegex(ValueError, 'Unbound'):
            validate(self.proof)

    def test_missing_compat_receipt_never_passes(self):
        del self.proof['jittor-compat']
        with self.assertRaisesRegex(ValueError, 'complete installed'):
            validate(self.proof)

    def test_unowned_import_never_passes(self):
        self.proof['jittor']['origin'] = str(self.root / 'other.py')
        with self.assertRaisesRegex(ValueError, 'ownership'):
            validate(self.proof)

    def test_measurement_closure_contains_local_runners_and_installation_proof(self):
        snapshot = source_files(ROOT)
        for name in ('_ecosystem_cases.py', '_ecosystem_runner.py', 'training_probe.py',
                     '_framework_installation.py', '_runtime_contract.py', 'registry_inventory.py'):
            self.assertIn('tools/validation/' + name, snapshot)
        self.assertFalse(any(path.startswith(('compat/', 'agent/', 'python/')) for path in snapshot))


class InstalledRecordTests(unittest.TestCase):
    def test_preexisting_source_edit_cannot_be_recaptured(self):
        import base64
        from types import SimpleNamespace
        from importlib.metadata import PackagePath
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / 'jittor/__init__.py'
            source.parent.mkdir()
            source.write_bytes(b'original installed source')
            entry = PackagePath('jittor/__init__.py')
            entry.hash = SimpleNamespace(mode='sha256', value=base64.urlsafe_b64encode(
                hashlib.sha256(source.read_bytes()).digest()).rstrip(b'=').decode())
            distribution = SimpleNamespace(files=[entry], locate_file=lambda p: root / p)
            verify_record(distribution)
            source.write_bytes(b'changed source but unchanged direct_url')
            with self.assertRaisesRegex(ValueError, 'wheel RECORD'):
                verify_record(distribution)

    def test_unhashed_runtime_payload_is_rejected(self):
        from types import SimpleNamespace
        from importlib.metadata import PackagePath
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'module.py').write_text('payload')
            entry = PackagePath('module.py')
            entry.hash = None
            distribution = SimpleNamespace(files=[entry], locate_file=lambda p: root / p)
            with self.assertRaisesRegex(ValueError, 'Unhashed'):
                verify_record(distribution)
