---
id: DGN_SCLEROTINIA
type: diagnostic
title: "균핵병 위험 조건 (sclerotinia risk conditions)"
status: draft
relations:
  refines: [DX_SCLEROTINIA]
  grounded_in: [DIS_SCLEROTINIA]
---

# 균핵병 위험 조건 (sclerotinia risk conditions)

`DX_SCLEROTINIA`(균핵병 발생 위험, sclerotinia risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/diseases/sclerotinia.md`(DIS_SCLEROTINIA).

## 조건 (knowledge-grounded)

- **저온다습(low-temperature high-humidity)** — 기온 20℃ 전후로 서늘하고 연속강우·잦은 비가 내릴 때
  발생. 근거: `../knowledge/diseases/sclerotinia.md` (PDF1 p88 "기온 20℃ 전후로 서늘할 때", "연속강우나
  자주 비가 내릴 때", PDF1 p110 "균핵병 … 20 전후").
- **연작·산성토양(continuous cropping, acidic soil)** — 토양전염 연작장해성, 연작·산성토양·수막하우스,
  미숙퇴비·유박과다 시용시 위험↑. 근거: `sclerotinia.md` (PDF1 p88 "토양으로 전염하는 연작 장해성
  병해이다", "연작, 산성토양, 수막하우스", "미숙퇴비, 유박과다 시용할 때").

## 확장 노트

- 지중가온·석회 시용(pH 5.2 산성토)·태양열 소독 등 관리 조건은 grounded_in에 knowledge 노드를 더해 확장.
