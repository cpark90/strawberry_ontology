---
type: rule
title: "진단 파이프라인 오케스트레이션 (diagnosis pipeline orchestration)"
status: draft
relations:
  consumes: [features]
  related_to: [rules/decision-tree, extended-diagnosis-branches, fuzzy-decision, cross-signal-branches, rules/priority-zone]
---

# rules/diagnosis-pipeline (draft)

> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> feature 참조는 entity id로 — 정의는 `../entities/features.md`(SSOT). 진단 id는 **산문에서만** 참조.
> 근거: `../knowledge/diagnosis-method/README.md`(방법론 색인, PDF3 p6~7·PDF2 p54~60·PDF1 p54/p107).
> 설계 입력: `../../scratchpad/diagnosis-logic-design.md` §5.1.


> **소비 feature(consumed)**: 오케스트레이션 — 하위 계층의 feature/`OBS_*` 전체(각 계층 문서 참조). (frontmatter `consumes: [features]`는 registry 참조 — 개별 feature는 노드 아님이라 여기 명시.)

## 0. 역할 (role) — 계층 오케스트레이션 개요

이 문서는 진단 로직 **계층들의 순서·역할·경계**를 명시하는 오케스트레이션 개요다. 자신은 새 임계를
정의하지 않고, 각 계층 rule 문서를 소비 순서로 엮는다. 방법론 자체가 확정 아닌 **배제법(exclusion)**
기반임을 원문이 규정한다: 증상→원인 표는 단일 확정이 아니라 후보를 좁혀가는 목록이다
([`../knowledge/diagnosis-method/symptom-cause-table/README.md`](../knowledge/diagnosis-method/symptom-cause-table/README.md), PDF2 p21).
전 부위 관찰 후 이동성으로 부위를 해석하는 절차도 원문 근거다
([`../knowledge/diagnosis-method/inspection-protocol/whole-plant-inspection.md`](../knowledge/diagnosis-method/inspection-protocol/whole-plant-inspection.md), PDF3 p6).

## 1. 핵심 불변식 (invariant) — non-exclusive, 열린 집합

**어떤 계층도 다른 계층의 확정을 덮어쓰지 않는다.** feature 분류기·지식 조건 평가·증상 후보화·국소화
필터·감별 게이트·prior 가중은 tier 없이 진단을 **균일하게** 다루며, 결과는 상호 배타가 아닌 **후보의
열린 집합(open set)**이다. 조건 영역이 겹치는 진단(예: `DX_N_EXCESS`↔`DX_VEG_OVER`, `DX_CA_DEF`↔`DX_POOR_COLOR`)은
상하 없이 병렬 제시한다. 이는 `extended-diagnosis-branches.md`의 non-exclusive 원칙, 그리고 증상→원인
표가 하나의 증상에 다중 원인을 두는 다:다 매핑임과 정합
([`symptom-cause-table/README.md`](../knowledge/diagnosis-method/symptom-cause-table/README.md), PDF2 p21).

## 2. 계층 순서·역할 (layer ordering)

| 순서 | 계층(문서) | 입력 | 역할 | 출력 | 근거(diagnosis-method) |
|---|---|---|---|---|---|
| L1 | feature 결정론 분류기 [`decision-tree.md`](decision-tree.md) | farm feature(`FT_*`) | feature로 판정되는 진단을 수치로 **확정 매핑**(early-exit) | 확정 진단(환경·병해·생리·영양 혼재) | (ANALYSIS 역설계; 방법론 색인 [`README.md`](../knowledge/diagnosis-method/README.md)) |
| L2 | 지식 조건 평가 [`extended-diagnosis-branches.md`](extended-diagnosis-branches.md) | farm feature + 지식 조건 | 병해·해충·생리 진단을 **non-exclusive** 평가(FD/OBS) | 조건 성립 진단 집합 | [`README.md`](../knowledge/diagnosis-method/README.md) (PDF1 p110 병해온도표 등) |
| L2b | 퍼지 위험도 [`fuzzy-decision.md`](fuzzy-decision.md) | farm feature(`FT_*`) | 소속도 기반 **등급 위험도(0~1)** — 크리스프 경계·사각지대(OPEN-1) 보완 | 진단별 위험도 순위 | X-0002 확률적 임계 정합 · PDF1 p110/p21 임계 앵커 |
| L2c | 교차·상태 신호 [`cross-signal-branches.md`](cross-signal-branches.md) | 미사용 상태량(`FT_RWC`·`FT_CO2`·`FT_DLEAF`·`FT_DCROWN`)·actuator·`FT_EC_SUPPLY`·`OBS_TISSUE` | 교차괴리(제어vs달성·공급vs배지) + 미사용 상태량으로 **동반 위험·인과** 신호 | 동반 위험·인과 진단 | C-0009 · X-0004 gap/soft · PDF1 p90/p88/p27/p66 |
| L3 | 증상→원인 후보화 [`symptom-cause-mapping.md`](symptom-cause-mapping.md) | `OBS_SYMPTOM_PART`·`OBS_SYMPTOM_PATTERN` | 부위·양상 IF-THEN으로 **후보 집합 생성**(배제법) | 원인 후보 집합 | [`symptom-cause-table/**`](../knowledge/diagnosis-method/symptom-cause-table/README.md) (PDF2 표4-1) |
| L4 | 이동성·pH 국소화 필터 [`nutrient-localization.md`](nutrient-localization.md) | `OBS_SYMPTOM_PART`·`FT_PH` | mobile/immobile + pH로 원소 후보 **축소** | 좁혀진 원소 후보 | [`inspection-protocol/**`](../knowledge/diagnosis-method/inspection-protocol/whole-plant-inspection.md) (PDF3 p6) |
| L5 | 비영양 배제·감별 게이트 [`differential-exclusion.md`](differential-exclusion.md) | `OBS_SPRAY_HISTORY`·`OBS_ROOT`·위조 양상 | 병해·약해·저온·길항 **배제·감별** | 조정된 후보 | [`nutrient-vs-disease/**`](../knowledge/diagnosis-method/nutrient-vs-disease/README.md)·[`differential-checklist/**`](../knowledge/diagnosis-method/differential-checklist/README.md) (PDF2 p56~60·PDF3 p7) |
| L6 | 생육단계·계절 prior 가중 [`stage-season-prior.md`](stage-season-prior.md) | 생육단계·계절 | 후보 **순위 가중**(확정 아님) | 정렬된 후보 | [`stage-disorder-matrix/**`](../knowledge/diagnosis-method/stage-disorder-matrix/README.md) (PDF1 p54·PDF2 p58) |

