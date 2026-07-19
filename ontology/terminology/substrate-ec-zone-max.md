---
type: term
title: "배지 EC zone최대 (substrate EC zone max)"
category: "feature(관측 지표)"
summary: "배지 전기전도도의 zone 최대(dS/m)"
order: 10
---

# 배지 EC zone최대 (substrate EC zone max)

배지 EC zone최대(substrate EC, zone max)는 배지 전기전도도의 4개 zone 중 최대값(dS/m)으로, 특정
구역의 국소 고EC를 포착한다.

- 정규 id: `FT_REC_MAX` · 계산: `substrate_ec_ds_m` zone 최대 — `entities/features.md` §2.2.
- 사용처: `rules/decision-tree.md`(고EC 판정), `rules/priority-zone.md`(환부 구역 선정).
