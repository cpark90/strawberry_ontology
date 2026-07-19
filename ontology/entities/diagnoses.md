---
type: registry
title: "진단 등록부 (diagnosis registry)"
status: draft
---

# entities/diagnoses (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

진단(diagnosis)은 특권적 층이 없는 **하나의 열린 집합(open set)**이다. 어떤 `DX_*`도 핵심/확장·
primary/secondary로 나뉘지 않으며, 두 **평가 메커니즘**이 진단을 **균일하게** 다룬다:
- **feature 기반 결정론 분류기(feature-based deterministic classifier)** — `../rules/decision-tree.md`가
  farm feature에서 자신이 다루는 진단을 매핑한다. ANALYSIS 역설계 + 재배 지식에서 파생된 규칙이며
  reference answer는 참고자료일 뿐 필수 보존 대상이 아니고 지식 근거로 개선될 수 있다.
- **지식 조건 기반 진단 평가(knowledge-grounded condition evaluation)** — `../knowledge/`의 병해·
  해충·생리장해 지식에서 소급되는 조건이 성립하는 진단을 평가한다(특히 feature 분류기가 확정하지
  않는 진단; `../rules/extended-diagnosis-branches.md`·`../diagnostics/`).

전체 진단 목록·상태는 `../grounding/README.md`(diagnosis 색인)·`../diagnostics/README.md`(조건 색인)가
SSOT다(열린 집합이므로 고정 개수를 hand-list하지 않는다).

## 1. 진단 (diagnosis)

아래는 feature 분류기(`../rules/decision-tree.md`)가 매핑하는 진단이다. `name` 열은 진단의
**진단명(canonical diagnosis name)** 이다 — 지식·도메인에서 오는 이름이며 진단 집합은 열린
집합(open set)이다. 정답 보고서의 정확한 표기(따옴표 등)는 진단 entity를 구속하지 않는 **보고서
표기 렌더링(reporting rendering)** 이며 `../reporting/report-notation.md`가 담당한다.

| id | name (진단명) | 유형 | scope | 비고 |
|---|---|---|---|---|
| `DX_COLD` | 동해 (난방 실패) | 전신성 | 전 구역 | 근권·기온 저온 |
| `DX_VEG_OVER` | 영양생장 과다 | 전신성 | 전 구역 | 초장 급증·초장 큼 |
| `DX_VEG_UNDER` | 영양생장 부족 | 전신성 | 전 구역 | 생육 정체·EC 정상·저온/저CO2 |
| `DX_ROOT_POOR` | 뿌리 발육 부진 | 전신성 | 전 구역 | 생육 정체·EC 상승 동반 |
| `DX_CA_DEF` | 칼슘부족 / 잎끝마름 | 국소성 | 특정 1~2 구역 | 고EC 장해(비고온) |
| `DX_DEFORM` | 기형과 생리장해 | 국소성 | 특정 1~2 구역 | 고EC + 고온·저함수율 |
| `DX_ANTHRAX` | 탄저병 발생 위험 | 국소성 | 특정 1~2 구역 | 고온다습 |
| `DX_POWDERY` | 흰가루병 발생 위험 | 국소성 | 특정 1~2 구역 | 중온다습 |
| `DX_GRAY_MOLD` | 잿빛곰팡이병 발생 위험 | 국소성 | 특정 1~2 구역 | 저온다습 |
| `DX_NORMAL` | 정상 운영 | 전신성 | 전 구역 | 보고서에선 `종합 판단은 정상 운영입니다`(따옴표 없음) |

**보고서 표기**: 진단명을 보고서 문장으로 쓰는 규칙(따옴표·정상 문구 변형 등)은 컨설팅 보고서 작성
대항목 `../reporting/report-notation.md`가 정한다(중립 레지스트리와 보고서-작성 분리). scope는 그 규칙이
`../rules/priority-zone.md`의 PZ(우선 점검 구역) 판정에 소비한다(전신성→`Z1~Z4`, 국소성→환부 구역).

## 2. 지식 조건으로 평가되는 진단 (knowledge-grounded diagnosis)

`../knowledge/`의 병해(disease)·해충(pest)·생리장해(physiological disorder) 지식에서 소급되는 진단.
각 진단은 `../grounding/DX_<NAME>.md`(diagnosis 노드)와 `../diagnostics/<kebab>.md`(조건,
`grounded_in`으로 knowledge 소급)의 쌍으로 정의된다. §1의 진단과 동일한 열린 집합의 일원이며, 다만
평가 근거가 정답셋 역설계 임계가 아니라 **PDF 근거로 소급되는 지식 조건**이라는 점만 다르다. feature
분류기와 상하 관계 없이 균일한 진단으로 평가된다.

- 전체 목록·상태는 hand-list하지 않는다(churn 방지). `../grounding/README.md`·`../diagnostics/README.md`의
  docgraph 생성 색인이 SSOT.
- **표기**: 병명 단정을 피하고 조건 평가·"관측 필요(requires observation)" 프레이밍으로 서술한다
  (관측이 필요한 항목은 "관측 필요" 명시). 보고서 표기 규칙은 `../reporting/report-notation.md`.
- **추가 절차**: 새 지식이 정리되면 `../diagnostics/README.md`의 authoring 템플릿으로 진단을
  추가한다. feature 분류기(`../rules/decision-tree.md`)는 변경하지 않는다.
