---
type: registry
title: "feature 등록부 (feature registry)"
status: draft
---

# entities/features (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)
> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> 이 파일은 symbol↔id↔원컬럼 매핑의 **SSOT**다. "legacy ANALYSIS 기호(정규화 대상)" 열은
> 정규화 이전 기호를 매핑 보존용으로만 남기고, 규칙·산문은 entity id를 쓴다.

## 2. feature — 진단 규칙 입력 (farm 단위)

아래 `FT_*`는 **현재 farm-CSV 관측 항목(observation items)** 이며, 그 결정론적 계산은
`../../online2/ANALYSIS.md` §2를 현재의 계산 출처(one derivation source)로 삼는다 — ontology는
수치를 재발명하지 않고 이 계산을 소비한다.
관측 항목은 **열린 집합(open set)** 이다: ANALYSIS farm-CSV 집합을 넘어 지식에 근거한 관측 항목
(증상 관찰·이미지 유래 feature 등)을 추가할 수 있다. ANALYSIS §2는 현재 값의 참고 출처일 뿐 관측
항목 집합을 고정하는 제약이 아니다. 아래는 규칙에서 참조하는 feature의 정의·기호.

### 2.1 환경 (environment)

| id | legacy ANALYSIS 기호(정규화 대상) | 정의 | 계산 |
|---|---|---|---|
| `FT_DAYTEMP` | `daytemp` | 주간 온도(℃) | `inside_temp_c` 평균, `6 <= hour < 18` |
| `FT_NIGHTTEMP` | `nighttemp` | 야간 온도(℃) | `inside_temp_c` 평균, `18 <= hour or hour < 6` |
| `FT_RH` | `rh` | 상대습도(%) | `inside_humidity_pct` 전체 평균 |
| `FT_CO2` | `co2` | CO2(ppm) | `co2_ppm` 전체 평균 |
| `FT_DAY_RH`※ | `day_rh` | 주간 RH(%) | `inside_humidity_pct` 평균, `6 <= hour < 18` (day/night temp와 동일 분해) |
| `FT_NIGHT_RH`※ | `night_rh` | 야간 RH(%) | `inside_humidity_pct` 평균, `18 <= hour or hour < 6` |

※ **주야 분해 파생 feature**(diurnal, X-0001 반영). 병해처럼 **낮/밤 조건이 반대**인 경우
(예: 흰가루병 = 낮 저습 + 밤 고습)를 모순 없이 표현하기 위해 도입. day/night temp와 동일 방식으로
raw에서 시각 분해 계산 가능하나, **현재 결정론 분류기(rules)는 전기간 평균 상대습도(relative
humidity, `FT_RH`)만 사용**한다 —
이 두 feature는 `../rules/diurnal-conditions.md`의 **설명·근거 정합 계층**에서 쓰인다.

### 2.2 근권 (root zone)

| id | legacy ANALYSIS 기호(정규화 대상) | 정의 | 계산 |
|---|---|---|---|
| `FT_RT` | `rt` | 배지온(℃) | `substrate_temp_c` 전체 평균 |
| `FT_RWC` | `rwc` | 배지 함수율(%) | `substrate_water_content_pct` 전체 평균 |
| `FT_REC` | `rec` | 배지 EC(dS/m), zone 평균 | `substrate_ec_ds_m` zone 평균 |
| `FT_REC_MAX` | `rec_max` | 배지 EC(dS/m), zone 최대 | `substrate_ec_ds_m` zone 최대 |

### 2.3 actuator (제어 로그, on-ratio%)

on/off 원값은 0 또는 201 → `on-ratio% = mean / 201 * 100`.

| id | 컬럼 | 표기 |
|---|---|---|
| `FT_FCU_FAN` | `fcu_fan` | FCU(%) |
| `FT_FCU_PUMP` | `fcu_pump` | (FCU 계열) |
| `FT_CIRC_FAN` | `circulation_fan` | 순환팬(%) |
| `FT_CO2_SUPPLY` | `co2_supply` | CO2공급(%) |
| `FT_NUTRIENT` | `nutrient_solution_system` | 양액 |
| `FT_SHADE` | `shade_screen` | 차광(%), `mean`(이미 % 단위) |
| `FT_CURTAIN` | `thermal_curtain` | 보온 커튼(%), `mean`(이미 % 단위) |

### 2.4 생육 Δ (growth delta, zone별)

Δ = 기간 마지막 관측 − 첫 관측.

| id | legacy ANALYSIS 기호(정규화 대상) | 정의 | 계산 |
|---|---|---|---|
| `FT_DH` | `dH` | 초장 Δ(cm) | `plant_height_cm` (마지막−첫), 규칙은 farm 평균 사용 |
| `FT_LASTH` | `lastH` | 기간말 초장(cm) | `plant_height_cm` 마지막 관측 |
| `FT_DLEAF` | — | 엽수 Δ | `leaf_count` (마지막−첫) |
| `FT_DCROWN` | — | 관부경 Δ(mm) | `crown_diameter_mm` (마지막−첫) |

### 2.5 이미지

| id | 정의 | 계산 |
|---|---|---|
| `FT_IMG_COUNT` | 이미지 장수 | `I_images/F{id}/*.jpg` 개수 |
