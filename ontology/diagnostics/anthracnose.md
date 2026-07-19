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
  전후의 고온다습 조건 · 과습한 토양에서 발병이 심하다", p110 병해요약표(표 요약): 탄저병 생육온도 28~32℃).
- **질소 편중·잔재물** — 질소질 편중시비, 포장 내 이병과·잔재물 많을 때 위험↑. 근거: `anthracnose.md`
  (PDF1 p89 "질소질 기비, 추비로 편중시비시 · 포장내 잔재물, 이병과 많을 때").

## 확장 노트

- 빗물 유입·수막보온 과습 등 발병 환경 조건은 grounded_in에 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DAYTEMP`(주간 온도) 고온(28℃ 전후·생육 28~32℃), `FT_RH`(상대습도) 다습 —
  정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F1** (`FT_DAYTEMP` 고온 ∧ `FT_RH` 다습 → `DX_ANTHRAX` 高). 근거는 이 진단의 28℃
  고온다습·생육온도 28~32℃(PDF1 p89/p110)와 동일.
- **등급 산출**: 위험도 = min(`FT_DAYTEMP` 고온, `FT_RH` 다습) → 高. 고온다습 영역에서 F12(역병)·
  F14(겹무늬)와 동시 발화 — 등급으로 병렬. 크리스프 R5a(`FT_RH>85`∧`FT_DAYTEMP>23.5`)의 soft 보완.
