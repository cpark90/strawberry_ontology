---
id: DGN_LEAF_NEMATODE
type: diagnostic
title: "잎선충 발생 조건 (leaf nematode risk conditions)"
status: draft
relations:
  refines: [DX_LEAF_NEMATODE]
  grounded_in: [PEST_LEAF_NEMATODE]
---

# 잎선충 발생 조건 (leaf nematode risk conditions)

`DX_LEAF_NEMATODE`(잎선충 발생 위험, leaf nematode risk)의 임계 조건을 grounded 지식에
근거해 정의한다. 근거 지식: `../knowledge/pests/leaf-nematode.md`(PEST_LEAF_NEMATODE).

## 조건 (knowledge-grounded)

- **고온건조·고온관리(high-temperature dry management)** — 고온건조한 시설내 급속증식, 고온관리시
  급속 증식. 근거: `../knowledge/pests/leaf-nematode.md` (PDF1 p105 "고온건조한 시설내에서
  급속증식하며 난방제 해충임", "고온관리시 급속 증식됨").
- **연작지·미숙퇴비·뿌리장해(monoculture, immature compost)** — 연작지 발생빈도 상승, 미숙 가축분
  퇴비로 전염, 뿌리 장해시 발생 조장. 근거: `../knowledge/pests/leaf-nematode.md` (PDF1 p105
  "연작지 발생빈도가 높아진다", "미숙 가축분 퇴비로 전염됨", "뿌리 장해시 발생이 조장됨",
  "1세대 경과에 25~30일 소요").

## 확장 노트

- 온도·습도 정량 임계는 정량 근거 없음(no quantitative basis) — 원본은 "고온건조" 정성 조건과
  세대기간(25~30일)·산란수(500~600개)만 제공.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 해충은 관측(성충/피해흔 계수) 필요 → 퍼지 등급 대신 "관측 필요"로 유지.
