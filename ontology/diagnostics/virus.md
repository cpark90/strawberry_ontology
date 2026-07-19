---
id: DGN_VIRUS
type: diagnostic
title: "바이러스병 위험 조건 (virus risk conditions)"
status: draft
relations:
  refines: [DX_VIRUS]
  grounded_in: [DIS_VIRUS]
---

# 바이러스병 위험 조건 (virus risk conditions)

`DX_VIRUS`(바이러스병 발생 위험, virus risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/diseases/virus.md`(DIS_VIRUS).

## 조건 (knowledge-grounded)

- **진딧물 매개(aphid vector)** — 보독충 진딧물의 흡즙시 감염, 특히 흰 진딧물은 중복감염 해충.
  생육온도 20~30℃. 근거: `../knowledge/diseases/virus.md` (PDF1 p81 "보독충 진딧물의 흡즙시 감염됨",
  PDF1 p82 "특히 흰 진딧물은 중복감염 해충임", PDF1 p110 병해요약표(표 요약): 바이러스병 생육온도 20~30).
- **유묘 감염·이병잔재/종자(seedling infection, infected residue/seed)** — 면역력 약한 유묘에서 감염,
  1차 전염원은 이병잔재·종자. 근거: `virus.md` (PDF1 p81 "면역력이 약한 유묘에서 감염됨", PDF1 p110
  병해요약표(표 요약): 1차 전염 이병잔재·종자, 2차 전염 진딧물·종자 진딧물·즙액).

## 확장 노트

- 바이러스 프리묘·한랭사 피복·경감제 등 관리 조건은 grounded_in에 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 이 진단은 farm feature로 소속도 산출 불가(증상 사진·정성 관측 필요) → 퍼지 등급 대신 "관측 필요(requires observation)"로 유지. 관측 후 `differential-exclusion.md`로 감별. (생육온도 20~30℃는 병원 생존역일 뿐 farm 위험 소속이 아니며, 매개 진딧물·증상 관측이 결정적.)
