---
type: rule
title: "비영양 배제·감별 게이트 (non-nutrient exclusion & differential gate)"
status: draft
relations:
  consumes: [features]
  related_to: [rules/decision-tree, extended-diagnosis-branches]
---

# rules/differential-exclusion (draft)

> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> feature 참조는 entity id로 — 정의는 `../entities/features.md`(SSOT). 진단 id는 **산문에서만** 참조.
> 근거: `../knowledge/diagnosis-method/nutrient-vs-disease/**`(PDF2 p56~60) + `../knowledge/diagnosis-method/differential-checklist/**`(PDF3 p7).
> 설계 입력: `../../scratchpad/diagnosis-logic-design.md` §4C.


> **소비 feature(consumed)**: `OBS_SPRAY_HISTORY`·`OBS_NONNUTRIENT`·`OBS_ROOT`·`OBS_CROWN_CUT`·`OBS_MICROBE_TEST`. (frontmatter `consumes: [features]`는 registry 참조 — 개별 feature는 노드 아님이라 여기 명시.)

## 0. 역할 (role) — 확정 전 배제·감별 게이트

영양장해로 단정하기 전에 **비영양 원인**을 배제하고, 영양 vs 병해를 감별하는 게이트다. 후보를 확정하지
않는다 — 비영양 원인이 양성이면 해당 원인 진단을 후보 상위로 올리고, 영양 후보를 낮춘다(덮어쓰기 아님,
병렬 유지). 상류(`symptom-cause-mapping.md`·`nutrient-localization.md`)의 후보를 소비하고, 하류
prior 가중(`stage-season-prior.md`)에 넘긴다.

## 1. 입력 feature (consumed)

- `OBS_SPRAY_HISTORY` — 최근 약제·조절제·제초제 살포 이력(표류 포함). `../entities/features.md` §2.7.
- `OBS_ROOT` — 뿌리 증상(갈변·썩음·세근 부재·활력저하). `../entities/features.md` §2.7.
- `OBS_SYMPTOM_PATTERN` — 위조(시들음) 동반 여부 판정에 사용. `../entities/features.md` §2.7.
- `FT_RT`·`FT_DAYTEMP`·`FT_NIGHTTEMP` — 난방고장(저온) 배제 시 저온 신호 대조. `../entities/features.md` §2.1/2.2.

## 2. 영양 vs 병해 감별 (nutrient vs disease)

| 게이트 규칙 (IF … THEN) | 판정 방향 | 후보 진단(산문 id) | 근거 |
|---|---|---|---|
| IF 황화 + 위조(시들음) 동반 THEN 병해충 우선(N 결핍은 위조 없음) | 영양 결핍 배제 | 병해(`DX_WILT` 등) > `DX_N_DEF` | [`nutrient-vs-disease/nitrogen-vs-soilborne-wilt.md`](../knowledge/diagnosis-method/nutrient-vs-disease/nitrogen-vs-soilborne-wilt.md) (PDF2 p60) |
| IF 하위엽 황화 + `OBS_ROOT` 도관 갈변 THEN 사상균(푸사리움) 우선; + 뿌리 혹 THEN 뿌리혹선충 | 영양 결핍 배제 | 병해(사상균)·뿌리혹선충(root-knot, 관측·미등재 진단) > `DX_N_DEF` | [`nitrogen-vs-soilborne-wilt.md`](../knowledge/diagnosis-method/nutrient-vs-disease/nitrogen-vs-soilborne-wilt.md) (PDF2 p60) |
| IF 질소 과잉/병징 혼동 THEN **크라운 절단 관찰**: 중심주 적갈변→근부병(질소과잉 무); 엽병 갈색병반+도관갈변→위황병(사상균) | 결정적 감별(관측) | `DX_N_EXCESS` ↔ 근부병·위황병 | [`nitrogen-excess-vs-vascular-disease.md`](../knowledge/diagnosis-method/nutrient-vs-disease/nitrogen-excess-vs-vascular-disease.md) (PDF2 p60) |
| IF 세균 vs 곰팡이 불명 THEN **간이검정**: 절단 크라운 물에 담가 유백색 세균 실 유출→청고병(세균); 비닐봉지 1~2일 균사 신장→위황병(사상균) | 병원균 구분(관측) | 세균병 ↔ 사상균병 | [`bacterial-vs-fungal-test.md`](../knowledge/diagnosis-method/nutrient-vs-disease/bacterial-vs-fungal-test.md) (PDF2 p60) |
| IF 잎 증상 세부(엽맥 녹색+엽신 황화=Mg / 전체 황화=N / 신장억제+진녹색=P / 노엽 갈색반점=K / 회색 마름=EC 과잉 / 생장점 황화·기형=Ca·B / 신엽 엽맥간 황화=Fe·B) | 원소 감별 | `DX_MG_DEF`·`DX_N_DEF`·`DX_P_DEF`·`DX_K_DEF`·`DX_SALT_INJURY`·`DX_CA_DEF`·`DX_B_DEF`·`DX_FE_DEF` | [`leaf-symptom-differential.md`](../knowledge/diagnosis-method/nutrient-vs-disease/leaf-symptom-differential.md) (PDF2 p56~57) |

