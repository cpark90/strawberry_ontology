---
type: term
title: "주간 온도 (daytime temperature)"
category: "feature(관측 지표)"
summary: "6~18시 시설 내부 기온 평균(℃)"
order: 1
---

# 주간 온도 (daytime temperature)

주간 온도(daytime temperature)는 시각 6~18시의 시설 내부 기온(inside air temperature) 평균(℃)이다.

- 정규 id: `FT_DAYTEMP` · 계산: `inside_temp_c` 평균(`6<=hour<18`) — `entities/features.md` §2.1(SSOT).
- 사용처: `rules/decision-tree.md`(진단 규칙 입력).
