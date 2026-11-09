"""A public host fixture must never substitute for the numerical runtime pin."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('host_frontend_check', ROOT / 'tools/check_host_frontend.py')
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class HostFrontendProfile(unittest.TestCase):
    def test_changed_runtime_pin_requires_review(self):
        profile = json.loads((ROOT / 'support/host-frontend.json').read_text())
        with self.assertRaisesRegex(ValueError, 'Runtime pin changed'):
            checker.validate(profile, 'different-core', Path('unused'))

    def test_changed_helper_bytes_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp)
            (source / 'helper.py').write_bytes(b'changed')
            profile = {'purpose': 'host-contracts-only', 'runtime_commit': 'core',
                       'files_sha256': {'helper.py': hashlib.sha256(b'original').hexdigest()}}
            with self.assertRaisesRegex(ValueError, 'source mismatch'):
                checker.validate(profile, 'core', source)

    def test_profile_does_not_change_runtime_dependencies(self):
        profile = json.loads((ROOT / 'support/host-frontend.json').read_text())
        config = json.loads((ROOT / 'compatibility.json').read_text())
        self.assertEqual(profile['runtime_commit'], config['framework_source']['commit'])
        self.assertNotEqual(profile['commit'], profile['runtime_commit'])
        text = (ROOT / 'pyproject.toml').read_text()
        self.assertIn(profile['runtime_commit'], text)
        self.assertNotIn(profile['commit'], text)
