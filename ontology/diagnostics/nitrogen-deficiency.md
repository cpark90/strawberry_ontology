---
id: DGN_N_DEF
type: diagnostic
title: "질소 결핍 조건 (nitrogen deficiency conditions)"
status: draft
relations:
  refines: [DX_N_DEF]
  grounded_in: [NUT_N]
---

# 질소 결핍 조건 (nitrogen deficiency conditions)

`DX_N_DEF`(질소 결핍, nitrogen deficiency)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/macro/N.md`(NUT_N).

## 조건 (knowledge-grounded)

- **발현 부위(이동성 국소화)** — 증상이 **노엽/하위엽(lower/old leaf)**에서 시작. 질소(N)는
  이동성(mobile) 원소라 노엽→신생엽으로 재이동하며 노엽부터 황화. 참조: `OBS_SYMPTOM_PART`(노엽).
  근거: `N.md` (PDF2 p2 "하위엽에서 상부의 신생엽으로 질소가 이동하므로 하위엽에서 먼저 발생",
  PDF3 p17 "질소 결핍(노엽의 황화)").
- **양상** — 하위엽 끝에서부터 황화(chlorosis) 후 괴사·탈락, 신생엽보다 연한 녹색. 참조:
  `OBS_SYMPTOM_PATTERN`(황화). 근거: `N.md` (PDF2 p16).
- **딸기 특이 신호** — 화방신장 부진·소형과. 근거: `N.md` (PDF1 p56).
- **저온 흡수저하** — 재배온도가 낮으면 질산태질소(NO3-N) 흡수 감소. 참조: `FT_RT`(지온, root-zone temp).
  근거: `N.md` (PDF2 p18).
- **길항 신호** — 칼륨(K) 시비 과다 시 N-K 길항으로 흡수 저하(권장비 1N:1K). 근거: `N.md` (PDF3 p5).
- **조직 함량 임계(관측 필요, requires observation)** — 잎 N < 1.5%(정상 1.5~3.0%) 이면 결핍 방향.
  참조: `OBS_TISSUE`. 근거: `N.md` (PDF2 p2).

## 확장 노트

- **N결핍 vs 병해 감별**: N결핍은 위조(시들음)를 동반하지 않는다 — 황화+위조 동반 시 병해충을 우선
  의심. 근거: `../knowledge/nutrients/**` 및 diagnosis-method (PDF2 p60).
- **N결핍 vs Mg결핍 엽맥 감별**: 노엽에서 **엽맥까지 함께 황화**되면 N결핍, **엽맥은 녹색 유지하고
  엽신만 엽맥간 황화**면 Mg결핍(`DX_MG_DEF`). 근거: PDF2 p56/p60.
- 새 근거는 grounded_in에 knowledge 노드를 추가한다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) — 질소는 pH 특이 결핍임계가 없어(F8/F9 미해당) **약한 대리**로만. (`FT_RT` 저온은 질산태질소 흡수저하 대리로 부가.) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 `F#` 없음(fuzzy-decision §2에 질소 pH 규칙 없음). IF `FT_PH` 극단 소속(약) THEN 위험 소폭 상향 대리에 그친다 — 주 판정은 발현 부위·조직 함량(관측). 근거는 기존 조건과 동일 — `N.md` (PDF2 p2/p18).
- **등급 산출**: 위험도는 `OBS_TISSUE`(잎 N < 1.5%) 관측 위주 → "관측 필요"로 유지(퍼지 대상 아님). `FT_PH`·`FT_RT` 소속은 부분 가중만.
