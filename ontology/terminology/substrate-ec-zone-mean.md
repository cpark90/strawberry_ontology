---
type: term
title: "배지 EC zone평균 (substrate EC zone mean)"
category: "feature(관측 지표)"
summary: "배지 전기전도도의 zone 평균(dS/m)"
order: 9
---

# 배지 EC zone평균 (substrate EC zone mean)

배지 EC zone평균(substrate EC, zone mean)은 배지 전기전도도(electrical conductivity)의 4개 zone
평균(dS/m)이다. 고EC 진단(뿌리 발육 부진·칼슘부족·기형과)의 핵심 입력이다.

- 정규 id: `FT_REC` · 계산: `substrate_ec_ds_m` zone 평균 — `entities/features.md` §2.2.
- 사용처: `rules/decision-tree.md`(R3a·R4 고EC 판정), 라벨 `LB_ROOT_EC_LOW`·`LB_ROOT_ECHIGH`.
