---
id: DGN_POOR_COLOR
type: diagnostic
title: "착색불량 조건 (poor color conditions)"
status: draft
relations:
  refines: [DX_POOR_COLOR]
  grounded_in: [PHY_POOR_COLOR]
---

# 착색불량 조건 (poor color conditions)

`DX_POOR_COLOR`(착색불량, poor color)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/physiological/poor-color.md`(PHY_POOR_COLOR).

## 조건 (knowledge-grounded)

- **성숙 조기 종료·동화양분 부족** — 과실 성숙이 너무 빠르거나 동화양분이 적고, 웃자람이 심하거나
  극고온 관리로 비대가 일찍 끝날 때. 근거: `../knowledge/physiological/poor-color.md`
  (PDF1 p77 "과실 성숙이 너무 빠르거나 동화양분이 적을 때 발생함 · 웃자람이 심한 포기에 발생 · 극고온 관리로 비대가 일찍끝남").
- **겨울철 저온·산성토양** — 겨울철 주야간온도·지온이 낮게 관리되고, 유기물 시용이 많고 산성토양일 때.
  근거: `poor-color.md` (PDF1 p50 "겨울철 주야간온도와 지온이 낮게 관리될때 · 유기물시용이 너무 많고 산성토양에서 발생함").
- **선단부 착색불량(칼슘부족)·백랍과(저온단일)** — 선단부 미착색은 칼슘부족 증상, 백랍증상은
  저온단일 12-3월에 발생. 근거: `poor-color.md`
  (PDF1 p77 "선단부가 착색이 덜되는 칼슘부족 증상과 착색후 밀납으로 덮여 얼룩 생기는 백랍증상으로 구별됨 · 저온단일조건인 12-3월에 발생").
- **저온 전류저하·잎 적자화(감별)** — 저온에서 광합성산물 전류가 저하되면 잎에 안토시아닌이
  축적(저온 적자화)되며, 이는 인산 결핍과 감별해야 한다. 근거: `poor-color.md`
  (PDF2 p65 "6℃ 이하의 저온에서는 전류능력이 현저히 저하한다. 그 결과 잎에 당류가 축적되어 안토시아닌이 축적된다 · 저온에 의해 잎이 적자백화되는 것은 인산 결핍으로 인한 증상은 아니다").

## 확장 노트

- 선단부 착색불량은 칼슘부족과 원인이 겹쳐 `DX_CA_DEF`(칼슘결핍)와 접점이 있다. 저온 적자화
  감별(잎 적자화 ↔ 인산 결핍 phosphorus deficiency)은 오분류 방지용 감별 근거로 함께 둔다.
- 정량 기준: 착색촉진 주간 23-25℃·야간 8-10℃(PDF1 p38), 전류 적온 13℃·현저 저하 6℃ 이하
  (PDF2 p65), 백랍과 발생기 12-3월(PDF1 p77).

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DAYTEMP`(주간 온도) 저온, `FT_NIGHTTEMP`(야간 온도) 저온, `FT_RT`(지온)
  저온 — 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 명시 퍼지 규칙 없음. IF (`FT_DAYTEMP` 저온 ∨ `FT_NIGHTTEMP` 저온 ∨ `FT_RT` 저온)
  THEN `DX_POOR_COLOR` 위험(저온 전류저하). 근거는 이 진단의 6℃ 이하 전류 현저저하(PDF2 p65)·
  겨울철 저온관리(PDF1 p50)와 동일. 산성토양은 정성 조건뿐이라 퍼지 변수로 넣지 않음.
- **등급 산출**: 위험도 = max(`FT_DAYTEMP` 저온, `FT_NIGHTTEMP` 저온, `FT_RT` 저온) 소속도 → 中~高.
  크리스프 저온 착색불량 임계의 soft 보완.
