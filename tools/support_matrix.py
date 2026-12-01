"""Render one bilingual support table from source-bound execution records."""
import argparse
import hashlib
import json
from pathlib import Path
from upstream_inventory import check, ROOT
from feature_inventory import refresh, sections
import framework_identity

DEVICES=('cpu','cuda','rocm','ascend')

TENSOR_DEVICES={'ascend':'npu'}
def tensor_device_matches(value,device):
    return bool(value) and value.split(':')[0]==TENSOR_DEVICES.get(device,device)

def validate_evidence(record, case, device, lock):
    if record.get('backend')!='jittor' or record.get('device')!=device:
        raise ValueError('evidence backend/device differs from claim')
    if record.get('upstream_commit')!=lock['commit']:
        raise ValueError('evidence has a different upstream commit')
    if record.get('framework_payload_sha256')!=framework_identity.expected_digests():raise ValueError('framework runtime payload differs')
    config=json.loads((ROOT/'compatibility.json').read_text())
    wheel=json.loads((ROOT/'upstream/runtime-wheel.json').read_text())
    if record.get('versions',{}).get('transformers')!=wheel['version'] or record.get('upstream_runtime_files_sha256')!=wheel['files']:
        raise ValueError('installed upstream version or complete payload differs')
    if record.get('compat_source_commit')!=config['framework_source'].get('compat_commit',config['framework_source']['commit']):raise ValueError('compat source differs')
    if record.get('framework_source_commit')!=config['framework_source']['commit']:
        raise ValueError('framework source differs from the declared integration')
    if record.get('versions',{}).get(config['package'])!=config['version']:
        raise ValueError('integration package version differs')
    for name in ('jittor','jittor-compat'):
        if record.get('versions',{}).get(name)!=config['framework_source']['version']:
            raise ValueError('framework package version differs')
    expected={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/config['module']).rglob('*.py')}
    if record.get('runtime_files_sha256')!=expected:
        raise ValueError('integration source hashes differ')
    if not tensor_device_matches(record.get('tensor_device',''),device) or not record.get('hardware'):
        raise ValueError('measured device or hardware identity differs')
    if record.get('exit_code')!=0 or record.get('collection_errors'):
        raise ValueError('evidence did not complete successfully')
    if record.get('fallback_before') is None or record.get('fallback_after')!=record['fallback_before']:
        raise ValueError('evidence has no verified zero-fallback interval')
    if any(r['outcome']!='passed' or r.get('wasxfail') for r in record.get('reports',[])):
        raise ValueError('skips, failures and expected failures cannot grant acceptance')
    calls={r['nodeid'] for r in record.get('reports',[]) if r['when']=='call' and r['outcome']=='passed'}
    selected=set(record.get('collected',[]))
    if not selected or calls!=selected:
        raise ValueError('collected and passing nodes differ')
    for node in selected:
        phases=[r['when'] for r in record['reports'] if r['nodeid']==node]
        if sorted(phases)!=['call','setup','teardown']:
            raise ValueError('each node requires successful setup, call and teardown')
    prefixes=case['official_paths']
    if not prefixes or any(not any(n.split('::',1)[0]==p for p in prefixes) for n in selected):
        raise ValueError('executed nodes do not belong to this scenario')
    if not record.get('versions') or not record.get('tensor_device'):
        raise ValueError('runtime identity is missing')
    return sorted(calls)


def official_execution_claim(previous, run_id, hardware, nodes):
    """Refresh L1 execution while keeping separate L2 and workflow evidence."""
    claim = dict(status='bounded_pass', run_id=run_id, hardware=hardware, test_nodes=nodes)
    for key in ('level', 'required_level', 'l2_run_id', 'l2_failure_id',
                'workflow_run_id', 'workflow_hardware',
                'historical_run_id', 'historical_l2_run_id'):
        if key in previous:
            claim[key] = previous[key]
    return claim


