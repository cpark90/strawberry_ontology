---
id: DGN_FUNGUS_GNAT
type: diagnostic
title: "작은뿌리파리 발생 조건 (fungus gnat risk conditions)"
status: draft
relations:
  refines: [DX_FUNGUS_GNAT]
  grounded_in: [PEST_FUNGUS_GNAT]
---

# 작은뿌리파리 발생 조건 (fungus gnat risk conditions)

`DX_FUNGUS_GNAT`(작은뿌리파리 발생 위험, fungus gnat risk)의 임계 조건을 grounded 지식에
근거해 정의한다. 근거 지식: `../knowledge/pests/fungus-gnat.md`(PEST_FUNGUS_GNAT).

## 조건 (knowledge-grounded)

- **과습·어두운 토양표면(wet dark soil surface)** — 수분 많고 어두운 토양표면에 100~300개 산란,
  곰팡이·유기물 섭식. 근거: `../knowledge/pests/fungus-gnat.md` (PDF1 p97 "수분 많고 어두운
  토양표면에 100~300개의 알을 낳음", "곰팡이, 유기물, 작물 조직 섭식").
- **육묘후반 미방제** — 육묘후반 미방제시 정식후 피해 급증. 근거: `../knowledge/pests/fungus-gnat.md`
  (PDF1 p31 "특히 육묘후반 미방제시 정식후 피해 급증함").

## 확장 노트

- 온도 정량 임계는 정량 근거 없음(no quantitative basis) — 원본은 "수분 많고 어두운 토양표면"
  정성 조건과 산란수만 제공.
- 근부탄저·시들음병 오인/심화(PDF1 p51·p52)는 인과 관계로, grounded_in에 병해 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 해충은 관측(성충/피해흔 계수) 필요 → 퍼지 등급 대신 "관측 필요"로 유지.
