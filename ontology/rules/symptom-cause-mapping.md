---
type: rule
title: "증상→원인 후보 생성 (symptom→cause candidate mapping)"
status: draft
relations:
  consumes: [features]
  related_to: [rules/decision-tree, extended-diagnosis-branches]
---

# rules/symptom-cause-mapping (draft)

> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> feature 참조는 entity id로 — 정의는 `../entities/features.md`(SSOT). 진단 id는 **산문에서만** 참조(문서 결합 회피).
> 근거: 각 행은 `../knowledge/diagnosis-method/symptom-cause-table/**`(PDF2 `about_strawberry2.pdf` `<표 4-1>`)로 소급.
> 설계 입력: `../../scratchpad/diagnosis-logic-design.md` §4A.


> **소비 feature(consumed)**: `OBS_SYMPTOM_PART`·`OBS_SYMPTOM_PATTERN`. (frontmatter `consumes: [features]`는 registry 참조 — 개별 feature는 노드 아님이라 여기 명시.)

## 0. 역할 (role) — 후보 생성기, 확정 아님

이 규칙은 관측 증상(부위·양상)을 입력으로 **원인 후보 진단 집합(candidate set)**을 만드는 생성기다.
확정하지 않는다. 운용 원칙은 **배제법(exclusion, PDF2 p21)**: 증상→원인 표는 정답이 아니라 **후보 목록**이며,
관련 없는 항목을 순차 제거하고 가장 가능성 높은 항목을 반복 점검, 확신이 없으면 표로 되돌아가 2순위를
점검한다 (`../knowledge/diagnosis-method/symptom-cause-table/README.md`, PDF2 p21). 이 규칙은
`decision-tree.md`(feature 분류기)·`extended-diagnosis-branches.md`(지식 조건 평가)의 확정을
**덮어쓰지 않고 보완**하며, 좁혀진 후보는 하류 계층(국소화 필터 → 감별 게이트 → prior 가중,
`diagnosis-pipeline.md`)이 소비한다.

## 1. 입력 feature (consumed observation items)

- `OBS_SYMPTOM_PART` — 증상 발현 **부위**(노엽·하위엽 / 신엽·상위엽 / 지상부 전체 / 생장·신장 / 개화·번식).
- `OBS_SYMPTOM_PATTERN` — 증상 **양상**(시들음·황화·백화·적변·괴사·상편생장/꼬임·기형·반점).
- 정의는 `../entities/features.md` §2.7(관측 필요, requires observation)이 SSOT. raw CSV에 없어 자동 확정
  불가한 항목은 후보로만 낸다(무음 손실 방지).

## 2. 부위별 IF(부위·양상) THEN 후보 (part-wise candidate rules)

각 행: **IF `OBS_SYMPTOM_PART` = 부위 AND `OBS_SYMPTOM_PATTERN` = 양상 THEN 후보 진단 집합**. 후보의
원소·조건 명칭은 근거 knowledge 문서 원문이며, 산문 진단 id는 후보 집합을 정규 진단으로 잇는 표현이다.

### 2.1 노엽·하위엽 (lower leaf, mobile-element 우세)

근거: [`symptom-cause-table/lower-leaf-mobile.md`](../knowledge/diagnosis-method/symptom-cause-table/lower-leaf-mobile.md) (PDF2 p21~22 `<표 4-1>`).

