"""Negative gates for source integrity, evidence and synchronized measurement."""
from contextlib import contextmanager
import copy
import hashlib
import json
from pathlib import Path
import sys
from types import SimpleNamespace
import pytest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import _measure
import _runtime
import upstream_inventory
import run_upstream_tests
import support_matrix


def test_snapshot_and_catalog_are_current():
    lock,catalog=upstream_inventory.check()
    assert lock['files'] and catalog['entries']
    for nodes in json.loads((ROOT/'support/upstream-suites.json').read_text())['suites'].values():
        run_upstream_tests.select_nodes(lock,'smoke',nodes)


def test_changed_official_bytes_are_rejected(tmp_path,monkeypatch):
    upstream=tmp_path/'upstream';snapshot=upstream/'fake';snapshot.mkdir(parents=True)
    (snapshot/'test.py').write_text('modified')
    (upstream/'lock.json').write_text(json.dumps({'snapshot':'fake','files':{'test.py':hashlib.sha256(b'original').hexdigest()}}))
    monkeypatch.setattr(upstream_inventory,'ROOT',tmp_path)
    with pytest.raises(ValueError,match='snapshot bytes'):
        upstream_inventory.check()


def test_static_registry_discovery_does_not_execute_upstream(tmp_path):
    source='from nowhere import OrderedDict\nCONFIG_MAPPING_NAMES = OrderedDict([("alpha", "AlphaConfig"), ("beta", "BetaConfig")])\nraise RuntimeError("never execute")\n'
    path=tmp_path/'src/mapping.py';path.parent.mkdir();path.write_text(source)
    catalog=upstream_inventory.derive(tmp_path,{'repository':'https://example.invalid/lib','commit':'a'*40,'files':{'src/mapping.py':'unused'}})
    assert {row['name'] for row in catalog['entries']}=={'alpha','beta'}


def test_backend_identity_rejects_native_oracle_as_candidate():
    class Var:pass
    class Tensor:pass
    native=SimpleNamespace(Tensor=Tensor)
    candidate=SimpleNamespace(Tensor=type('Candidate',(Var,),{}))
    jt=SimpleNamespace(Var=Var)
    with pytest.raises(RuntimeError):_runtime.require_identity(native,'jittor',jt)
    with pytest.raises(RuntimeError):_runtime.require_identity(candidate,'torch',jt)
    _runtime.require_identity(candidate,'jittor',jt)
    _runtime.require_identity(native,'torch',None)


def test_jittor_cpu_measurement_flushes_lazy_work(monkeypatch):
    events=[]
    class Var:pass
    jt=SimpleNamespace(Var=Var,sync_all=lambda:events.append('flush'))
    monkeypatch.setitem(sys.modules,'jittor',jt)
    _runtime.synchronize(SimpleNamespace(Tensor=Var),'cpu')
    assert events==['flush']


@pytest.mark.parametrize('device,owner', [('cuda', 'cuda'), ('ascend', 'npu')])
def test_accelerator_measurement_uses_one_public_synchronize(monkeypatch, device, owner):
    events=[]
    class Var:pass
    jt=SimpleNamespace(Var=Var, sync_all=lambda:events.append('extra_flush'))
    monkeypatch.setitem(sys.modules, 'jittor', jt)
    # The compat device API submits lazy work and waits for the device itself.
    torch=SimpleNamespace(Tensor=Var, **{
        owner:SimpleNamespace(synchronize=lambda:events.append('submit_and_wait'))})
    _runtime.synchronize(torch, device)
    assert events==['submit_and_wait']


def test_measurement_counts_warmup_and_waits_after_each_step(monkeypatch):
    events=[];clock=iter([0.,2.,4.,7.])
    monkeypatch.setattr(_measure.time,'perf_counter',lambda:next(clock))
    result=_measure.measure(lambda:events.append('step'),lambda:events.append('sync'),1,2)
    assert result['latency_seconds']==[2.,3.] and result['total_seconds']==5.
    assert events==['step','sync','sync','step','sync','sync','step','sync']
    with pytest.raises(ValueError):_measure.measure(lambda:None,lambda:None,0,0)


