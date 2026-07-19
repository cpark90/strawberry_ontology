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
  주로 발생", p110 "잿빛곰팡이병 … 생육온도 20 전후℃").
- **야간 과습** — 야간과습 시 발생이 급격히 증가, 결실기 과습·밀폐조건에서 다발. 근거: `gray-mold.md`
  (PDF1 p2 "야간과습시 잿빛곰팡이병 발생이 급격히 많아짐", p51 "결실기 과습조건에서 다발생").
- **질소 편중·기온 급강하** — 질소질 편중시비, 기온 급강하 시 무가온에서 발생. 근거: `gray-mold.md`
  (PDF1 p86 "질소질 편중시비시 다발생 · 기온 급강하때 무가온시 발생").

## 확장 노트

- 통풍 저하·일조 부족 등 조건은 grounded_in에 knowledge 노드를 더해 확장.
