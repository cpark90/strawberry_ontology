---
id: DGN_CA_DEF
type: diagnostic
title: "칼슘부족 / 잎끝마름 조건 (calcium deficiency conditions)"
status: draft
relations:
  refines: [DX_CA_DEF]
  grounded_in: [NUT_CA]
---

# 칼슘부족 / 잎끝마름 조건 (calcium deficiency conditions)

`DX_CA_DEF`(칼슘부족/잎끝마름, calcium deficiency / tip burn)의 임계 조건을 grounded 지식에
근거해 정의한다. 근거 지식: `../knowledge/nutrients/macro/Ca.md`(NUT_CA).

## 조건 (knowledge-grounded)

- **저증산(low transpiration) 조건** — 광도가 낮거나 상대습도가 높아 증산량이 감소하면 칼슘이
  생장점으로 이동하지 못해 결핍 발현(칼슘은 증산류 의존·재이동 불가). 근거:
  `../knowledge/nutrients/macro/Ca.md` (PDF2 p16 "광도가 낮거나 상대습도가 높은 환경조건에서
  증산량이 감소하면 칼슘 결핍이 발생").
- **근권 고EC·과습·저온** — 물관부 칼슘 이동이 토양수분 부족·염류농도·통기불량·저온에 좌우됨.
  근거: `Ca.md` (PDF3 p27 "통기불량(과습)·저온도 … 물관부 칼슘 이동: NH4 영양·토양수분 부족·
  토양염류 농도 등에 영향").
- **길항** — Mg·K·NH4-N 농도가 높으면 Ca 흡수 억제(Ca:Mg 2:1, K:Ca:Mg 4:2:1). 근거: `Ca.md`(PDF3 p29).

## 확장 노트

- 정량 함량 임계(잎 Ca 0.5~3%, 수확한계 0.7%)는 `Ca.md` 참조. 새 근거는 grounded_in에 추가.