def test_runtime_context_sets_device_and_rejects_fallback(monkeypatch):
    monkeypatch.setattr(_runtime,'check_upstream_payload',lambda:{'fixed':'hash'})
    monkeypatch.setattr(_runtime.framework_identity,'verify',lambda _: {'fixed':'hash'})
    events=[];counts=iter([0,1])
    class Var:pass
    @contextmanager
    def scope(**kwargs):
        events.append(kwargs)
        yield
        events.append('closed')
    jt=SimpleNamespace(Var=Var,runtime=SimpleNamespace(scope=scope),sync_all=lambda:None,
                       core=SimpleNamespace(backend_fallback_count=lambda:next(counts)))
    torch=SimpleNamespace(Tensor=Var)
    monkeypatch.setitem(sys.modules,'jittor',jt);monkeypatch.setitem(sys.modules,'torch',torch)
    monkeypatch.setattr(_runtime,'prepare',lambda *args:(torch,'cpu',{}))
    with pytest.raises(RuntimeError,match='fallback occurred'):
        with _runtime.runtime_context('jittor','cpu'):pass
    assert events[0]=={'use_cuda':0,'backend_fallback':'error'}


def test_unimplemented_device_is_rejected_before_import():
    with pytest.raises(ValueError,match='CPU/CUDA'):
        with _runtime.runtime_context('jittor','rocm'):pass


def passing_record():
    config=json.loads((ROOT/'compatibility.json').read_text())
    lock=json.loads((ROOT/'upstream/lock.json').read_text())
    case=json.loads((ROOT/'support/scope.json').read_text())['cases'][0]
    node=case['official_paths'][0]+'::test_example'
    record=dict(framework_payload_sha256=_runtime.framework_identity.expected_digests(),backend='jittor',device='cpu',upstream_commit=lock['commit'],exit_code=0,
                collection_errors=[],fallback_before=0,fallback_after=0,collected=[node],
                upstream_runtime_files_sha256=json.loads((ROOT/'upstream/runtime-wheel.json').read_text())['files'],
                versions={'transformers':lock['version'],config['package']:config['version'],'jittor':config['framework_source']['version'],'jittor-compat':config['framework_source']['version']},tensor_device='cpu',hardware='test CPU',
                runtime_files_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/config['module']).rglob('*.py')},
                framework_source_commit=config['framework_source']['commit'],
                compat_source_commit=config['framework_source'].get('compat_commit',config['framework_source']['commit']),
                reports=[dict(nodeid=node,when=stage,outcome='passed',wasxfail=None) for stage in ('setup','call','teardown')])
    return record,case,lock


@pytest.mark.parametrize('fault',['skip','xfail','teardown','collect-only','fallback','device','source','version'])
def test_incomplete_or_foreign_evidence_cannot_grant_support(fault):
    record,case,lock=passing_record()
    if fault=='skip':record['reports'][1]['outcome']='skipped'
    elif fault=='xfail':record['reports'][1]['wasxfail']='expected'
    elif fault=='teardown':record['reports'][2]['outcome']='failed'
    elif fault=='collect-only':record['reports']=[]
    elif fault=='fallback':record['fallback_after']=1
    elif fault=='device':record['device']='cuda'
    elif fault=='source':record['upstream_commit']='b'*40
    elif fault=='version':record['versions']={}
    with pytest.raises(ValueError):support_matrix.validate_evidence(record,case,'cpu',lock)


def test_complete_evidence_is_bounded_to_executed_nodes():
    record,case,lock=passing_record()
    assert support_matrix.validate_evidence(record,case,'cpu',lock)==record['collected']


def test_result_paths_cannot_overwrite_or_pollute_checkout(tmp_path):
    path=tmp_path/'result.json';path.write_text('{}')
    with pytest.raises(FileExistsError):_runtime.outside_output(path)
    with pytest.raises(ValueError):_runtime.outside_output(ROOT/'result.json')


