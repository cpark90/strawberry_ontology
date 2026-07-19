---
id: DGN_SOFT_FRUIT
type: diagnostic
title: "무름과 조건 (soft fruit conditions)"
status: draft
relations:
  refines: [DX_SOFT_FRUIT]
  grounded_in: [PHY_SOFT_FRUIT]
---

# 무름과 조건 (soft fruit conditions)

`DX_SOFT_FRUIT`(무름과, soft fruit)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/physiological/soft-fruit.md`(PHY_SOFT_FRUIT).

## 조건 (knowledge-grounded)

- **비대기 질소질 과다** — 비대기 질소질 과다로 비대는 빠르나 과육이 물러짐. 근거:
  `../knowledge/physiological/soft-fruit.md`
  (PDF1 p76 "비대기 질소질과다로 비대는 빠르나 과육은 물러짐" · PDF1 p56(질소질 과잉) "선단무름과, 저장성 떨어짐").
- **칼슘 부족** — 생육조절용 칼슘성분이 부족하면 칼슘결핍 장해로 착색불량·무름과가 많아짐. 근거:
  `soft-fruit.md` (PDF1 p76 "생육조절용 칼슘성분 부족시" · PDF1 p43 "칼슘결핍 장해가 다발생하여 착색불량, 무름과가 많아진다").
- **과습·광합성 미흡** — 토양 과습으로 뿌리신장이 불량하거나, 과도한 적엽·엽면적 부족으로 광합성이
  미흡할 때. 근거: `soft-fruit.md`
  (PDF1 p76 "과도한 적엽이나 엽면적이 적어 광합성 작용이 미흡할때 발생 · 토양 과습으로 뿌리신장불량").
- **고온·수확 지연** — 고온에서 과실 경도가 약해지고 극고온에 처하면 금방 물러지며, 수확 소요
  일수가 길수록 다발생. 근거: `soft-fruit.md`
  (PDF1 p44 "고온에서 경도가 약해진다 · 시설내 극고온에 처해지면 금방 물러진다" · PDF1 p50 "과실수확에 소요되는 일수가 길어질수록 다발생").

## 확장 노트

- 무름과는 칼슘 부족이 핵심 원인축이라 `DX_CA_DEF`(칼슘결핍, PDF1 p43)와 겹치고, 질소 과다는
  과번무(`DX_VEG_OVER`) 계열과 접점이 있다. 과실 경도(fruit firmness) 결과 축이 뚜렷해 별도
  진단으로 관측한다.
- 정량 임계 없음(no quantitative basis) — 무름과 전용 온도·수치 기준 없음(정성 조건 `고온`·`질소질과다`·`과습`만 서술, PDF1 p76·p44·p56).

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 이 진단은 farm feature로 소속도 산출 불가(증상 사진·정성 관측 필요) → 퍼지 등급 대신 "관측 필요(requires observation)"로 유지. 관측 후 `differential-exclusion.md`로 감별.
