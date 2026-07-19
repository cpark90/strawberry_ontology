---
id: DGN_MOTH
type: diagnostic
title: "나방류 발생 조건 (moth risk conditions)"
status: draft
relations:
  refines: [DX_MOTH]
  grounded_in: [PEST_MOTH]
---

# 나방류 발생 조건 (moth risk conditions)

`DX_MOTH`(나방류 발생 위험, moth risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/pests/moth.md`(PEST_MOTH).

## 조건 (knowledge-grounded)

- **고온기 폭식성·시기별 종 분화(high-temperature, season-specific species)** — 담배거세미나방은
  고온기 폭식성, 육묘기간은 담배거세미나방, 2~3월은 파밤나방 유충. 근거: `../knowledge/pests/moth.md`
  (PDF1 p102 "담배거세미나방은 폭식성 해충으로 고온기 초기 방제에 주력한다", "육묘기간은 주로
  담배거세미나방이며 2-3월은 파밤나방 유충임", "성충의 산란수는 1800개 정도임").
- **콩밭 인접·환기 유입** — 콩밭주변 육묘포장 다발, 환기량 증가시 외부 성충 유입. 근거:
  `../knowledge/pests/moth.md` (PDF1 p102 "콩밭주변의 육묘포장에서 다발생", "정식포장주변에
  콩밭에서 유입됨", PDF1 p52 "환기량이 많아지면 외부에서 성충유입 많아짐").

## 확장 노트

- 온도 정량 임계는 정량 근거 없음(no quantitative basis) — 원본은 "고온기"·시기(2~3월) 정성 조건과
  산란수(1800개)만 제공.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 해충은 관측(성충/피해흔 계수) 필요 → 퍼지 등급 대신 "관측 필요"로 유지.