def test_unknown_official_path_is_rejected():
    lock=json.loads((ROOT/'upstream/lock.json').read_text())
    with pytest.raises(ValueError):run_upstream_tests.select_nodes(lock,'smoke',['../tests/test_contracts.py'])


def test_lazy_results_survive_until_synchronization():
    import weakref
    refs=[]
    class Lazy:pass
    def step():
        result=Lazy();refs.append(weakref.ref(result));return result
    def sync():
        if refs and len(refs)>seen[0]:
            assert refs[-1]() is not None
            seen[0]=len(refs)
    seen=[0]
    _measure.measure(step,sync,2,3)
    assert seen==[5] and all(ref() is None for ref in refs)

@pytest.mark.parametrize('outcome,xfail',[('skipped',None),('passed','expected'),('failed',None)])
def test_runner_rejects_all_skip_or_xfail(outcome,xfail):
    assert not run_upstream_tests.has_passing_call([dict(when='setup',outcome='passed'),dict(when='call',outcome=outcome,wasxfail=xfail)])


def test_missing_teardown_cannot_grant_support():
    record,case,lock=passing_record();record['reports'].pop()
    with pytest.raises(ValueError,match='teardown'):
        support_matrix.validate_evidence(record,case,'cpu',lock)

@pytest.mark.parametrize('fault',['placement','hardware','core-version','runtime-hash'])
def test_device_source_and_framework_identity_are_bound(fault):
    record,case,lock=passing_record()
    if fault=='placement':record['tensor_device']='cuda:0'
    elif fault=='hardware':record['hardware']=''
    elif fault=='core-version':record['versions']['jittor']='wrong'
    elif fault=='runtime-hash':record['runtime_files_sha256']={}
    with pytest.raises(ValueError):support_matrix.validate_evidence(record,case,'cpu',lock)


def test_official_capabilities_refresh_without_promoting_or_erasing():
    import feature_inventory
    _,catalog=upstream_inventory.check()
    scope=json.loads((ROOT/'support/scope.json').read_text())
    fresh=feature_inventory.refresh(scope,catalog)
    assert fresh==scope and len(fresh['upstream_features'])>100
    row=fresh['upstream_features'][0]
    row['limitations']='Explicitly reviewed limitation'
    row['backends']['cpu']={'status':'bounded_pass','run_id':'keep-me'}
    updated=feature_inventory.refresh(fresh,catalog)
    assert updated['upstream_features'][0]['backends']['cpu']['run_id']=='keep-me'
    assert updated['upstream_features'][0]['limitations']==row['limitations']
    fresh['upstream_features'].pop()
    restored=feature_inventory.refresh(fresh,catalog)
    assert all(c['status']=='unverified' for c in restored['upstream_features'][-1]['backends'].values())
    assert restored!=fresh


def test_disappearing_capability_needs_explicit_review():
    import feature_inventory
    _,catalog=upstream_inventory.check()
    scope=json.loads((ROOT/'support/scope.json').read_text())
    scope['upstream_features'].append(dict(id='upstream:removed'))
    with pytest.raises(ValueError,match='disappeared'):
        feature_inventory.refresh(scope,catalog)


def test_official_capability_claim_uses_existing_evidence_gate():
    scope=json.loads((ROOT/'support/scope.json').read_text())
    results=json.loads((ROOT/'support/results.json').read_text())
    lock,_=upstream_inventory.check()
    scope['upstream_features'][0]['backends']['cpu']={'status':'bounded_pass','run_id':'invented'}
    with pytest.raises(ValueError,match='execution record'):
        support_matrix.validate(scope,results,lock)


def test_generated_matrix_displays_capability_limitations():
    scope=json.loads((ROOT/'support/scope.json').read_text())
    results=json.loads((ROOT/'support/results.json').read_text())
    lock,catalog=upstream_inventory.check()
    row=scope['upstream_features'][0].copy()
    row['group']='examples'
    row['limitations']='requires explicit review'
    scope['upstream_features'].append(row)
    for english in (False,True):
        assert 'requires explicit review' in support_matrix.render_details(scope,results,lock,catalog,english)


