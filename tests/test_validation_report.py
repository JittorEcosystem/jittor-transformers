"""Fixed reader template, bounded status aggregation and evidence visibility."""
import copy
import json
from pathlib import Path
import sys
import pytest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import validation_report as vr
import support_matrix as sm

def inputs():
    scope=json.loads((ROOT/'support/scope.json').read_text())
    results=json.loads((ROOT/'support/results.json').read_text())
    return sm.report_inputs(scope),results

def test_support_links_every_device_to_existing_stable_anchor():
    tasks,results=inputs()
    for english in (False,True):
        suffix='.en' if english else ''
        matrix=vr.support(tasks,results,english);ledger=vr.validation(tasks,results,english)
        assert '## ' not in matrix and '.json)' not in matrix
        for task in tasks:
            assert matrix.count('(validation'+suffix+'.md#'+vr.anchor(task['id'])+')')==4
            assert ledger.count('<a id="'+vr.anchor(task['id'])+'"></a>')==1
            assert task['title']['en' if english else 'zh'] in matrix
        assert [line for line in matrix.splitlines() if line.startswith('| [')][0].startswith('| ['+('Unit tests' if english else '单测')+']')

@pytest.mark.parametrize('change',['missing','extra','invalid','collision'])
def test_task_names_and_anchor_collisions_fail_closed(change):
    rows=[dict(id='a',group='examples',sources=['examples/a-b/run.py'])]
    names={'examples/a-b':{'zh':'测试任务','en':'Test task'}}
    if change=='missing':names={}
    if change=='extra':names['extra']={'zh':'多余','en':'Extra'}
    if change=='invalid':names['examples/a-b']['en']='bad|name'
    if change=='collision':
        rows.append(dict(id='b',group='examples',sources=['examples/a_b/run.py']))
        names['examples/a_b']={'zh':'另一个','en':'Another'}
    with pytest.raises(ValueError):vr.make_tasks({'upstream_features':rows},{'repository':'https://example.invalid','commit':'abc'},names)

def task_fixture():
    case=dict(id='selected',backends={d:{'status':'unverified'} for d in vr.DEVICES})
    return {'id':'task','title':{'zh':'任务','en':'Task'},'url':None,'cases':[case,copy.deepcopy(case)]}

def test_partial_negative_evidence_does_not_reject_whole_task_and_stays_visible():
    task=task_fixture();case=task['cases'][0]
    case['backends']['cpu']={'status':'unsupported','selection':{'reason':'selected configuration','command':'run selected'}}
    case['limitations']='unsupported dtype on selected model only'
    assert vr.status(task['cases'],'cpu')=='unverified'
    text=vr.validation([task],{},True)
    assert 'unsupported dtype on selected model only' in text and 'run selected' in text and 'Unsupported' in text

def test_failed_runs_and_plans_are_visible_without_becoming_passes():
    task=task_fixture();case=task['cases'][0]
    case['backends']['cpu'].update(run_id='failed-run',selection={'reason':'available hardware','command':'run selected'})
    results={'official_runs':{'failed-run':{'backend':'jittor','device':'cpu','exit_code':1,'error':'original failure'}}}
    text=vr.validation([task],results,True)
    assert 'Failed' in text and 'original failure' in text and 'available hardware' in text
    assert vr.status(task['cases'],'cpu')=='unverified'

def test_native_reference_cannot_become_candidate_and_all_bounded_is_still_partial():
    task=task_fixture()
    for case in task['cases']:case['backends']['cpu']={'status':'bounded_pass','run_id':'run'}
    assert vr.status(task['cases'],'cpu')=='verified'
    with pytest.raises(ValueError,match='candidate'):
        vr.support([task],{'official_runs':{'run':{'backend':'pytorch','device':'cpu','exit_code':0}}},True)
    # Any recorded in-scope limitation keeps the task partial.
    task['cases'][1]['limitations']='out-of-scope configuration'
    assert vr.status(task['cases'],'cpu')=='partial'

def test_not_applicable_needs_reason_and_unknown_status_is_rejected():
    task=task_fixture();task['cases'][0]['backends']['cpu']={'status':'not_applicable'}
    with pytest.raises(ValueError,match='reason'):vr.validation([task],{},True)
    task['cases'][0]['backends']['cpu']={'status':'invented'}
    with pytest.raises(ValueError,match='Unknown'):vr.support([task],{},True)


def test_existing_local_case_records_are_not_dropped():
    task=task_fixture();case=task['cases'][0]
    case['backends']['cpu']['selection']={'reason':'existing selected case'}
    tasks=vr.make_tasks({'upstream_features':[],'cases':[case]}, {'repository':'https://example.invalid','commit':'abc'}, {})
    assert 'existing selected case' in vr.validation(tasks,{},True)


def test_acceptance_criteria_live_in_testing_not_execution_ledger():
    for suffix in ('','.en'):
        testing=(ROOT/'docs'/('testing'+suffix+'.md')).read_text()
        ledger=(ROOT/'docs'/('validation'+suffix+'.md')).read_text()
        # The depth table and its tolerance wording stay in the testing guide.
        # The ledger may carry L2 comparison records, whose field rows are not
        # the acceptance-criteria table.
        assert '| L2' in testing
        assert '| L2:' not in ledger and '| L2：' not in ledger
        for phrase in ('不是新跑','These are recorded executions','not newly awarded'):
            assert phrase not in ledger


