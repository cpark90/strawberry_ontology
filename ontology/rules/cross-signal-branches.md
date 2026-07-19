---
type: rule
title: "교차·상태 신호 분기 (cross-signal & state branches)"
status: draft
relations:
  consumes: [features]
  related_to: [rules/decision-tree, extended-diagnosis-branches, diagnosis-pipeline]
---

# rules/cross-signal-branches (draft)

> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md). feature id는 `../entities/features.md`(SSOT). 진단 id는 산문 참조.
> **소비 feature(consumed)**: `FT_RWC`·`FT_CO2`·`FT_DLEAF`·`FT_DCROWN`·`FT_EC_SUPPLY`·`FT_REC`·`FT_PH`·`FT_RT`·
> `FT_NIGHTTEMP`·`FT_RH`·`FT_DIF`·actuator(`FT_FCU_FAN`·`FT_CURTAIN`·`FT_CO2_SUPPLY`…)·`OBS_TISSUE`. (frontmatter
> `consumes: [features]`는 registry 참조.)

`decision-tree.md`(크리스프)·`fuzzy-decision.md`(등급)가 아직 **안 쓰는 상태 신호**와, feature들 사이의
**교차·괴리(mismatch)**·**관측 게이트**를 진단 분기로 추가한다(C-0009 반영, vnv-report-08 구상). 모두
**non-exclusive 동반 평가** — 핵심 벤치마크 트리(R1~R6)의 순서·확정을 **바꾸지 않는다**. 임계는 단일값이
아니라 **gap/soft**로 표기한다(`../feedback/to_user/X-0004.md` APPROVED). 정량 근거 없는 분기는 "관측
필요(requires observation)"로 남긴다.

## 1. 미사용 상태량 분기 (unused state signals, raw CSV — 즉시 검증가능)

| 신호 | 분기(soft) | 진단(동반) | 근거 |
|---|---|---|---|
| `FT_RWC` 高(과습) | 함수율 과습역 (soft·관측; 분리선 없음) | 역병(`DX_PHYTOPHTHORA`)·아고병(`DX_CROWN_ROT`)·근권 장해(`DX_ROOT_POOR`) 위험↑ | PDF1 p90(과습·환기부족)·p85 |
| `FT_RWC` 低(수분부족) | 함수율 부족역 (soft·관측; 분리선 없음) | 백분과·기형과(`DX_DEFORM`)·딱딱한과(`DX_HARD_FRUIT`) 위험↑ | PDF1 p72/p76 |
| `FT_CO2` 低 지속 | 광합성 제한역 (soft·관측; 데이터 급락 없음) | 당도저하(`DX_LOW_SUGAR`)·착색불량(`DX_POOR_COLOR`)·생육 정체 보강 | 저CO2→광합성산물 부족(PDF1 p11/p24 CO2 관리) |
| `FT_DLEAF` ≈0(신엽 정지) | 엽 전개 정지 (분리선 `FT_DLEAF`≈0: 코어 0.00·soft ≤0.25) | 순멎이 장해(`DX_GROWTH_ARREST`, 심지현상)·근권 장해 | PDF1 p66 "신엽 출현 정지" |
| `FT_DCROWN` <0(관부 위축) | 관부경 감소 (분리선 `FT_DCROWN` < −1.0: soft −1.9~−0.5) | 주 피로현상→영양생장 부족(`DX_VEG_UNDER`)·뿌리 활력 저하 | plant-fatigue(PHY_PLANT_FATIGUE)·root-disorder(PDF1 p80) |

> **분리선 provenance(정직표기, X-0004)**: 위 gap/soft 분리선(DCROWN·DLEAF·EC 괴리·난방 mismatch)은
> **example_set 35farm 재현 관측치**이며 problem_set 일반화 벤치마크가 아니다(C-0010). `FT_RWC`·`FT_CO2`는
> 데이터가 분리선을 못 주어 soft·관측 유지(임계 날조 금지). 값 확정 전 vnv 재실행 회귀 유지.

## 2. 교차·괴리 분기 (cross / mismatch — 인과 진단에 강력)

제어노력·공급값과 달성상태의 **불일치**를 신호로 삼는다. 인과(원인) 진단을 뒷받침한다.

- **난방 실패(→`DX_COLD` 인과 확정)**: 난방 actuator(`FT_FCU_*`) 가동 신호에도 `FT_RT`/`FT_NIGHTTEMP`가
  저온이면 난방 역부족 — 라벨 "동해(난방 실패)"의 인과를 데이터로 뒷받침(PDF1 p2/p16 야간 관리온). **관측**: fcu 45~90 고가동 ∧ `FT_RT`≈6.5 저온이 R1 동해에만 성립.