## 3. 비영양 원인 배제 문진 (differential checklist)

영양장해 단정 전 아래 문진 항목이 양성이면 해당 비영양 원인을 우선 검토한다. 근거:
[`differential-checklist/README.md`](../knowledge/diagnosis-method/differential-checklist/README.md) (PDF3 p7).

| IF 문진 항목 양성 | THEN 우선 검토 원인 | 후보 진단(산문 id) | 근거 |
|---|---|---|---|
| `OBS_SPRAY_HISTORY`: 최근 약제·조절제·계면활성제·제초제 살포(이웃 표류 포함) | 약해·제초제 피해 | `DX_CHEMICAL_INJURY`·`DX_CHLOROSIS` | [`pesticide-history.md`](../knowledge/diagnosis-method/differential-checklist/pesticide-history.md) (PDF3 p7) |
| 재배환경(온·습·광) 비정상 | 환경 스트레스 | `DX_COLD`·`DX_NORMAL` 재평가 | [`cultivation-environment.md`](../knowledge/diagnosis-method/differential-checklist/cultivation-environment.md) (PDF3 p7) |
| 최근 일기 급변 | 급변 스트레스 | 환경 진단 재평가 | [`sudden-weather.md`](../knowledge/diagnosis-method/differential-checklist/sudden-weather.md) (PDF3 p7) |
| 주변 대기오염(O3·SO2) 노출 | 대기오염 피해 | 비영양(오염) 우선 | [`air-pollutants.md`](../knowledge/diagnosis-method/differential-checklist/air-pollutants.md) (PDF3 p7) |
| 시설 난방장치 고장 이력 (+ `FT_RT`·`FT_DAYTEMP` 저온 신호) | 저온·동해 | `DX_COLD` | [`heating-failure.md`](../knowledge/diagnosis-method/differential-checklist/heating-failure.md) (PDF3 p7) |
| 에틸렌 발생 장비/기계 사용 | 에틸렌 생리장해 | `DX_DEFORM`·`DX_GROWTH_ARREST` 등 에틸렌 관련 | [`ethylene-equipment.md`](../knowledge/diagnosis-method/differential-checklist/ethylene-equipment.md) (PDF3 p7) |
| 병해충 존재 | 병해·해충 | `extended-diagnosis-branches.md` 병해·해충 진단 | [`pest-disease.md`](../knowledge/diagnosis-method/differential-checklist/pest-disease.md) (PDF3 p7) |
| 비일상적 특별 처리 | 비정형 원인 | 개별 검토 | [`unusual-treatment.md`](../knowledge/diagnosis-method/differential-checklist/unusual-treatment.md) (PDF3 p7) |

## 4. 미량원소 결핍 = 길항 과다 우선 (micronutrient antagonism)

IF 미량원소(특히 Fe) 결핍 관찰 THEN "시비 부족"으로 단정하지 말고 **길항원소(Mn·Cu·Zn 중금속) 과다 시비**를
우선 의심한다 — 원소 과잉 진단(`DX_MN_TOX`·`DX_CU_TOX`·`DX_ZN_TOX`)을 결핍 후보와 병렬 유지.
근거: [`stage-disorder-matrix/micronutrient-deficiency-principle.md`](../knowledge/diagnosis-method/stage-disorder-matrix/micronutrient-deficiency-principle.md) (PDF2 p58).

## 5. 뿌리 게이트 (root gate)

IF `OBS_ROOT`가 [갈변·썩음 / 줄기 푸석 / 잎 말림·적변 / 활력저하·쉽게 뽑힘 / 세근 없음 / 과잉시비 아닌
염류장해 / 주야(특히 낮) 시들음] 중 해당 THEN 근권 장해를 의심해 근권(`FT_RT`·`FT_RWC`·`FT_REC`) 점검으로
넘긴다. 후보: `DX_ROOT_POOR`. 근거: [`root-symptom-checklist/root-observation-items.md`](../knowledge/diagnosis-method/root-symptom-checklist/root-observation-items.md) (PDF1 p107).

## 6. 하류 처리 (downstream)

배제·감별로 조정된 후보는 `stage-season-prior.md`가 생육단계·계절로 순위를 가중한다. 어떤 게이트도 다른
계층의 확정을 덮어쓰지 않는다(non-exclusive, 열린 집합) — `diagnosis-pipeline.md` §오케스트레이션.

## OPEN 항목 (rule)

- **OPEN-DE-1**: 크라운 절단·세균/곰팡이 간이검정·문진 항목 다수는 관측(현장 처치·문진)이라 farm raw CSV로
  자동 판정 불가 — vnv가 정답셋에서 이 관측·문진 정보가 제공되는지 확인 필요. 미제공 시 "관측 필요"로 표기.