**경계 원칙**:
- L1·L2는 기존 SSOT로 **불변**(임계·순서 재정의 금지). L3~L6은 신설 계층으로 후보를 생성·좁히·정렬만 한다.
- **L1(크리스프 확정)·L2b(퍼지 등급)는 병렬**: L1은 primary 확정 진단, L2b는 등급 위험 스펙트럼(경계·동반)이다.
  둘 다 L2 지식 조건과 non-exclusive이며, 퍼지 위험도는 병명 확정이 아니라 보고서의 "정도(degree)" 서술에 쓴다.
  L1의 크리스프 임계는 `decision-tree.md` §1B가 지식으로 확장, 그 soft 경계는 L2b가 등급으로 보완한다.
- **L2c(교차·상태 신호)도 non-exclusive 동반** — 미사용 상태량·교차괴리(제어vs달성·공급vs배지)로 인과·동반
  위험을 낸다(벤치마크 트리 불변). 임계는 gap/soft(X-0004), 시간 slope·zone 분산은 데이터 확보 후 단계 도입(OPEN-CS).
- L4~L6은 임계를 **재정의하지 않고 소비**한다(한 곳에서 분기): 원소 임계는 `../diagnostics/`·`../knowledge/`,
  근권/EC 임계는 L1이 소급 근거. 무음 손실 금지: 자동 판정 불가 항목은 "관측 필요(requires observation)"로 표기.
- 인용 구역·PZ 판정(`priority-zone.md`·`citation-ranking.md`)은 진단 후 zone 서술 계층으로, 이 파이프라인과
  직교(orthogonal)한다 — 진단 후보 산출에 간섭하지 않는다.

## 3. 결합 관측 항목 (shared observation features)

L3~L6이 소비하는 관측 항목은 `../entities/features.md` §2.6/2.7의 열린 집합이다:
`FT_PH`·`OBS_SYMPTOM_PART`·`OBS_SYMPTOM_PATTERN`·`OBS_TISSUE`·`OBS_ROOT`·`OBS_SPRAY_HISTORY`, 그리고
진단 입력 확장분 `OBS_NONNUTRIENT`(비영양 배제 문진)·`OBS_CROWN_CUT`·`OBS_MICROBE_TEST`(결정적 감별)·
`OBS_EXTENT_TREND`(발생범위·경향·진행)·`OBS_STAGE`·`OBS_SEASON`(prior)·`OBS_PEST`·`OBS_CULTIVAR`·`OBS_IMAGE`.
이들은 raw CSV에 없어 관측(잎 분석·증상 관찰·문진·이미지)이 필요하며, 정의·소비 계층은 `entities/features.md`
§2.7로 소급된다.

## 4. 확장 절차 (extension)

- 새 진단(원소 결핍/과잉 등)은 `../diagnostics/`·`../grounding/`에 추가하고 L3~L6의 후보 표에 산문 id로
  잇는다. L1·L2 매핑은 변경하지 않는다(간섭 없음, `extended-diagnosis-branches.md` §3 정합).
- 새 관측 항목은 `../entities/features.md`에 등재 후 해당 계층이 `consumes`로 참조한다.

## OPEN 항목 (rule)

- **OPEN-DP-1**: L3~L6의 관측 입력이 정답셋에서 어떤 형태로 제공되는지(이미지·서술·미제공) vnv 확인 필요 —
  미제공 시 파이프라인은 L1·L2 결과만으로 진단하고 L3~L6은 "관측 필요" 후보로만 낸다(무음 손실 방지).
- **OPEN-DP-2**: L1·L2 확정과 L3~L6 후보가 충돌(예: L1 `DX_NORMAL` vs L3 원소 결핍 후보)할 때 병렬 제시
  범위·서술 규칙은 reporting 계층 결정 사항 — vnv 재현율 회귀 후 orchestrator가 `to_user` X-#### 후보로 검토.
