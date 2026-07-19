---
id: DGN_HARD_FRUIT
type: diagnostic
title: "딱딱한과 조건 (hard fruit conditions)"
status: draft
relations:
  refines: [DX_HARD_FRUIT]
  grounded_in: [PHY_HARD_FRUIT]
---

# 딱딱한과 조건 (hard fruit conditions)

`DX_HARD_FRUIT`(딱딱한과, hard fruit)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/physiological/hard-fruit.md`(PHY_HARD_FRUIT).

## 조건 (knowledge-grounded)

- **봄철 시설내 고온** — 봄철 시설내 고온으로 발생. 근거:
  `../knowledge/physiological/hard-fruit.md` (PDF1 p76 "봄철 시설내 고온으로 발생함").
- **초세 약화·해충 피해** — 초세(plant vigor)가 약해지고 총채벌레(스립프스, thrips) 흡즙 피해를
  입을 때 발생. 근거: `hard-fruit.md`
  (PDF1 p76 "초세 약해지고 해충피해시 발생 · 스립프스에 의한 피해과임").
- **환기불량** — 초세저하와 시설내 환기불량 시 다발생. 근거: `hard-fruit.md`
  (PDF1 p76(비대불량 장해증상) "초세저하와 시설내 환기불량시 다발생함").

## 확장 노트

- 딱딱한과는 총채벌레(thrips) 흡즙 피해가 직접 원인이라 병해충 계열과 접점이 있으나, 지식
  문서는 생리장해(비대불량)로 분류한다. 과실이 비대하지 못해 황갈색으로 단단해지는 소과가 특징.
- 정량 임계 없음(no quantitative basis) — PDF1 p76은 정성 조건(`봄철 고온`·`초세 약화`·`환기불량`)만 서술.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 이 진단은 farm feature로 소속도 산출 불가(증상 사진·정성 관측 필요) → 퍼지 등급 대신 "관측 필요(requires observation)"로 유지. 관측 후 `differential-exclusion.md`로 감별.
