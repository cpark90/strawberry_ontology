---
type: rule
title: "퍼지 진단 결정 (fuzzy diagnosis decision)"
status: draft
relations:
  consumes: [features]
  related_to: [rules/decision-tree, extended-diagnosis-branches, diagnosis-pipeline]
---

# rules/fuzzy-decision (draft)

> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md). feature id는 `../entities/features.md`(SSOT).

`decision-tree.md`는 **크리스프 임계(crisp threshold)** 로 early-exit 확정한다 — 경계에서 급변하고
사각지대(예: OPEN-1 `18~19 ℃` 고습)가 생긴다. 이 규칙은 **퍼지 이론(fuzzy theory)** 으로 feature를
**소속도(membership degree, 0~1)** 로 다루어 진단마다 **등급 위험도(graded risk)** 를 낸다. 경계가
부드럽고(gradual), 여러 진단의 위험을 동시에(non-exclusive) 낸다. 임계 불확실성을 확률적으로 다루자는
`../feedback/to_user/X-0002.md`(APPROVED) 정책과 정합한다. 진단명 확정이 아니라 **위험 스펙트럼**을
산출하며, 크리스프 트리·지식 조건 평가와 병렬로 소비된다.


> **소비 feature(consumed)**: `FT_DAYTEMP`·`FT_NIGHTTEMP`·`FT_RH`·`FT_REC`·`FT_RT`·`FT_PH`·`FT_DH`(§1 소속변수). (frontmatter `consumes: [features]`는 registry 참조 — 개별 feature는 노드 아님이라 여기 명시.)

## 1. 퍼지 변수·소속집합 (linguistic variables & membership sets)

각 feature를 언어값(저온/적온/고온 등)으로 퍼지화한다. 소속함수(membership function)는 삼각(triangular)·
사다리꼴(trapezoidal)이며 **breakpoint는 knowledge 정량 임계로 grounding**(인접 집합은 겹쳐 부드러운 전이).

| feature | 집합(언어값) | 소속함수 breakpoint(℃/%/dS·m/pH) | 근거 |
|---|---|---|---|
| `FT_DAYTEMP` | 저온 / 적온 / 고온 | 저온 `≤10`→`15`, 적온 `20`~`24`~`28`, 고온 `28`→`32↑` | PDF1 p1/p16/p110 |
| `FT_NIGHTTEMP` | 저온 / 적온 / 고온 | 저온 `≤3`→`5`, 적온 `5`~`8`~`10`, 고온 `13`→`17↑`(도장) | PDF1 p8/p16/p48 |
| `FT_RH` | 건조 / 적정 / 다습 | 건조 `≤50`→`60`, 적정 `60`~`70`~`80`, 다습 `80`→`85↑` | PDF1 p1/p21/p22 |
| `FT_REC`(배지 EC) | 결핍 / 적정 / 고EC | 결핍 `≤0.30`→`0.6`, 적정 `0.9`~`1.1`~`1.2`, 고EC `1.2`→`1.5↑` | PDF3 p3/p16 · PDF1 p27/p39 |
| `FT_RT`(지온) | 저온 / 적온 / 고온 | 저온 `≤12`→`13`, 적온 `18`~`19`~`20`, 고온 `28`→`30↑` | PDF1 p17/p51 |
| `FT_PH`(급액 pH) | 산성 / 적정 / 알칼리 | 산성 `≤5.4`→`5.6`, 적정 `5.6`~`6.0`~`6.3`, 알칼리 `6.6`→`7.0↑` | PDF2 p12 · PDF1 p39 |
| `FT_DH`(초장 Δ) | 정체 / 정상 / 급증 | 정체 `≤0`→`2`, 정상 `2`~`3.5`~`5`, 급증 `5`→`5.5↑` | PDF1 p42/p48 |

> `FT_PH`는 급액 pH 대리지표(배지 실측 아님). 소속함수 모양·breakpoint 폭은 knowledge 임계를 앵커로 하되
> 정밀 튜닝은 vnv 몫(OPEN-F1).

## 2. 퍼지 규칙 (fuzzy rules) — IF (소속) THEN 진단 위험

antecedent는 위 소속도로 평가(AND=min, OR=max). 각 규칙은 knowledge 근거로 소급한다.