def validate_workflow_evidence(run, case, device, lock):
    """Verify one official example script execution against locked payloads."""
    config = json.loads((ROOT / 'compatibility.json').read_text())
    wheel = json.loads((ROOT / 'upstream/runtime-wheel.json').read_text())
    expected_upstream = _canonical_digest(wheel['files'])
    expected_compat = config['framework_source'].get('compat_commit', config['framework_source']['commit'])
    if run.get('case') != case['id'] or run.get('backend') != 'jittor' or run.get('device') != device:
        raise ValueError('workflow evidence backend, device or case differs from claim')
    if run.get('exit_code') != 0:
        raise ValueError('workflow evidence did not complete successfully')
    script = run.get('script')
    if not script or script not in case.get('sources', []):
        raise ValueError('workflow evidence script does not belong to this scenario')
    if script not in lock.get('files', {}) or run.get('script_sha256') != lock['files'][script]:
        raise ValueError('workflow evidence script bytes differ from upstream/lock.json')
    if not run.get('command'):
        raise ValueError('workflow evidence lacks executed command')
    if run.get('torch_namespace_owned') is not True or run.get('native_torch_modules'):
        raise ValueError('workflow evidence lacks verified Jittor torch namespace ownership')
    versions = run.get('versions') or {}
    if not str(versions.get('torch', '')).startswith('2.0.'):
        raise ValueError('workflow evidence recorded non-Jittor torch version')
    if versions.get('transformers') != wheel['version'] or run.get('upstream_payload_sha256') != expected_upstream:
        raise ValueError('workflow evidence upstream version or complete payload differs')
    if run.get('upstream_commit') != lock['commit']:
        raise ValueError('workflow evidence has a different upstream commit')
    if run.get('framework_payload_sha256') != framework_identity.expected_digests():
        raise ValueError('workflow framework runtime payload differs')
    if run.get('framework_source_commit') != config['framework_source']['commit']:
        raise ValueError('workflow framework source differs from declared integration')
    if run.get('compat_source_commit') != expected_compat:
        raise ValueError('workflow compat source differs')
    if versions.get(config['package']) != config['version']:
        raise ValueError('workflow integration package version differs')
    for name in ('jittor', 'jittor-compat'):
        if versions.get(name) != config['framework_source']['version']:
            raise ValueError('workflow framework package version differs')
    expected_rt = {
        str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in (ROOT / config['module']).rglob('*.py')
    }
    if run.get('runtime_files_sha256') != expected_rt:
        raise ValueError('workflow integration source hashes differ')
    if not tensor_device_matches(run.get('tensor_device', ''), device) or not run.get('hardware'):
        raise ValueError('workflow measured device or hardware identity differs')
    if run.get('fallback_before') is None or run.get('fallback_after') != run['fallback_before']:
        raise ValueError('workflow evidence has no verified zero-fallback interval')
    return script


def validate(scope, results, lock):
    for case in scope['cases']+scope.get('upstream_features',[]):
        if any(path not in lock['files'] or not path.startswith('tests/') for path in case['official_paths']):
            raise ValueError('Unknown original test mapping')
        if set(case['backends'])!=set(DEVICES):
            raise ValueError('scenario must list every hardware backend')
        for device,claim in case['backends'].items():
            if claim['status'] not in ('unverified','bounded_pass','blocked','not_applicable'):
                raise ValueError('invalid support status')
            if claim['status']=='not_applicable':
                if not (claim.get('scope') or case.get('limitations')):
                    raise ValueError('not applicable status requires a reason')
                continue
            if claim['status']=='blocked':
                if not claim.get('scope'):
                    raise ValueError('blocked status requires a reason')
                continue
            if claim['status']=='bounded_pass':
                if claim.get('workflow'):
                    # Representative workflow executions (the documented example
                    # under the installed runtime) are recorded separately from
                    # official pytest evidence and bind the same locked identity.
                    run=results.get('workflow_runs',{}).get(claim.get('run_id'))
                    if run is None:
                        raise ValueError('workflow claim has no execution record')
                    validate_workflow_evidence(run,case,device,lock)
                    if claim.get('hardware')!=run['hardware']:
                        raise ValueError('workflow claim hardware differs from the record')
                    continue
                if claim.get('workflow_run_id'):
                    wrun=results.get('workflow_runs',{}).get(claim['workflow_run_id'])
                    if wrun is None:
                        raise ValueError('workflow_run_id has no execution record')
                    validate_workflow_evidence(wrun,case,device,lock)
                    if claim.get('workflow_hardware') and claim['workflow_hardware']!=wrun['hardware']:
                        raise ValueError('workflow claim hardware differs from the record')
                run=results['official_runs'].get(claim.get('run_id'))
                if run is None:
                    raise ValueError('accepted claim has no execution record')
                nodes=validate_evidence(run,case,device,lock)
                if nodes!=claim.get('test_nodes') or claim.get('hardware')!=run['hardware']:
                    raise ValueError('claim exceeds evidence or hardware identity is missing')
    validate_l2(scope,results,lock)

