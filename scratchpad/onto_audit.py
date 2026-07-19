#!/usr/bin/env python3
"""온톨로지 관리 도구 — ONTOLOGYSTYLE §6 셀프체크 자동화.
ontology/ (+ feedback/) markdown을 스캔해 관계·무결성 이슈를 보고한다.
검사: (1) broken 상대링크 (2) dangling/orphan id (3) orphan 문서 (4) SSOT 중복 정의 후보.
사용: python onto_audit.py   (repo 루트에서)
"""
import os, re, glob
from collections import defaultdict

ROOT = "ontology"
ID_RE = re.compile(r'\b((?:DX|FT|LB|NUT|PHY|DIS|PEST|ENV|SUB|SEC|ZONE|TBL)_[A-Z0-9_]+)\b')
LINK_RE = re.compile(r'\[[^\]]*\]\(([^)]+)\)')

def md_files(root):
    return sorted(glob.glob(f"{root}/**/*.md", recursive=True))

files = md_files(ROOT)
texts = {f: open(f, encoding="utf-8").read() for f in files}

# ---- (1) broken 상대 링크 ----
broken = []
for f, t in texts.items():
    base = os.path.dirname(f)
    for m in LINK_RE.finditer(t):
        target = m.group(1).split("#")[0].strip()
        if not target or target.startswith(("http", "mailto:")):
            continue
        path = os.path.normpath(os.path.join(base, target))
        if not os.path.exists(path):
            broken.append((f, target))

# ---- (2) id 인벤토리: 정의 위치 추정 ----
# 템플릿 slot({X})·prefix 조각(끝이 _)은 entity id가 아니므로 제외한다.
SLOT_RE = re.compile(r'\{[^}]*\}')
id_files = defaultdict(set)          # id -> 등장 파일 전체
id_bare = defaultdict(int)           # id -> {} 밖 등장 횟수(진짜 참조)
id_def_files = defaultdict(set)      # id -> 정의로 보이는 파일
id_fm_home = defaultdict(set)        # id -> frontmatter `id:`로 선언한 파일(권위 정의처)
for f, t in texts.items():
    for line in t.splitlines():
        ids = ID_RE.findall(line)
        bare_line = SLOT_RE.sub("", line)          # 슬롯 제거 후 남는 참조
        bare_ids = set(ID_RE.findall(bare_line))
        for i in ids:
            id_files[i].add(f)
            if i in bare_ids:
                id_bare[i] += 1
        # frontmatter의 `id: X`가 권위 있는 정의처(docgraph SSOT)
        fm_id = re.match(r'^id:\s*([A-Za-z0-9_]+)\s*$', line)
        if fm_id:
            id_def_files[fm_id.group(1)].add(f)
            id_fm_home[fm_id.group(1)].add(f)
        if ids and (line.lstrip().startswith("|") and ("`"+ids[0]+"`") in line
                    or "[" + ids[0] + "]" in line
                    or re.search(r'\[.*'+re.escape(ids[0])+r'.*\]', line)
                    or line.startswith("#")):
            for i in ids:
                id_def_files[i].add(f)

# 실참조 id만: 슬롯 밖 등장이 있고, prefix 조각(끝 _)이 아님
all_ids = {i for i in id_files if id_bare.get(i) and not i.endswith("_")}
never_defined = sorted(i for i in all_ids if not id_def_files.get(i))

# ---- (3) orphan 문서: 어떤 문서에서도 링크되지 않는 .md (README 제외 대상) ----
linked_targets = set()
for f, t in texts.items():
    base = os.path.dirname(f)
    for m in LINK_RE.finditer(t):
        target = m.group(1).split("#")[0].strip()
        if target and not target.startswith(("http", "mailto:")):
            linked_targets.add(os.path.normpath(os.path.join(base, target)))
orphans = [f for f in files
           if os.path.basename(f) != "README.md"
           and f not in linked_targets]

# ---- (4) SSOT 중복 정의: 같은 id가 home 계층에서 2+ 파일에 정의 ----
# core id(DX/FT/LB/ZONE/SEC)의 home은 entities/, knowledge id는 knowledge/ leaf(비README).
# 그 외(README·rules·grounding·templates)의 등장은 참조로 보고 정의로 세지 않는다.
# SSOT 위반 = 같은 id를 frontmatter로 2+ 파일이 선언(docgraph도 unique key로 강제).
multi_def = {i: sorted(fs) for i, fs in id_fm_home.items() if len(fs) > 1}

print("="*60)
print(f"온톨로지 감사 — {len(files)} 문서, {len(all_ids)} 고유 id")
print("="*60)
print(f"\n[1] Broken 링크: {len(broken)}")
for f, tgt in broken[:40]:
    print(f"    {f} -> {tgt}")
print(f"\n[2] 정의처 없는 id(참조만, dangling 후보): {len(never_defined)}")
for i in never_defined[:60]:
    print(f"    {i}  (등장: {', '.join(sorted(os.path.relpath(x, ROOT) for x in id_files[i])[:3])} …)")
print(f"\n[3] Orphan 문서(어디서도 링크 안됨, README 제외): {len(orphans)}")
for f in orphans[:60]:
    print(f"    {os.path.relpath(f, ROOT)}")
print(f"\n[4] SSOT 중복정의 후보(같은 id, 2+ 파일 정의신호): {len(multi_def)}")
for i, fs in list(multi_def.items())[:30]:
    print(f"    {i}: {', '.join(os.path.relpath(x, ROOT) for x in fs)}")