@pytest.mark.parametrize('field',['sources','discovery_ids'])
def test_accepted_capability_source_changes_require_evidence_review(field):
    import feature_inventory
    _,catalog=upstream_inventory.check()
    scope=json.loads((ROOT/'support/scope.json').read_text())
    row=scope['upstream_features'][0]
    row['backends']['cpu']={'status':'bounded_pass','run_id':'existing'}
    row[field]=['previous source identity']
    with pytest.raises(ValueError,match='Accepted capability sources changed'):
        feature_inventory.refresh(scope,catalog)


@pytest.mark.parametrize('status',['unsupported','partial','supported','invented'])
def test_unknown_capability_status_cannot_render_as_unverified(status):
    scope=json.loads((ROOT/'support/scope.json').read_text())
    results=json.loads((ROOT/'support/results.json').read_text())
    lock,_=upstream_inventory.check()
    scope['upstream_features'][0]['backends']['cpu']={'status':status}
    with pytest.raises(ValueError,match='invalid support status'):
        support_matrix.validate(scope,results,lock)


@pytest.mark.parametrize('english',[False,True])
def test_matrix_starts_with_tests_and_defines_acceptance_depth(english):
    scope=json.loads((ROOT/'support/scope.json').read_text())
    results=json.loads((ROOT/'support/results.json').read_text())
    lock,catalog=upstream_inventory.check()
    text=support_matrix.render_details(scope,results,lock,catalog,english)
    first='Unit tests and current acceptance' if english else '单测与当前验收'
    contracts='Acceptance criteria' if english else '验收标准'
    inventory='Tests and examples' if english else '单测与示例'
    assert text.index("## "+first)<text.index("## "+contracts)<text.index("## "+inventory)
    assert text.split('## ')[1].startswith(first)
    for required in ('L1','L2','L3','L4','atol/rtol','NaN/Inf','bounded_pass','fallback'):
        assert required in text
    assert ('all relevant input and parameter gradients' if english else '全部相关输入梯度与参数梯度') in text
    assert ('evidence is pending at the required depth' if english else '所需深度的证据待完成') in text
    assert ('optimizer-state trajectories' if english else '优化器状态轨迹') in text
    assert ('layered training acceptance' if english else '分层训练验收') in text
    assert ('joint hard gates' if english else '共同设门槛') in text


def test_support_discovery_excludes_internal_symbols_and_helpers():
    import feature_inventory
    catalog={'entries':[{'id':kind+source,'kind':kind,'source':source,'runnable':runnable} for kind,source,runnable in [('test_module','tests/models/foo/test_foo.py',False),('example','examples/a/run.py',True),('example','examples/b/run.py',True),('example','examples/helper.py',False),('documentation','docs/run.md',True),('static_registry','src/map.py',True)]]}
    rows=feature_inventory.discover(catalog)
    assert [row['sources'][0] for row in rows]==['tests/models/foo/test_foo.py','examples/a/run.py','examples/b/run.py']
    assert len({row['id'] for row in rows})==3


def test_test_summary_never_promotes_one_pass_to_all():
    import feature_inventory
    _,catalog=upstream_inventory.check()
    scope=feature_inventory.refresh({'cases':[]},catalog)
    rows=[r for r in scope['upstream_features'] if r['group']=='tests']
    lock={'repository':'https://example.invalid','commit':'abc'}
    initial='\n'.join(feature_inventory.sections(scope,lock,True))
    assert '| [Unit tests](testing.en.md) | Unverified' in initial
    assert not any('](' in line and '/tests/' in line for line in initial.splitlines())
    rows[0]['backends']['cpu']={'status':'bounded_pass','hardware':'CPU'}
    assert '| [Unit tests](testing.en.md) | Partial' in '\n'.join(feature_inventory.sections(scope,lock,True))
    for row in rows:row['backends']['cpu']={'status':'bounded_pass','hardware':'CPU'}
    assert '| [Unit tests](testing.en.md) | Partial' in '\n'.join(feature_inventory.sections(scope,lock,True))