def _canonical_digest(mapping):
    return hashlib.sha256(json.dumps(mapping,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def validate_l2(scope,results,lock):
    """Bind each declared L2 claim to a passed independent-oracle comparison."""
    checks=results.get('l2_checks',{})
    config=json.loads((ROOT/'compatibility.json').read_text())
    wheel=json.loads((ROOT/'upstream/runtime-wheel.json').read_text())
    expected_upstream=_canonical_digest(wheel['files'])
    expected_framework=framework_identity.expected_digests()
    expected_compat=config['framework_source'].get('compat_commit',config['framework_source']['commit'])
    bound=set()
    for case in scope['cases']+scope.get('upstream_features',[]):
        for device,claim in case['backends'].items():
            if 'required_level' in claim and (claim['required_level'] != 'L2'
                    or claim.get('level') not in ('L1','L2') or claim.get('status') != 'bounded_pass'):
                raise ValueError('an L2 target requires bounded execution evidence at L1 or L2')
            if claim.get('level')=='L2' and not claim.get('l2_run_id'):
                raise ValueError('L2 level requires a comparison record')
            if claim.get('l2_run_id') and claim.get('l2_failure_id'):
                raise ValueError('a claim cannot carry both L2 evidence and an L2 finding')
            failure_id=claim.get('l2_failure_id')
            if failure_id:
                failure=(results.get('l2_failures') or {}).get(failure_id)
                if failure is None:
                    raise ValueError('L2 finding has no record')
                if failure_id in bound:
                    raise ValueError('L2 finding is bound to more than one scenario')
                bound.add(failure_id)
                if failure.get('case_id')!=case['id'] or failure.get('device')!=device:
                    raise ValueError('L2 finding belongs to another scenario or device')
                if failure.get('passed') is not False:
                    raise ValueError('L2 finding record is not a failure')
                if claim.get('level')=='L2':
                    raise ValueError('a failed L2 comparison cannot claim L2')
                continue
            run_id=claim.get('l2_run_id')
            if not run_id:
                continue
            record=checks.get(run_id)
            if record is None:
                raise ValueError('L2 claim has no comparison record')
            if run_id in bound:
                raise ValueError('L2 record is bound to more than one scenario')
            bound.add(run_id)
            if record.get('case_id')!=case['id']:
                raise ValueError('L2 record belongs to another scenario')
            if record.get('device')!=device or record.get('backend_pair')!=['torch','jittor']:
                raise ValueError('L2 backend pair or device differs from the claim')
            if record.get('passed') is not True:
                raise ValueError('L2 comparison did not pass')
            if record.get('upstream_commit')!=lock['commit']:
                raise ValueError('L2 comparison used a different upstream commit')
            reference=record.get('reference',{})
            candidate=record.get('candidate',{})
            if reference.get('upstream_payload_sha256')!=expected_upstream:
                raise ValueError('L2 oracle upstream payload differs from the locked wheel')
            if candidate.get('framework_payload_sha256')!=expected_framework:
                raise ValueError('L2 candidate framework payload differs from the locked integration')
            if candidate.get('framework_source_commit')!=config['framework_source']['commit']:
                raise ValueError('L2 candidate framework source differs')
            if candidate.get('compat_source_commit')!=expected_compat:
                raise ValueError('L2 candidate compat source differs')
            if record.get('versions',{}).get('transformers')!=wheel['version']:
                raise ValueError('L2 upstream version differs')
            if record.get('versions',{}).get('jittor-transformers')!=config['version']:
                raise ValueError('L2 integration package version differs')
            tolerances=record.get('tolerances') or {}
            if tolerances.get('exact'):
                pass
            elif not (isinstance(tolerances.get('atol'),(int,float))
                      and isinstance(tolerances.get('rtol'),(int,float))):
                raise ValueError('L2 record lacks a declared tolerance')
            for field in ('max_abs_diff_outputs','max_rel_diff_outputs'):
                if not isinstance(record.get(field),(int,float)):
                    raise ValueError('L2 record lacks measured differences')
    if (set(checks)|set(results.get('l2_failures') or {}))-bound:
        raise ValueError('Unreferenced L2 comparison records: '+', '.join(sorted(
            (set(checks)|set(results.get('l2_failures') or {}))-bound)))

def acceptance_criteria(english=False):
    if english:
        return [
            '## Acceptance criteria and status meanings', '',
            '**Unverified** means evidence is pending at the required depth. **Failure** means an executed check violated its stated assertion. **Blocked** means a prerequisite prevented execution. **Not applicable** requires a scenario-specific reason (for example, no backward requirement for a pure inference claim).', '',
            '| Depth | Required evidence |', '|---|---|',
            '| Host | Tool, fixture, metadata and package contracts only; no numerical or device acceptance. |',
            '| L1: execution | The actual official API completes without errors on the claimed device. |',
            '| L2: numerical agreement | An independent native PyTorch reference uses the same upstream version, checkpoint, all parameters and buffers, inputs, seed, dtype and device. Compare forward outputs/logits/loss as applicable; metrics require outputs and accumulated state. Differentiable/training claims also compare all relevant input and parameter gradients, including matching None/zero/NaN/Inf semantics. Declare per-dtype atol/rtol; agreement need not be bitwise equality. Inference-only backward may be not applicable with a reason. |',
            '| L3: training | L2 plus [layered training acceptance](training-quality.en.md): same-state complete computation, independent optimizer and independent sustained quality are joint hard gates; free parameter and optimizer-state trajectories remain attribution evidence with original differences retained. Save/reload continuation retains its separate original assertions wherever claimed. A single forward/backward or decreasing loss alone is insufficient. |',
            '| L4: performance | Correctness at the required depth plus realistic workload sizes, synchronized warm measurements, peak memory, independent baselines and declared acceptance thresholds. Merely recording timings is insufficient. |', '',
            '**Every applicable level requires device placement and zero fallback.** Compare CPU with native CPU; CUDA, ROCm and Ascend each need separate evidence on exact recorded hardware. Record placement for each node and subprocess.', '',
            '`bounded_pass` means the recorded nodes passed their official assertions.', '',
        ]
    return [
        '## 验收标准与状态含义', '',
        '**未验证**表示所需深度的证据待完成。**失败**表示实际执行违反了声明的断言；**阻塞**表示前置条件阻止执行；**不适用**必须写明场景理由（例如纯推理声明不要求反向）。', '',
        '| 深度 | 所需证据 |', '|---|---|',
        '| Host | 仅工具、fixture、元数据与打包契约，不是数值或设备验收。 |',
        '| L1：可执行 | 在声明设备上真实调用官方 API，完成且无错误。 |',
        '| L2：数值一致 | 独立原生 PyTorch 参考使用相同上游版本、checkpoint、全部参数与 buffers、输入、seed、dtype 和设备。按场景比较前向输出/logits/loss；指标库比较输出与累积状态。可微或训练声明还必须比较全部相关输入梯度与参数梯度，包括 None/零/NaN/Inf 语义一致。逐 dtype 声明 atol/rtol，不要求逐位相等；纯推理的反向可注明理由后标为不适用。 |',
        '| L3：可训练 | 在 L2 基础上采用[分层训练验收](training-quality.md)：同状态完整计算、独立优化器与独立持续训练质量共同设门槛，自由参数与优化器状态轨迹用于归因并保留原始差异。声明保存/恢复能力时，另验证 save/reload 后继续训练，保留原有恢复断言。单次前向反向或仅 loss 下降不足。 |',
        '| L4：性能验收 | 满足所需正确性深度，再用真实规模任务、同步预热测量、峰值内存、独立基线和预先声明的阈值验收；只有计时结果不足。 |', '',
        '**各适用等级都要求真实设备 placement 与零 fallback。**CPU 对比原生 CPU；CUDA、ROCm、Ascend 分别绑定具体实测硬件。记录每个测试节点及子进程的真实设备。', '',
        '`bounded_pass` 表示记录中的节点通过其官方断言。', '',
    ]

def render_details(scope, results, lock, catalog, english=False):
    suffix='.en' if english else ''
    host=results.get('host',{})
    runs=results['official_runs']
    node_count=sum(len(set(run.get('collected',[]))) for run in runs.values())
    lines=['# '+('Feature and hardware support' if english else '功能与芯片支持'),'',
           '[中文](support.md) · [English](support.en.md)', '', ('Unit tests first; then common workflows, extensions, scaling and specialized tasks.' if english else '单测优先；其余按常用核心任务、扩展、规模化及专项场景排序。'),'',
           '## '+('Unit tests and current acceptance' if english else '单测与当前验收'),'',
           (f"Recorded host: {host.get('passed',0)} passed, {host.get('skipped',0)} skipped. Controlled fixtures, package/import boundaries and tool negative tests only; no numerical or device acceptance." if english else f"已记录 Host：{host.get('passed',0)} 项通过、{host.get('skipped',0)} 项跳过。仅受控 fixtures、打包/导入边界与工具负向测试，不是数值或设备验收。"),'',
           (f'Official candidate records: {len(runs)}; recorded node executions: {node_count}.' if english else f'官方候选端记录：{len(runs)} 份；记录内节点执行数：{node_count}。'),'']
    if results.get('reference_checks'):
        ref=results['reference_checks']
        lines += [(f"Native reference only: {ref.get('passed',0)} official nodes passed." if english else f"仅原生参考：{ref.get('passed',0)} 个官方节点通过。"),'']
    lines += [('Run `python tools/run_host_tests.py`; use [testing and reproduction commands](testing'+suffix+'.md) for official executions and their limits.' if english else '执行 `python tools/run_host_tests.py`；官方测试与复现命令及边界见[测试与验证](testing'+suffix+'.md)。'),'']
    lines += acceptance_criteria(english)
    lines += [('**Representative-configuration acceptance**: Before execution, choose a representative script, model/checkpoint, dtype, device, tolerances and target acceptance level that the current hardware can run, then compare against an independent native PyTorch reference with the same configuration. Metric tasks may omit a model/checkpoint but must identify the metric, inputs and state. The selected configuration defines the acceptance scope. Other configurations remain unverified; partial verification records the covered configurations.' if english else '**代表配置验收**：每项任务在运行前选择当前硬件可执行的代表脚本、模型/checkpoint、dtype、device、容差及目标验收等级，并与相同配置的独立原生 PyTorch 参考比较。指标任务可不涉及模型/checkpoint，但须声明具体指标、输入和状态。以选定配置为验收范围。其他配置保持未验证；部分验证记录已覆盖的配置。'),'']
    lines += sections(scope,lock,english)
    return '\n'.join(lines)

def report_inputs(scope):
    from validation_report import make_tasks
    lock=json.loads((ROOT/'upstream/lock.json').read_text())
    names=json.loads((ROOT/'support/tasks.json').read_text())
    return make_tasks(scope,lock,names)

def render(scope, results, lock, catalog, english=False):
    from validation_report import support
    return support(report_inputs(scope),results,english)

def render_validation(scope, results, lock, catalog, english=False):
    from validation_report import validation
    details=render_details(scope,results,lock,catalog,english)
    heading="## Tests and examples" if english else "## 单测与示例"
    intro=details.split(heading,1)[0]
    intro=intro[intro.index("## "):]
    intro=intro.split("## Acceptance criteria" if english else "## 验收标准",1)[0].rstrip()
    return validation(report_inputs(scope),results,english,intro)

def import_l2(path,scope,results):
    """Import one independent-oracle comparison: passes as L2, failures as findings."""
    raw=path.read_bytes();report=json.loads(raw)
    if report.get('schema_version')!=1 or report.get('backend_pair')!=['torch','jittor']:
        raise ValueError('not a torch/jittor L2 comparison report')
    if report.get('preview_commit'):
        raise ValueError('a preview comparison of an unreleased integration head '
                         'cannot be imported as pinned L2 evidence')
    by_id={c['id']:c for c in scope['cases']+scope.get('upstream_features',[])}
    findings_path=ROOT/'support/l2-findings.json'
    findings=json.loads(findings_path.read_text()) if findings_path.exists() else {}
    report_digest=hashlib.sha256(raw).hexdigest()
    added=0
    for task,entry in sorted(report['cases'].items()):
        if entry.get('status')=='not_applicable':
            continue
        case=by_id.get(entry.get('case_id'))
        if case is None:
            raise ValueError('L2 case is not part of the declared scope: '+str(entry.get('case_id')))
        device=entry.get('device')
        if device not in DEVICES:
            raise ValueError('invalid L2 device')
        claim=case['backends'][device]
        if claim['status'] not in ('bounded_pass','unverified'):
            raise ValueError('L2 cannot upgrade a claim with status '+claim['status'])
        run_id='l2:'+entry['case_id']+':'+device
        if entry.get('passed') is not True:
            results.get('l2_checks',{}).pop(run_id,None)
            results.setdefault('l2_failures',{})[run_id]=dict(
                schema_version=1,task=task,case_id=entry['case_id'],kind=entry.get('kind'),
                level='L1',backend_pair=['torch','jittor'],device=device,dtype=entry.get('dtype'),
                seed=entry.get('seed'),passed=False,error=entry.get('error'),
                reference=entry.get('reference'),candidate=entry.get('candidate'),
                versions=entry.get('versions'),upstream_commit=entry.get('upstream_commit'),
                report_sha256=report_digest,
                finding=findings.get(entry['case_id'],{}).get('summary'),
                fix_pr=findings.get(entry['case_id'],{}).get('pr'),
                fixed_in=findings.get(entry['case_id'],{}).get('fixed_in'),
                fix_status=findings.get(entry['case_id'],{}).get('fix_status'),
                fix_verification=findings.get(entry['case_id'],{}).get('fix_verification'),
            )
            claim['l2_failure_id']=run_id
            claim['level']='L1'
            claim.pop('l2_run_id',None)
            added+=1
            continue
        tolerances=dict(entry.get('tolerance') or {})
        if entry.get('kind') in ('structural','scheduler'):
            tolerances['exact']=True
        candidate=entry.get('candidate',{});reference=entry.get('reference',{})
        results.get('l2_failures',{}).pop(run_id,None)
        results.setdefault('l2_checks',{})[run_id]=dict(
            schema_version=1,task=task,case_id=entry['case_id'],kind=entry.get('kind'),
            level='L2',backend_pair=['torch','jittor'],device=device,dtype=entry.get('dtype'),
            seed=entry.get('seed'),tolerances=tolerances,
            max_abs_diff_outputs=entry.get('max_abs_diff_outputs'),
            max_rel_diff_outputs=entry.get('max_rel_diff_outputs'),
            max_abs_diff_gradients=entry.get('max_abs_diff_gradients'),
            max_rel_diff_gradients=entry.get('max_rel_diff_gradients'),
            max_error_ratio_outputs=entry.get('max_error_ratio_outputs'),
            max_error_ratio_gradients=entry.get('max_error_ratio_gradients'),
            compared_tensors=entry.get('compared_tensors'),
            gradient_count=entry.get('gradient_count'),
            input_gradient_count=entry.get('input_gradient_count'),
            model_class=entry.get('model_class'),parameters=entry.get('parameters'),
            passed=True,reference=reference,candidate=candidate,
            precision=entry.get('precision'),
            versions=entry.get('versions'),upstream_commit=entry.get('upstream_commit'),
            digests=entry.get('digests'),hardware=candidate.get('hardware'),
            report_sha256=report_digest,
        )
        claim['l2_run_id']=run_id
        claim['level']='L2'
        claim.pop('l2_failure_id',None)
        added+=1
    return added

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--update',action='store_true')
    parser.add_argument('--record',type=Path,help='import one completed external evidence JSON')
    parser.add_argument('--workflow-record',type=Path,help='import one completed official example workflow JSON')
    parser.add_argument('--l2-record',type=Path,help='import one passed torch/jittor L2 comparison report')
    parser.add_argument('--case')
    parser.add_argument('--device',choices=DEVICES)
    parser.add_argument('--hardware',help='concrete measured chip/model, not a vendor family')
    args=parser.parse_args()
    lock,catalog=check()
    scope_path=ROOT/'support/scope.json';results_path=ROOT/'support/results.json'
    scope=json.loads(scope_path.read_text());results=json.loads(results_path.read_text())
    refreshed=refresh(scope,catalog)
    if not args.update and not args.record and not args.workflow_record and not args.l2_record and refreshed!=scope:
        raise ValueError('Official capability rows missing or stale; regenerate and review')
    scope=refreshed
    changed=False
    if args.record:
        if not args.case or not args.device or not args.hardware:
            parser.error('--record needs --case, --device and --hardware')
        case=next(c for c in scope['cases']+scope['upstream_features'] if c['id']==args.case)
        raw=args.record.read_bytes();record=json.loads(raw)
        nodes=validate_evidence(record,case,args.device,lock)
        if args.hardware!=record['hardware']:
            raise ValueError('hardware label must equal measured hardware identity')
        run_id=case['id']+':'+args.device
        record['raw_sha256']=hashlib.sha256(raw).hexdigest()
        results['official_runs'][run_id]=record
        case['backends'][args.device] = official_execution_claim(
            case['backends'][args.device], run_id, args.hardware, nodes)
        changed=True
    if args.workflow_record:
        if not args.case or not args.device:
            parser.error('--workflow-record needs --case and --device')
        case=next(c for c in scope['cases']+scope['upstream_features'] if c['id']==args.case)
        raw=args.workflow_record.read_bytes();record=json.loads(raw)
        validate_workflow_evidence(record,case,args.device,lock)
        if args.hardware and args.hardware!=record['hardware']:
            raise ValueError('hardware label must equal measured hardware identity')
        wrun_id='workflow:'+case['id']+':'+args.device
        record['raw_sha256']=hashlib.sha256(raw).hexdigest()
        results.setdefault('workflow_runs',{})[wrun_id]=record
        claim=case['backends'][args.device]
        if claim['status']=='bounded_pass' and claim.get('run_id'):
            claim['workflow_run_id']=wrun_id
            claim['workflow_hardware']=record['hardware']
        else:
            case['backends'][args.device]=dict(
                status='bounded_pass',workflow=True,run_id=wrun_id,
                hardware=record['hardware'],
                **{k:claim[k] for k in ('level','required_level','l2_run_id','l2_failure_id') if k in claim})
        changed=True
    if args.l2_record:
        if import_l2(args.l2_record,scope,results):
            changed=True
    validate(scope,results,lock)
    if changed:
        scope_path.write_text(json.dumps(scope,indent=2,ensure_ascii=False)+'\n')
        results_path.write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n')
    if args.update:
        scope_path.write_text(json.dumps(scope,indent=2,ensure_ascii=False)+'\n')
    for english in (False,True):
        path=ROOT/'docs'/('support.en.md' if english else 'support.md')
        content=render(scope,results,lock,catalog,english)
        if args.update or changed:path.write_text(content)
        elif path.read_text()!=content:raise ValueError('support page is stale; regenerate with --update')
        path=ROOT/'docs'/('validation.en.md' if english else 'validation.md');content=render_validation(scope,results,lock,catalog,english)
        if args.update or changed:path.write_text(content)
        elif not path.exists() or path.read_text()!=content:raise ValueError('validation page is stale; regenerate with --update')
    print('Support source/evidence/table consistency verified')

if __name__=='__main__':main()
