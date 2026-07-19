#!/usr/bin/env python3
"""vnv: 신규 grounding(DX_CROWN_ROT/DOUBLE_SPOT/PHYTOPHTHORA) 인용 대조.
각 (page, quote)가 pdf1.txt 의 해당 form-feed page 에 실재하는지 확인.
재실행: python3 scratchpad/vnv_grounding_new.py
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF1 = os.path.join(ROOT, "scratchpad", "ref_text", "pdf1.txt")

pages = open(PDF1, encoding="utf-8", errors="replace").read().split("\f")
# pages[i] 는 (i+1) 페이지로 가정(report 01 form-feed page 기준)

def norm(s):
    # 공백·개행 제거해 OCR 줄바꿈 견딤
    return re.sub(r"\s+", "", s)

npages = [norm(p) for p in pages]

# 검증할 (page, quote) — 신규 grounding 3파일에서 직접 발췌
checks = {
  "DX_CROWN_ROT": [
    (85, "초기 저온과 과습상태에서 새순에 찬 물방울이 떨어질 때 생김"),
    (85, "25℃이하의 다습환경에서 발생"),
    (85, "토양전염성 곰팡이 병해임"),
    (85, "생장점 부근의 연약한잎과 크라운이 갈변하기 시작함"),
    (85, "점차 크라운 상단이 흑갈색으로 변하며 말라죽는다"),
    (85, "치료용 카브리오에이 살포함"),
  ],
  "DX_DOUBLE_SPOT": [
    (92, "피해받은 잎에서 월동후 고온에서 비산하여 병반을 만든다"),
    (92, "비료성분이 적고 생육부진시 다발생하는 병해임"),
    (92, "포자 발육적온은 28-30도의 고온임"),
    (92, "하엽에 적자색의 작은 반점이 생김"),
    (92, "런너와 엽병에 적자색 장타원형의 움푹 들어간 병반생기고 고사한다"),
    (92, "규산영양제 살포로 조직을 강화함"),
  ],
  "DX_PHYTOPHTHORA": [
    (90, "토양전염과 물에 의한 전염으로 과습조건에서 환기부족시 발생함"),
    (90, "중고온성 균으로 한번 발생하면 약제 방제효과가 적다"),
    (90, "배수불량, 과다관수, 양액재배, 장마기 노지 육묘포장에서 다발생함"),
    (90, "설향품종이 특히 역병에 약하다"),
    (90, "과실은 수침상의 회갈색되고 흰곰팡이가 발생하고 악취가 난다"),
    (51, "처음에 잎이 시들고 화방이 쳐지기 시작한다"),
    (51, "뿌리를 캐보면 조직이 물러지면서 분리된다"),
    (30, "역병 등록약제인 커튼입상수화제 안전 사용함"),
    (110, "역병"),   # 표 행, 부분 확인
  ],
}

total = ok = 0
misp = []  # 텍스트는 있으나 페이지 다름
missing = []  # 텍스트 자체 없음
for dx, items in checks.items():
    print(f"\n=== {dx} ===")
    for pg, q in items:
        total += 1
        nq = norm(q)
        on_page = (1 <= pg <= len(npages)) and (nq in npages[pg-1])
        if on_page:
            ok += 1
            print(f"  ✅ p{pg}: {q[:34]}…")
        else:
            # 다른 페이지에 있나?
            found = [i+1 for i, p in enumerate(npages) if nq in p]
            if found:
                misp.append((dx, pg, found, q))
                print(f"  ⚠️  p{pg} 불일치 — 실제 p{found}: {q[:34]}…")
            else:
                missing.append((dx, pg, q))
                print(f"  ❌ p{pg} 텍스트 없음: {q[:34]}…")

print(f"\n--- 요약: {ok}/{total} page-정확 실재 | 오page {len(misp)} | 누락 {len(missing)} ---")