- **환기 역부족(→병해 위험↑)**: 환기·순환 actuator(`FT_FCU_FAN`·`FT_CIRC_FAN`·`FT_CURTAIN`) 가동에도
  `FT_RH`가 다습이면 과습 미해소 → 잿빛(`DX_GRAY_MOLD`)·역병·아고 위험↑ (PDF1 p88 환기·과습).
- **공급 vs 배지 EC 괴리(→염류 집적)**: `FT_EC_SUPPLY`(급액)는 정상인데 `FT_REC`(배지) 고EC → 염류 집적·
  배수불량 → 염류장해(`DX_SALT_INJURY`)·근권 장해(`DX_ROOT_POOR`) (PDF1 p27/p39, features §2.6 공급≠배지). **분리선 ≈ `FT_REC` > `FT_EC_SUPPLY`**(집적=배지가 공급 초과, gap +0.1 경계).
- **급액 pH 이탈(→흡수장해)**: `FT_PH` 이탈 시 pH 게이트로 원소 흡수장해 (`nutrient-localization.md` pH 규칙 소비).
- **길항 비율 이탈(관측)**: `OBS_TISSUE`의 K:Ca:Mg가 균형(≈4:2:1)에서 벗어나면 길항 결핍·영양 과부족
  (`DX_NUTRIENT_IMBALANCE`) — **관측(조직 분석) 필요** (PDF3 p5).

## 3. 관측 게이트 승격 (OBS_* as 1급 분기 입력)

feature 분류기가 못 가르는 지식 진단(병해·해충·생리·원소)은 관측 신호로 분기된다. 아래 OBS_*는 각 계층의
**1급 입력**이다(정의 `../entities/features.md` §2.7):

- `OBS_SYMPTOM_PART`(발현 부위) → **이동성 국소화 최상위 분기**(노엽 mobile / 신엽 immobile) —
  원소 18진단의 주 분기축(`nutrient-localization.md`, PDF3 p6).
- `OBS_SYMPTOM_PATTERN`(양상) → 증상→원인 후보화(`symptom-cause-mapping.md`).
- `OBS_ROOT` → 근권 장해 게이트(`DX_ROOT_POOR`·`DX_PHYTOPHTHORA`·`DX_WILT`).
- `OBS_SPRAY_HISTORY`·`OBS_NONNUTRIENT` → 약해·비영양 배제(`differential-exclusion.md`, `DX_CHEMICAL_INJURY`).
- `OBS_TISSUE` → 원소 결핍/과잉 정량 확정(조직 임계, PDF2). `OBS_PEST` → 해충 확정.

## 4. 시간·공간 구조 분기 (temporal / spatial — 단계 도입)

- **주야 편차**: `FT_DIF`(=`FT_DAYTEMP−FT_NIGHTTEMP`, features §2.1c) — 야간 고온 편차 축소 → 도장
  (`DX_VEG_OVER`, F7), 낮 저습+밤 고습 → 흰가루(`DX_POWDERY`, F3). 이미 등록·부분 사용.
- **후기 급변(slope)**: 기간 후반 `FT_RH`·`FT_REC` 급증 → 잿빛·역병 전이(평균이 못 잡음).
- **zone 간 분산**: `FT_REC`·온도·`FT_RWC`의 Z1~Z4 분산 → **국소성↔전신성 게이트**(분산 큼=국소 환부, 작음=전신).

> **OPEN-CS-1**: §4의 후기 slope·zone 분산은 **시계열/zone 원자료 확보 후 단계 도입** — 현재는 관측·OPEN으로
> 남긴다(무음 손실 방지). 도입 시 임계는 gap/soft(X-0004), 값은 vnv가 reference 벤치마크로 튜닝(fuzzy OPEN-F1).
> **OPEN-CS-2**: §1·§2 분기의 상태량 임계(과습/부족·mismatch 판정선)는 knowledge 정성 근거가 다수라 초기엔
> soft·"관측 병행". **DCROWN·DLEAF·EC 괴리·난방 mismatch 4개는 C-0010에서 example_set 분리선으로 정량화**(gap/soft), `FT_RWC`·`FT_CO2`는 soft 유지. vnv가 `vnv_verify.py`로 35/35 무영향 + 동반 발화 정확도를 대조.
