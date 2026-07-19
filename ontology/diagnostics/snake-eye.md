---
id: DGN_SNAKE_EYE
type: diagnostic
title: "뱀눈무늬병 위험 조건 (snake eye risk conditions)"
status: draft
relations:
  refines: [DX_SNAKE_EYE]
  grounded_in: [DIS_SNAKE_EYE]
---

# 뱀눈무늬병 위험 조건 (snake eye risk conditions)

`DX_SNAKE_EYE`(뱀눈무늬병 발생 위험, snake eye risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/diseases/snake-eye.md`(DIS_SNAKE_EYE).

## 조건 (knowledge-grounded)

- **육묘초기 저온·과습(nursery-stage low-temperature, water-saturation)** — 18~22℃ 육묘초기에 발생
  많고, 과습조건에서 급속 피해 증가. 근거: `../knowledge/diseases/snake-eye.md` (PDF1 p91 "18도-22도의
  육묘초기 발생 많음", "과습조건에서 급속 피해 증가함").
- **중점토양·차광육묘(heavy clay soil, shade nursery)** — 습기 많은 중점토양 재배·차광막 피복육묘시
  다발생. 근거: `snake-eye.md` (PDF1 p91 "습기가 많은 중점토양 재배시 발생한다", "차광막 피복육묘시
  다발생한다").

## 확장 노트

- 질소 과용 금지·적엽·밀식 회피 등 관리 조건은 grounded_in에 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DAYTEMP`(주간 온도) 적온(18~22℃ 육묘초기), `FT_RH`(상대습도) 다습 —
  정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F15** (`FT_DAYTEMP` 적온 ∧ `FT_RH` 다습 → `DX_SNAKE_EYE` 中). 근거는 이 진단의
  18~22℃ 육묘초기·과습(PDF1 p91)과 동일.
- **등급 산출**: 위험도 = min(`FT_DAYTEMP` 적온, `FT_RH` 다습) × 中 → 中. 중점토양·차광육묘는 정성
  관측으로 감별.