| 규칙 | IF | THEN 진단 위험 | 근거 |
|---|---|---|---|
| F1 | `DAYTEMP` 고온 ∧ `RH` 다습 | `DX_ANTHRAX` 高 | PDF1 p89 (28℃ 고온다습) |
| F2 | `DAYTEMP` 적온(≈20) ∧ `RH` 다습 ∧ `NIGHTTEMP` 저온 | `DX_GRAY_MOLD`·`DX_SCLEROTINIA` 高 | PDF1 p86/p88 (15~20℃ 저온다습) |
| F3 | `DAYTEMP` 중온(적온↔고온 경계 19~23) ∧ 주간 `RH` 건조 ∧ 야간 `RH` 다습 | `DX_POWDERY` 中~高 | PDF1 p87 · `diurnal-conditions.md`(X-0001) |
| F4 | `REC` 고EC ∧ `DAYTEMP` 고온 | `DX_DEFORM` 高 | PDF1 p36 (고EC+고온) |
| F5 | `REC` 고EC ∧ `DAYTEMP` ¬고온 | `DX_CA_DEF` 高 | R4b 정합 (비고온 고EC) |
| F6 | `RT` 저온 ∨ `DAYTEMP` 저온 | `DX_COLD` 高 | PDF1 p2 (5℃ 생육정지) |
| F7 | `DH` 급증 ∧ `NIGHTTEMP` 고온 | `DX_VEG_OVER` 高 | PDF1 p48 (야간 ≥17℃ 도장) |
| F8 | `PH` 알칼리 | `DX_FE_DEF`(pH>6.6)·`DX_MN_DEF`·`DX_ZN_DEF`·`DX_CU_DEF`·`DX_B_DEF`(pH≥7) 위험 = 알칼리 소속도 | PDF2 p4 · PDF3 p37/p40/p43/p48 |
| F9 | `PH` 산성 | `DX_MO_DEF`(pH≤5.4)·`DX_CA_DEF`·`DX_MG_DEF`·`DX_LEAF_CURL` 위험 | PDF2 p54/p32 · PDF1 p68 |
| F10 | `REC` 결핍 | `DX_NUTRIENT_IMBALANCE`(결핍측) 위험 | PDF3 p3 (EC≤0.30 결핍역) |
| F11 | `DAYTEMP` (저온↔적온 경계 15~19) ∧ `RH` 다습 | `DX_GRAY_MOLD`~`DX_POWDERY` 경계 위험(등급) | **크리스프 OPEN-1 사각지대 해소** — 급변 대신 부분 소속으로 위험 낸다 |
| F12 | `DAYTEMP` (적온↔고온 20~28) ∧ `RH` 다습 ∧ `RT` ¬저온 | `DX_PHYTOPHTHORA` 中~高 | PDF1 p90/p110 (중고온성 28~20℃ 과습) |
| F13 | `DAYTEMP` 저온~적온(≤25) ∧ `RH` 다습 | `DX_CROWN_ROT` 中 | PDF1 p85 (25℃ 이하 다습, 새순 결로) |
| F14 | `DAYTEMP` 고온(28~30, 포자 발육적온) | `DX_DOUBLE_SPOT` 中 | PDF1 p92 |
| F15 | `DAYTEMP` 적온(18~22 육묘) ∧ `RH` 다습 | `DX_SNAKE_EYE` 中 | PDF1 p91 |
| F16 | `REC` 고EC(급액/배지) [원소 관측 병행] | 원소 과잉·독성(`DX_N_EXCESS`·`DX_*_TOX`) 위험 상향(대리지표) | 확정은 시비농도(mM)·조직 관측 — PDF2 과잉 근거 |
| F17 | `DAYTEMP` 고온 ∧ `RH` 건조 | 응애(`DX_MITE`) 발생 risk; `DAYTEMP`≈30 → 담배가루이(`DX_WHITEFLY`) | PDF1 p96/p31·p98 |
| F18 | `RT` 적온(≈25) ∧ `RH` 고(≈89) | 뿌리응애(`DX_ROOT_MITE`) 발생 risk | PDF1 p103 |

> **F16~F18은 발생 risk 상향 대리지표**다 — feature로 확정하지 않고, 원소 과잉(시비농도·조직)·해충(계수·피해흔)은
> 반드시 관측으로 확정한다(`differential-exclusion.md`). 나머지 원소 결핍/과잉·해충은 관측 전용(퍼지 비대상).

> **동시 발화(co-firing)**: 저온다습 영역은 F2(잿빛·균핵)·F11(경계)·F13(아고)이, 고온다습 영역은 F1(탄저)·
> F12(역병)·F14(겹무늬)가 부분 소속으로 함께 걸린다 — 퍼지는 이 겹치는 위험을 **등급으로 병렬** 낸다
> (크리스프 트리의 단일 확정과 달리). 관측(증상 사진)으로 최종 감별은 `differential-exclusion.md`.

## 3. 추론·역퍼지화 (inference & defuzzification)

- **추론(Mamdani)**: 규칙 강도 `w_k = min(antecedent 소속도)`(AND) / `max`(OR). 규칙 결론의 위험 등급
  (高=1.0·中=0.6·低=0.3 앵커)에 `w_k`를 곱해 clip.
- **집계(aggregation)**: 한 진단에 여러 규칙이 걸리면 `위험도(dx) = max_k(w_k · 등급_k)`(0~1).
- **역퍼지화(defuzzification)**: 진단별 `위험도`를 그대로 등급 점수로 쓰거나(간이), 결론 MF를
  centroid로 수치화. 산출물은 **진단별 위험도 순위**(단일 확정 아님).
- **관측 필요 진단**(대부분 해충·조직 함량 진단)은 feature로 소속도 산출 불가 → 퍼지에 넣지 않고
  `extended-diagnosis-branches.md`의 "관측 필요"로 남긴다(무음 손실 방지).

## 4. 크리스프·지식 조건과의 관계

- `decision-tree.md`(크리스프)는 **primary 확정 진단 1개**(early-exit)를 낸다. 이 규칙은 **위험 스펙트럼**
  (여러 진단 등급)을 병렬로 낸다 — 둘은 상하 없이 상호 보완(크리스프=결정, 퍼지=불확실·경계·동반 위험).
- `../rules/diagnosis-pipeline.md`에서 크리스프 분류(L1)·지식 조건(L2) 뒤 **퍼지 위험도 계층**으로 소비된다.
- 보고서 서술: 퍼지 위험도는 "…위험이 높아지는 조건" 같은 **정도(degree) 프레이밍**에 쓰고 병명 확정엔 쓰지 않는다.

## OPEN 항목 (rule)

- **OPEN-F1**: 소속함수 모양(삼각 vs 사다리꼴)·breakpoint 폭·결론 등급 앵커(高/中/低 수치)는 knowledge
  임계를 앵커로 한 초기값이다 — 정밀값은 vnv가 reference를 참고 벤치마크로 대조해 튜닝(reference는 참고자료).
- **OPEN-F2**: 규칙 간 충돌(같은 feature 영역에 여러 진단) 시 집계는 현재 max — 가중·우선순위 필요 여부 vnv 확인.
