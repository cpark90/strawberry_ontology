---
type: index
title: "knowledge 계층 색인 (knowledge index)"
---

# knowledge/ — reference 지식 온톨로지 (draft)

> 상태: **draft** (vnv 검증 전). `reference/` PDF 3종의 재배 지식 **전체**를 grounded 온톨로지로
> 담는 계층. `reference/`의 원소별 영양장해·생리장해·병해충·재배환경·상토관리 지식을 원문 근거로
> 구조화한 **재배 지식 전반**의 기반이다.

## 목적

- core 온톨로지는 "feature→진단→서술" 파이프라인을 위한 최소 지식이다.
- knowledge 계층은 `reference/`의 원소별 영양장해·생리장해·병해충·재배환경·상토관리 지식을
  **원문 근거(page-anchored)** 로 구조화해, core의 grounding을 **확장·심화**하고 향후 진단·처방
  확장의 지식 기반이 된다.
- 모든 항목은 grounding-first: `PDF{n} p{N}: "인용"`. 소스는 `scratchpad/ref_text/`의 clean text
  (`pdf1_clean.txt`·`pdf2_clean.txt`·`pdf3.txt`).

## 하위 디렉토리 (항목별 문서는 각 디렉토리 README 참조)

| 디렉토리 | 도메인 | 구조 | 주 소스 |
|---|---|---|---|
| [`nutrients/`](nutrients/README.md) | 원소 영양 + 유해원소 | `macro/`(C·H·O·N·P·K·Ca·Mg·S) + `micro/`(Fe·Mn·Zn·B·Cu·Mo·Cl·Na·Si·Co) + `harmful/`(Al·Ni 유해) + `nutrient-imbalance.md`(과부족 우산) | pdf2, pdf3 |
| [`physiological/`](physiological/README.md) | 생리장해 | 장해별 문서(동해·기형과·순멎이·주 피로·축엽·웃자람·tip-burn 등). 염류장해→`substrate/`, 영양 과부족→`nutrients/` 이전 | pdf1 |
| [`diseases/`](diseases/README.md) | 병해 | 병해별 문서 11종 + 요약표 + 방제 실무 | pdf1 |
| [`pests/`](pests/README.md) | 해충 | 해충별 문서 12종 | pdf1 |
| [`ipm/`](ipm/README.md) | 종합 방제(IPM) | 병해·해충 cross-cutting — 시기별 처방·혼용(IPM_SEASONAL) + 방제 실무 절차(IPM_SPRAY_PRACTICE). 병해 하위 아님, 별도 대항목 | pdf1 |
| [`environment/`](environment/README.md) | 재배환경·생육관리 | `temperature/`·`facilities/` 서브디렉토리 + 습도·CO2·광·관수·생육단계 | pdf1, pdf2 |
| [`substrate/`](substrate/README.md) | 상토·EC·pH·시비 | ec·ph·양분유효성·측정법·시비관리 | pdf2, pdf3 |
| [`diagnosis-method/`](diagnosis-method/README.md) | 진단 방법론 | 계통 점검·감별진단 문진(진단 전 관찰·기록 프로토콜) | pdf3 |
| [`cultivars/`](cultivars/README.md) | 품종 | 설향(Seolhyang) 등 품종별 특성(초형·화방·과실·양분반응·병해 취약성) | pdf1 |

> 조직 규칙(재귀): 항목=문서, 대항목=디렉토리+README. 하위가 많으면 서브디렉토리로 승격(예:
> `nutrients/{macro,micro}/`, `environment/{temperature,facilities}/`). 상세는 `../README.md`.

## 진단·관측 지표와의 관계

- **진단(diagnosis)과는 독립적**이다 — 지식은 grounded 도메인 사실이고, 진단·임계 조건은
  `../diagnostics/`의 diagnostic 문서가 이 지식을 `grounded_in`으로 근거 삼아 정의한다
  (지식→진단 매핑이 아니라 **진단←지식 소급**). 새 지식이 정리되면 그것을 근거로 새 진단·조건을
  추가할 수 있다.
- **관측 지표(feature/label)** 와의 연관은 각 지식 문서 본문에서 `FT_*`·`LB_*` id로 표기한다
  (예: 온도 지식 ↔ `FT_DAYTEMP`, EC 지식 ↔ `FT_REC`, 근권 저온 ↔ `LB_ROOT_COLD`).

## 미결

- 각 도메인 파일의 OCR 손상 구간(특히 pdf2 밀집 표)은 `scratchpad/ref_text/README_cleanup.md`
  복원 불가 목록 참조 → 해당 인용은 vnv가 원본 이미지 대조.
- knowledge 계층 확정은 vnv의 PDF 대조 후. 현재 전부 draft.
