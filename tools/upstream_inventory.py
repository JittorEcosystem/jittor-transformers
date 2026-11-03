"""Verify byte-preserved upstream inputs and regenerate a discovery catalog."""
import argparse
import ast
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def runnable_example(path):
    if 'modular-transformers' in path.parts:return False  # Source-generation fixtures, not runtime tasks.
    if path.suffix=='.sh':return bool(re.search(r'(?m)^\s*(?:exec\s+)?(?:python[0-9.]*|torchrun|accelerate|bash|sh)\s+',path.read_text()))
    if path.suffix!='.py':return False
    tree=ast.parse(path.read_text())
    for node in tree.body:
        if isinstance(node,ast.If) and isinstance(node.test,ast.Compare):
            values=[node.test.left,*node.test.comparators]
            if any(isinstance(v,ast.Name) and v.id=='__name__' for v in values) and any(isinstance(v,ast.Constant) and v.value=='__main__' for v in values):return True
        if isinstance(node,(ast.Expr,ast.Assign,ast.AnnAssign,ast.With,ast.For)):
            if any(isinstance(call,ast.Call) and isinstance(call.func,ast.Attribute) and call.func.attr in {'from_pretrained','generate','backward','step','train'} for call in ast.walk(node)):return True
    return False


def derive(snapshot, lock):
    entries = []
    url = lock['repository'] + '/blob/' + lock['commit'] + '/'
    for relative in sorted(lock['files']):
        path = Path(relative)
        if relative.startswith('tests/') and path.name.startswith('test_') and path.suffix == '.py':
            entries.append(dict(id=relative, kind='test_module', source=relative, category='/'.join(path.parts[1:-1]) or 'root', url=url+relative))
        elif relative.startswith('examples/') and path.suffix in ('.py','.sh'):
            entries.append(dict(id=relative,kind='example',source=relative,runnable=runnable_example(snapshot/relative),url=url+relative))
        elif relative.startswith('docs/') and path.suffix in ('.md', '.rst'):
            entries.append(dict(id=relative, kind='documentation', source=relative, url=url+relative))
        elif relative.startswith('src/') and path.suffix == '.py':
            tree = ast.parse((snapshot / relative).read_text())
            for node in tree.body:
                if not isinstance(node, ast.Assign):
                    continue
                for target in node.targets:
                    if not isinstance(target, ast.Name) or not (target.id.endswith('MAPPING_NAMES') or target.id == 'SUPPORTED_TASKS'):
                        continue
                    names = set()
                    for item in ast.walk(node.value):
                        if isinstance(item, ast.Tuple) and item.elts and isinstance(item.elts[0], ast.Constant) and isinstance(item.elts[0].value, str):
                            names.add(item.elts[0].value)
                        if item is node.value and isinstance(item, ast.Dict):
                            names.update(k.value for k in item.keys if isinstance(k, ast.Constant) and isinstance(k.value, str))
                    for name in sorted(names):
                        entries.append(dict(id=target.id+':'+name, kind='static_registry', source=relative, group=target.id, name=name, url=url+relative))
    return dict(schema_version=1, upstream_commit=lock['commit'], interpretation='Static discovery only. Modules/registries/docs overlap and are not executed pytest nodes or supported features.', entries=entries)

def check(update=False):
    lock = json.loads((ROOT/'upstream/lock.json').read_text())
    snapshot = ROOT/'upstream'/lock['snapshot']
    actual = {p.relative_to(snapshot).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in snapshot.rglob('*') if p.is_file() and '__pycache__' not in p.parts and '.pytest_cache' not in p.parts}
    if actual != lock['files']:
        raise ValueError('upstream snapshot bytes differ from the pinned lock')
    compat = json.loads((ROOT/'compatibility.json').read_text())
    if compat['upstream']['default_version'] != lock['version']:
        raise ValueError('snapshot version differs from installation default')
    wheel=json.loads((ROOT/'upstream/runtime-wheel.json').read_text())
    if wheel['version']!=lock['version']:raise ValueError('runtime wheel version differs from source snapshot')
    for name,digest in lock['files'].items():
        if name.startswith('src/transformers/') and wheel['files'].get(name.removeprefix('src/transformers/'))!=digest:
            raise ValueError('runtime wheel differs from selected original source: '+name)
    catalog = derive(snapshot, lock)
    path = ROOT/'upstream/catalog.json'
    if update:
        path.write_text(json.dumps(catalog, indent=2)+'\n')
    elif json.loads(path.read_text()) != catalog:
        raise ValueError('discovery catalog is stale; regenerate with --update')
    return lock, catalog

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--update', action='store_true')
    args = parser.parse_args()
    lock, catalog = check(args.update)
    counts = {}
    for row in catalog['entries']:
        counts[row['kind']] = counts.get(row['kind'], 0)+1
    print(json.dumps(dict(snapshot_files=len(lock['files']), discovery=counts, executed_tests=False)))

if __name__ == '__main__':
    main()
