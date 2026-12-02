"""Generate the reader-facing matrix and validation ledger from existing records."""
import json
from pathlib import Path
import re
from collections import defaultdict, Counter
ROOT=Path(__file__).resolve().parents[1]
DEVICES=('cpu','cuda','rocm','ascend')
DEVICE_NAMES={'cpu':'CPU','cuda':'NVIDIA / CUDA','rocm':'AMD / ROCm','ascend':'Ascend'}
PASS={'supported','partial','bounded_pass'}
STATES=PASS|{'unverified','blocked','unsupported','not_applicable','failed'}
def anchor(value):return re.sub('[^a-z0-9]+','-',value.lower()).strip('-')
def inline(value):
    if value is None or value=='' or value==[]:return '—'
    if isinstance(value,dict):value='; '.join(str(k)+': '+inline(v) for k,v in value.items())
    elif isinstance(value,(list,tuple)):value=', '.join(inline(v) for v in value)
    return str(value).replace('|','/').replace('\n',' ').replace('<','&lt;')
def claim(case,device):
    value=case['backends'][device]
    if isinstance(value,str):
        value={'status':value,'run_id':case.get('runtime_evidence',{}).get(device),'test_nodes':case.get('test_nodes',[]),'selection':case.get('selection',{}).get(device)}
    if value['status'] not in STATES:raise ValueError('Unknown validation status')
    return value

def task_key(source):
    from feature_inventory import example_task
    return example_task(source)
def make_tasks(scope,lock,names):
    groups=defaultdict(list);tests=list(scope.get('cases',[]))
    for row in scope['upstream_features']:
        if row['group']=='tests':tests.append(row)
        elif row['group']=='examples':groups[task_key(row['sources'][0])].append(row)
    if set(names)!={key for key,_ in groups}:raise ValueError('Task names must match discovered tasks')
    tasks=[dict(id='unit-tests',title={'zh':'单测','en':'Unit tests'},url=None,cases=tests)]
    groups_by_key = {key: (kind, cases) for (key, kind), cases in groups.items()}
    for key in names:
        kind, cases = groups_by_key[key]
        title=names[key]
        if set(title)!={'zh','en'} or any(not isinstance(x,str) or not x.strip() or len(x)>80 or re.search(r'[\n|\[\]<>]',x) for x in title.values()):raise ValueError('Invalid bilingual task name')
        tasks.append(dict(id=key,title=title,url=lock['repository']+'/'+kind+'/'+lock['commit']+'/'+key,cases=cases,
                          aliases=[anchor(c['sources'][0]) for c in cases if c['sources'][0] != key and c['sources'][0].startswith('examples/pytorch/') and c['sources'][0].count('/') == 2]))
    ids=[anchor(t['id']) for t in tasks]
    if len(set(ids))!=len(ids) or not all(ids):raise ValueError('Task anchors collide')
    return tasks

def runs(results):
    records=dict(results.get('runtime_runs',{}))
    records.update(results.get('workflow_runs',{}))
    records.update(results.get('official_runs',{}))
    return records
def registered(cases,device):
    return [case for case in cases if claim(case,device)['status']!='unverified' or claim(case,device).get('selection') or claim(case,device).get('run_id') or case.get('limitations')]
def task_complete(cases):
    # The declared representative scope is fully covered when no in-scope
    # limitation is recorded. Device availability is judged per cell: an absent
    # accelerator must not block a CPU/CUDA configuration whose own evidence
    # passes, so other devices are deliberately not consulted here.
    return not any(case.get('limitations') for case in cases)
def is_official_example(case):
    return case.get('group') == 'examples' or str(case.get('id', '')).startswith('official:example:')


def has_workflow_run(evidence):
    return bool(evidence.get('workflow_run_id') or evidence.get('workflow'))


def case_status(case, device):
    evidence = claim(case, device)
    if (evidence['status'] in PASS and evidence.get('required_level') == 'L2'
            and evidence.get('level') != 'L2'):
        return 'partial'
    if evidence['status'] in PASS and is_official_example(case) and not has_workflow_run(evidence):
        return 'partial'
    return evidence['status']


def status(cases,device):
    states={case_status(c,device) for c in cases}
    claimed=states-{'unverified','not_applicable'}
    if claimed&PASS:
        # A task whose declared representative configuration is fully covered
        # shows Verified; unverified variants are outside that declared scope
        # and any recorded limitation keeps the task partial. The unit-test
        # task declares only the selected official nodes, so the same rule
        # applies to it.
        if claimed<=PASS and 'partial' not in claimed and task_complete(cases) and cases:
            return 'verified'
        return 'partial'
    # A failure or incompatibility in one selected configuration is not a task-wide conclusion.
    if states and len(states)==1 and next(iter(states)) in {'not_applicable','blocked'}:return next(iter(states))
    return 'unverified'
