#!/usr/bin/env python3
"""docgraph — design-doc ontology tool.

Subcommands:
  validate       run all consistency checks (exit 1 on any error)
  index          regenerate <!-- generated:* --> blocks in the index READMEs
  index --check  verify generated blocks are up to date (no write)
  impact <key>   list documents that (transitively) depend on <key>
  graph          print a Mermaid dependency graph
  export <name>  export snapshots + design-graph.json per exports/<name>.manifest
  import-feedback <impl-repo>  scan the implementation repo's docs/feedback/

Vocabulary and constraints are defined in docs/ONTOLOGY.md.
Frontmatter is a restricted YAML subset: top-level scalars plus a
`relations:` block whose entries are flow lists ([a, b, c]).
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'ontology')       # ontology_straw/ontology/
# 파일럿 범위: 어휘(terminology) 대항목만 스캔한다(어휘·도구 검증 후 확장).
# 확장 시 이 집합에 grounding/entities/rules/templates/knowledge 를 추가한다.
SCAN_DIRS = {'terminology', 'grounding', 'entities', 'rules', 'reporting',
             'knowledge', 'diagnostics'}
SCAN_ROOT_FILES = {'ONTOLOGY.md'}            # DOCS 루트에서 스캔할 개별 파일
EXCLUDED_DIRS = set()

DOC_TYPES = {'term', 'diagnosis', 'diagnostic', 'grounding-topic', 'issue',
             'registry', 'rule', 'template', 'knowledge', 'index', 'meta'}
ID_TYPES = {'diagnosis'}                     # id가 파일명 stem과 일치해야 하는 type
STATUS_VALUES = {
    'diagnosis': {'draft', 'verified'},
    'diagnostic': {'draft', 'verified'},
    'grounding-topic': {'draft', 'verified'},
    'issue': {'open', 'resolved'},
    'registry': {'draft', 'verified'},
    'rule': {'draft', 'verified'},
    'template': {'draft', 'verified'},
    'knowledge': {'draft', 'verified'},
}
# term 분류(색인 표시 순서). 새 category는 여기 추가.
TERM_CATEGORY_ORDER = ['진단(diagnosis)', 'feature(관측 지표)', '근권·상토(root zone)',
                       '환경(environment)', '병리·장해(disorder)', '온톨로지 체계(system)']
STATUS_KO = {
    'draft': '설계 초기', 'verified': '검증됨',
    'open': 'OPEN', 'resolved': 'RESOLVED',
}
# relation: (allowed source types, allowed target types, is dependency edge)
RELATIONS = {
    'grounds': ({'diagnosis', 'grounding-topic'},
                {'diagnosis', 'registry'}, True),
    'triggers': ({'rule'}, {'diagnosis'}, True),
    'consumes': ({'rule'}, {'registry'}, True),
    'refines': ({'diagnostic'}, {'diagnosis'}, True),
    'grounded_in': ({'diagnostic'}, {'knowledge'}, True),
    'antagonizes': ({'knowledge'}, {'knowledge'}, False),
    'resolved_by': ({'issue'}, {'diagnosis', 'rule', 'registry'}, True),
    'related_to': (DOC_TYPES, DOC_TYPES, False),
}
INDEX_BLOCKS = {
    'terminology/README.md': ['terms'],
    'grounding/README.md': ['diagnoses', 'grounding_topics'],
    'entities/README.md': ['registries'],
    'rules/README.md': ['rules'],
    'reporting/templates/README.md': ['templates'],
    'diagnostics/README.md': ['diagnostics'],
}
BEGIN = '<!-- generated:%s -->'
END = '<!-- /generated -->'

SCALAR_RE = re.compile(r'^([a-z_]+): (.*)$')
RELATION_RE = re.compile(r'^  ([a-z_]+): \[(.*)\]$')
LINK_RE = re.compile(r'\]\(([^)#]+\.md)\)')


def parse_frontmatter(text, path, errors):
    """Parse the restricted YAML subset. Returns meta dict or None."""
    if not text.startswith('---\n'):
        errors.append('%s: frontmatter missing' % path)
        return None
    end = text.find('\n---\n', 4)
    if end < 0:
        errors.append('%s: frontmatter not terminated' % path)
        return None
    meta = {'relations': {}}
    in_relations = False
    for line in text[4:end].splitlines():
        if line == 'relations:':
            in_relations = True
            continue
        m = RELATION_RE.match(line)
        if in_relations and m:
            targets = [t.strip() for t in m.group(2).split(',') if t.strip()]
            meta['relations'][m.group(1)] = targets
            continue
        m = SCALAR_RE.match(line)
        if m:
            in_relations = False
            value = m.group(2)
            if value.startswith('"') and value.endswith('"'):
                value = value[1:-1]
            elif value.isdigit():
                value = int(value)
            meta[m.group(1)] = value
            continue
        errors.append('%s: unparseable frontmatter line: %r' % (path, line))
    return meta


def load_docs(errors):
    """Load all docs. Returns (docs, by_key, by_stem)."""
    docs = []
    for base, dirs, files in os.walk(DOCS):
        dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS]
        for name in sorted(files):
            if not name.endswith('.md'):
                continue
            rel = os.path.relpath(os.path.join(base, name), DOCS)
            top = rel.split(os.sep)[0]
            # 파일럿 범위: SCAN_DIRS 하위 또는 루트의 SCAN_ROOT_FILES 만 로드
            if top not in SCAN_DIRS and rel not in SCAN_ROOT_FILES:
                continue
            text = open(os.path.join(DOCS, rel)).read()
            meta = parse_frontmatter(text, rel, errors)
            if meta is None:
                continue
            stem = name[:-3]
            docs.append({'path': rel, 'dir': os.path.dirname(rel),
                         'stem': stem, 'meta': meta, 'text': text})
    stem_counts = {}
    for d in docs:
        if 'id' not in d['meta']:
            stem_counts[d['stem']] = stem_counts.get(d['stem'], 0) + 1
    for d in docs:
        if 'id' in d['meta']:
            d['key'] = d['meta']['id']
        elif stem_counts[d['stem']] > 1:
            d['key'] = d['path'][:-3]  # 예: requirements/README
        else:
            d['key'] = d['stem']
    by_key = {}
    by_stem = {}
    for d in docs:
        if d['key'] in by_key:
            errors.append('%s: duplicate key %s (also %s)'
                          % (d['path'], d['key'], by_key[d['key']]['path']))
        by_key[d['key']] = d
        by_stem.setdefault(d['stem'], []).append(d)
    return docs, by_key, by_stem


def resolve(target, by_key, by_stem):
    """Resolve a relation target (id | stem | folder/stem) to a doc."""
    if target in by_key:
        return by_key[target]
    if '/' in target:
        for candidates in by_stem.values():
            for d in candidates:
                if d['path'][:-3] == target:
                    return d
        return None
    candidates = by_stem.get(target, [])
    if len(candidates) == 1:
        return candidates[0]
    return None


def id_sort_key(key):
    m = re.match(r'([A-Z]+)(\d+)(.*)', key)
    if m:
        return (m.group(1), int(m.group(2)), m.group(3))
    return ('~', 0, key)


def of_type(docs, doc_type):
    return [d for d in docs if d['meta'].get('type') == doc_type]


# ---------------------------------------------------------------- generation

def gen_requirements(docs, by_key, by_stem):
    lines = ['| ID | 문서 | 제목 | 상태 |', '|---|---|---|---|']
    for d in sorted(of_type(docs, 'requirement'),
                    key=lambda d: id_sort_key(d['key'])):
        fn = os.path.basename(d['path'])
        lines.append('| %s | [%s](%s) | %s | %s |'
                     % (d['key'], fn, fn, d['meta']['title'],
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


def gen_issues(docs, by_key, by_stem):
    lines = ['| 우선 | ID | 문서 | 제목 | 파생 | 상태 |',
             '|---|---|---|---|---|---|']
    for d in sorted(of_type(docs, 'issue'),
                    key=lambda d: d['meta'].get('priority', 999)):
        fn = os.path.basename(d['path'])
        derived = ', '.join(d['meta']['relations'].get('derived_from', [])) or '—'
        lines.append('| %s | %s | [%s](%s) | %s | %s | %s |'
                     % (d['meta'].get('priority', '?'), d['key'], fn, fn,
                        d['meta']['title'], derived,
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


def gen_assemblies(docs, by_key, by_stem):
    lines = ['| 문서 | Assembly | 요약 | 상태 |', '|---|---|---|---|']
    for d in sorted(of_type(docs, 'assembly'),
                    key=lambda d: d['meta'].get('order', 999)):
        fn = os.path.basename(d['path'])
        lines.append('| [%s](%s) | %s | %s | %s |'
                     % (fn, fn, d['meta']['title'], d['meta'].get('summary', ''),
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


def gen_parts(docs, by_key, by_stem):
    used_by = {}
    for a in of_type(docs, 'assembly'):
        for p in a['meta']['relations'].get('uses', []):
            used_by.setdefault(p, []).append(a['stem'])
    lines = ['| ID | 문서 | 부품 | 사용 assembly | 상태 |',
             '|---|---|---|---|---|']
    for d in sorted(of_type(docs, 'part'), key=lambda d: id_sort_key(d['key'])):
        fn = 'parts/' + os.path.basename(d['path'])
        users = ', '.join(used_by.get(d['key'], [])) or '—'
        lines.append('| %s | [%s](%s) | %s | %s | %s |'
                     % (d['key'], fn, fn, d['meta']['title'], users,
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


def gen_components(docs, by_key, by_stem):
    lines = ['| 문서 | 컴포넌트 | 플랫폼 | 상태 |', '|---|---|---|---|']
    for d in sorted(of_type(docs, 'component'),
                    key=lambda d: d['meta'].get('order', 999)):
        fn = os.path.basename(d['path'])
        lines.append('| [%s](%s) | %s | %s | %s |'
                     % (fn, fn, d['meta']['title'], d['meta'].get('platform', ''),
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


def gen_terms(docs, by_key, by_stem):
    terms = of_type(docs, 'term')
    chunks = []
    seen_categories = [c for c in TERM_CATEGORY_ORDER] + sorted(
        {t['meta'].get('category', '?') for t in terms}
        - set(TERM_CATEGORY_ORDER))
    for category in seen_categories:
        rows = sorted([t for t in terms
                       if t['meta'].get('category') == category],
                      key=lambda d: d['meta'].get('order', 999))
        if not rows:
            continue
        lines = ['### %s' % category, '| 용어 | 문서 | 한 줄 정의 |',
                 '|---|---|---|']
        for d in rows:
            fn = os.path.basename(d['path'])
            lines.append('| %s | [%s](%s) | %s |'
                         % (d['meta']['title'], fn, fn,
                            d['meta'].get('summary', '')))
        chunks.append('\n'.join(lines))
    return '\n\n'.join(chunks)


def gen_designs(docs, by_key, by_stem):
    rows = of_type(docs, 'design')
    if not rows:
        return '(없음)'
    lines = ['| 문서 | 제목 | 근거 | 선행 issue | 상태 |', '|---|---|---|---|---|']
    for d in sorted(rows, key=lambda d: d['stem']):
        fn = os.path.basename(d['path'])
        based = ', '.join(d['meta']['relations'].get('based_on', [])) or '—'
        deps = ', '.join(d['meta']['relations'].get('depends_on', [])) or '—'
        lines.append('| [%s](%s) | %s | %s | %s | %s |'
                     % (fn, fn, d['meta']['title'], based, deps,
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


def gen_research(docs, by_key, by_stem):
    rows = of_type(docs, 'research')
    if not rows:
        return '(없음)'
    lines = ['| 문서 | 주제 | 요약 | 관련 |', '|---|---|---|---|']
    for d in sorted(rows, key=lambda d: d['meta'].get('order', 999)):
        fn = os.path.basename(d['path'])
        related = ', '.join(d['meta']['relations'].get('related_to', [])) or '—'
        lines.append('| [%s](%s) | %s | %s | %s |'
                     % (fn, fn, d['meta']['title'], d['meta'].get('summary', ''),
                        related))
    return '\n'.join(lines)


def gen_diagnoses(docs, by_key, by_stem):
    lines = ['| ID | 문서 | 진단(한글(영어)) | 상태 |', '|---|---|---|---|']
    for d in sorted(of_type(docs, 'diagnosis'),
                    key=lambda d: id_sort_key(d['key'])):
        fn = os.path.basename(d['path'])
        lines.append('| %s | [%s](%s) | %s | %s |'
                     % (d['key'], fn, fn, d['meta']['title'],
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


def gen_grounding_topics(docs, by_key, by_stem):
    lines = ['| 문서 | 주제 | 근거 대상(grounds) | 상태 |', '|---|---|---|---|']
    for d in sorted(of_type(docs, 'grounding-topic'), key=lambda d: d['stem']):
        fn = os.path.basename(d['path'])
        grounds = ', '.join(d['meta']['relations'].get('grounds', [])) or '—'
        lines.append('| [%s](%s) | %s | %s | %s |'
                     % (fn, fn, d['meta']['title'], grounds,
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


def gen_registries(docs, by_key, by_stem):
    # entities/ 하위 registry만 색인(다른 대항목의 registry는 각 대항목 README가 담당)
    lines = ['| 문서 | 등록부(한글(영어)) | 상태 |', '|---|---|---|']
    ents = [d for d in of_type(docs, 'registry')
            if os.path.basename(os.path.dirname(d['path'])) == 'entities']
    for d in sorted(ents, key=lambda d: d['stem']):
        fn = os.path.basename(d['path'])
        lines.append('| [%s](%s) | %s | %s |'
                     % (fn, fn, d['meta']['title'],
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


def gen_rules(docs, by_key, by_stem):
    lines = ['| 문서 | 규칙(한글(영어)) | 발화 진단(triggers) | 소비(consumes) | 상태 |',
             '|---|---|---|---|---|']
    for d in sorted(of_type(docs, 'rule'), key=lambda d: d['stem']):
        fn = os.path.basename(d['path'])
        rel = d['meta']['relations']
        trig = ', '.join(rel.get('triggers', [])) or '—'
        cons = ', '.join(rel.get('consumes', [])) or '—'
        lines.append('| [%s](%s) | %s | %s | %s | %s |'
                     % (fn, fn, d['meta']['title'], trig, cons,
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


def gen_templates(docs, by_key, by_stem):
    lines = ['| 문서 | 템플릿(한글(영어)) | 상태 |', '|---|---|---|']
    for d in sorted(of_type(docs, 'template'), key=lambda d: d['stem']):
        fn = os.path.basename(d['path'])
        lines.append('| [%s](%s) | %s | %s |'
                     % (fn, fn, d['meta']['title'],
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


def gen_diagnostics(docs, by_key, by_stem):
    lines = ['| 문서 | 진단 조건(한글(영어)) | 대상 진단(refines) | 근거 지식(grounded_in) | 상태 |',
             '|---|---|---|---|---|']
    for d in sorted(of_type(docs, 'diagnostic'), key=lambda d: d['stem']):
        fn = os.path.basename(d['path'])
        rel = d['meta']['relations']
        refines = ', '.join(rel.get('refines', [])) or '—'
        grounded = ', '.join(rel.get('grounded_in', [])) or '—'
        lines.append('| [%s](%s) | %s | %s | %s | %s |'
                     % (fn, fn, d['meta']['title'], refines, grounded,
                        STATUS_KO[d['meta']['status']]))
    return '\n'.join(lines)


GENERATORS = {
    'terms': gen_terms,
    'diagnoses': gen_diagnoses,
    'diagnostics': gen_diagnostics,
    'grounding_topics': gen_grounding_topics,
    'registries': gen_registries,
    'rules': gen_rules,
    'templates': gen_templates,
}


def run_index(docs, by_key, by_stem, check_only, errors):
    for readme, blocks in INDEX_BLOCKS.items():
        full = os.path.join(DOCS, readme)
        if not os.path.exists(full):
            errors.append('%s: index README missing' % readme)
            continue
        text = open(full).read()
        updated = text
        for block in blocks:
            begin, end = BEGIN % block, END
            pattern = re.compile(re.escape(begin) + r'\n.*?' + re.escape(end),
                                 re.DOTALL)
            if not pattern.search(updated):
                errors.append('%s: markers for block %r missing'
                              % (readme, block))
                continue
            content = GENERATORS[block](docs, by_key, by_stem)
            updated = pattern.sub(lambda m: begin + '\n' + content + '\n' + end,
                                  updated)
        if updated == text:
            continue
        if check_only:
            errors.append('%s: generated blocks stale — run '
                          '`python3 tools/docgraph.py index`' % readme)
        else:
            open(full, 'w').write(updated)
            print('regenerated %s' % readme)


# ---------------------------------------------------------------- validation

def run_validate(docs, by_key, by_stem, errors):
    priorities = {}
    for d in docs:
        meta, path = d['meta'], d['path']
        doc_type = meta.get('type')
        if doc_type not in DOC_TYPES:
            errors.append('%s: unknown type %r' % (path, doc_type))
            continue
        if 'title' not in meta:
            errors.append('%s: title missing' % path)
        # id <-> filename prefix
        if doc_type in ID_TYPES:
            if 'id' not in meta:
                errors.append('%s: id required for type %s' % (path, doc_type))
            else:
                prefix = d['stem'].split('-')[0].upper()
                if str(meta['id']).replace('-', '').upper() != prefix:
                    errors.append('%s: id %s does not match filename prefix'
                                  % (path, meta['id']))
        # status
        if doc_type in STATUS_VALUES:
            if meta.get('status') not in STATUS_VALUES[doc_type]:
                errors.append('%s: invalid status %r for type %s'
                              % (path, meta.get('status'), doc_type))
        # issue-specific
        if doc_type == 'issue':
            priority = meta.get('priority')
            if not isinstance(priority, int):
                errors.append('%s: issue priority missing' % path)
            elif priority in priorities:
                errors.append('%s: priority %d duplicates %s'
                              % (path, priority, priorities[priority]))
            else:
                priorities[priority] = d['key']
            has_resolution = 'resolved_by' in meta['relations']
            if meta.get('status') == 'resolved' and not has_resolution:
                errors.append('%s: resolved issue needs resolved_by' % path)
            if meta.get('status') == 'open' and has_resolution:
                errors.append('%s: open issue must not have resolved_by' % path)
        # relations
        for relation, targets in meta['relations'].items():
            if relation not in RELATIONS:
                errors.append('%s: unknown relation %r' % (path, relation))
                continue
            domains, ranges, _ = RELATIONS[relation]
            if doc_type not in domains:
                errors.append('%s: %s not allowed from type %s'
                              % (path, relation, doc_type))
            for target in targets:
                target_doc = resolve(target, by_key, by_stem)
                if target_doc is None:
                    errors.append('%s: %s target %r not found (or ambiguous)'
                                  % (path, relation, target))
                elif target_doc['meta'].get('type') not in ranges:
                    errors.append('%s: %s target %s has type %s (not allowed)'
                                  % (path, relation, target,
                                     target_doc['meta'].get('type')))
        # body links
        body = d['text']
        for m in LINK_RE.finditer(body):
            link = os.path.normpath(os.path.join(DOCS, d['dir'], m.group(1)))
            if not os.path.exists(link):
                errors.append('%s: broken body link %s' % (path, m.group(1)))
    # deprecated requirements should be superseded (warning-grade, but strict)
    superseded = set()
    for d in of_type(docs, 'requirement'):
        for target in d['meta']['relations'].get('supersedes', []):
            superseded.add(target)
    for d in of_type(docs, 'requirement'):
        if d['meta'].get('status') == 'deprecated' and d['key'] not in superseded:
            errors.append('%s: deprecated requirement has no superseding D'
                          % d['path'])
    # index freshness
    run_index(docs, by_key, by_stem, check_only=True, errors=errors)


# -------------------------------------------------------------------- export

EXTERNAL_LINK_RE = re.compile(r'\[([^\]]+)\]\((?:\.\./)+[^)]*\)')
BANNER = ('\n> **SNAPSHOT 사본** — 원본: 설계 repo의 `%s` (기준 commit `%s`).\n'
          '> 이 파일은 `docgraph.py export`가 생성 — **직접 수정 금지**, 변경은 원본에서\n'
          '> 수행 후 재export. 본문의 `D{n}`/`I{n}`은 원본 repo의 requirements/issues\n'
          '> 문서를 가리킨다.\n')


def load_manifest(name):
    path = os.path.join(ROOT, 'exports', name + '.manifest')
    if not os.path.exists(path):
        print('manifest not found: %s' % path)
        sys.exit(2)
    settings, files = {}, []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        key, _, value = line.partition(':')
        if key.strip() == 'file':
            files.append(value.strip())
        else:
            settings[key.strip()] = value.strip()
    return settings, files


def run_export(docs, name):
    import datetime
    import json
    import subprocess

    settings, files = load_manifest(name)
    target_specs = os.path.normpath(os.path.join(ROOT, settings['target_specs']))
    commit = subprocess.run(['git', '-C', ROOT, 'rev-parse', '--short', 'HEAD'],
                            capture_output=True, text=True).stdout.strip()
    dirty = bool(subprocess.run(['git', '-C', ROOT, 'status', '--porcelain',
                                 '--', 'docs'],
                                capture_output=True, text=True).stdout.strip())
    if dirty:
        print('warning: docs/ has uncommitted changes — '
              'snapshot content may be newer than base commit %s' % commit)
    os.makedirs(target_specs, exist_ok=True)
    entries = []
    for rel in files:
        text = open(os.path.join(ROOT, rel)).read()
        text = EXTERNAL_LINK_RE.sub(lambda m: '`%s`' % m.group(1), text)
        end = text.index('\n---\n', 4) + len('\n---\n')
        banner = BANNER % (rel, commit + ('+dirty' if dirty else ''))
        name_only = os.path.basename(rel)
        open(os.path.join(target_specs, name_only), 'w').write(
            text[:end] + banner + text[end:])
        entries.append({'source': rel, 'target': name_only})
        print('exported', name_only)
    manifest = {'base_commit': commit + ('+dirty' if dirty else ''),
                'exported_at': datetime.date.today().isoformat(),
                'files': entries}
    with open(os.path.join(target_specs, 'sync-manifest.json'), 'w') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    graph_target = settings.get('target_graph')
    if graph_target:
        nodes = []
        for d in docs:
            meta = d['meta']
            nodes.append({'key': d['key'], 'id': meta.get('id'),
                          'type': meta.get('type'), 'title': meta.get('title'),
                          'status': meta.get('status'),
                          'priority': meta.get('priority'),
                          'path': d['path'], 'relations': meta['relations']})
        full = os.path.normpath(os.path.join(ROOT, graph_target))
        with open(full, 'w') as f:
            json.dump({'base_commit': commit, 'nodes': nodes}, f,
                      ensure_ascii=False, indent=1)
        print('exported', os.path.basename(full), '(%d nodes)' % len(nodes))


FEEDBACK_SUGGESTIONS = {
    'issue-proposal': '신규 I{n} 등록 검토 (issues 색인 마지막 번호 + 1)',
    'param-change': '해당 D 문서의 ⚙ 값 갱신 + 논의 기록 → export 재실행',
    'spec-deviation': '해당 DESIGN_* 원본과 구현 비교 → 스펙 갱신 또는 구현 수정 결정',
}


def run_import_feedback(docs, by_key, by_stem, impl_path):
    feedback_dir = os.path.join(impl_path, 'docs', 'feedback')
    if not os.path.isdir(feedback_dir):
        print('feedback directory not found: %s' % feedback_dir)
        sys.exit(2)
    parse_errors = []
    open_count = 0
    for f in sorted(os.listdir(feedback_dir)):
        if not f.endswith('.md') or f == 'README.md':
            continue
        meta = parse_frontmatter(open(os.path.join(feedback_dir, f)).read(),
                                 f, parse_errors)
        if meta is None or meta.get('status') != 'open':
            continue
        open_count += 1
        targets = [t.strip() for t in
                   str(meta.get('targets', '')).strip('[]').split(',')
                   if t.strip()]
        print('%s — %s' % (f, meta.get('title', '(제목 없음)')))
        print('  kind: %s' % meta.get('kind', '?'))
        for t in targets:
            doc = resolve(t, by_key, by_stem)
            if doc is None:
                print('  target %s: NOT FOUND in design graph' % t)
            else:
                print('  target %s: %s (%s, %s)'
                      % (t, doc['path'], doc['meta'].get('type'),
                         doc['meta'].get('status', '—')))
        print('  → 제안 조치: %s'
              % FEEDBACK_SUGGESTIONS.get(meta.get('kind'), '수동 검토'))
        print()
    if parse_errors:
        print('\n'.join(parse_errors), file=sys.stderr)
    if not open_count:
        print('open feedback 없음')


# ------------------------------------------------------------------ analysis

def dependency_edges(docs, by_key, by_stem):
    """Edges (source, relation, target_key): source depends on target."""
    edges = []
    for d in docs:
        for relation, targets in d['meta']['relations'].items():
            if relation not in RELATIONS or not RELATIONS[relation][2]:
                continue
            for target in targets:
                target_doc = resolve(target, by_key, by_stem)
                if target_doc is not None:
                    edges.append((d['key'], relation, target_doc['key']))
    return edges


def run_impact(docs, by_key, by_stem, key):
    if key not in by_key:
        target_doc = resolve(key, by_key, by_stem)
        if target_doc is None:
            print('unknown key: %s' % key)
            sys.exit(1)
        key = target_doc['key']
    reverse = {}
    for source, relation, target in dependency_edges(docs, by_key, by_stem):
        reverse.setdefault(target, []).append((source, relation))
    frontier, depth, seen = [key], 0, {key}
    while frontier:
        depth += 1
        next_frontier = []
        rows = []
        for node in frontier:
            for source, relation in sorted(reverse.get(node, [])):
                if source in seen:
                    continue
                seen.add(source)
                next_frontier.append(source)
                d = by_key[source]
                rows.append('  %-28s %-12s --%s--> %s'
                            % (source, '(%s)' % d['meta']['type'],
                               relation, node))
        if rows:
            print('depth %d:' % depth)
            print('\n'.join(rows))
        frontier = next_frontier
    if len(seen) == 1:
        print('no documents depend on %s' % key)


def run_graph(docs, by_key, by_stem):
    print('flowchart LR')
    groups = {}
    for d in docs:
        doc_type = d['meta'].get('type')
        if doc_type in ('index', 'meta', 'term', 'overview', 'research'):
            continue
        groups.setdefault(doc_type, []).append(d)
    for doc_type, members in groups.items():
        print('  subgraph %s' % doc_type)
        for d in sorted(members, key=lambda d: id_sort_key(d['key'])):
            node = d['key'].replace('-', '_')
            print('    %s["%s"]' % (node, d['key']))
        print('  end')
    for source, relation, target in dependency_edges(docs, by_key, by_stem):
        if by_key[source]['meta']['type'] == 'term':
            continue
        print('  %s -- %s --> %s'
              % (source.replace('-', '_'), relation, target.replace('-', '_')))


def main():
    args = sys.argv[1:]
    commands = ('validate', 'index', 'impact', 'graph', 'export',
                'import-feedback')
    if not args or args[0] not in commands:
        print(__doc__)
        sys.exit(2)
    errors = []
    docs, by_key, by_stem = load_docs(errors)
    command = args[0]

    if command == 'validate':
        run_validate(docs, by_key, by_stem, errors)
    elif command == 'index':
        run_index(docs, by_key, by_stem, check_only='--check' in args,
                  errors=errors)
    elif command == 'impact':
        if len(args) < 2:
            print('usage: docgraph.py impact <key>')
            sys.exit(2)
        run_impact(docs, by_key, by_stem, args[1])
    elif command == 'graph':
        run_graph(docs, by_key, by_stem)
    elif command == 'export':
        if len(args) < 2:
            print('usage: docgraph.py export <manifest-name>')
            sys.exit(2)
        run_export(docs, args[1])
    elif command == 'import-feedback':
        if len(args) < 2:
            print('usage: docgraph.py import-feedback <impl-repo-path>')
            sys.exit(2)
        run_import_feedback(docs, by_key, by_stem, args[1])

    if errors:
        print('\n'.join(errors), file=sys.stderr)
        print('%d problem(s)' % len(errors), file=sys.stderr)
        sys.exit(1)
    if command == 'validate':
        print('OK — %d documents, all checks passed' % len(docs))


main()
