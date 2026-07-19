---
id: DGN_NORMAL
type: diagnostic
title: "정상 운영 조건 (normal operation conditions)"
status: draft
relations:
  refines: [DX_NORMAL]
  grounded_in: [ENV_TEMP_DAY, ENV_RH]
---

# 정상 운영 조건 (normal operation conditions)

`DX_NORMAL`(정상 운영, normal operation)의 조건을 grounded 지식에 근거해 정의한다. 정상은
**특정 장해 조건이 성립하지 않고, 관측 지표가 적정 범위에 있는 잔여(residual) 상태**다.
근거 지식: `../knowledge/environment/temperature/day.md`(ENV_TEMP_DAY)·`../knowledge/environment/humidity.md`(ENV_RH).

## 조건 (knowledge-grounded)

- **다른 진단 조건 미충족** — 위 `diagnostics/`의 이상 진단 조건이 하나도 성립하지 않는다(잔여 판정).
- **지표가 적정 범위** — 온도·습도 등 관측 지표가 재배 적정 범위 안. 근거:
  `../knowledge/environment/temperature/day.md` (PDF1 p1 "관리적온: 낮 25℃전후, 밤 10℃전후"),
  `../knowledge/environment/humidity.md` (PDF1 p21 "상대습도가 60~80% 되도록 해야 개화 수정 양호").

## 확장 노트

- 정상은 병명 단정을 피하고 "구역별 편차 점검" 프레이밍으로 서술한다(`../reporting/templates/normal-variant.md`).
- 적정 EC·CO2·지온 등 추가 정상 범위는 grounded_in에 knowledge 노드를 더해 확장.
