---
id: DGN_P_DEF
type: diagnostic
title: "인산 결핍 조건 (phosphorus deficiency conditions)"
status: draft
relations:
  refines: [DX_P_DEF]
  grounded_in: [NUT_P]
---

# 인산 결핍 조건 (phosphorus deficiency conditions)

`DX_P_DEF`(인산 결핍, phosphorus deficiency)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/macro/P.md`(NUT_P).

## 조건 (knowledge-grounded)

- **발현 부위(이동성 국소화)** — 증상이 **노엽/하위엽(lower/old leaf)**에서 시작. 인(P)은 이동성(mobile)
  원소. 참조: `OBS_SYMPTOM_PART`(노엽). 근거: `P.md` (PDF3 p17/p22 "노엽의 엽신이 자주색으로 변함").
- **양상(딸기 3특징)** — ①황화 후 즉시 고사(질소 결핍과 대비), ②하위엽 농록색/자주색(안토시아닌),
  ③숙기지연·암술 주두 발육억제. 참조: `OBS_SYMPTOM_PATTERN`(적변·황화). 근거: `P.md` (PDF2 p64).
- **급액/배지 pH 임계(결핍유발 pH)** — 강산성 또는 알칼리 조건서 인 유효도 급감(교정 목표 약 6.0 약산성).
  참조: `FT_PH`(급액 pH, nutrient solution pH). 근거: `P.md` (PDF3 p21/p23, PDF2 p8 "강산성서 Al·Fe와
  결합해 불용성 침전").
- **과습·길항 신호** — 상토 함수량 高(과습)·질산태질소 高·철 高·아연 高 시 P 흡수 제한/억제. 참조:
  `FT_REC`(배지 EC)·관측. 근거: `P.md` (PDF2 p42~43).
- **조직 함량 임계(관측 필요, requires observation)** — 잎 P < 0.3%(수확 최저한계) 이면 결핍 방향. 참조:
  `OBS_TISSUE`. 근거: `P.md` (PDF2 p2).

## 확장 노트

- **P결핍 자주색화 vs 저온 적자화(anthocyanin) 감별**: 노엽 자주색은 저온에 의한 전류(translocation)
  저하(적온 13℃·현저저하 ≤6℃, `DX_POOR_COLOR`)로도 발현된다. P결핍은 **신장억제+진녹색·숙기지연**을
  동반. 근거: PDF2 p56/p65.
- **원인 인자(약근거)**: 강산성 토양의 알루미늄 장해(Al toxicity)가 체내 인산 불용화를 통해 P결핍을 심화
  — `../knowledge/nutrients/harmful/Al.md`(PDF2 p8) 참조. grounded_in 보강 후보.
- 새 근거는 grounded_in에 knowledge 노드를 추가한다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) 산성·알칼리 **양극단** 집합(강산성·알칼리서 인 유효도 급감) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 `F#` 없음(P 특이 pH 단일임계 부재). IF `FT_PH` 산성 ∨ 알칼리 소속(약, OR=max) THEN 위험 상향 대리 — 확정은 조직 함량(관측). 근거는 기존 조건과 동일 — `P.md` (PDF3 p21/p23, PDF2 p8).
- **등급 산출**: 위험도는 `OBS_TISSUE`(잎 P < 0.3%) 관측 위주 → "관측 필요"로 유지(퍼지 대상 아님). `FT_PH` 양극단 소속은 부분 가중만.