def label(state,english):
    labels={'verified':('验证','Verified'),'partial':('部分验证','Partially verified'),'unverified':('未验证','Unverified'),'blocked':('阻塞','Blocked'),'unsupported':('未支持','Unsupported'),'not_applicable':('不适用','Not applicable'),'failed':('失败','Failed')}
    return labels[state][int(english)]
def validate(tasks,results):
    records=runs(results)
    ids=[anchor(key) for key in records]
    if len(set(ids))!=len(ids):raise ValueError('Execution anchors collide')
    for task in tasks:
        for device in DEVICES:
            for case in registered(task['cases'],device):
                c=claim(case,device);run=records.get(c.get('run_id'))
                if c.get('run_id') and not run:raise ValueError('Missing execution record')
                if c.get('workflow_run_id'):
                    wrun=results.get('workflow_runs',{}).get(c['workflow_run_id'])
                    if not wrun:raise ValueError('Missing workflow execution record')
                    if wrun.get('backend')!='jittor' or wrun.get('device')!=device or wrun.get('exit_code')!=0:
                        raise ValueError('Accepted workflow record is not matching candidate execution')
                if c.get('l2_run_id') and c['l2_run_id'] not in results.get('l2_checks',{}):raise ValueError('Missing L2 comparison record')
                if c.get('l2_failure_id') and c['l2_failure_id'] not in results.get('l2_failures',{}):raise ValueError('Missing L2 finding record')
                if c['status'] in PASS and (not run or run.get('backend')!='jittor' or run.get('device')!=device or run.get('exit_code')!=0):raise ValueError('Accepted record is not matching candidate execution')
                if c['status']=='not_applicable' and not (case.get('limitations') or c.get('scope')):raise ValueError('Not applicable requires a reason')
                if c['status']=='blocked' and not c.get('scope'):raise ValueError('Blocked status requires a reason')

def support(tasks,results,english):
    validate(tasks,results);suffix='.en' if english else ''
    lines=['# '+('Feature and hardware support' if english else '功能与芯片支持'),'','[中文](support.md) · [English](support.en.md)', '', ('Unit tests first; then common workflows, extensions, scaling and specialized tasks.' if english else '单测优先；其余按常用核心任务、扩展、规模化及专项场景排序。'),'',
           ('Click a device status to see selected configurations and results.' if english else '点击芯片状态查看已测配置与结果。'),'',
           '['+('Validation records' if english else '验证记录')+'](validation'+suffix+'.md) · ['+('Testing and acceptance rules' if english else '测试与验收规则')+'](testing'+suffix+'.md)','',
           '| '+('Task' if english else '任务')+' | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |','|---|---|---|---|---|']
    for task in tasks:
        title=task['title']['en' if english else 'zh'];url=task['url'] or 'testing'+suffix+'.md'
        cells=['['+label(status(task['cases'],device),english)+'](validation'+suffix+'.md#'+anchor(task['id'])+')' for device in DEVICES]
        lines.append('| ['+title+']('+url+') | '+' | '.join(cells)+' |')
    return '\n'.join(lines).rstrip()+'\n'

def resolved_findings(english):
    path=ROOT/'support/l2-findings.json'
    if not path.exists():return []
    data=json.loads(path.read_text())
    rows=[]
    for key,item in data.items():
        if not item.get('fixed_in') and not item.get('fix_status'):continue
        rows.append(item)
    if not rows:return []
    lines=['<a id="resolved-findings"></a>','','## '+('Resolved L2 findings' if english else '已解决的 L2 发现'),'',
           '| '+('Finding | PR | Fixed in | Status | Verification' if english else '发现 | PR | 修复提交 | 状态 | 验证')+' |','|---|---|---|---|---|']
    for item in rows:
        lines.append('| '+inline(item.get('summary') or '—')+' | '+inline(item.get('pr') or '—')+' | '
                     +inline(item.get('fixed_in') or '—')+' | '+inline(item.get('fix_status') or '—')+' | '
                     +inline(item.get('fix_verification_summary') or '—')+' |')
    lines.append('')
    return lines