| 양상 (pattern) | 원인 후보(원문) | 후보 진단 집합(산문 id) |
|---|---|---|
| 시들음(위조) | 뿌리·관부 손상 / 상토 EC 과다 / 유관속 병 / 통기불량 / 증산>흡수 / pH 低 / 밀식 | `DX_ROOT_POOR`·`DX_SALT_INJURY`·시들음 병해(`DX_WILT`) |
| 백화·황화·적변 | Fe·Mn 독성 / N·K·P·Mg 결핍 / 약광 / 에틸렌 / 제초제 | `DX_N_DEF`·`DX_K_DEF`·`DX_P_DEF`·`DX_MG_DEF`·`DX_FE_TOX`·`DX_MN_TOX`·`DX_CHLOROSIS`·`DX_CHEMICAL_INJURY` |
| 적변(붉게 변함) | 저온 / P·Zn 결핍 / 뿌리 부패 / 과습 | `DX_COLD`·`DX_P_DEF`·`DX_ZN_DEF`·`DX_ROOT_POOR`·`DX_POOR_COLOR` |
| 가장자리 괴사 | EC 과다 / Fe·Mg·Mn 독성·결핍 / 건조 | `DX_SALT_INJURY`·`DX_FE_TOX`·`DX_MN_TOX`·`DX_MG_DEF`·`DX_ROOT_POOR` |
| 상편생장·꼬임 | EC 과다 / P·Mg·K·S·Cu 결핍 / K·Ca·S·Zn 결핍 / 암모늄·K 과다 | `DX_LEAF_CURL`·`DX_SALT_INJURY`·`DX_K_DEF`·`DX_MG_DEF`·`DX_N_EXCESS` |
| 반점형 괴사(과대 노엽) | 건조 / 고온 / 농약 고농도 독성 / 과습 / 제초제 | `DX_CHEMICAL_INJURY`·`DX_ROOT_POOR` |

### 2.2 신엽·상위엽 (new leaf, immobile-element 우세)

근거: [`symptom-cause-table/new-leaf-immobile.md`](../knowledge/diagnosis-method/symptom-cause-table/new-leaf-immobile.md) (PDF2 p22 `<표 4-1>`).

| 양상 (pattern) | 원인 후보(원문) | 후보 진단 집합(산문 id) |
|---|---|---|
| 백화·황화 | Fe·B·Ca·Cu 결핍 / pH 高 / 뿌리 손상 / 과습 / 생육 억제 | `DX_FE_DEF`·`DX_B_DEF`·`DX_CA_DEF`·`DX_CU_DEF`·`DX_ROOT_POOR` |
| 반점형 괴사 | Ca·Cu·B 결핍 / 저온 / 암모늄 독성 | `DX_CA_DEF`·`DX_CU_DEF`·`DX_B_DEF`·`DX_COLD`·`DX_N_EXCESS` |
| 상편생장·꼬임 | Ca·Zn·B 결핍 / EC 高 / 강광 | `DX_CA_DEF`·`DX_ZN_DEF`·`DX_B_DEF`·`DX_SALT_INJURY` |
| 기형화(뒤틀림) | Ca·B 결핍 / EC 高 / 무기원소 과잉 / 에틸렌 / 제초제 / 강광 | `DX_CA_DEF`·`DX_B_DEF`·`DX_DEFORM`·`DX_SALT_INJURY`·`DX_CHEMICAL_INJURY` |

### 2.3 지상부 전체 (whole shoot)

근거: [`symptom-cause-table/whole-shoot.md`](../knowledge/diagnosis-method/symptom-cause-table/whole-shoot.md) (PDF2 p22 `<표 4-1>`).

| 양상 (pattern) | 원인 후보(원문) | 후보 진단 집합(산문 id) |
|---|---|---|
| 불규칙 황화·대형 반점 괴사 | Mn·Zn 결핍 / 고온 / 건조 / 농약 독성 / 에틸렌 / 제초제 | `DX_MN_DEF`·`DX_ZN_DEF`·`DX_CHEMICAL_INJURY` |
| 전체 반점형 괴사 | 농약 독성 / 식물병(바이러스·녹병) | `DX_CHEMICAL_INJURY`·`DX_VIRUS` |
| 고리 형태 꼬임 | N·P·K·S·Ca·B 결핍 / EC 高·低 / 뿌리 손상 / 통기불량 / 조절제 과다 | `DX_NUTRIENT_IMBALANCE`·`DX_K_DEF`·`DX_CA_DEF`·`DX_B_DEF`·`DX_SALT_INJURY`·`DX_ROOT_POOR` |

