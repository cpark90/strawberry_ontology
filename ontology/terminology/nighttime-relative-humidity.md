---
type: term
title: "야간 상대습도 (nighttime relative humidity)"
category: "feature(관측 지표)"
summary: "18~6시 상대습도 평균(%), 주야 병해 설명용 파생 지표"
order: 5
---

# 야간 상대습도 (nighttime relative humidity)

야간 상대습도(nighttime relative humidity)는 시각 18~6시의 상대습도 평균(%)으로, 주야 분해
(diurnal) 파생 feature다. 낮 저습·밤 고습형 병해 설명에 쓰인다.

- 정규 id: `FT_NIGHT_RH` · 계산: `inside_humidity_pct` 평균(`18<=hour or hour<6`) — `entities/features.md` §2.1.
- 사용처: `rules/diurnal-conditions.md`. 결정론 분류기는 미사용.
