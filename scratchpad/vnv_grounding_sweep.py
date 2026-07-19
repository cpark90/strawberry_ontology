#!/usr/bin/env python3
"""vnv: grounding/ 전체 인용 소급성 전수 검증.
각 grounding/*.md 의 `PDF{n} p{N}: "quote" · "quote"` 인용을 pdfN.txt 해당 page(±1 straddle)에서 확인.
page 마커 '===== PDFn PAGE N =====' 기준. PDF1 은 세로라벨 문자 끼임 관대 처리.
재실행: python3 scratchpad/vnv_grounding_sweep.py
"""
import os, re, glob
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(ROOT, "scratchpad", "ref_text")

# 1) 페이지 인덱스: {pdf_num: {page_int: normalized_text}}
PAGE_MARK = re.compile(r'=+\s*PDF(\d)\s+PAGE\s+(\d+)\s*=+')
def norm(s): return re.sub(r"\s+", "", s)
LABELCH = re.compile(r"[증상판단발병원인방제대책구분병해]")  # PDF1 세로 라벨열 문자
def norm_lbl(s): return LABELCH.sub("", norm(s))

pages = defaultdict(dict)
for n in (1, 2, 3):
    txt = open(os.path.join(REF, f"pdf{n}.txt"), encoding="utf-8", errors="replace").read()
    parts = PAGE_MARK.split(txt)
    # parts: [pre, pdf, page, body, pdf, page, body, ...]
    for i in range(1, len(parts), 3):
        pg = int(parts[i+1]); body = parts[i+2]
        pages[n][pg] = body

# 2) 인용 추출: 각 파일에서 'PDF{n} p{N}' 뒤의 따옴표 문자열들
CITE_HEAD = re.compile(r'PDF(\d)\s*p(\d+)\s*:?')
QUOTE = re.compile(r'"([^"]+)"')

def check_quote(pdf, pg, q):
    nq, nql = norm(q), norm_lbl(q)
    pg_pages = pages.get(pdf, {})
    def has(p):
        b = pg_pages.get(p)
        if not b: return False
        nb = norm(b)
        return nq in nb or (pdf == 1 and nql in norm_lbl(b))
    if has(pg): return "exact"
    if has(pg-1) or has(pg+1): return "straddle"
    # 아무 페이지에나 있나
    for p, b in pg_pages.items():
        nb = norm(b)
        if nq in nb or (pdf == 1 and nql in norm_lbl(b)):
            return f"mispage:{p}"
    return "MISSING"

files = sorted(glob.glob(os.path.join(ROOT, "ontology", "grounding", "*.md")))
tot = exact = strad = misp = miss = 0
missing_detail = []
misp_detail = []
per_pdf = defaultdict(lambda: [0,0,0,0])  # pdf -> [exact,straddle,misp,miss]

for f in files:
    txt = open(f, encoding="utf-8").read()
    # 라인 단위로 현재 PDF/page 문맥을 추적하며 따옴표 인용 확인
    cur = None
    for line in txt.splitlines():
        m = CITE_HEAD.search(line)
        if m:
            cur = (int(m.group(1)), int(m.group(2)))
        if cur:
            for qm in QUOTE.finditer(line):
                raw = qm.group(1).strip()
                # 한 따옴표 안에 ' · '(middle dot)로 이어붙인 다중 원문줄은 조각별로 분리 검증
                for q in re.split(r"\s*·\s*", raw):
                    q = q.strip()
                    if len(norm(q)) < 6:  # 너무 짧은 표 조각 skip
                        continue
                    tot += 1
                    r = check_quote(cur[0], cur[1], q)
                    pj = cur[0]
                    if r == "exact": exact += 1; per_pdf[pj][0]+=1
                    elif r == "straddle": strad += 1; per_pdf[pj][1]+=1
                    elif r.startswith("mispage"):
                        misp += 1; per_pdf[pj][2]+=1
                        misp_detail.append((os.path.basename(f), cur, r, q[:40]))
                    else:
                        miss += 1; per_pdf[pj][3]+=1
                        missing_detail.append((os.path.basename(f), cur, q[:50]))

print(f"grounding 파일 {len(files)}개, 검증 인용 {tot}건")
print(f"  exact(라벨page 정확)   : {exact}")
print(f"  straddle(±1 경계)      : {strad}")
print(f"  mispage(다른 page 실재): {misp}")
print(f"  MISSING(어디에도 없음) : {miss}")
print(f"\nPDF별 [exact,straddle,mispage,missing]:")
for pj in sorted(per_pdf): print(f"  PDF{pj}: {per_pdf[pj]}")

print(f"\n--- MISSING 상세({len(missing_detail)}) ---")
for fn, c, q in missing_detail[:60]:
    print(f"  {fn}  PDF{c[0]} p{c[1]}: {q}")
print(f"\n--- MISPAGE 상세({len(misp_detail)}) 상위 30 ---")
for fn, c, r, q in misp_detail[:30]:
    print(f"  {fn}  라벨 PDF{c[0]} p{c[1]} → {r}: {q}")
