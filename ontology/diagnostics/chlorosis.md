---
id: DGN_CHLOROSIS
type: diagnostic
title: "퇴록 조건 (chlorosis conditions)"
status: draft
relations:
  refines: [DX_CHLOROSIS]
  grounded_in: [PHY_CHLOROSIS_CHEM]
---

# 퇴록 조건 (chlorosis conditions)

`DX_CHLOROSIS`(퇴록, chlorosis)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/physiological/chlorosis-chem.md`(PHY_CHLOROSIS_CHEM).

## 조건 (knowledge-grounded)

- **육묘기·정식초기 고농도 살균제 살포** — 침투력이 강한 살균제를 고농도로 살포하고, 고온시기라
  약제 흡수력이 높을 때 발생. 근거: `../knowledge/physiological/chlorosis-chem.md`
  (PDF1 p67 "육묘기나 정식초기 침투력이 강한 살균제를 고농도 살포시 발생함 · 고온시기에 약제 흡수력 높아짐").
- **수광량 과다·약액 과다흡수** — 수광량이 많아 약액이 빨리 마르면서 과다 흡수되거나, 침투성농약
  희석농도가 높거나 침투확산제와 혼용 살포할 때. 근거: `chlorosis-chem.md`
  (PDF1 p67 "수광량 많으면 약액이 빨리 마르면서 과다 흡수된다 · 침투성농약의 희석농도가 높을때 · 농약+침투확산제 혼용 살포시").
- **연작·고농도 관주** — 연작으로 뿌리흡수 장해가 있거나 고농도 비료·액비를 관주 처리할 때. 근거:
  `chlorosis-chem.md` (PDF1 p67 "연작으로 뿌리흡수 장해시 · 고농도비료, 액비 관주처리시").

## 확장 노트

- 퇴록은 약해(chemical injury)의 신엽 이상 유형으로, 상위 원인 계열은 `DX_CHEMICAL_INJURY`(약해)와
  겹친다. 증상 축(신엽 기형·엽병 가늘어짐·포기 왜소)이 뚜렷해 별도 진단으로 분리한다.
- 정량 임계 없음(no quantitative basis) — PDF1 p67에 퇴록 전용 온도·수치 기준 없음(`고온시기`·`고농도`만 서술).

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 이 진단은 farm feature로 소속도 산출 불가(증상 사진·정성 관측 필요) → 퍼지 등급 대신 "관측 필요(requires observation)"로 유지. 관측 후 `differential-exclusion.md`로 감별.