def test_example_task_grouping_keeps_semantic_boundaries_and_bounded_claims():
    from feature_inventory import example_task,sections,BACKENDS
    assert example_task('examples/pytorch/summarization/run_a.py')==('examples/pytorch/summarization','tree')
    assert example_task('examples/pytorch/text-classification/run_b.py')==('examples/pytorch/text-classification','tree')
    assert example_task('examples/3D_parallel.py')==('examples/3D_parallel.py','blob')
    rows=[dict(group='examples',sources=['examples/pytorch/summarization/'+name],backends={d:{'status':'unverified'} for d in BACKENDS}) for name in ['run_a.py','run_b.py']]
    scope={'upstream_features':rows};lock={'repository':'https://example.invalid','commit':'abc'}
    text='\n'.join(sections(scope,lock,True))
    assert text.count('/tree/abc/examples/pytorch/summarization)')==1
    assert 'run_a.py' not in text and 'run_b.py' not in text
    for row in rows:row['backends']['cpu']={'status':'bounded_pass'}
    assert '/tree/abc/examples/pytorch/summarization) | Partial' in '\n'.join(sections(scope,lock,True))


def test_representative_configuration_does_not_require_all_models():
    scope=json.loads((ROOT/'support/scope.json').read_text())
    results=json.loads((ROOT/'support/results.json').read_text())
    lock,catalog=upstream_inventory.check()
    text=support_matrix.render_details(scope,results,lock,catalog,True)
    assert 'The selected configuration defines the acceptance scope' in text
    assert 'Other configurations remain unverified' in text

@pytest.mark.parametrize('mutation',['added','missing','changed'])
def test_installed_upstream_inventory_detects_changes(tmp_path,mutation):
    path=tmp_path/'module.py';path.write_text('original')
    before=_runtime.upstream_payload(tmp_path)
    if mutation=='added':(tmp_path/'extra.py').write_text('extra')
    elif mutation=='missing':path.unlink()
    else:path.write_text('modified')
    assert _runtime.upstream_payload(tmp_path)!=before

def test_installed_upstream_symlink_rejected(tmp_path):
    (tmp_path/'module.py').write_text('source');(tmp_path/'alias.py').symlink_to(tmp_path/'module.py')
    with pytest.raises(RuntimeError,match='symlink'):_runtime.upstream_payload(tmp_path)

def test_official_runner_preserves_configuration_and_required_plugins():
    source=(ROOT/'tools/run_upstream_tests.py').read_text()
    assert "'-c','pyproject.toml'" in source
    assert "'-p','xdist.plugin'" in source and "'-p','pytest_env.plugin'" in source
    assert 'addopts=' not in source
    assert "shutil.copytree(snapshot/'tests',stage/'tests')" in source
    assert "sys.path.insert(0,str(snapshot))" not in source

@pytest.mark.parametrize('mutation',['version','added','missing'])
def test_evidence_binds_complete_installed_upstream(mutation):
    record,case,lock=passing_record()
    if mutation=='version':record['versions']['transformers']='0.0.0'
    elif mutation=='added':record['upstream_runtime_files_sha256']['extra.py']='bad'
    else:record['upstream_runtime_files_sha256'].pop(next(iter(record['upstream_runtime_files_sha256'])))
    with pytest.raises(ValueError,match='installed upstream'):support_matrix.validate_evidence(record,case,'cpu',lock)

@pytest.mark.parametrize('mutation',['added','missing','changed'])
def test_framework_payload_changes_are_detected(tmp_path,mutation,monkeypatch):
    import framework_identity
    import types
    package=tmp_path/'installed/jittor';package.mkdir(parents=True)
    p=package/'kernel.cc';p.write_text('original')
    expected=framework_identity.payload(package)
    (tmp_path/'support').mkdir()
    (tmp_path/'support/framework-runtime.json').write_text(json.dumps({'jittor':{'commit':'fixed','files':expected}}))
    monkeypatch.setattr(framework_identity,'ROOT',tmp_path)
    monkeypatch.setattr(framework_identity.metadata,'distribution',lambda _:types.SimpleNamespace(locate_file=lambda _:package))
    assert framework_identity.verify({'jittor':'fixed'})
    if mutation=='added':(package/'extra.py').write_text('unexpected')
    elif mutation=='missing':p.unlink()
    else:p.write_text('changed')
    with pytest.raises(RuntimeError,match='added, missing or changed'):framework_identity.verify({'jittor':'fixed'})


