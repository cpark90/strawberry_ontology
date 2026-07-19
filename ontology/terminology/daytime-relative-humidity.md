---
type: term
title: "주간 상대습도 (daytime relative humidity)"
category: "feature(관측 지표)"
summary: "6~18시 상대습도 평균(%), 주야 병해 설명용 파생 지표"
order: 4
---

# 주간 상대습도 (daytime relative humidity)

주간 상대습도(daytime relative humidity)는 시각 6~18시의 상대습도 평균(%)으로, 낮/밤 조건이
반대인 병해(예: 흰가루병=낮 저습+밤 고습)를 모순 없이 설명하기 위한 주야 분해(diurnal) 파생 feature다.

- 정규 id: `FT_DAY_RH` · 계산: `inside_humidity_pct` 평균(`6<=hour<18`) — `entities/features.md` §2.1.
- 사용처: `rules/diurnal-conditions.md`(설명·근거 정합 계층). 결정론 분류기는 미사용.
