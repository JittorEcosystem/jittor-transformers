"""Run byte-preserved official tests in an independently installed runtime."""
import argparse
import json
import os
import shutil
import tempfile
from pathlib import Path
import sys

from upstream_inventory import check, ROOT
from _runtime import outside_output, runtime_context

class Evidence:
    def __init__(self):
        self.collected=[]
        self.reports=[]
        self.collection_errors=[]
    def pytest_collection_finish(self, session):
        self.collected=[item.nodeid for item in session.items]
    def pytest_collectreport(self, report):
        if report.failed:
            self.collection_errors.append(str(report.longrepr))
    def pytest_runtest_logreport(self, report):
        self.reports.append(dict(nodeid=report.nodeid, when=report.when, outcome=report.outcome, wasxfail=getattr(report,'wasxfail',None), detail=str(report.longrepr) if report.longrepr else None))

def select_nodes(lock, suite, explicit):
    suites=json.loads((ROOT/'support/upstream-suites.json').read_text())
    nodes=explicit or suites['suites'][suite]
    for node in nodes:
        filename=node.split('::',1)[0]
        if not filename.startswith('tests/') or filename not in lock['files']:
            raise ValueError('unknown official test path: '+filename)
    return nodes

def has_passing_call(reports):
    return any(r["when"]=="call" and r["outcome"]=="passed" and not r.get("wasxfail") for r in reports)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--backend', choices=['jittor','torch'], required=True)
    parser.add_argument('--device', choices=['cpu','cuda','ascend'], default='cpu')
    parser.add_argument('--suite', default='smoke')
    parser.add_argument('--evidence', required=True)
    parser.add_argument('nodes', nargs='*', help='optional original tests/... paths or pytest node IDs')
    args=parser.parse_args()
    output=outside_output(args.evidence)
    lock,_=check()
    nodes=select_nodes(lock,args.suite,args.nodes)
    if args.backend=='jittor':
        os.environ['JITTOR_TORCH_SHIM']='1'
    elif os.environ.get('JITTOR_TORCH_SHIM')=='1':
        raise RuntimeError('reference environment inherits the Jittor shim')
    os.environ.setdefault('HF_HUB_OFFLINE','1')
    os.environ.setdefault('TRANSFORMERS_OFFLINE','1')
    sys.dont_write_bytecode=True
    os.environ['PYTHONDONTWRITEBYTECODE']='1'
    os.environ['PYTEST_REFERENCE_CACHE']=str(output.parent/'reference-cache')
    os.environ['PYTEST_DISABLE_PLUGIN_AUTOLOAD']='1'
    os.environ.pop('PYTEST_ADDOPTS',None)
    os.environ.pop('PYTEST_PLUGINS',None)
    # The Torch API names the ACL-backed NPU ``cuda``; the shim maps it to npu.
    os.environ['TRANSFORMERS_TEST_DEVICE']={'ascend':'cuda','rocm':'cuda'}.get(args.device,args.device)
    record=dict(schema_version=1, requested_backend=args.backend, requested_device=args.device,
                upstream_commit=lock['commit'], nodes=nodes)
    evidence=Evidence()
    try:
        with runtime_context(args.backend,args.device) as (_,_,identity):
            record.update(identity)
            import pytest
            snapshot=ROOT/'upstream'/lock['snapshot']
            with tempfile.TemporaryDirectory(prefix='transformers-official-',dir=output.parent) as temp:
                stage=Path(temp)
                shutil.copytree(snapshot/'tests',stage/'tests')
                for name in ('conftest.py','pyproject.toml'):
                    shutil.copy2(snapshot/name,stage/name)
                # Tests append <repository>/utils to sys.path for fixtures such
                # as test_module.custom_configuration; stage that tree when the
                # snapshot carries it so imports resolve as upstream does.
                if (snapshot/'utils').is_dir():
                    shutil.copytree(snapshot/'utils',stage/'utils')
                # Some official tests load the repository source tree directly
                # (tests/pipelines/test_pipelines_common.py executes
                # <root>/src/transformers/__init__.py and then returns the
                # already-imported package). The snapshot deliberately carries
                # only the static registry inputs and the installed wheel
                # supplies the runtime, so provide an empty placeholder: the
                # load succeeds and resolves to the installed package without
                # re-executing its __init__ under the staged path.
                if not (snapshot/'src/transformers/__init__.py').is_file():
                    (stage/'src/transformers').mkdir(parents=True, exist_ok=True)
                    (stage/'src/transformers/__init__.py').write_text(
                        '# Placeholder: the installed transformers package is the runtime.\n')
                os.chdir(stage)
                sys.path.insert(0,str(stage))
                # The staged tests are imported as the ``tests`` package, as
                # upstream does. Adding stage/tests exposes its plain
                # directories as top-level namespace packages; tests/kernels
                # would then shadow the real ``kernels`` distribution and
                # break transformers' is_kernels_available() version probe.
                code=int(pytest.main(['-q','-c','pyproject.toml','-p','xdist.plugin','-p','pytest_env.plugin','-p','no:cacheprovider',*nodes],plugins=[evidence]))
            if code==0 and not has_passing_call(evidence.reports):
                code=1
                record['error']='No actual passing test call; skips/xfails are not execution evidence'
            record.update(exit_code=code, collected=evidence.collected, reports=evidence.reports,
                          collection_errors=evidence.collection_errors)
        record.update(identity)
        return code
    except Exception as error:
        record.update(exit_code=1,error=type(error).__name__+': '+str(error))
        raise
    finally:
        with output.open('x') as handle:
            handle.write(json.dumps(record,indent=2)+'\n')

if __name__=='__main__':
    raise SystemExit(main())