def test_top_level_workloads_and_shell_variants_are_in_task_inventory():
    import feature_inventory
    lock,catalog=upstream_inventory.check()
    rows=feature_inventory.discover(catalog)
    sources={row['sources'][0] for row in rows if row['group']=='examples'}
    assert {'examples/pytorch/context_parallel.py','examples/quantization/custom_quantization.py',
            'examples/pytorch/multiple-choice/run_no_trainer.sh','examples/pytorch/token-classification/run.sh'} <= sources
    assert not any(p.startswith('examples/modular-transformers/') for p in sources)
    assert feature_inventory.example_task('examples/pytorch/context_parallel.py')==('examples/pytorch/context_parallel.py','blob')


def test_helper_definitions_do_not_become_top_level_workloads(tmp_path):
    path=tmp_path/'helper.py';path.write_text('def helper():\n    model.train()\n')
    assert not upstream_inventory.runnable_example(path)


def test_root_examples_keep_independent_task_boundaries():
    import feature_inventory as fi
    import validation_report as vr
    prefix = 'examples/pytorch/'
    for file in ('context_parallel.py', 'xla_spawn.py'):
        assert fi.example_task(prefix + file) == (prefix + file, 'blob')
        assert vr.task_key(prefix + file) == fi.example_task(prefix + file)
    for file in ('continuous_batching.py', 'continuous_batching_simple.py',
                 'transformers_serve_cb_eval_job.py'):
        assert vr.task_key(prefix + file) == (prefix + 'continuous_batching.py', 'blob')
    assert vr.task_key(prefix + 'new_scenario.py') == (prefix + 'new_scenario.py', 'blob')


def test_complete_example_task_membership_and_parallel_variants():
    import validation_report as vr
    import json
    scope=json.loads((ROOT/'support/scope.json').read_text())
    names=json.loads((ROOT/'support/tasks.json').read_text())
    lock=json.loads((ROOT/'upstream/lock.json').read_text())
    tasks=vr.make_tasks(scope,lock,names)[1:]
    expected=[r['id'] for r in scope['upstream_features'] if r['group']=='examples']
    assigned=[r['id'] for t in tasks for r in t['cases']]
    assert sorted(assigned)==sorted(expected)
    assert len(assigned)==len(set(assigned))
    parallel=next(t for t in tasks if t['id']=='examples/3D_parallel.py')
    assert {r['sources'][0] for r in parallel['cases']}=={'examples/3D_parallel.py','examples/pytorch/3d_parallel_checks.py'}
    assert list(names)[:4]==['examples/pytorch/text-generation','examples/pytorch/language-modeling','examples/pytorch/continuous_batching.py','examples/quantization']


def _l2_scope_and_record(case_id='official:example:examples/demo/run.py'):
    import hashlib
    import framework_identity
    config=json.loads((ROOT/'compatibility.json').read_text())
    wheel=json.loads((ROOT/'upstream/runtime-wheel.json').read_text())
    payload=hashlib.sha256(json.dumps(wheel['files'],sort_keys=True,
                                      separators=(',',':')).encode()).hexdigest()
    scope={'cases':[{'id':case_id,'official_paths':[],
                     'backends':{d:{'status':'unverified'} for d in support_matrix.DEVICES}}],
           'upstream_features':[]}
    record={'schema_version':1,'task':'demo','case_id':case_id,'level':'L2',
            'backend_pair':['torch','jittor'],'device':'cpu','dtype':'float32','seed':0,
            'tolerances':{'atol':1e-4,'rtol':1e-3},
            'max_abs_diff_outputs':1e-6,'max_rel_diff_outputs':1e-5,
            'passed':True,'versions':{'transformers':wheel['version'],
                                     'jittor-transformers':config['version']},
            'upstream_commit':json.loads((ROOT/'upstream/lock.json').read_text())['commit'],
            'reference':{'upstream_payload_sha256':payload},
            'candidate':{'framework_payload_sha256':framework_identity.expected_digests(),
                         'framework_source_commit':config['framework_source']['commit'],
                         'compat_source_commit':config['framework_source'].get(
                             'compat_commit',config['framework_source']['commit'])}}
    return scope,record


