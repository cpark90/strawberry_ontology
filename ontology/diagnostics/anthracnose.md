---
id: DGN_ANTHRAX
type: diagnostic
title: "탄저병 위험 조건 (anthracnose risk conditions)"
status: draft
relations:
  refines: [DX_ANTHRAX]
  grounded_in: [DIS_ANTHRAX]
---

# 탄저병 위험 조건 (anthracnose risk conditions)

`DX_ANTHRAX`(탄저병 발생 위험, anthracnose risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/diseases/anthracnose.md`(DIS_ANTHRAX).

## 조건 (knowledge-grounded)

- **고온다습** — 28℃ 전후의 고온다습, 발육 최적온도 23℃, 생육온도 28~32℃. 과습한 토양·결로에서
  발병 심화. 근거: `../knowledge/diseases/anthracnose.md` (PDF1 p89 "발육 최적온도는 23℃ · 28℃
  전후의 고온다습 조건 · 과습한 토양에서 발병이 심하다", p110 "탄저병 … 생육온도 28~32℃").
- **질소 편중·잔재물** — 질소질 편중시비, 포장 내 이병과·잔재물 많을 때 위험↑. 근거: `anthracnose.md`
  (PDF1 p89 "질소질 기비, 추비로 편중시비시 · 포장내 잔재물, 이병과 많을 때").

## 확장 노트

- 빗물 유입·수막보온 과습 등 발병 환경 조건은 grounded_in에 knowledge 노드를 더해 확장.
