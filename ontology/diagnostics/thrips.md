---
id: DGN_THRIPS
type: diagnostic
title: "총채벌레류 발생 조건 (thrips risk conditions)"
status: draft
relations:
  refines: [DX_THRIPS]
  grounded_in: [PEST_THRIPS]
---

# 총채벌레류 발생 조건 (thrips risk conditions)

`DX_THRIPS`(총채벌레류 발생 위험, thrips risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/pests/thrips.md`(PEST_THRIPS).

## 조건 (knowledge-grounded)

- **시설내 급속증식·연간 20세대(protected-culture, 20 generations/year)** — 시설내 연중 급속증식,
  연간 20세대 증식. 근거: `../knowledge/pests/thrips.md` (PDF1 p95 "시설내 연중 급속증식하여 생육을
  저해하고 기형과 발생한다", "연간 20세대 증식하여 피해 심함", "성충크기는 1.3mm로 황색이다").
- **봄철 다발** — 시설내 연간 20세대 증식하며 주로 봄에 다발. 근거: `../knowledge/pests/thrips.md`
  (PDF1 p52 "대만총채벌레와 꽃노랑총채벌레가 피해를 준다", "시설내 연간 20세대 증식하며 주로 봄에 다발생").

## 확장 노트

- 온도·습도 정량 임계는 정량 근거 없음(no quantitative basis) — 원본은 발생 시기(봄)·세대수(20세대)만 제공.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 해충은 관측(성충/피해흔 계수) 필요 → 퍼지 등급 대신 "관측 필요"로 유지.
