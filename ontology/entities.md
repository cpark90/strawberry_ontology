# entities.md — entity 계층 (draft)

> 상태: **draft** — vnv 정답셋 검증 전. 확정 아님.
> 출처: `../online2/ANALYSIS.md` §2(계산식)·§3(진단 10종)·§5(zone/라벨).
> 이 파일은 ontology의 **명사(entity)** 를 정의한다. 규칙(동사)은 `rules.md`, 근거는 `grounding.md`.

각 entity에는 기계 소비용 안정 id를 부여한다. id는 재사용·의미 변경 금지(추가만).

---

## 1. 진단 (diagnosis) — 10종

이상 9종 + 정상 1종. `name`은 정답 보고서에 나타나는 **정확한 표기**(따옴표 규칙 포함)를 따른다.

| id | name (보고서 표기) | 유형 | scope | 비고 |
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

**표기 규칙**:
- 이상 9종: `종합 진단은 '<name>'입니다.` (작은따옴표).
- 정상: `종합 판단은 정상 운영입니다.` (따옴표 없음, 문구도 "진단"→"판단").
- scope는 `rules.md`의 PZ(우선 점검 구역) 판정에 소비된다 (전신성→`Z1~Z4`, 국소성→환부 구역).

---

## 2. feature — 진단 규칙 입력 (farm 단위)

raw CSV → feature 결정론적 계산은 `../online2/ANALYSIS.md` §2가 SOP다(역설계 완전 일치).
ontology는 이 값을 **재계산하지 않고 소비**한다. 아래는 규칙에서 참조하는 feature의 정의·기호.

### 2.1 환경 (environment)

| id | 기호(규칙) | 정의 | 계산 |
|---|---|---|---|
| `FT_DAYTEMP` | `daytemp` | 주간 온도(℃) | `inside_temp_c` 평균, `6 <= hour < 18` |
| `FT_NIGHTTEMP` | `nighttemp` | 야간 온도(℃) | `inside_temp_c` 평균, `18 <= hour or hour < 6` |
| `FT_RH` | `rh` | 상대습도(%) | `inside_humidity_pct` 전체 평균 |
| `FT_CO2` | `co2` | CO2(ppm) | `co2_ppm` 전체 평균 |

### 2.2 근권 (root zone)

| id | 기호(규칙) | 정의 | 계산 |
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

| id | 기호(규칙) | 정의 | 계산 |
|---|---|---|---|
| `FT_DH` | `dH` | 초장 Δ(cm) | `plant_height_cm` (마지막−첫), 규칙은 farm 평균 사용 |
| `FT_LASTH` | `lastH` | 기간말 초장(cm) | `plant_height_cm` 마지막 관측 |
| `FT_DLEAF` | — | 엽수 Δ | `leaf_count` (마지막−첫) |
| `FT_DCROWN` | — | 관부경 Δ(mm) | `crown_diameter_mm` (마지막−첫) |

### 2.5 이미지

| id | 정의 | 계산 |
|---|---|---|
| `FT_IMG_COUNT` | 이미지 장수 | `I_images/F{id}/*.jpg` 개수 |

> ANALYSIS §6·73行: 정답은 이미지 **내용을 해석하지 않고** 개수·boilerplate만 사용(검증 필요).

---

## 3. zone — 구역

| id | 값 |
|---|---|
| `ZONE_Z1`..`ZONE_Z4` | `Z1`,`Z2`,`Z3`,`Z4` (farm당 4구역, zone별 14일×24h=336행) |

zone은 세 축에서 인용된다: env / root / ctrl. 인용은 worst top-2 랭킹(`rules.md`).

---

## 4. 라벨 (label, threshold flag)

축별 boilerplate flag. 대부분 farm에 `CO2 부족`·`고습` 공통 → 변별력 약함(진단명이 핵심 변별자).
임계값은 **미확정**(ANALYSIS §6 남은 분석) → `rules.md`에서 미결로 관리.

| id | 축 | name (보고서 표기) | 관련 feature |
|---|---|---|---|
| `LB_ENV_CO2_LOW` | env | CO2 부족 | `co2` |
| `LB_ENV_HUMID` | env | 고습 | `rh` |
| `LB_ENV_NIGHT_COLD` | env | 야간 저온 | `nighttemp` |
| `LB_ROOT_WC_LOW` | root | 배지 함수율 낮음 | `rwc` |
| `LB_ROOT_EC_LOW` | root | 배지 EC 낮음 | `rec` |
| `LB_ROOT_COLD` | root | 근권 저온 | `rt` |
| `LB_CTRL_CO2_LOW` | ctrl | CO2 공급 낮음 | `co2_supply` |
| `LB_CTRL_FCU_LONG` | ctrl | FCU 장시간 가동 | `fcu_fan` |
| `LB_CTRL_CIRC_LOW` | ctrl | 순환팬 낮음 | `circulation_fan` |

---

## 5. 보고서 섹션 (report section)

| id | name | 내용 |
|---|---|---|
| `SEC_DIAG` | [상태 진단] | 진단명 + PZ + 축별 인용 구역·수치 + 생육 Δ + 이미지 |
| `SEC_CAUSE` | [원인 분석] | 진단 배경 인과 서술(grounding 소급) |
| `SEC_ACTION` | [관리 제안] | 점검·조치·추적 제안(grounding 소급) |

verbosity 등급(score50/70/90) 규칙은 `templates.md`.
