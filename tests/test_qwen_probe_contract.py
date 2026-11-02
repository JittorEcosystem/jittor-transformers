"""Host checks for manual probe guards, not Qwen or Ascend acceptance."""
from contextlib import nullcontext
import importlib.util
from pathlib import Path
from types import SimpleNamespace
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('qwen_acl_probe', ROOT / 'tools/probes/run_qwen3_transformers.py')
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


class QwenProbeContracts(unittest.TestCase):
    def setUp(self):
        self.jt = SimpleNamespace(introspection=SimpleNamespace(
            capabilities=SimpleNamespace(backend=lambda name: SimpleNamespace(enabled=name == 'acl')),
            policy=SimpleNamespace(runtime=SimpleNamespace(use_cuda=1))))
        self.tensor = SimpleNamespace(sync=lambda: None, location=lambda: 'device',
                                      device_id=0, placement_backend=2, is_cuda=True)

    def test_materialized_acl_tensor_is_accepted(self):
        probe.require_acl_tensor(self.jt, self.tensor, 'fixture')

    def test_cuda_spelling_does_not_prove_acl_residency(self):
        self.tensor.placement_backend = 1
        with self.assertRaisesRegex(RuntimeError, 'not resident'):
            probe.require_acl_tensor(self.jt, self.tensor, 'fixture')

    def test_host_fallback_is_rejected_even_with_cuda_alias(self):
        self.tensor.location = lambda: 'host'
        with self.assertRaisesRegex(RuntimeError, 'not resident'):
            probe.require_acl_tensor(self.jt, self.tensor, 'fixture')

    def test_swallowed_fallback_is_rejected(self):
        count = [0]
        self.jt.core = SimpleNamespace(backend_fallback_count=lambda: count[0])
        self.jt.runtime = SimpleNamespace(scope=lambda **kwargs: nullcontext())
        with self.assertRaisesRegex(RuntimeError, 'fallback attempted'):
            with probe.forbid_backend_fallbacks(self.jt):
                count[0] += 1
