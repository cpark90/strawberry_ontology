---
id: DGN_SALT_INJURY
type: diagnostic
title: "염류장해 조건 (salt injury conditions)"
status: draft
relations:
  refines: [DX_SALT_INJURY]
  grounded_in: [SUB_SALT_INJURY]
---

# 염류장해 조건 (salt injury conditions)

`DX_SALT_INJURY`(염류장해, salt injury)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/substrate/salt-injury.md`(SUB_SALT_INJURY).

## 조건 (knowledge-grounded)

- **과다시비·미부숙 퇴비·편중 흡수** — 양분 과다시비와 편중 흡수가 진행되고, 부숙이 덜된 퇴비·유박
  비료를 과다 시용할 때. 근거: `../knowledge/substrate/salt-injury.md`
  (PDF1 p27 "양분의 과다시비와 편중흡수가 진행된다 · 부숙이 덜된 퇴비는 질소질 많고 가스발생함 · 포장퇴비와 유박비료 과다시용시 장해다발생").
- **고농도 관주·삼투압 탈수** — 1회 관주용 비료 농도가 과다하면 축적된 고농도 염류의 삼투압으로
  뿌리 수분을 빼앗김. 근거: `salt-injury.md`
  (PDF1 p49 "고농도 염류로 삼투압에 의해 뿌리속 수분을 계속 뺏기게 된다 · 1회 관주용 비료의 농도가 과다할때 다발생함").
- **염분 집적·용탈 부족** — 시비량이 많고 관수량 부족으로 염분이 배수공으로 용탈되지 못하고 상토에
  집적될 때. 근거: `salt-injury.md`
  (PDF3 p18 "시비량이 너무 많다 · 염분의 축적 · 관수량 부족으로 염분이 배수공을 통하여 용탈되지 못하고 상토에 집적될 때").
- **EC 임계** — 사질토 EC1.0, 일반토양 EC1.5부터 장해·고사, 포화추출법 0.90-1.10에서 위조 발현.
  근거: `salt-injury.md`
  (PDF1 p27 "극단적 사질토에선 EC1.0부터 장해가 발생 · 일반토양에서 EC1.5부터 급격히 고사한다" · PDF3 p16 포화추출법 "0.90 – 1.10"에서 위조현상).

## 확장 노트

- 염류장해는 뿌리 고사·세근 갈변이라는 결과 축에서 `DX_ROOT_POOR`(뿌리발육 부진)와 겹치고,
  엽색 진녹·축엽 증상에서 `DX_LEAF_CURL`(축엽, PDF1 p27)과 겹친다. 염류(EC) 원인
  축이 뚜렷해 별도 진단으로 관측한다. `DX_NA_CL_TOX`(나트륨·염소 과잉)와도 염류 원인축을 공유(상하 없이 병렬).
- 정량 기준: 사질토 EC1.0·일반토양 EC1.5(PDF1 p27), 관리 상한 EC1.2(PDF1 p2)·최대한계 EC1.5
  (PDF1 p38), 포화추출법 0.90-1.10(PDF3 p16), 결핍역 0.30dS/m 이하(PDF3 p3).

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_REC`(배지 EC) 고EC — 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 명시 퍼지 규칙 없음(고EC 소속은 **F4·F5**와 공유 원인축). IF `FT_REC` 고EC THEN
  `DX_SALT_INJURY` 위험. 근거는 이 진단의 사질토 EC1.0·일반토 EC1.5 장해(PDF1 p27)·포화추출
  0.90–1.10 위조(PDF3 p16)와 동일.
- **등급 산출**: 위험도 = `FT_REC` 고EC 소속도 → 高/中/低. 크리스프 1B-2(`FT_REC>1.5`/`>1.0`)의
  soft 보완(경계 고EC를 급변 없이 등급화).
