---
type: rule
title: "진단 decision tree (diagnosis decision tree)"
status: draft
relations:
  triggers: [DX_COLD, DX_VEG_OVER, DX_VEG_UNDER, DX_ROOT_POOR, DX_CA_DEF, DX_DEFORM, DX_ANTHRAX, DX_POWDERY, DX_GRAY_MOLD, DX_NORMAL]
  consumes: [features]
---

# rules/decision-tree (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)
> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> feature 참조는 entity id로 — 정의는 `../entities/features.md`(SSOT).


> **소비 feature(consumed)**: `FT_RT`·`FT_DAYTEMP`·`FT_NIGHTTEMP`·`FT_DH`·`FT_LASTH`·`FT_REC`·`FT_REC_MAX`·`FT_RH`·`FT_RWC`·`FT_PH`(§1B). (frontmatter `consumes: [features]`는 registry 참조 — 개별 feature는 노드 아님이라 여기 명시.)

## 1. 진단 decision tree (feature → diagnosis)

**순서 민감**: 위에서 아래로 **첫 매칭에서 확정**(early-exit). 현재 트리는 ANALYSIS §4 역설계에서
출발했고 재배 지식으로 개선·확장될 수 있다 — 이 구현에서 순서를 바꾸면 분류 결과가 달라진다
(예: `FT_REC > 0.9 dS/m`가 R3와 R4에 모두 등장, R3가 선평가).

feature는 farm 단위(zone 평균), 배지 EC(substrate EC)는 zone 평균(`FT_REC`)과 zone 최대(`FT_REC_MAX`)
둘 다 사용.

| 순위 | 조건 | 진단 | 근거 신호 |
|---|---|---|---|
| R1 | `FT_RT < 9 ℃` **또는** `FT_DAYTEMP < 13 ℃` | `DX_COLD` | 근권·기온 저온 |
| R2 | `FT_DH > 5.5 cm` **그리고** `FT_LASTH > 33 cm` | `DX_VEG_OVER` | 초장 급증·초장 큼 |
| R3 | `FT_DH < 0 cm` **그리고** `FT_LASTH < 14 cm` (생육 정체) | ↓ 분기 | |
| R3a | └ `FT_REC > 0.9 dS/m` | `DX_ROOT_POOR` | EC 상승 동반 |
| R3b | └ else | `DX_VEG_UNDER` | EC 정상·저온/저CO2 |
| R4 | `FT_REC > 0.9 dS/m` **또는** `FT_REC_MAX > 1.8 dS/m` (고EC 장해) | ↓ 분기 | |
| R4a | └ `FT_DAYTEMP > 20 ℃` | `DX_DEFORM` | 고온·저함수율 |
| R4b | └ else | `DX_CA_DEF` | (비고온 고EC) |
| R5 | 고습·기온 병해 (아래 순서로 평가) | ↓ 분기 | |
| R5a | └ `FT_RH > 85 %` **&** `FT_DAYTEMP > 23.5 ℃` | `DX_ANTHRAX` | 고온다습 |
| R5b | └ `FT_RH > 79 %` **&** `FT_DAYTEMP > 19 ℃` | `DX_POWDERY` | 중온다습 |
| R5c | └ `FT_RH > 76 %` **&** `FT_DAYTEMP < 18 ℃` | `DX_GRAY_MOLD` | 저온다습 |
| R6 | else | `DX_NORMAL` | 정상 운영 |

**주의**:
- R3와 R4의 `FT_REC > 0.9 dS/m`는 동일 임계지만 진입 조건(생육 정체 여부)이 달라 결과가 갈린다.
  R3(생육 정체)에서 고EC(high EC)면 `DX_ROOT_POOR`, R4(정체 아님)에서 고EC면 `DX_CA_DEF`/`DX_DEFORM`.
- R5a→R5b→R5c는 순서대로 평가하며 첫 매칭 확정. 임계 구간이 겹치지 않도록 주간 온도(daytime
  temperature, `FT_DAYTEMP`) 대역이 분리돼 있으나(>23.5 / >19 / <18 ℃), `18 ≤ FT_DAYTEMP ≤ 19 ℃`
  & 고습 구간은 어느 병해에도 안 걸려 R6로 떨어질 수 있음 → **OPEN-1**(정답셋에 해당 케이스 존재
  여부 vnv 확인).

## 1B. 지식 기반 확장 분기 (knowledge feature branches)

R1~R6(정답셋 역설계)이 크리스프하게 확정하는 10종 외에, **knowledge에 정량 임계가 있는 진단**을
farm feature로 추가 매핑한다. 이 분기는 **early-exit 아님**(R1~R6의 순서·확정을 바꾸지 않는다) —
분류 후 병렬로 feature-derivable 진단의 위험을 함께 낸다. 정량 임계는 모두 knowledge PDF 인용으로 소급하며,
관측이 필요한 정성 조건은 `extended-diagnosis-branches.md`로 넘긴다. **soft 경계는 `fuzzy-decision.md`가
등급 위험도로 보완**한다(크리스프 임계의 사각지대 OPEN-1 등).

