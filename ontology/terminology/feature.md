---
type: term
title: "지표 (feature)"
category: "온톨로지 체계(system)"
summary: "raw 관측에서 결정론적으로 계산돼 규칙 입력이 되는 수치(FT_*)"
order: 3
---

# 지표 (feature)

지표(feature)는 raw CSV 관측에서 결정론적 계산식으로 산출돼 진단 규칙의 입력이 되는 수치다.
온톨로지는 이 값을 재계산하지 않고 의미·인과를 부여한다.

- 정규 id 접두: `FT_*` · 관련 관계: `consumes`(rule → registry).
- 사용처: `entities/features.md`(SSOT).
