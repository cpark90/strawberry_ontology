---
id: DGN_LEAF_BEETLE
type: diagnostic
title: "딸기잎벌레 발생 조건 (leaf beetle risk conditions)"
status: draft
relations:
  refines: [DX_LEAF_BEETLE]
  grounded_in: [PEST_LEAF_BEETLE]
---

# 딸기잎벌레 발생 조건 (leaf beetle risk conditions)

`DX_LEAF_BEETLE`(딸기잎벌레 발생 위험, leaf beetle risk)의 임계 조건을 grounded 지식에 근거해
정의한다. 근거 지식: `../knowledge/pests/strawberry-leaf-beetle.md`(PEST_LEAF_BEETLE).

## 조건 (knowledge-grounded)

- **토양월동 성충·7~8월 발생 최대(soil-overwintering, July-August peak)** — 성충이 토양부근에서
  월동, 작물주위 토양에 500개 산란, 7~8월 최대 발생. 근거:
  `../knowledge/pests/strawberry-leaf-beetle.md` (PDF1 p99 "성충은 토양부근에서 월동함",
  "작물주위 토양에 500개 산란", "성충은 7~8월 최대 발생함").
- **부화·유충 이행 주기** — 산란 10일후 부화하여 뿌리 가해, 유충 1개월후 번데기. 근거:
  `../knowledge/pests/strawberry-leaf-beetle.md` (PDF1 p99 "10일후 부화하여 뿌리가해",
  "유충은 1개월후 번데기가 됨").

## 확장 노트

- 온도·습도 정량 임계는 정량 근거 없음(no quantitative basis) — 원본은 발생 시기(7~8월)·산란수만 제공.
- OCR 주의: PDF1 p99(딸기잎벌레)·p100(딸기꽃바구미)·p101(애검은거위벌레) 세 항목 본문이 동일
  문자열로 반복 — 종별 구분 서술 원본 부재/중복 가능성. vnv가 원본 PDF로 재확인 필요
  (딸기꽃바구미 DGN_FLOWER_WEEVIL와 조건 겹침).

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 해충은 관측(성충/피해흔 계수) 필요 → 퍼지 등급 대신 "관측 필요"로 유지.
