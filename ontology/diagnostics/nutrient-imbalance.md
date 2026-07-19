---
id: DGN_NUTRIENT_IMBALANCE
type: diagnostic
title: "영양 과부족 장해 조건 (nutrient imbalance conditions)"
status: draft
relations:
  refines: [DX_NUTRIENT_IMBALANCE]
  grounded_in: [NUT_IMBALANCE]
---

# 영양 과부족 장해 조건 (nutrient imbalance conditions)

`DX_NUTRIENT_IMBALANCE`(영양 과부족 장해, nutrient imbalance)의 조건을 grounded 지식에
근거해 정의한다. 근거 지식: `../knowledge/nutrients/nutrient-imbalance.md`(NUT_IMBALANCE).

## 조건 (knowledge-grounded)

- **저EC(결핍역)** — 상토 EC가 낮으면 결핍 증상이 발현. 근거:
  `../knowledge/nutrients/nutrient-imbalance.md` (PDF3 p3 "상토의 EC가 0.30dS/m 이하일 때(포화추출법)" 결핍증상 발현).
- **지온·수분에 의한 흡수 저하** — 지온이 너무 높으면 뿌리활력 저하로 흡수가 저하되고, 수분이
  적으면 질소·가리 다량성분 흡수가 적으며 칼슘 흡수력이 떨어짐. 근거: `nutrient-imbalance.md`
  (PDF1 p26 "지온 너무 높으면 뿌리활력저하로 흡수저하 · 수분이 적으면 질소, 가리 다량성분 흡수적음 · 이동성이 약한 칼슘의 흡수력이 떨어짐").
- **길항작용에 의한 편중 흡수(과잉역)** — 성분 간 최적 비율이 무너지면 편중 흡수로 과부족.
  근거: `nutrient-imbalance.md` (PDF3 p5 "최적 비율은 4K : 2Ca : 1Mg" · 질소와 칼륨 "1N : 1K의 비율이 추천됨").
- **성분별 결핍/과잉 증상** — 칼슘·붕소·철·마그네슘 등 성분별 결핍/과잉 증상은 종합표로 소급.
  근거: `nutrient-imbalance.md` (PDF1 p55 성분별 종합표: 칼슘 부족 "윗잎 황화, 오그라듬, 갈변고사, 고온시 활착부진" · 붕소 결핍 "생장점 생육정지 및 위축, 갈변고사, 뿌리장해, 축엽" · 철 결핍 "신엽의 엽맥을 제외한 황백화, 기형과(잘록)" · 마그네슘 결핍 "엽맥사이 황화 현상, 잎 끝 말림").

## 확장 노트

- 이 진단은 성분별 결핍/과잉의 상위(요약 레퍼런스)다. 개별 성분은 `DX_CA_DEF`(칼슘결핍) 및
  `../knowledge/nutrients/` 하위 문서(NUT_N·NUT_K·NUT_CA·NUT_MG·NUT_B·NUT_FE 등)로 세분되며,
  본 진단은 어느 단일 진단으로 확정되지 않는 복합 과부족을 관측한다.
- 정량 기준: EC 0.30dS/m 이하 결핍 발현(PDF3 p3), 길항 최적 비율 4K:2Ca:1Mg·1N:1K(PDF3 p5).

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_REC`(배지 EC) 결핍 — 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F10** (`FT_REC` 결핍 → `DX_NUTRIENT_IMBALANCE` 결핍측 위험). 근거는 이 진단의 EC ≤0.30
  dS/m 결핍역(PDF3 p3)과 동일.
- **등급 산출**: 위험도 = `FT_REC` 결핍 소속도 → 高/中/低. 크리스프 1B-2(`FT_REC≤0.30`)의 soft
  보완(경계 저EC를 급변 없이 등급화). 과잉역(길항 편중)은 조직 함량 관측 필요.
