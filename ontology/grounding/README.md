---
type: index
title: "grounding 계층 색인 (grounding index)"
---

# grounding/README (draft)

> 상태: **draft** — vnv가 PDF 원문 대조 검증 전. 확정 아님.
> 원칙(grounding-first): 모든 진단·인과·처방 서술은 `reference/` PDF의 구체 위치로 소급.
> 근거 없는 항목은 공란+OPEN으로 남긴다(무음 손실 금지).
> 아래 두 표는 `tools/docgraph.py index`가 각 문서 frontmatter에서 생성한다 —
> **손으로 편집하지 않는다**(frontmatter를 고치고 `index`를 돌린다). churn·drift 방지.

## 진단 문서 (diagnosis)

<!-- generated:diagnoses -->
| ID | 문서 | 진단(한글(영어)) | 상태 |
|---|---|---|---|
| DX_ANTHRAX | [DX_ANTHRAX.md](DX_ANTHRAX.md) | 탄저병 발생 위험 (anthracnose risk) | 설계 초기 |
| DX_CA_DEF | [DX_CA_DEF.md](DX_CA_DEF.md) | 칼슘부족 / 잎끝마름 (calcium deficiency / tip burn) | 설계 초기 |
| DX_COLD | [DX_COLD.md](DX_COLD.md) | 동해 (난방 실패, cold injury) | 설계 초기 |
| DX_DEFORM | [DX_DEFORM.md](DX_DEFORM.md) | 기형과 생리장해 (deformed fruit disorder) | 설계 초기 |
| DX_GRAY_MOLD | [DX_GRAY_MOLD.md](DX_GRAY_MOLD.md) | 잿빛곰팡이병 발생 위험 (gray mold risk) | 설계 초기 |
| DX_NORMAL | [DX_NORMAL.md](DX_NORMAL.md) | 정상 운영 (normal operation) | 설계 초기 |
| DX_POWDERY | [DX_POWDERY.md](DX_POWDERY.md) | 흰가루병 발생 위험 (powdery mildew risk) | 설계 초기 |
| DX_ROOT_POOR | [DX_ROOT_POOR.md](DX_ROOT_POOR.md) | 뿌리 발육 부진 (root development failure) | 설계 초기 |
| DX_VEG_OVER | [DX_VEG_OVER.md](DX_VEG_OVER.md) | 영양생장 과다 (excessive vegetative growth) | 설계 초기 |
| DX_VEG_UNDER | [DX_VEG_UNDER.md](DX_VEG_UNDER.md) | 영양생장 부족 (insufficient vegetative growth) | 설계 초기 |
<!-- /generated -->

## 주제 문서 (grounding-topic)

<!-- generated:grounding_topics -->
| 문서 | 주제 | 근거 대상(grounds) | 상태 |
|---|---|---|---|
| [labels.md](labels.md) | 라벨 grounding (label grounding) | — | 설계 초기 |
| [open-conflicts.md](open-conflicts.md) | 충돌·OPEN 항목 (conflicts & open items) | — | 설계 초기 |
| [pdf2-reinforcement.md](pdf2-reinforcement.md) | pdf2 보강 (nutrient disorder reinforcement) | DX_CA_DEF, DX_ROOT_POOR, DX_VEG_UNDER | 설계 초기 |
| [sources.md](sources.md) | 출처 상태 (source status) | — | 설계 초기 |
<!-- /generated -->
