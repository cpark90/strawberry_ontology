---
type: term
title: "생육 Δ (growth delta)"
category: "feature(관측 지표)"
summary: "기간 마지막·첫 관측 차이로 계산한 초장·엽수·관부경 변화량"
order: 12
---

# 생육 Δ (growth delta)

생육 Δ(growth delta)는 기간 마지막 관측에서 첫 관측을 뺀 생육 변화량(Δ = last − first)이다.
초장·엽수·관부경 세 지표로 영양생장 과다/부족을 변별한다.

- 정규 id: `FT_DH`(초장 Δ, cm)·`FT_LASTH`(기간말 초장)·`FT_DLEAF`(엽수 Δ)·`FT_DCROWN`(관부경 Δ, mm) — `entities/features.md` §2.4.
- 사용처: `rules/decision-tree.md`(영양생장 과다/부족 판정).
