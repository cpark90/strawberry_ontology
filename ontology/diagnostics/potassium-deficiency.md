---
id: DGN_K_DEF
type: diagnostic
title: "칼륨 결핍 조건 (potassium deficiency conditions)"
status: draft
relations:
  refines: [DX_K_DEF]
  grounded_in: [NUT_K]
---

# 칼륨 결핍 조건 (potassium deficiency conditions)

`DX_K_DEF`(칼륨 결핍, potassium deficiency)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/macro/K.md`(NUT_K).

## 조건 (knowledge-grounded)

- **발현 부위(이동성 국소화)** — 증상이 **노엽/하위엽(lower/old leaf)**에서 시작. 칼륨(K)은
  이동성(mobile) 원소. 참조: `OBS_SYMPTOM_PART`(노엽). 근거: `K.md` (PDF3 p17 "노엽의 가장자리가
  반점형태로 괴사한 후 점차 안쪽으로 확산").
- **양상** — 노엽 엽연(가장자리) 황화→갈색 고사(불에 그을린 모양), 가장자리→안쪽 확산; 또는 엽병-엽신
  연결부 진갈색 큰 반점 후 괴사. 참조: `OBS_SYMPTOM_PATTERN`(괴사·반점). 근거: `K.md` (PDF2 p3, PDF3 p24).
- **저온 흡수저하** — 저온 관리 시 K 흡수 급감(동절기 저온→스폰지과 유발). 참조: `FT_RT`(지온). 근거:
  `K.md` (PDF2 p18/p69).
- **길항 신호** — 상토 Mg 高·Ca 高·NH4-N 高(30~40ppm 초과)·Na 高 시 K 흡수 억제; K↔Mg 경합. 근거:
  `K.md` (PDF2 p44/p10, 최적비 4K:2Ca:1Mg PDF3 p5).
- **조직 함량 임계(관측 필요, requires observation)** — 잎 K < 1.5%(수확기 정상 하한) 이면 결핍 방향.
  참조: `OBS_TISSUE`. 근거: `K.md` (PDF2 p3).

## 확장 노트

- **K결핍 엽연 괴사 vs EC 과잉(염류장해) 감별**: 노엽 가장자리 회색/갈색 마름은 배지 EC 과잉
  (`DX_SALT_INJURY`)으로도 발현. K결핍은 저온·추비 부족 이력과 스폰지과 신호를 동반. 근거: PDF2 p56.
- **K결핍 vs Mg결핍**: 둘 다 노엽서 발현하나 K는 **엽연 괴사(가장자리)**, Mg는 **엽맥간 황화(내부)**로
  구분. Mg 고농도 시비가 K 결핍을 유발할 수 있어 K↔Mg 균형 함께 검토. 근거: `K.md`/`Mg.md` (PDF2 p10).
- 새 근거는 grounded_in에 knowledge 노드를 추가한다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) — 칼륨은 pH 특이 결핍임계가 없어 **약한 대리**로만. (`FT_RT` 저온은 K 흡수저하 대리로 부가.) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 `F#` 없음. 주 판정은 발현 부위·조직 함량·저온 이력(관측). `FT_PH` 소속은 위험 상향에 미기여. 근거는 기존 조건과 동일 — `K.md` (PDF2 p3/p18).
- **등급 산출**: 위험도는 `OBS_TISSUE`(잎 K < 1.5%) 관측 위주 → "관측 필요"로 유지(퍼지 대상 아님). `FT_PH`·`FT_RT` 소속은 부분 가중만.