def validation(tasks,results,english,preface=''):
    validate(tasks,results)
    suffix='.en' if english else ''
    lines=['# '+('Validation records' if english else '验证记录'),'','[中文](validation.md) · [English](validation.en.md)', '', ('Unit tests first; then common workflows, extensions, scaling and specialized tasks.' if english else '单测优先；其余按常用核心任务、扩展、规模化及专项场景排序。'),'',
           ('Generated from the same scope and evidence as the support matrix. Each task has a stable section.' if english else '与支持表由同一份范围和证据生成，每项任务有固定章节。'),'',
           '['+('Support matrix' if english else '支持范围')+'](support'+suffix+'.md) · ['+('Testing' if english else '测试说明')+'](testing'+suffix+'.md)','']
    for task in tasks:
        lines += ['<a id="'+alias+'"></a>' for alias in task.get('aliases',[])]
        lines+=['<a id="'+anchor(task['id'])+'"></a>','','## '+task['title']['en' if english else 'zh'],'']
        if task['url']:lines+=['['+('Official task' if english else '官方任务')+']('+task['url']+')','']
        lines+=['| '+('Device | Selected scope | Result | Evidence | Not covered' if english else '设备 | 选定范围 | 结果 | 证据 | 未覆盖范围')+' |','|---|---|---|---|---|']
        for device in DEVICES:
            cases=registered(task['cases'],device)
            if not cases:
                lines.append('| '+DEVICE_NAMES[device]+' | '+('No configuration recorded' if english else '尚未登记配置')+' | '+label('unverified',english)+' | — | '+('All configurations unverified' if english else '全部配置未验证')+' |');continue
            for case in cases:
                c=claim(case,device);run=runs(results).get(c.get('run_id'),{})
                state = case_status(case, device)
                if state in PASS and state != 'partial':
                    state = 'verified' if task_complete(task['cases']) else 'partial'
                if run and run.get('exit_code') not in (None,0):state='failed'
                selected={k:c[k] for k in ('level','selection','scope','test_nodes','hardware','workflow_hardware') if c.get(k)}
                selected.update({k:case[k] for k in ('models','parameters','oracle','tolerances') if case.get(k)})
                evidence_parts=[]
                if c.get('workflow_run_id'):
                    evidence_parts.append('['+('Workflow run' if english else '官方示例实跑')+'](#execution-'+anchor(c['workflow_run_id'])+')')
                if c.get('run_id'):
                    evidence_parts.append('['+('Execution summary' if english else '执行摘要')+'](#execution-'+anchor(c['run_id'])+')')
                if c.get('l2_run_id'):
                    evidence_parts.append('['+('L2 comparison' if english else 'L2 对比')+'](#execution-'+anchor(c['l2_run_id'])+')')
                if c.get('l2_failure_id'):
                    evidence_parts.append('['+('L2 finding' if english else 'L2 发现')+'](#execution-'+anchor(c['l2_failure_id'])+')')
                evidence=' · '.join(evidence_parts) or '—'
                uncovered = case.get('limitations') or ('Other configurations' if english else '其他配置')
                if c['status'] in PASS and is_official_example(case) and not has_workflow_run(c):
                    missing_wf = ('Official example script not executed (unit test + L2 parity only)' if english
                                  else '官方示例脚本未实跑（当前仅单测节点 + L2 数值对拍）')
                    uncovered = [missing_wf, uncovered]
                if c.get('required_level') == 'L2' and c.get('level') != 'L2':
                    pending = 'L2 comparison pending' if english else 'L2 数值对照待复验'
                    uncovered = [pending, uncovered]
                lines.append('| '+DEVICE_NAMES[device]+' | '+inline(case.get('id'))+'; '+(inline(selected) if selected else ('Selection not recorded' if english else '未记录选择细节'))+' | '+label(state,english)+' | '+evidence+' | '+inline(uncovered)+' |')
        lines.append('')
    lines+=['<a id="execution-results"></a>','','## '+('Execution summaries' if english else '执行摘要'),'']
    records=runs(results)
    if not records:lines += [('No official candidate execution is registered.' if english else '尚未登记官方候选端执行。'),'']
    for key,run in records.items():
        lines+=['<a id="execution-'+anchor(key)+'"></a>','','### '+inline(key),'',
                '| '+('Field | Recorded value' if english else '字段 | 记录值')+' |','|---|---|']
        if run.get('kind')=='workflow':
            summary={
                'kind':'workflow',
                'script':run.get('script'),
                'script_sha256':run.get('script_sha256'),
                'backend':run.get('backend'),
                'device':run.get('device'),
                'tensor_device':run.get('tensor_device'),
                'hardware':run.get('hardware'),
                'exit_code':run.get('exit_code'),
                'torch_namespace_owned':run.get('torch_namespace_owned'),
                'native_torch_modules':run.get('native_torch_modules'),
                'versions':run.get('versions'),
                'upstream_commit':run.get('upstream_commit'),
                'upstream_payload_sha256':run.get('upstream_payload_sha256'),
                'framework_source_commit':run.get('framework_source_commit'),
                'compat_source_commit':run.get('compat_source_commit'),
                'fallback_before':run.get('fallback_before'),
                'fallback_after':run.get('fallback_after'),
                'duration_sec':run.get('duration_sec'),
                'command':run.get('command'),
                'notes':run.get('notes'),
                'error':run.get('error'),
            }
            if run.get('world_size'):
                summary['world_size']=run.get('world_size')
                summary['launcher']=run.get('launcher')
                if run.get('per_rank_devices'):
                    summary['per_rank_devices']=run.get('per_rank_devices')
            for field,value in summary.items():lines.append('| '+field+' | '+inline(value)+' |')
            lines.append('')
            continue
        counts=Counter(r.get('outcome') for r in run.get('reports',[]) if r.get('when')=='call')
        summary={'backend':run.get('backend'),'device':run.get('device'),'hardware':run.get('hardware'),'exit_code':run.get('exit_code'),'collected_nodes':len(set(run.get('collected',[]))),'call_results':dict(counts),'versions':run.get('versions') or {k:v for k,v in run.items() if k.endswith('_version')},'upstream_commit':run.get('upstream_commit'),'framework_source_commit':run.get('framework_source_commit'),'compat_source_commit':run.get('compat_source_commit'),'fallback_before':run.get('fallback_before'),'fallback_after':run.get('fallback_after'),'placement_scope':run.get('placement_scope'),'command':run.get('command'),'error':run.get('error')}
        for field,value in summary.items():lines.append('| '+field+' | '+inline(value)+' |')
        lines+=['',('Original selected nodes:' if english else '原始选定节点：'),'']+['- `'+inline(node)+'`' for node in run.get('collected',[])]+['']
    for key,check in results.get('l2_checks',{}).items():
        lines+=['<a id="execution-'+anchor(key)+'"></a>','','### '+inline(key),'',
                '| '+('Field | Recorded value' if english else '字段 | 记录值')+' |','|---|---|']
        tolerances=check.get('tolerances') or {}
        tolerance=('exact' if tolerances.get('exact') else
                   'atol='+str(tolerances.get('atol'))+' rtol='+str(tolerances.get('rtol')))
        reference=check.get('reference') or {};candidate=check.get('candidate') or {}
        summary={'level':'L2','result':('pass' if check.get('passed') else 'fail'),
                 'task':check.get('task'),'case_id':check.get('case_id'),
                 'backend_pair':check.get('backend_pair'),'device':check.get('device'),
                 'hardware':check.get('hardware'),'dtype':check.get('dtype'),
                 'seed':check.get('seed'),'tolerance':tolerance,
                 'precision':check.get('precision'),
                 'max_abs_diff_outputs':check.get('max_abs_diff_outputs'),
                 'max_rel_diff_outputs':check.get('max_rel_diff_outputs'),
                 'max_abs_diff_gradients':check.get('max_abs_diff_gradients'),
                 'max_rel_diff_gradients':check.get('max_rel_diff_gradients'),
                 'max_error_ratio_outputs':check.get('max_error_ratio_outputs'),
                 'max_error_ratio_gradients':check.get('max_error_ratio_gradients'),
                 'compared_tensors':check.get('compared_tensors'),
                 'gradient_count':check.get('gradient_count'),
                 'model_class':check.get('model_class'),'parameters':check.get('parameters'),
                 'digests':check.get('digests'),
                 'oracle':reference,'candidate':candidate,
                 'upstream_commit':check.get('upstream_commit'),
                 'report_sha256':check.get('report_sha256')}
        for field,value in summary.items():lines.append('| '+field+' | '+inline(value)+' |')
        lines.append('')
    for key,check in results.get('l2_failures',{}).items():
        lines+=['<a id="execution-'+anchor(key)+'></a>','','### '+inline(key),'',
                '| '+('Field | Recorded value' if english else '字段 | 记录值')+' |','|---|---|']
        summary={'level':'L1','l2_result':'fail','task':check.get('task'),
                 'case_id':check.get('case_id'),'backend_pair':check.get('backend_pair'),
                 'device':check.get('device'),'dtype':check.get('dtype'),
                 'seed':check.get('seed'),'error':check.get('error'),
                 'finding':check.get('finding'),'fix_pr':check.get('fix_pr'),
                 'fixed_in':check.get('fixed_in'),
                 'fix_status':check.get('fix_status'),
                 'fix_verification':check.get('fix_verification'),
                 'oracle':check.get('reference'),'candidate':check.get('candidate'),
                 'upstream_commit':check.get('upstream_commit'),
                 'report_sha256':check.get('report_sha256')}
        for field,value in summary.items():lines.append('| '+field+' | '+inline(value)+' |')
        lines.append('')
    lines += resolved_findings(english)
    if preface:lines += [preface,'']
    return '\n'.join(lines).rstrip()+'\n'
