---
type: rule
title: "이동성·pH 국소화 필터 (mobility · pH localization filter)"
status: draft
relations:
  consumes: [features]
  related_to: [rules/decision-tree, extended-diagnosis-branches]
---

# rules/nutrient-localization (draft)

> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> feature 참조는 entity id로 — 정의는 `../entities/features.md`(SSOT). 진단 id는 **산문에서만** 참조.
> 근거: `../knowledge/diagnosis-method/inspection-protocol/**`(PDF3 p6) + `../knowledge/nutrients/**` + `../knowledge/substrate/ph.md`(PDF2 p12, PDF1 p39).
> 설계 입력: `../../scratchpad/diagnosis-logic-design.md` §4B + §3F.


> **소비 feature(consumed)**: `OBS_SYMPTOM_PART`·`FT_PH`. (frontmatter `consumes: [features]`는 registry 참조 — 개별 feature는 노드 아님이라 여기 명시.)

## 0. 역할 (role) — 후보 축소 필터, 확정 아님

`symptom-cause-mapping.md`가 만든 원소 결핍/과잉 후보 집합을 **발현 부위 이동성(mobility)**과
**배지·급액 pH**로 절반씩 좁히는 필터다. 확정하지 않는다 — 후보를 줄여 하류 감별 게이트
(`differential-exclusion.md`)·prior 가중(`stage-season-prior.md`)에 넘긴다. 원소 결핍/과잉 진단
(`DX_*_DEF`·`DX_*_TOX`)의 1차 국소화 규칙이다.

## 1. 입력 feature (consumed)

- `OBS_SYMPTOM_PART` — 발현 부위(노엽·하위엽 / 신엽·상위엽·생장점). `../entities/features.md` §2.7.
- `FT_PH` — 급액 pH(nutrient solution pH), `A_actuator` `ph_sensor` zone 평균. `../entities/features.md` §2.6.
  (배지 pH 전용 feature는 `../entities/features.md`에 미등재 — `../knowledge/substrate/ph.md` §feature 연관. 급액 pH를 대리지표로 사용.)
- (관측) `OBS_TISSUE` — 잎 분석 조직 함량. 자동 판정 불가 시 "관측 필요(requires observation)"로 표기.

## 2. 이동성 국소화 (mobility localization)

핵심 원칙: 이동성 원소는 노엽부터, 비이동성 원소는 신엽부터 결핍이 발현한다
([`inspection-protocol/whole-plant-inspection.md`](../knowledge/diagnosis-method/inspection-protocol/whole-plant-inspection.md), PDF3 p6).

| IF `OBS_SYMPTOM_PART` | THEN 후보 원소(부위 이동성) | 후보 진단(산문 id) | 근거 |
|---|---|---|---|
| 노엽·하위엽에서 시작 | **mobile: N·P·K·Mg** | `DX_N_DEF`·`DX_P_DEF`·`DX_K_DEF`·`DX_MG_DEF` (+ `DX_MO_DEF` mobile) | [`whole-plant-inspection.md`](../knowledge/diagnosis-method/inspection-protocol/whole-plant-inspection.md) (PDF3 p6) |
| 신엽·상위엽·생장점에서 시작 | **immobile: Ca·B·Fe·Mn** (+ Zn·Cu) | `DX_CA_DEF`·`DX_B_DEF`·`DX_FE_DEF`·`DX_MN_DEF`·`DX_ZN_DEF`·`DX_CU_DEF` | [`whole-plant-inspection.md`](../knowledge/diagnosis-method/inspection-protocol/whole-plant-inspection.md) (PDF3 p6) |

**세부 감별(노엽 mobile 내부 분리)** — 근거 [`nutrient-vs-disease/nitrogen-vs-similar-deficiency.md`](../knowledge/diagnosis-method/nutrient-vs-disease/nitrogen-vs-similar-deficiency.md) (PDF2 p60), [`leaf-symptom-differential.md`](../knowledge/diagnosis-method/nutrient-vs-disease/leaf-symptom-differential.md) (PDF2 p56~57):

| 부위·양상 세부 | 1차 의심(원문) | 후보 진단(산문 id) |
|---|---|---|
| 노엽 엽맥·엽신 모두 황화(전체 황화) | 질소(N) 결핍 | `DX_N_DEF` |
| 하엽 엽맥은 녹색, 엽신만 황화 | 마그네슘(Mg) 결핍 | `DX_MG_DEF` |
| 신장 억제 + 진한 녹색(심하면 노엽 자주색) | 인산(P) 결핍 초기 | `DX_P_DEF` |
| 노엽 갈색 반점형 괴사 | 칼륨(K) 결핍 | `DX_K_DEF` |
| 노엽 가장자리 회색 마름·괴사 | 염류(EC) 과잉 | `DX_SALT_INJURY` |
| 신엽 극단적 황화·백화(엽맥간) | 철(Fe) 결핍(신엽) | `DX_FE_DEF` |
| 생장점·신엽 끝 황화·괴사·기형 | 칼슘(Ca)·붕소(B) 결핍(진행으로 분리: Ca 생장점 탈락, B 기형 심화) | `DX_CA_DEF`·`DX_B_DEF` |

