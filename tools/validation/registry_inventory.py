"""Source-derived Transformers model-family/task denominator."""
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess
REPOS = ('transformers',)
ROOT = Path(__file__).resolve().parents[2]
def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root)] + list(args), text=True).strip()

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_json(path, value):
    path = Path(path).expanduser().resolve()
    if path == ROOT or ROOT in path.parents:
        raise ValueError("Raw inventories and scorecards must be outside the Jittor checkout")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

class SourceRegistry:
    def __init__(self, root, paths):
        self.root = root
        self.trees = {}
        self.constants = {}
        self.members = {}
        for relative in sorted(paths):
            path = root / relative
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=relative)
            self.trees[relative] = tree
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    for item in node.body:
                        if isinstance(item, ast.Assign):
                            for target in item.targets:
                                if isinstance(target, ast.Name):
                                    try:
                                        value = ast.literal_eval(item.value)
                                    except (ValueError, TypeError):
                                        continue
                                    if isinstance(value, str):
                                        self.constants[node.name + "." + target.id] = value
                                        self.members.setdefault(target.id, set()).add(value)

    def value(self, node):
        if isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name):
                key = node.value.id + "." + node.attr
                if key in self.constants:
                    return self.constants[key]
            # ModelType aggregates constants through multiple inheritance.
            # Resolve inherited enum members only when the value is unambiguous.
            values = self.members.get(node.attr, set())
            if len(values) == 1:
                return next(iter(values))
            raise ValueError("Unresolved registry member: " + node.attr)
        return ast.literal_eval(node)

    def mapping_keys(self, node):
        if isinstance(node, ast.Dict):
            if any(key is None for key in node.keys):
                raise ValueError("Registry dictionary unpacking needs an explicit extractor")
            return [self.value(key) for key in node.keys]
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id in ("OrderedDict", "dict") and len(node.args) == 1
                and isinstance(node.args[0], (ast.List, ast.Tuple))):
            return [self.value(pair.elts[0]) for pair in node.args[0].elts]
        raise ValueError("Unsupported registry construction at line %s" % getattr(node, "lineno", "?"))

    def assignments(self, pattern):
        found = []
        for relative, tree in self.trees.items():
            for node in ast.walk(tree):
                if isinstance(node, (ast.Assign, ast.AnnAssign)):
                    targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                    for target in targets:
                        if isinstance(target, ast.Name) and re.fullmatch(pattern, target.id):
                            found.append((relative, target.id, node.value))
        return found


def inventory(repo, checkout):
    if repo not in REPOS:
        raise ValueError('Unknown downstream repo: ' + repo)
    checkout = Path(checkout).expanduser().resolve()
    commit = git(checkout, 'rev-parse', 'HEAD')
    if not re.fullmatch('[0-9a-f]{40}', commit):
        raise ValueError('Expected a full upstream commit SHA')
    if git(checkout, 'status', '--porcelain', '--untracked-files=no'):
        raise ValueError('Upstream checkout is dirty; denominator must match its commit')
    remote = git(checkout, 'remote', 'get-url', 'origin')
    files = git(checkout, 'ls-files', '--', '*.py').splitlines()
    prefix = 'src/transformers/'
    files = [path for path in files if path.startswith(prefix)]
    selected = [path for path in files if path.endswith('models/auto/modeling_auto.py')]
    source = SourceRegistry(checkout, selected)
    axes = []
    used = set()
    declaration_details = None

    def add(axis, name, members, sources):
        if any((row['axis'] == axis for row in axes)):
            raise ValueError('Ambiguous registry axis %s for %s' % (axis, repo))
        members = list(members)
        if not members or not all((isinstance(member, str) and member for member in members)):
            raise ValueError('Empty or invalid %s registry %s' % (repo, name))
        members = sorted(set(members))
        axes.append({'axis': axis, 'registry': name, 'count': len(members), 'members': members, 'sources': sorted(set(sources))})
        used.update(sources)
    mappings = source.assignments('MODEL_.*MAPPING_NAMES|MODEL_MAPPING_NAMES')
    base = [(path, name, node) for (path, name, node) in mappings if name == 'MODEL_MAPPING_NAMES']
    if len(base) != 1:
        raise ValueError('Expected exactly one Transformers MODEL_MAPPING_NAMES')
    (path, name, node) = base[0]
    add('model_family', name, source.mapping_keys(node), [path])
    add('task', 'MODEL_*_MAPPING_NAMES', [name for (_, name, _) in mappings], [p for (p, _, _) in mappings])
    version = None
    for relative in files:
        if relative.endswith(('/__init__.py', '/version.py', '/_version.py')):
            tree = ast.parse((checkout / relative).read_text(encoding='utf-8'))
            for node in tree.body:
                if isinstance(node, ast.Assign) and any((isinstance(t, ast.Name) and t.id == '__version__' for t in node.targets)):
                    try:
                        value = ast.literal_eval(node.value)
                    except (ValueError, TypeError):
                        continue
                    if isinstance(value, str):
                        version = value
                        used.add(relative)
                        break
            if version:
                break
    result = {'schema_version': 1, 'repo': repo, 'upstream': {'commit': commit, 'remote': remote, 'version': version}, 'scope': 'Source-declared registry members; no member is verified by enumeration.', 'axes': axes, 'sources': [{'path': path, 'sha256': digest(checkout / path)} for path in sorted(used)]}
    result['package_sources'] = [{'path': path, 'sha256': digest(checkout / path)} for path in sorted(files)]
    package_files = git(checkout, 'ls-files', '--', prefix).splitlines()
    result['package_files'] = [{'path': path, 'sha256': digest(checkout / path)} for path in sorted(package_files)]
    return result
