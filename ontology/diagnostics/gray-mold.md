---
id: DGN_GRAY_MOLD
type: diagnostic
title: "잿빛곰팡이병 위험 조건 (gray mold risk conditions)"
status: draft
relations:
  refines: [DX_GRAY_MOLD]
  grounded_in: [DIS_GRAY_MOLD]
---

# 잿빛곰팡이병 위험 조건 (gray mold risk conditions)

`DX_GRAY_MOLD`(잿빛곰팡이병 발생 위험, gray mold risk)의 임계 조건을 grounded 지식에 근거해
정의한다. 근거 지식: `../knowledge/diseases/gray-mold.md`(DIS_GRAY_MOLD).

## 조건 (knowledge-grounded)

- **저온다습** — 15~20℃의 저온다습에서 주로 발생, 생육온도 20℃ 전후. 다중보온 수막하우스·채광
  나쁜 하우스에서 다발. 근거: `../knowledge/diseases/gray-mold.md` (PDF1 p86 "15-20℃의 저온다습시
  주로 발생", p110 병해요약표(표 요약): 잿빛곰팡이병 생육온도 20 전후℃).
- **야간 과습** — 야간과습 시 발생이 급격히 증가, 결실기 과습·밀폐조건에서 다발. 근거: `gray-mold.md`
  (PDF1 p2 "야간과습시 잿빛곰팡이병 발생이 급격히 많아짐", p51 "결실기 과습조건에서 다발생").
- **질소 편중·기온 급강하** — 질소질 편중시비, 기온 급강하 시 무가온에서 발생. 근거: `gray-mold.md`
  (PDF1 p86 "질소질 편중시비시 다발생 · 기온 급강하때 무가온시 발생").

## 확장 노트

- 통풍 저하·일조 부족 등 조건은 grounded_in에 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DAYTEMP`(주간 온도) 적온(≈20℃), `FT_RH`(상대습도) 다습, `FT_NIGHTTEMP`
  (야간 온도) 저온 — 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F2** (`FT_DAYTEMP` 적온 ∧ `FT_RH` 다습 ∧ `FT_NIGHTTEMP` 저온 → `DX_GRAY_MOLD`·
  `DX_SCLEROTINIA` 高). 경계 15~19℃는 **F11**이 등급 보완. 근거는 이 진단의 15~20℃ 저온다습·
  야간과습(PDF1 p86/p2)과 동일.
- **등급 산출**: 위험도 = min(`FT_DAYTEMP` 적온, `FT_RH` 다습, `FT_NIGHTTEMP` 저온) → 高. 저온다습
  영역에서 F13(아고)과 동시 발화. 크리스프 R5c(`FT_RH>76`∧`FT_DAYTEMP<18`) 사각지대(OPEN-1)를
  F11이 해소.
