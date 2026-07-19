---
type: index
title: "rules 계층 색인 (rule index)"
---

# rules/README (draft)

> 상태: **draft** — vnv 참고 대조 전. 확정 아님.
> 출처: `../../online2/ANALYSIS.md` §4(decision tree)·§5(zone/PZ/라벨). ANALYSIS 역설계 + 재배 지식
> 파생 규칙 계층이며 — reference answer는 참고자료일 뿐 필수 보존 대상이 아니고 지식 근거로 개선될 수 있다.
> entity id는 `../entities/README.md` 참조. 이 층은 결정론 층을 **재발명하지 않고 소비·문서화**한다.
> 규칙 변경 시 vnv가 reference answer를 참고 벤치마크로 모사 충실도(fidelity)를 대조한다.
> 아래 표는 `tools/docgraph.py index`가 frontmatter에서 생성한다 — **손으로 편집하지 않는다**.

## 규칙 문서 (rule)

<!-- generated:rules -->
| 문서 | 규칙(한글(영어)) | 발화 진단(triggers) | 소비(consumes) | 상태 |
|---|---|---|---|---|
| [citation-ranking.md](citation-ranking.md) | 인용 구역 랭킹 (citation zone ranking) | — | zones, features | 설계 초기 |
| [decision-tree.md](decision-tree.md) | 진단 decision tree (diagnosis decision tree) | DX_COLD, DX_VEG_OVER, DX_VEG_UNDER, DX_ROOT_POOR, DX_CA_DEF, DX_DEFORM, DX_ANTHRAX, DX_POWDERY, DX_GRAY_MOLD, DX_NORMAL | features | 설계 초기 |
| [diurnal-conditions.md](diurnal-conditions.md) | 주야 조건 표현 (diurnal condition representation) | — | — | 설계 초기 |
| [extended-diagnosis-branches.md](extended-diagnosis-branches.md) | 지식 조건 기반 진단 평가 (knowledge-grounded diagnosis evaluation) | DX_CROWN_ROT, DX_DOUBLE_SPOT, DX_PHYTOPHTHORA, DX_SCLEROTINIA, DX_SLIME_MOLD, DX_SNAKE_EYE, DX_VIRUS, DX_WILT, DX_APHID, DX_FLOWER_WEEVIL, DX_FUNGUS_GNAT, DX_LEAF_NEMATODE, DX_MITE, DX_MOTH, DX_ROOT_LESION_NEMATODE, DX_ROOT_MITE, DX_SLUG, DX_LEAF_BEETLE, DX_THRIPS, DX_WHITEFLY, DX_CHEMICAL_INJURY, DX_CHLOROSIS, DX_GROWTH_ARREST, DX_HARD_FRUIT, DX_LEAF_CURL, DX_LOW_SUGAR, DX_NUTRIENT_IMBALANCE, DX_POOR_COLOR, DX_SALT_INJURY, DX_SOFT_FRUIT, DX_UNPOLLINATED_FRUIT | features | 설계 초기 |
| [label-thresholds.md](label-thresholds.md) | 라벨 임계값 (label thresholds) | — | entities/labels, features | 설계 초기 |
| [open-items.md](open-items.md) | 규칙 OPEN 항목 (rule open items) | — | — | 설계 초기 |
| [priority-zone.md](priority-zone.md) | 우선 점검 구역 규칙 (priority zone rule) | — | diagnoses, zones | 설계 초기 |
<!-- /generated -->
