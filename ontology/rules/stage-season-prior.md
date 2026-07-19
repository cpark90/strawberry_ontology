---
type: rule
title: "생육단계·계절 prior 가중 (growth-stage & season prior weighting)"
status: draft
relations:
  consumes: [features]
  related_to: [rules/decision-tree, extended-diagnosis-branches]
---

# rules/stage-season-prior (draft)

> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> feature 참조는 entity id로 — 정의는 `../entities/features.md`(SSOT). 진단 id는 **산문에서만** 참조.
> 근거: `../knowledge/diagnosis-method/stage-disorder-matrix/**`(growth-stage-ranking PDF1 p54, seasonal-disorder PDF2 p58).
> 설계 입력: `../../scratchpad/diagnosis-logic-design.md` §4D.


> **소비 feature(consumed)**: `OBS_STAGE`·`OBS_SEASON`. (frontmatter `consumes: [features]`는 registry 참조 — 개별 feature는 노드 아님이라 여기 명시.)

## 0. 역할 (role) — 정렬·가중, 확정 아님

생육단계·계절로 후보 진단의 **우선순위(순위·가중)를 조정**하는 계층이다. 진단을 확정하거나 배제하지
않는다 — 상류(`symptom-cause-mapping.md`·`nutrient-localization.md`·`differential-exclusion.md`)가 만든
후보 집합의 순위만 재조정한다(non-exclusive, 열린 집합). 단계·계절 정보가 강한 prior일 뿐 결정적 신호가
아니라는 원문 정합: 다발생 순위는 "많음 > 적음"의 경향치다 (PDF1 p54).

## 1. 입력 feature (consumed)

- 생육단계(활착·초기·중기·후기)·계절은 case 기간(`case_list.csv`의 기간)·생육 관측
  (`FT_LASTH`·`FT_DH`·`FT_DCROWN`, `../entities/features.md` §2.4)에서 유도한다. 단계 판정 자체가
  관측·메타 유래이면 "관측 필요"로 표기(무음 손실 방지).

## 2. 생육단계별 우세 진단 prior (stage prior)

근거: [`stage-disorder-matrix/growth-stage-ranking.md`](../knowledge/diagnosis-method/stage-disorder-matrix/growth-stage-ranking.md) (PDF1 p54, `>`=다발순).
각 단계에서 상위 순위 후보의 prior 가중을 높인다(확정 아님).

| 생육단계 | 장해 우세 순위(많음>적음) | 병해 우세 | 후보 가중(산문 id) |
|---|---|---|---|
| 활착기 | 활착부진 > 가스장해 > 신엽노화 > 칼슘결핍 | 뿌리고사증 > 탄저병 > 시들음병 | `DX_ROOT_POOR`·`DX_CA_DEF`·`DX_ANTHRAX`·`DX_WILT` |
| 생육초기 | 시들음 > 착과불량 > 기형과 > 2화방 미출현 | 시들음병 > 잿빛곰팡이 > 흰가루 > 역병 | `DX_ROOT_POOR`·`DX_DEFORM`·`DX_GRAY_MOLD`·`DX_POWDERY`·`DX_PHYTOPHTHORA` |
| 생육중기 | 축엽 > 기형과 > 착색불량 > 뿌리활력저하 > 칼슘결핍 | 잿빛곰팡이 > 흰가루 > 아고병 > 역병 | `DX_LEAF_CURL`·`DX_DEFORM`·`DX_POOR_COLOR`·`DX_ROOT_POOR`·`DX_CA_DEF`·`DX_GRAY_MOLD`·`DX_POWDERY`·`DX_CROWN_ROT` |
| 생육후기 | 칼슘결핍 > 웃자람 > 무름과 > 런너다발 > 변색잎 | 흰가루 > 잿빛곰팡이 > 시들음 > 탄저 | `DX_CA_DEF`·`DX_VEG_OVER`·`DX_SOFT_FRUIT`·`DX_POWDERY`·`DX_GRAY_MOLD` |

**대표 규칙**: IF 생육단계 = 중기·후기 THEN 칼슘결핍(`DX_CA_DEF`)·웃자람(`DX_VEG_OVER`) prior 가중 상향
(PDF1 p54). 충해 순위(활착기 작은뿌리파리·응애·진딧물 등)도 동 문서에 있어 해충 후보 정렬에 사용
([`growth-stage-ranking.md`](../knowledge/diagnosis-method/stage-disorder-matrix/growth-stage-ranking.md), PDF1 p54).

## 3. 계절·시기 prior (seasonal prior)

근거: [`stage-disorder-matrix/seasonal-disorder.md`](../knowledge/diagnosis-method/stage-disorder-matrix/seasonal-disorder.md) (PDF2 p58, `<표 8-1>` 본문 p59는 OCR 불가).

- **증상 발현 지연 원칙**: 생리장해는 재배 조건 악화 후 지연 발현하며, 발현 후 대책은 늦다 → **시기별
  예방 > 사후 대응**으로 prior를 둔다 (PDF2 p58).
- **질소 예외**: 질소는 비교적 빨리 결핍증상이 나타나고 대책도 쉬움 → 질소 관련 후보(`DX_N_DEF`·`DX_N_EXCESS`)는
  즉시 발현·대응 가능 신호로 취급(다른 원소 대비 지연 가정 완화) (PDF2 p58).

## 4. 하류 처리 (downstream)

가중 조정된 후보 순위는 최종 진단 서술(reporting)이 소비한다. 이 계층은 feature 분류기·지식 조건 평가의
확정을 덮어쓰지 않고 후보 **순위만** 조정한다(non-exclusive) — `diagnosis-pipeline.md` §오케스트레이션.

## OPEN 항목 (rule)

- **OPEN-SSP-1**: 계절 매트릭스 `<표 8-1>`(PDF2 p59)이 OCR 불가라 원소별 시기 prior 정량은 미확보 —
  vnv가 PDF 원문 대조로 복구 여부 확인(브리프 §5.5 승계). 현재는 p58 본문 원칙(예방>사후·질소 예외)만 사용.
- **OPEN-SSP-2**: 생육단계 판정을 case 기간·생육 Δ에서 유도하는 규칙이 미정 — vnv가 정답셋에서 단계
  레이블 제공 형태 확인 필요.