### 2.4 생육·신장·측지 (growth · elongation · branching)

근거: [`symptom-cause-table/growth-elongation.md`](../knowledge/diagnosis-method/symptom-cause-table/growth-elongation.md) (PDF2 p22~23 `<표 4-1>`).

| 양상 (pattern) | 원인 후보(원문) | 후보 진단 집합(산문 id) |
|---|---|---|
| 생장 지연(외관 정상) | 시비부족 결핍 / 뿌리 썩음 / 저온 / 조절제 과다 / 노화묘 | `DX_NUTRIENT_IMBALANCE`·`DX_ROOT_POOR`·`DX_COLD`·`DX_VEG_UNDER` |
| 과신장(절간·엽병) | 시비 과다(특히 암모늄) / 고온 / 약광 / 밀식 / 노화 | `DX_N_EXCESS`·`DX_VEG_OVER` |
| 측지 과다(witches broom) | B·Zn 결핍 / 병원균 / 에틸렌 / 제초제 | `DX_B_DEF`·`DX_ZN_DEF`·`DX_CHEMICAL_INJURY`·`DX_VIRUS` |
| 관부(crown) 피해 | 뿌리 썩음 / EC 과다 / P·Fe·Ca·B·Cu 결핍 / 과습 / 근권 고온 / 건조 / 곰팡이 | `DX_ROOT_POOR`·`DX_CROWN_ROT`·`DX_SALT_INJURY`·`DX_P_DEF`·`DX_FE_DEF`·`DX_CA_DEF`·`DX_B_DEF`·`DX_CU_DEF` |

### 2.5 개화·화기·번식 (flowering · reproduction)

근거: [`symptom-cause-table/flowering-reproduction.md`](../knowledge/diagnosis-method/symptom-cause-table/flowering-reproduction.md) (PDF2 p23 `<표 4-1>`).

| 양상 (pattern) | 원인 후보(원문) | 후보 진단 집합(산문 id) |
|---|---|---|
| 개화 불량·꽃잎 전개 불량 | 개화조건 부적당(광·저온) / 에틸렌 / 조절제 / 건조 / 유년상 / N 과다 / 통기불량 | `DX_UNPOLLINATED_FRUIT`·`DX_N_EXCESS` |
| 화아 갈변·시듦 | 야간 고온 / 에틸렌 / 비료 독성 / 통기불량 / 건조 / Ca 결핍 | `DX_DEFORM`·`DX_CA_DEF` |
| 소화(小花, 수확 관련) | EC 高 / 수확 직전 N(암모늄) 高 / 관수 과부족 / 비료농도 低 | `DX_SALT_INJURY`·`DX_N_EXCESS`·`DX_NUTRIENT_IMBALANCE` |

## 3. 후보 집합의 하류 처리 (downstream)

- 노엽/신엽 부위 후보는 `nutrient-localization.md`가 이동성(mobility)·pH로 절반으로 좁힌다.
- 비영양 원인(농약·에틸렌·제초제·저온·병해)은 `differential-exclusion.md` 게이트가 배제·감별한다.
- 생육단계·계절은 `stage-season-prior.md`가 후보 순위를 가중한다(확정 아님).
- 어떤 계층도 다른 계층의 확정을 덮어쓰지 않는다(non-exclusive, 열린 집합) — `diagnosis-pipeline.md` §오케스트레이션.

## OPEN 항목 (rule)

- **OPEN-SCM-1**: `OBS_SYMPTOM_PART`·`OBS_SYMPTOM_PATTERN`은 관측(증상 사진·현장 관찰) 입력이라 farm raw
  CSV로 자동 판정 불가 — vnv가 정답셋에서 이 관측이 어떤 형태로 제공되는지(이미지 `FT_IMG_COUNT`/서술)
  확인 필요. 미제공 시 후보 생성 없이 feature 분류기 결과만 사용.
