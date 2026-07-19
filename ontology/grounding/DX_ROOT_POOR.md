---
id: DX_ROOT_POOR
type: diagnosis
title: "뿌리 발육 부진 (root development failure)"
status: draft
---

# grounding/DX_ROOT_POOR (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)
> 표기: 정규화된 표현(normalized expression) + 한글 용어(영어 용어) 병기 (CLAUDE.md 규칙).
> feature 참조는 entity id로 — 정의는 `../entities/features.md`(SSOT).

## DX_ROOT_POOR — 뿌리 발육 부진(root development failure)

전신성 진단(systemic diagnosis). 근권(root zone)의 고EC(high electrical conductivity)·저온(low
temperature)·과습/과건(over-wet/over-dry)으로 뿌리 활력(root vigor)이 떨어지고 지상부 생육(shoot
growth)이 함께 둔화되는 장해.

**관련 feature(정규화)**
- 배지 EC zone평균(substrate EC, zone mean) — `FT_REC` — 원 컬럼 `substrate_ec_ds_m`의 zone 평균.
- 배지 EC zone최대(substrate EC, zone max) — `FT_REC_MAX` — `substrate_ec_ds_m`의 zone 최대.
- 배지온(substrate temperature) — `FT_RT` · 배지 함수율(substrate water content) — `FT_RWC`.

**원인(cause)**
- PDF1 p39: "EC가 1.2이상되면서 서서히 뿌리가 갈변"
- PDF1 p49: "토양에 축적된 고농도 염류로 삼투압에 의해 뿌리속 수분을 계속 뺏기게 된다"
- PDF1 p26: "지온 너무 높으면 뿌리활력저하로 흡수저하 · 수분이 많으면 토양내 공기부족, 흡수장해"
- PDF1 p20: "과습시 세근발생이 안되고 직근위주 · 심하면 뿌리가 물러지면서 갈변"
- PDF3 p4: 근권부의 염농도가 과도하게 높을 때 뿌리에 피해를 유발하고 다른 원소의 흡수량이 저하됨(표 요약, OCR 표붕괴)
- PDF3 p18: "상토가 건조하여 토양 용액이 농축되면 뿌리가 고사한다 · 뿌리 선단부가 고사될 경우 역병균등이 원인이 된 뿌리썩음 발생"

**관리(management)**
- PDF1 p19: "활착후 개화기까지는 관수량이 약간 적도록 하여 뿌리신장을 돕는다"
- PDF1 p80: "발근제,활력근,붕산살포(관주)"
- PDF3 p18(대책): "시비 농도를 낮춘다 · 시비 횟수를 줄인다 · 관개수의 양을 증가시켜 배수공을 통해 용탈시킨다"
- PDF1 p16: "35% 차광막 피복하고 발근제와 칼슘제를 엽면살포"

**수치기준(quantitative criteria)** — 근권 EC·배지온 관련 도메인 지식:
- PDF1 p27: "극단적 사질토에선 EC1.0부터 장해가 발생 · 일반토양에서 EC1.5부터 급격히 고사" · PDF1 p39: EC가 1.2이상되면서 서서히 뿌리가 갈변
- PDF1 p17: "지하부 생육적온은 18-20℃ 기준임 · 저온한계 지온 12~13℃ · 고온한계 지온은 30℃로 생육장해가 생김"
- PDF3 p16: 혼합상토 EC 해석표(포화추출 dS/m) — 5.00–6.00 위조현상 발현·잎 가장자리의 황화현상(표 요약, OCR 표붕괴), >6.00 "위조 및 수확 불가"
