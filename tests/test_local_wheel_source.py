"""Local wheel receipts must prove both archive bytes and Git-derived payloads."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools/validation'))
from _framework_installation import source_bound


class LocalWheelSourceTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.source = json.loads((ROOT / 'compatibility.json').read_text())['framework_source']
        self.sha = self.source['commit']
        folder = Path(temporary.name) / self.sha
        folder.mkdir()
        self.wheel = folder / 'framework.whl'
        self.wheel.write_bytes(b'fixture archive')
        self.direct = {'url': self.wheel.as_uri(), 'archive_info': {'hashes': {
            'sha256': hashlib.sha256(self.wheel.read_bytes()).hexdigest()}}}
        self.verify = Mock()
        self.addCleanup(patch.stopall)
        patch.dict(sys.modules, {'framework_identity': types.SimpleNamespace(verify=self.verify)}).start()

    def test_valid_archive_requires_complete_payload_verification(self):
        self.assertTrue(source_bound(self.direct, self.sha))
        self.verify.assert_called_once_with({'jittor': self.sha,
            'jittor-compat': self.source.get('compat_commit', self.sha)})

    def test_changed_archive_is_rejected_before_payload_check(self):
        self.wheel.write_bytes(b'changed archive')
        self.assertFalse(source_bound(self.direct, self.sha))
        self.verify.assert_not_called()

    def test_matching_receipt_cannot_hide_wrong_payload(self):
        self.verify.side_effect = ValueError('Git payload mismatch')
        with self.assertRaisesRegex(ValueError, 'Git payload mismatch'):
            source_bound(self.direct, self.sha)

    def test_unbound_path_or_missing_receipt_is_rejected(self):
        self.assertFalse(source_bound(self.direct, '0' * 40))
        self.direct.pop('archive_info')
        self.assertFalse(source_bound(self.direct, self.sha))
        self.verify.assert_not_called()
