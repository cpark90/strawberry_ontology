---
id: DGN_PHYTOPHTHORA
type: diagnostic
title: "역병 위험 조건 (phytophthora risk conditions)"
status: draft
relations:
  refines: [DX_PHYTOPHTHORA]
  grounded_in: [DIS_PHYTOPHTHORA]
---

# 역병 위험 조건 (phytophthora risk conditions)

`DX_PHYTOPHTHORA`(역병 발생 위험, phytophthora risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/diseases/phytophthora.md`(DIS_PHYTOPHTHORA).

## 조건 (knowledge-grounded)

- **과습·환기부족(water-saturation, poor ventilation)** — 토양전염·수매전염, 과습조건에서 환기부족시
  발생. 중고온성 균, 생육온도 28~20℃. 근거: `../knowledge/diseases/phytophthora.md` (PDF1 p90
  "토양전염과 물에 의한 전염으로 과습조건에서 환기부족시 발생함", "중고온성 균", PDF1 p110 병해요약표(표 요약): 역병 생육온도 28~20).
- **배수불량·과다관수(poor drainage, over-irrigation)** — 배수불량·과다관수·양액재배·장마기 노지
  육묘포장에서 다발생. 설향품종이 특히 취약. 근거: `phytophthora.md` (PDF1 p90 "배수불량, 과다관수,
  양액재배, 장마기 노지 육묘포장에서 다발생함", "설향품종이 특히 역병에 약하다").

## 확장 노트

- 토양·배지 소독, 아인산 관주 등 관리 조건은 grounded_in에 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DAYTEMP`(주간 온도) 적온↔고온(20~28℃), `FT_RH`(상대습도) 다습, `FT_RT`
  (지온) 비저온(¬저온) — 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F12** (`FT_DAYTEMP` 20~28 ∧ `FT_RH` 다습 ∧ `FT_RT` ¬저온 → `DX_PHYTOPHTHORA` 中~高).
  근거는 이 진단의 중고온성 생육 28~20℃·과습 환기부족(PDF1 p90/p110)과 동일.
- **등급 산출**: 위험도 = min(`FT_DAYTEMP` 적온↔고온, `FT_RH` 다습, `FT_RT` ¬저온) → 中~高. 고온다습
  영역에서 F1(탄저)·F14(겹무늬)와 동시 발화 — 등급으로 병렬.