def test_l2_level_requires_a_comparison_record():
    scope,_=_l2_scope_and_record()
    scope['cases'][0]['backends']['cpu']={'status':'bounded_pass','level':'L2'}
    lock,_=upstream_inventory.check()
    with pytest.raises(ValueError,match='comparison record'):
        support_matrix.validate_l2(scope,{},lock)


def test_l2_record_binds_payloads_and_must_pass():
    scope,record=_l2_scope_and_record()
    lock,_=upstream_inventory.check()
    scope['cases'][0]['backends']['cpu']={'status':'bounded_pass','level':'L2','l2_run_id':'l2:x'}
    support_matrix.validate_l2(scope,{'l2_checks':{'l2:x':record}},lock)
    for field,value,match in (
            ('passed',False,'did not pass'),
            ('reference',{'upstream_payload_sha256':'bad'},'upstream payload'),
            ('candidate',{'framework_payload_sha256':'bad'},'framework payload')):
        broken=copy.deepcopy(record);broken[field]=value
        with pytest.raises(ValueError,match=match):
            support_matrix.validate_l2(scope,{'l2_checks':{'l2:x':broken}},lock)


def test_failed_l2_is_recorded_as_a_finding_not_evidence():
    scope,_=_l2_scope_and_record()
    lock,_=upstream_inventory.check()
    scope['cases'][0]['backends']['cpu']={'status':'bounded_pass','l2_failure_id':'l2:x'}
    failure={'case_id':'official:example:examples/demo/run.py','device':'cpu',
             'passed':False,'error':'frontend API gap'}
    support_matrix.validate_l2(scope,{'l2_failures':{'l2:x':failure}},lock)
    scope['cases'][0]['backends']['cpu']['level']='L2'
    with pytest.raises(ValueError,match='requires a comparison record'):
        support_matrix.validate_l2(scope,{'l2_failures':{'l2:x':failure}},lock)
    scope['cases'][0]['backends']['cpu']={'status':'bounded_pass','l2_failure_id':'l2:x'}
    with pytest.raises(ValueError,match='finding has no record'):
        support_matrix.validate_l2(scope,{},lock)


def test_unreferenced_l2_records_are_rejected():
    scope,record=_l2_scope_and_record()
    lock,_=upstream_inventory.check()
    with pytest.raises(ValueError,match='Unreferenced L2'):
        support_matrix.validate_l2(scope,{'l2_checks':{'l2:x':record}},lock)


def test_task_remains_partial_until_its_evidenced_level_matches_the_l2_target():
    from validation_report import case_status, status

    case = {'backends': {'cpu': {'status': 'bounded_pass', 'level': 'L1',
                                 'required_level': 'L2'},
                         'cuda': {'status': 'bounded_pass', 'level': 'L2',
                                  'required_level': 'L2'}}}
    assert case_status(case, 'cpu') == 'partial'
    assert status([case], 'cpu') == 'partial'
    assert status([case], 'cuda') == 'verified'
    case['backends']['cpu'] = support_matrix.official_execution_claim(
        case['backends']['cpu'], 'updated-run', 'CPU', ['tests/demo.py::test_demo'])
    assert case['backends']['cpu']['run_id'] == 'updated-run'
    assert status([case], 'cpu') == 'partial'
    case['backends']['cpu'].update(level='L2', l2_run_id='comparison')
    case['backends']['cpu'] = support_matrix.official_execution_claim(
        case['backends']['cpu'], 'final-run', 'CPU', ['tests/demo.py::test_demo'])
    assert case['backends']['cpu']['l2_run_id'] == 'comparison'
    assert status([case], 'cpu') == 'verified'