def test_task_tables_precede_host_execution_overview():
    tasks,results=inputs()
    for english in (False,True):
        text=vr.validation(tasks,results,english,'HOST_EXECUTION_OVERVIEW')
        assert text.index('<a id="unit-tests">')<text.index('<a id="execution-results">')<text.index('HOST_EXECUTION_OVERVIEW')
        for key in vr.runs(results):assert vr.anchor(key) in text


def test_device_labels_and_support_introduction_follow_shared_template():
    tasks,results=inputs()
    for english in (False,True):
        matrix=vr.support(tasks,results,english)
        ledger=vr.validation(tasks,results,english)
        assert '| CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |' in matrix
        for name in ('CPU','NVIDIA / CUDA','AMD / ROCm','Ascend'):
            assert '| '+name+' |' in ledger
        assert ('Click a device status to see selected configurations and results.' if english else '点击芯片状态查看已测配置与结果。') in matrix


def test_official_example_requires_workflow_run_for_verified_status():
    case = {
        'id': 'official:example:examples/pytorch/text-generation/run_generation.py',
        'group': 'examples',
        'sources': ['examples/pytorch/text-generation/run_generation.py'],
        'backends': {
            'cpu': {'status': 'bounded_pass', 'run_id': 'ut-cpu', 'level': 'L2', 'l2_run_id': 'l2-cpu'},
            'cuda': {'status': 'bounded_pass', 'run_id': 'ut-cuda', 'workflow_run_id': 'wf-cuda', 'level': 'L2', 'l2_run_id': 'l2-cuda'},
            'rocm': {'status': 'unverified'},
            'ascend': {'status': 'unverified'},
        },
    }
    task = {'id': 'examples/pytorch/text-generation', 'title': {'zh': '文本生成', 'en': 'Text generation'}, 'url': 'https://example.invalid', 'cases': [case]}
    results = {
        'official_runs': {
            'ut-cpu': {'backend': 'jittor', 'device': 'cpu', 'exit_code': 0},
            'ut-cuda': {'backend': 'jittor', 'device': 'cuda', 'exit_code': 0},
        },
        'workflow_runs': {
            'wf-cuda': {'kind': 'workflow', 'backend': 'jittor', 'device': 'cuda', 'exit_code': 0, 'script': 'examples/pytorch/text-generation/run_generation.py'},
        },
        'l2_checks': {'l2-cpu': {'passed': True}, 'l2-cuda': {'passed': True}},
    }
    # Unit test + L2 without actual official example script execution must stay partial.
    assert vr.case_status(case, 'cpu') == 'partial'
    assert vr.status([case], 'cpu') == 'partial'
    # Official example script execution + L2 earns verified.
    assert vr.case_status(case, 'cuda') == 'bounded_pass'
    assert vr.status([case], 'cuda') == 'verified'
    zh_ledger = vr.validation([task], results, False)
    en_ledger = vr.validation([task], results, True)
    assert '官方示例脚本未实跑' in zh_ledger
    assert 'Official example script not executed' in en_ledger
    assert '[官方示例实跑](#execution-wf-cuda)' in zh_ledger
    assert '[Workflow run](#execution-wf-cuda)' in en_ledger


def test_workflow_evidence_rejects_native_pytorch_and_fallbacks():
    import hashlib
    import framework_identity
    lock, _ = sm.check()
    config = json.loads((ROOT / 'compatibility.json').read_text())
    wheel = json.loads((ROOT / 'upstream/runtime-wheel.json').read_text())
    script = 'examples/pytorch/text-generation/run_generation.py'
    case = {'id': 'official:example:' + script, 'sources': [script]}
    good = {
        'kind': 'workflow',
        'case': case['id'],
        'script': script,
        'script_sha256': lock['files'][script],
        'command': ['python', script, '--model_type', 'gpt2'],
        'backend': 'jittor',
        'device': 'cuda',
        'tensor_device': 'cuda:0',
        'hardware': 'NVIDIA GeForce RTX 4090',
        'exit_code': 0,
        'torch_namespace_owned': True,
        'native_torch_modules': [],
        'upstream_commit': lock['commit'],
        'upstream_payload_sha256': sm._canonical_digest(wheel['files']),
        'framework_payload_sha256': framework_identity.expected_digests(),
        'framework_source_commit': config['framework_source']['commit'],
        'compat_source_commit': config['framework_source'].get('compat_commit', config['framework_source']['commit']),
        'versions': {
            'transformers': wheel['version'],
            'torch': '2.0.2',
            'jittor': config['framework_source']['version'],
            'jittor-compat': config['framework_source']['version'],
            config['package']: config['version'],
        },
        'runtime_files_sha256': {
            str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (ROOT / config['module']).rglob('*.py')
        },
        'fallback_before': 0,
        'fallback_after': 0,
    }
    assert sm.validate_workflow_evidence(good, case, 'cuda', lock) == script
    for patch in (
        {'torch_namespace_owned': False},
        {'native_torch_modules': ['torch._C']},
        {'fallback_after': 1},
        {'script': 'examples/pytorch/language-modeling/run_mlm.py'},
        {'versions': dict(good['versions'], torch='2.15.0+cu132')},
        {'command': []},
    ):
        bad = copy.deepcopy(good)
        bad.update(patch)
        with pytest.raises(ValueError):
            sm.validate_workflow_evidence(bad, case, 'cuda', lock)
