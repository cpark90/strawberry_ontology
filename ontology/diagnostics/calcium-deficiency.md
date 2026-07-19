---
id: DGN_CA_DEF
type: diagnostic
title: "칼슘부족 / 잎끝마름 조건 (calcium deficiency conditions)"
status: draft
relations:
  refines: [DX_CA_DEF]
  grounded_in: [NUT_CA, PHY_TIP_BURN]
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
- **잎끝마름(tip burn) 발현** — 신엽 엽연·엽선단이 물러지며 갈변·괴사(증산류 Ca 이동 실패). 근거: `../knowledge/physiological/tip-burn.md`(PHY_TIP_BURN).

## 확장 노트

- 정량 함량 임계(잎 Ca 0.5~3%, 수확한계 0.7%)는 `Ca.md` 참조. 새 근거는 grounded_in에 추가.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_REC`(배지 EC) 고EC, `FT_DAYTEMP`(주간 온도) 비고온(¬고온), `FT_RH`(상대습도)
  다습(저증산), `FT_PH`(급액 pH) 산성 — 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F5** (`FT_REC` 고EC ∧ `FT_DAYTEMP` ¬고온 → `DX_CA_DEF` 高) · **F9** (`FT_PH` 산성 →
  `DX_CA_DEF` 위험). `FT_RH` 다습은 저증산으로 Ca 이동 실패 위험(PDF2 p16). 근거는 이 진단의 기존
  조건(고습 저증산·근권 고EC·저온)과 동일.
- **등급 산출**: 위험도 = max( min(`FT_REC` 고EC, `FT_DAYTEMP` ¬고온), `FT_PH` 산성, `FT_RH` 다습 )
  소속도 → 高/中/低. 크리스프 R4b(비고온 고EC)의 soft 보완.
