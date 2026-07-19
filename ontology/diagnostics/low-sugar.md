---
id: DGN_LOW_SUGAR
type: diagnostic
title: "당도저하 조건 (low sugar conditions)"
status: draft
relations:
  refines: [DX_LOW_SUGAR]
  grounded_in: [PHY_LOW_SUGAR]
---

# 당도저하 조건 (low sugar conditions)

`DX_LOW_SUGAR`(당도저하, low sugar)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/physiological/low-sugar.md`(PHY_LOW_SUGAR).

## 조건 (knowledge-grounded)

- **조기 수확·미숙 수확** — 3-5월 기온이 높아져 과실 성숙·수확이 빨라진 상태에서 제대로 성숙되기
  전에 수확할 때. 근거: `../knowledge/physiological/low-sugar.md`
  (PDF1 p50 "3-5월 기온이 높아져서 과실성숙과 수확이 빨라진 상태에서 제대로 성숙되기전 수확하기 때문임").
- **뿌리 노화·착과 부담** — 뿌리가 노화된 상태에서 착과부담을 느끼고 결실에 필요한 여러 성분이
  부족할 때. 근거: `low-sugar.md`
  (PDF1 p50 "뿌리가 노화된 상태에서 착과부담을 느끼고 결실에 필요한 여러 성분의 부족증상으로 생긴다").
- **관수 과다·토양 물리력 저하** — 토양완충력·상토 물리력이 저하되어 관수 시 수분이 과다할 때
  급속도로 당도가 저하. 근거: `low-sugar.md`
  (PDF1 p50 "토양완충력 저하, 상토의 물리력 저하로 관수시 수분이 과다할 때 급속도로 당도가 저하됨").

## 확장 노트

- 당도저하는 품질(quality) 축 장해로, 수확 시기·관수 관리와 밀접하다. 성숙 조기 종료·관수 과다는
  착색불량(`DX_POOR_COLOR`)과도 원인이 겹친다.
- 정량 기준: 설향 당도 10-11브릭스(PDF1 p6), 80% 착색 수확 권장(PDF1 p44). 당도저하 발현
  자체의 정량 임계는 없음(no quantitative basis).

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DAYTEMP`(주간 온도) 고온만 부분 연계(3~5월 기온상승 → 조기성숙 경향) —
  나머지 조건(조기수확·뿌리노화·관수과다)은 관측·관리 이력. 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 명시 퍼지 규칙 없음, 발현 정량 임계도 없음(no quantitative basis). IF `FT_DAYTEMP` 고온
  THEN `DX_LOW_SUGAR` 위험(약, 조기성숙 경향). 근거는 이 진단의 3~5월 고온기 조기수확(PDF1 p50)과 동일.
- **등급 산출**: feature 소속만으로는 등급 산출이 제한적(정성 위주)이라 `FT_DAYTEMP` 고온 소속도를
  경향(약 위험)으로만 쓰고, 확정은 당도 측정·관수 이력 관측에 의존.
