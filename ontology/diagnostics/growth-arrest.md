---
id: DGN_GROWTH_ARREST
type: diagnostic
title: "순멎이 장해 조건 (growth arrest conditions)"
status: draft
relations:
  refines: [DX_GROWTH_ARREST]
  grounded_in: [PHY_GROWTH_ARREST]
---

# 순멎이 장해 조건 (growth arrest conditions)

`DX_GROWTH_ARREST`(순멎이 장해, growth arrest)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/physiological/growth-arrest.md`(PHY_GROWTH_ARREST).

## 조건 (knowledge-grounded)

- **절대 양분흡수 방해·부적절 시비** — 생육에 필요한 절대량의 양분흡수가 방해받고 토양시비량이
  부적절할 때 다발생. 근거: `../knowledge/physiological/growth-arrest.md`
  (PDF1 p66 "생육에 필요한 절대량의 양분흡수가 방해를 받을 때 생김 · 토양시비량이 부적절할시 다발생하는 장해임").
- **고온건조·고온기 정식(심지현상)** — 고온건조로 양분흡수가 부족하거나 고온기 정식으로 뿌리
  발생이 부족할 때. 근거: `growth-arrest.md`
  (PDF1 p66(심지현상) "고온건조한 상태로 양분흡수부족 · 고온기 정식으로 뿌리발생 부족").
- **칼슘·붕소 흡수 불량·저지온 과습(신엽 출현 정지)** — 발생한 뿌리가 칼슘·붕소를 흡수하지 못해
  생리적 위조를 보이거나 지온이 낮고 과습피해를 입을 때. 근거: `growth-arrest.md`
  (PDF1 p66 "발생한 뿌리가 칼슘, 붕소 흡수가 안되어 생리적 위조를 보일때 · 지온이 낮고 과습피해 입었을때").
- **냉해** — 냉해를 받으면 순멎이 증상이 발생. 근거: `growth-arrest.md`
  (PDF1 p14 "냉해 받으면 순멎이 증상이 발생한다").

## 확장 노트

- 순멎이는 다수 상위 원인과 겹친다: 냉해(`DX_COLD`, PDF1 p14), 칼슘·붕소 흡수 불량(칼슘결핍
  `DX_CA_DEF`), 고온기 뿌리발생 부족(뿌리발육 부진 `DX_ROOT_POOR`). 순멎이는 이들의 공통 결과
  증상(신엽·2화방 정지)으로, 별도 진단으로 관측한다.
- 관리 근거 없음(no quantitative basis) — PDF1 p66에 순멎이 전용 대책 없음(예방 요지는 p29).

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 이 진단은 farm feature로 소속도 산출 불가(증상 사진·정성 관측 필요) → 퍼지 등급 대신 "관측 필요(requires observation)"로 유지. 관측 후 `differential-exclusion.md`로 감별.
