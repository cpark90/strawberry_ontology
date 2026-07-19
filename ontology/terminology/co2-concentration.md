---
type: term
title: "CO2 농도 (CO2 concentration)"
category: "feature(관측 지표)"
summary: "기간 전체 시설 내부 CO2 평균(ppm)"
order: 6
---

# CO2 농도 (CO2 concentration)

CO2 농도(CO2 concentration)는 기간 전체 시설 내부 CO2 평균(ppm)이다. 대부분 farm에서 낮게 나와
`CO2 부족` 라벨이 공통으로 붙는다.

- 정규 id: `FT_CO2` · 계산: `co2_ppm` 전체 평균 — `entities/features.md` §2.1.
- 사용처: `rules/decision-tree.md`(영양생장 부족 축), 라벨 `LB_ENV_CO2_LOW`.