### 1B-1. 병해 온도·습도·지온 분기 (PDF1 p110 병해온도표 · p21 온·습도→병해)

| 조건(feature) | 진단 | 근거 |
|---|---|---|
| `FT_DAYTEMP` 28~32 ℃ **&** `FT_RH` 다습(>85) | 탄저병(`DX_ANTHRAX`) | PDF1 p89/p110 |
| `FT_DAYTEMP` ≈20 ℃(20~28) **&** `FT_RH` 다습 **&** 과습(`FT_RWC` 高) | 역병(`DX_PHYTOPHTHORA`) | PDF1 p90/p110 |
| `FT_DAYTEMP` ≈20 ℃ **&** `FT_RH` 다습(저온다습) | 균핵병(`DX_SCLEROTINIA`)·잿빛곰팡이(`DX_GRAY_MOLD`) | PDF1 p88/p86/p110 |
| `FT_DAYTEMP` >28 ℃ **&** `FT_RH` 다습 **&** `FT_RT` >16 ℃ | 시들음병(`DX_WILT`) | PDF1 p84/p51 |
| `FT_DAYTEMP` <25 ℃ **&** `FT_RH` 다습(새순 결로) | 아고병(`DX_CROWN_ROT`) | PDF1 p85 |
| `FT_DAYTEMP` 28~30 ℃(포자 발육적온) | 겹무늬병(`DX_DOUBLE_SPOT`) | PDF1 p92 |
| `FT_DAYTEMP` 15~25 ℃ **&** `FT_RH` 저(<60)·주야편차 大 | 흰가루병(`DX_POWDERY`, diurnal) | PDF1 p87 · `diurnal-conditions.md` |

### 1B-2. 영양 pH·EC 분기 (배지 pH 대리지표 `FT_PH` · 배지 EC `FT_REC`; design §3F/§3E)

| 조건(feature) | 진단 | 근거 |
|---|---|---|
| `FT_PH` > 6.6 | 철 결핍(`DX_FE_DEF`) | PDF1 p62 · PDF2 p4 |
| `FT_PH` ≥ 7.0 | 망간·아연·구리·붕소 결핍(`DX_MN_DEF`·`DX_ZN_DEF`·`DX_CU_DEF`·`DX_B_DEF`) | PDF3 p37/p40/p43/p48 |
| `FT_PH` < 5.5 | 칼슘·마그네슘 결핍(`DX_CA_DEF`·`DX_MG_DEF`)·축엽(`DX_LEAF_CURL`) | PDF2 p32 · PDF1 p68 |
| `FT_PH` ≤ 5.4 | 몰리브덴 결핍(`DX_MO_DEF`, 산성서 결핍—반대 거동) | PDF2 p54 |
| `FT_REC` ≤ 0.30 dS/m | 결핍역(`DX_NUTRIENT_IMBALANCE` 결핍측) | PDF3 p3 |
| `FT_REC` >1.5(일반토)·>1.0(사질토) 또는 `FT_REC_MAX` 高 | 염류장해(`DX_SALT_INJURY`) | PDF1 p27/p39 |

> `FT_PH`는 급액(공급) pH 대리지표다(배지 실측 pH 아님, `entities/features.md` §2.6). 조직 함량 임계는
> raw로 판정 불가라 `OBS_TISSUE` "관측 필요". 정량 근거 없는 원소(N·P·K·S 결핍의 pH 특이임계 등)는 이 분기에
> 넣지 않고 증상 부위·이동성(`nutrient-localization.md`)으로 평가한다.

## 2. 지식 조건 기반 평가와의 관계 (integration)

R1~R6은 이 **feature 기반 결정론 분류기가 다루는 진단**을 매핑하는 경로다. 이 트리는 ANALYSIS 역설계
+ 재배 지식에서 파생된 규칙 계층이며 — reference answer는 참고자료일 뿐 필수 보존 대상이 아니고 지식
근거로 개선될 수 있다. 병해·해충·생리장해 등 지식 조건으로 평가되는 진단은 이 분류기와 상하 관계 없이,
분류 후 `extended-diagnosis-branches.md`가 지식 조건 기반으로 non-exclusive 평가한다(균일한 진단).

### OPEN 항목 (rule)
- **OPEN-1**: R5의 `FT_DAYTEMP` 경계 사각지대(18~19 ℃ 고습) 케이스가 정답셋에 있는지, 있다면 어디로
  분류되는지 vnv 확인 필요. 현재 트리는 R6(정상)로 보냄.
