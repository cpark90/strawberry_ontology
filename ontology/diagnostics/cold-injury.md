---
id: DGN_COLD
type: diagnostic
title: "동해 조건 (cold injury conditions)"
status: draft
relations:
  refines: [DX_COLD]
  grounded_in: [ENV_TEMP_NIGHT, ENV_TEMP_LIMIT]
---

# 동해 조건 (cold injury conditions)

`DX_COLD`(동해, cold injury)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/environment/temperature/night.md`(ENV_TEMP_NIGHT)·`limit.md`(ENV_TEMP_LIMIT).

## 임계 조건 (thresholds, knowledge-grounded)

- **야간 온도(night temperature) 저온** — 겨울철 야간 최저한계 5℃, 관리 기준 8~10℃. 야간이 최저
  한계 아래로 떨어지면 냉해·동해. 근거: `../knowledge/environment/temperature/night.md`,
  `limit.md` (PDF1 p8 "야간 최저한계온도 5도·8-10도 기준", p1 "밤 10℃전후").
- **생육 정지 온도** — 5℃ 이하에서 생육 정지, 0℃에서 꽃가루 동해로 수정능력 상실. 근거:
  `limit.md` (PDF1 p2 "5℃ 이하에서 생육이 정지", p16 "0도에서는 꽃가루가 동해를 받아 수정능력 상실").

## 확장 노트

- 근권 저온(지온)·주야 온도교차 등 조건은 `grounded_in`에 knowledge 노드를 더해 확장.
