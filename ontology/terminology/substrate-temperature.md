---
type: term
title: "배지온 (substrate temperature)"
category: "feature(관측 지표)"
summary: "기간 전체 배지(근권) 온도 평균(℃)"
order: 7
---

# 배지온 (substrate temperature)

배지온(substrate temperature)은 기간 전체 배지(근권) 온도 평균(℃)으로, 지온(soil temperature)에
해당한다. 양분흡수·뿌리활력을 좌우한다.

- 정규 id: `FT_RT` · 계산: `substrate_temp_c` 전체 평균 — `entities/features.md` §2.2.
- 사용처: `rules/decision-tree.md`(동해·뿌리 발육 부진 저온 축), 라벨 `LB_ROOT_COLD`.
- 근거: 지하부 생육적온 18~20℃·저온한계 12~13℃·고온한계 30℃(PDF1 p17).
