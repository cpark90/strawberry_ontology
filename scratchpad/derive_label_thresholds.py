#!/usr/bin/env python3
"""라벨 임계값 후보 역산 — 정답 보고서의 zone 인용 `Z\\d(라벨; 수치)`에서
라벨 유무별 필드 값 분포로 임계 경계를 추정한다.
주의: 인용 zone(worst top-2)만 관측 → 편향. vnv는 raw CSV 전 zone으로 재역산할 것.
사용: python derive_label_thresholds.py   (repo 루트에서)
출력: rules.md §4 후보 표의 경계 구간.
"""
import re, glob

files = glob.glob('online2/answers/reference_answers/score*/F*_answer.txt')

def parse_vals(s):
    d = {}
    for pat, key in [(r'주간\s*([\d.]+)℃','day'),(r'야간\s*([\d.]+)℃','night'),
                     (r'RH\s*([\d.]+)%','rh'),(r'CO2\s*([\d.]+)\s*ppm','co2'),
                     (r'배지온\s*([\d.]+)℃','rt'),(r'수분\s*([\d.]+)%','rwc'),
                     (r'EC\s*([\d.]+)\s*dS/m','rec'),
                     (r'FCU\s*([\d.]+)%','fcu'),(r'순환팬\s*([\d.]+)%','circ'),
                     (r'CO2공급\s*([\d.]+)%','co2sup'),(r'차광\s*([\d.]+)%','shade')]:
        m = re.search(pat, s)
        if m: d[key] = float(m.group(1))
    return d

cites = []
for f in files:
    t = open(f, encoding='utf-8').read()
    for m in re.finditer(r'Z\d\(([^)]*)\)', t):
        inner = m.group(1)
        if ';' not in inner: continue
        labs, vals = inner.split(';', 1)
        labels = {x.strip() for x in labs.split(',') if x.strip()}
        cites.append((labels, parse_vals(vals)))

print("총 zone 인용:", len(cites))

label_field = {
    'CO2 부족':('co2','low'), '고습':('rh','high'), '야간 저온':('night','low'),
    '배지 함수율 낮음':('rwc','low'), '배지 EC 낮음':('rec','low'), '배지 EC 높음':('rec','high'),
    '근권 저온':('rt','low'),
    'CO2 공급 낮음':('co2sup','low'), 'FCU 장시간 가동':('fcu','high'), '순환팬 낮음':('circ','low'),
}

for label, (fld, direction) in label_field.items():
    withl = [v[fld] for lab, v in cites if label in lab and fld in v]
    without = [v[fld] for lab, v in cites if label not in lab and fld in v]
    if not withl:
        print(f"[{label}] 관측 없음"); continue
    if direction == 'low':
        b = f"{max(withl):.2f} ~ {min(without):.2f}" if without else f"관측최대 {max(withl):.2f}(비라벨 0)"
        print(f"[{label}] 값 < 임계  경계 {b}  (라벨 {len(withl)}/비라벨 {len(without)})")
    else:
        b = f"{max(without):.2f} ~ {min(withl):.2f}" if without else f"관측최소 {min(withl):.2f}(비라벨 0)"
        print(f"[{label}] 값 > 임계  경계 {b}  (라벨 {len(withl)}/비라벨 {len(without)})")
