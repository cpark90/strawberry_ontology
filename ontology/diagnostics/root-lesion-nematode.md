---
id: DGN_ROOT_LESION_NEMATODE
type: diagnostic
title: "뿌리썩이선충 발생 조건 (root-lesion nematode risk conditions)"
status: draft
relations:
  refines: [DX_ROOT_LESION_NEMATODE]
  grounded_in: [PEST_ROOT_LESION_NEMATODE]
---

# 뿌리썩이선충 발생 조건 (root-lesion nematode risk conditions)

`DX_ROOT_LESION_NEMATODE`(뿌리썩이선충 발생 위험, root-lesion nematode risk)의 임계 조건을
grounded 지식에 근거해 정의한다. 근거 지식:
`../knowledge/pests/root-lesion-nematode.md`(PEST_ROOT_LESION_NEMATODE).

## 조건 (knowledge-grounded)

- **연작지 고온관리(monoculture high-temperature management)** — 연작지에서 고온관리시 급속 번식하여
  흡즙피해. 근거: `../knowledge/pests/root-lesion-nematode.md` (PDF1 p106 "연작지에서 고온관리시
  급속 번식하여 흡즙피해 일으킴", "연작지 발생빈도가 높아진다", "1세대 경과에 25~30일 소요").
- **미숙퇴비·경운 이동(immature compost, tillage spread)** — 미숙 가축분 퇴비 전염, 트랙터 경운시
  이동. 근거: `../knowledge/pests/root-lesion-nematode.md` (PDF1 p106 "미숙 가축분 퇴비로 전염됨",
  "트랙터 경운 작업시 이동함").

## 확장 노트

- 온도·습도 정량 임계는 정량 근거 없음(no quantitative basis) — 원본은 "고온관리" 정성 조건과
  세대기간(25~30일)·산란수(500~600개)만 제공.
- 잎선충(DGN_LEAF_NEMATODE)과 발생·피해 서술이 유사 — 종 구분은 vnv가 원본 PDF로 대조 필요.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 해충은 관측(성충/피해흔 계수) 필요 → 퍼지 등급 대신 "관측 필요"로 유지.