def test_multi_rank_workflow_validation_and_aggregation():
    import run_official_example as roe

    roe.validate_multi_rank_args(1, 'single')
    roe.validate_multi_rank_args(2, 'torchrun')
    roe.validate_multi_rank_args(2, 'jittor')
    with pytest.raises(ValueError):
        roe.validate_multi_rank_args(0, 'single')
    with pytest.raises(ValueError):
        roe.validate_multi_rank_args(1, 'torchrun')
    with pytest.raises(ValueError):
        roe.validate_multi_rank_args(2, 'single')

    cmd_tr = roe.build_launcher_command('torchrun', 2, 'cuda', Path('/tmp/runner.py'), ['--_worker-config', '/tmp/w.json'])
    assert 'torch.distributed.run' in cmd_tr and '--nproc-per-node' in cmd_tr
    cmd_jt = roe.build_launcher_command('jittor', 2, 'cuda', Path('/tmp/runner.py'), ['--_worker-config', '/tmp/w.json'], log_dir='/tmp/jlogs')
    assert 'jittor.distributed.launch' in cmd_jt and '--keep-visible-devices' in cmd_jt and '--log-dir' in cmd_jt

    def rank_rec(rank, device_str, **overrides):
        rec = dict(
            rank=rank,
            backend='jittor',
            device='cuda',
            tensor_device=device_str,
            hardware='NVIDIA GeForce RTX 4090',
            script='examples/pytorch/context_parallel.py',
            script_sha256='a' * 64,
            upstream_commit='u' * 40,
            upstream_payload_sha256='p' * 64,
            framework_source_commit='f' * 40,
            compat_source_commit='f' * 40,
            framework_payload_sha256={'jittor': '1', 'jittor-compat': '2'},
            runtime_files_sha256={'jittor_transformers/__init__.py': '3'},
            versions={'transformers': '5.9.0', 'torch': '2.0.2', 'jittor': '2.0.2', 'jittor-compat': '2.0.2'},
            torch_namespace_owned=True,
            native_torch_modules=[],
            fallback_before=0,
            fallback_after=0,
            exit_code=0,
            error=None,
        )
        rec.update(overrides)
        return rec

    base = dict(schema_version=1, kind='workflow', case='official:example:examples/pytorch/context_parallel.py',
                script='examples/pytorch/context_parallel.py', script_sha256='a' * 64,
                command=['torchrun', '--nproc_per_node', '2', '--standalone', 'examples/pytorch/context_parallel.py'])
    merged = roe.aggregate_rank_records([rank_rec(1, 'cuda:1'), rank_rec(0, 'cuda:0')], 2, 'torchrun', base)
    assert merged['world_size'] == 2 and merged['launcher'] == 'torchrun'
    assert merged['per_rank_devices'] == ['cuda:0', 'cuda:1']
    assert merged['fallback_before'] == 0 and merged['fallback_after'] == 0

    with pytest.raises(RuntimeError, match='Expected 2 rank'):
        roe.aggregate_rank_records([rank_rec(0, 'cuda:0')], 2, 'torchrun', base)
    with pytest.raises(RuntimeError, match='exit_code=1'):
        roe.aggregate_rank_records([rank_rec(0, 'cuda:0'), rank_rec(1, 'cuda:1', exit_code=1)], 2, 'torchrun', base)
    with pytest.raises(RuntimeError, match='backend fallback'):
        roe.aggregate_rank_records([rank_rec(0, 'cuda:0'), rank_rec(1, 'cuda:1', fallback_after=1)], 2, 'torchrun', base)
    with pytest.raises(RuntimeError, match='differs from rank 0'):
        roe.aggregate_rank_records([rank_rec(0, 'cuda:0'), rank_rec(1, 'cuda:1', upstream_payload_sha256='z' * 64)], 2, 'torchrun', base)
