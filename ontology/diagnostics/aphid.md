---
id: DGN_APHID
type: diagnostic
title: "진딧물류 발생 조건 (aphid risk conditions)"
status: draft
relations:
  refines: [DX_APHID]
  grounded_in: [PEST_APHID]
---

# 진딧물류 발생 조건 (aphid risk conditions)

`DX_APHID`(진딧물류 발생 위험, aphid risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/pests/aphid.md`(PEST_APHID).

## 조건 (knowledge-grounded)

- **고온기 번식(high-temperature proliferation)** — 온도 상승기·고온기에 새순 흡즙, 번식력 왕성.
  근거: `../knowledge/pests/aphid.md` (PDF1 p94 "온도가 상승하는 시기에 새순을 흡즙 가해한다",
  "고온기에 번식력이 왕성하다", "1세대 수명은 29일 정도임").
- **중고온기 잎뒤 흡즙** — 목화진딧물 다발. 근거: `../knowledge/pests/aphid.md`
  (PDF1 p31 "중고온시기에 잎뒤에서 흡즙피해를 입힌다", "검은색 목화진딧물이 주로 발생하여 피해준다").

## 확장 노트

- 온도 정량 임계(발생 최저·최적 온도)는 정량 근거 없음(no quantitative basis) — 원본은 "고온기"
  정성 서술만 제공. vnv가 원본 PDF로 정량치 확인 필요.
- 바이러스병 매개(DIS_VIRUS)는 별도 인과 관계로, grounded_in에 매개 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 해충은 관측(성충/피해흔 계수) 필요 → 퍼지 등급 대신 "관측 필요"로 유지.
