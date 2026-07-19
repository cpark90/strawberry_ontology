---
type: term
title: "야간 온도 (nighttime temperature)"
category: "feature(관측 지표)"
summary: "18~6시 시설 내부 기온 평균(℃)"
order: 2
---

# 야간 온도 (nighttime temperature)

야간 온도(nighttime temperature)는 시각 18~6시의 시설 내부 기온 평균(℃)이다.

- 정규 id: `FT_NIGHTTEMP` · 계산: `inside_temp_c` 평균(`18<=hour or hour<6`) — `entities/features.md` §2.1.
- 사용처: `rules/decision-tree.md`, 라벨 `LB_ENV_NIGHT_COLD`(야간 저온).
