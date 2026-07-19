#!/usr/bin/env python3
"""vnv: 이미지 참조 무결성 검증.
- knowledge/*.md + assets/pdf_images/README.md 의 모든 이미지 링크가 실제 파일로 해소되는지
- 디스크의 실제 파일 중 어디에서도 참조되지 않는 orphan 이 있는지
재실행: python3 scratchpad/vnv_images.py
"""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMGROOT = os.path.join(ROOT, "assets", "pdf_images")

# 1) 디스크 실제 파일 집합
disk = set()
for d in ("PDF1", "PDF2", "PDF3"):
    dd = os.path.join(IMGROOT, d)
    if os.path.isdir(dd):
        for f in os.listdir(dd):
            if f.lower().endswith((".jpg", ".png")):
                disk.add(f"{d}/{f}")

# 2) 참조 수집: 링크 target 이 assets/pdf_images 아래 이미지인 것만
imglink = re.compile(r"\]\(([^)]*assets/pdf_images/(PDF\d)/([^)]+?\.(?:jpg|png|jpeg)))\)", re.I)
refs = {}  # "PDFn/file" -> [source files]
src_files = [os.path.join(IMGROOT, "README.md")]
src_files += glob.glob(os.path.join(ROOT, "ontology", "knowledge", "**", "*.md"), recursive=True)

for sf in src_files:
    try:
        txt = open(sf, encoding="utf-8").read()
    except Exception:
        continue
    for m in imglink.finditer(txt):
        pdf, fn = m.group(2), os.path.basename(m.group(3))
        key = f"{pdf}/{fn}"
        refs.setdefault(key, []).append(os.path.relpath(sf, ROOT))

# 3) 대조
referenced = set(refs)
dangling = sorted(referenced - disk)     # 참조하나 파일 없음
orphan = sorted(disk - referenced)       # 파일 있으나 참조 없음

print(f"disk files: {len(disk)} | referenced distinct: {len(referenced)} | ref links total: {sum(len(v) for v in refs.values())}")
print(f"\n[DANGLING] 참조하나 파일 없음: {len(dangling)}")
for k in dangling:
    print(f"  - {k}   <- {', '.join(sorted(set(refs[k])))}")
print(f"\n[ORPHAN] 파일 있으나 어디서도 참조 안됨: {len(orphan)}")
for k in orphan:
    print(f"  - {k}")