## 3. pH 국소화 (pH direction filter)

배지·급액 pH가 원소 유효성을 좌우한다: pH 상승 시 인·철·망간·붕소 가용성이 급감하고, 몰리브덴은
반대로 산성에서 결핍된다 ([`../knowledge/substrate/ph.md`](../knowledge/substrate/ph.md), PDF2 p12·PDF1 p39;
방향의 진단 활용은 [`stage-disorder-matrix/micronutrient-deficiency-principle.md`](../knowledge/diagnosis-method/stage-disorder-matrix/micronutrient-deficiency-principle.md) PDF2 p58과 정합). 원소별 결핍 유발 pH:

| IF `FT_PH`(급액) 또는 배지 pH | THEN 유효성 급감 → 결핍 후보 | 후보 진단(산문 id) | 근거 |
|---|---|---|---|
| pH > 6.6 | 철(Fe) 흡수 장해 | `DX_FE_DEF` | [`../knowledge/nutrients/micro/Fe.md`](../knowledge/nutrients/micro/Fe.md) (PDF1 p62), `ph.md` (PDF2 p12) |
| pH ≥ 7.0 | 망간·아연·구리·붕소 가용성 급감 | `DX_MN_DEF`·`DX_ZN_DEF`·`DX_CU_DEF`·`DX_B_DEF` | [`Mn.md`](../knowledge/nutrients/micro/Mn.md)·[`Zn.md`](../knowledge/nutrients/micro/Zn.md)·[`Cu.md`](../knowledge/nutrients/micro/Cu.md)·[`B.md`](../knowledge/nutrients/micro/B.md) (PDF3 p40/p38/p43/p48), `ph.md`(PDF1 p39: pH≥7 급속 장해·pH≥8 Mn·인산 부족) |
| pH ≤ 5.4 (산성, 거동 반대) | 몰리브덴(Mo) 결핍 | `DX_MO_DEF` | [`Mo.md`](../knowledge/nutrients/micro/Mo.md) (PDF2 p54), `ph.md`(PDF2 p4~5: Mo는 산성서 결핍) |
| pH ≤ 5.5 | 칼슘·마그네슘 흡수 저하(축엽 동반) | `DX_CA_DEF`·`DX_MG_DEF`·`DX_LEAF_CURL` | [`../knowledge/substrate/ph.md`](../knowledge/substrate/ph.md) (PDF2 p32) |

**미량원소 결핍 원인 원칙(길항 우선)**: 미량원소(특히 Fe) 결핍이 관측되면 "시비 부족"으로 단정하지 말고
**길항원소(Mn·Cu·Zn 중금속) 과다 시비**를 우선 의심한다 — 원소 과잉 진단(`DX_MN_TOX`·`DX_CU_TOX`·`DX_ZN_TOX`)을
병렬 후보로 유지한다. 근거: [`stage-disorder-matrix/micronutrient-deficiency-principle.md`](../knowledge/diagnosis-method/stage-disorder-matrix/micronutrient-deficiency-principle.md) (PDF2 p58).

## 4. 하류 처리 (downstream)

- 좁혀진 후보는 `differential-exclusion.md` 게이트가 비영양 원인(약해·저온·병해)을 배제·감별한다.
- `stage-season-prior.md`가 생육단계·계절로 후보 순위를 가중한다. non-exclusive(열린 집합) — `diagnosis-pipeline.md`.

## OPEN 항목 (rule)

- **OPEN-NL-1**: `FT_PH`는 급액(공급단) pH라 배지 실측 pH와 다를 수 있다(`../entities/features.md` §2.6). 원소별
  결핍 유발 pH 임계(6.6/7.0/5.4)는 배지 pH 기준이므로, 급액 pH를 대리지표로 쓸 때 오차를 vnv가 정답셋에서 확인 필요.
- **OPEN-NL-2**: 원소별 결핍 유발 pH 임계(Fe>6.6 등)의 정량 근거는 `../knowledge/nutrients/micro/*`·PDF에 소급하되,
  vnv가 각 micro 문서에 해당 임계 원문이 실재하는지 대조 필요(브리프 §3F 인용 vet).
