---
id: DGN_CROWN_ROT
type: diagnostic
title: "아고병 위험 조건 (crown rot risk conditions)"
status: draft
relations:
  refines: [DX_CROWN_ROT]
  grounded_in: [DIS_CROWN_ROT]
---

# 아고병 위험 조건 (crown rot risk conditions)

`DX_CROWN_ROT`(아고병 발생 위험, crown rot risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/diseases/crown-rot.md`(DIS_CROWN_ROT).

## 조건 (knowledge-grounded)

- **초기 저온·과습(low-temperature high-humidity)** — 25℃ 이하 다습환경, 초기 저온·과습에서 새순에
  찬 물방울이 떨어질 때 발생. 근거: `../knowledge/diseases/crown-rot.md` (PDF1 p85 "초기 저온과
  과습상태에서 새순에 찬 물방울이 떨어질 때 생김", "25℃이하의 다습환경에서 발생").
- **과다관수·포화상태(water saturation)** — 흐린날 과다관수로 포화상태 되거나 천정 물방울 낙하시
  급진전. 근거: `crown-rot.md` (PDF1 p85 "새순이 나오는 크라운 부위에 천정에서 물방울이 떨어져서 생김",
  "흐린날 과다관수로 포화상태 될때").

## 확장 노트

- 야간보온·관수후 환기 등 관리 조건은 grounded_in에 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DAYTEMP`(주간 온도) 저온~적온(≤25℃), `FT_RH`(상대습도) 다습 —
  정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F13** (`FT_DAYTEMP` 저온~적온 ∧ `FT_RH` 다습 → `DX_CROWN_ROT` 中). 근거는 이 진단의
  25℃ 이하 다습·새순 결로(PDF1 p85)와 동일.
- **등급 산출**: 위험도 = min(`FT_DAYTEMP` 저온~적온, `FT_RH` 다습) × 中 → 中. 저온다습 영역에서
  F2(잿빛·균핵)와 동시 발화 — 등급으로 병렬. 관수 포화·물방울 낙하는 정성 관측으로 감별.
