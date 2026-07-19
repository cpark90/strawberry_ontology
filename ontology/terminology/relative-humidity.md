---
type: term
title: "상대습도 (relative humidity)"
category: "feature(관측 지표)"
summary: "기간 전체 시설 내부 상대습도 평균(%)"
order: 3
---

# 상대습도 (relative humidity)

상대습도(relative humidity)는 기간 전체 시설 내부 상대습도의 평균(%)이다. 현재 결정론 분류기는
병해 판정에 이 전기간 평균값만 사용한다.

- 정규 id: `FT_RH` · 계산: `inside_humidity_pct` 전체 평균 — `entities/features.md` §2.1.
- 사용처: `rules/decision-tree.md`(탄저·흰가루·잿빛곰팡이 습도 축), 라벨 `LB_ENV_HUMID`(고습).
