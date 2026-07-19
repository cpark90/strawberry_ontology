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

### 2.1b 외기·기상 (outside · weather, `E_environment/*.csv`)

온실 밖 기상 관측. 병해 전염(비·바람 — PDF1 p110 "전염 비,바람")·강우 유입·일사에 의한 생육/온도 관리에
쓰인다. raw CSV 컬럼 그대로.

| id | 컬럼 | 정의 | 계산 |
|---|---|---|---|
| `FT_OUTTEMP` | `outside_temp_c` | 외기온(℃) | 전체 평균 |
| `FT_OUTRH` | `outside_humidity_pct` | 외기 상대습도(%) | 전체 평균 |
| `FT_SOLAR` | `outside_solar_radiation` | 일사량(solar radiation) | 전체 평균/시간대 평균 |
| `FT_WIND` | `wind_speed_m_s` | 풍속(m/s) | 전체 평균 |
| `FT_WINDDIR` | `wind_direction_deg` | 풍향(°) | 최빈/평균 |
| `FT_RAIN` | `rain_detected` | 강우 감지(0/1) | 발생 비율/횟수 |

### 2.1c 가공 환경값 (derived environment values, 관측 요소)

온실 환경데이터로부터 **주로 사용하는 파생 지표**. grounding 여부를 명시한다(근거 없는 관행 지표는 표기).

| id | 정의 | 계산 | 근거 |
|---|---|---|---|
| `FT_DIF` | 주야 온도차(day-night temperature difference) | `FT_DAYTEMP − FT_NIGHTTEMP` | **grounded**: PDF1 p15 "주야 온도편차 8~10℃", 흰가루 온도편차(PDF1 p87) |
| `FT_GDD` | 적산온도(accumulated/growing degree, ℃) | 기간 일평균온도 합(개화 기준) | **grounded**: PDF1 p37 "개화→성숙 600-1000℃ 적산온도" |
| `FT_TAMP` | 일 온도진폭(diurnal amplitude, ℃) | 일 최고−최저 온도 | **grounded(간접)**: 주야편차(PDF1 p15)와 동류 — `FT_DIF`와 중복 시 하나만 사용 |
| `FT_DLI` | 일적산 광량(daily light integral 유사) | `FT_SOLAR` 일 적산 | 부분 grounded: 일사량·수광량 정성(PDF1 p11/p12); **DLI 정량 임계는 PDF 근거 없음(표준 관행)** |
| `FT_VPD` | 수증기압차(vapor pressure deficit, kPa) | 온도·`FT_RH`에서 산출 | **PDF 근거 없음 — 표준 원예 지표(관행)**. 증산·병해 위험 해석용, 진단 확정엔 grounded feature 우선 |

> 가공값 중 `FT_DIF`·`FT_GDD`는 PDF 근거가 있어 진단 규칙에 직접 쓸 수 있고, `FT_VPD`·`FT_DLI`(정량)는
> **표준 관행 지표(근거 없음)** 라 참고·해석 보조로만 쓰고 병명 확정엔 grounded feature를 우선한다(무음 손실 방지).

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

### 2.6 급액·양액 센서 (fertigation sensors)

`A_actuator/*.csv`에 제어 로그와 함께 기록되는 **급액(공급) 양액 센서** 값. 배지(근권) 값(`FT_REC`
= 배지 EC)과 **구분**된다 — 이건 공급단 값이라 배지 실측과 다를 수 있다. 원소 결핍/과잉 진단의
pH 의존 규칙(§`../rules/nutrient-localization.md`)이 참조할 수 있다.

| id | 컬럼 | 정의 | 계산 |
|---|---|---|---|
| `FT_PH` | `ph_sensor` | 급액 pH (nutrient solution pH) | zone 평균 (배지 pH 아님 — 공급단) |
| `FT_EC_SUPPLY` | `ec_sensor` | 급액 EC(dS/m) (supply EC) | zone 평균 (`FT_REC` 배지 EC와 별개) |

### 2.7 지식 기반 관측 항목 (knowledge-grounded observation items, 관측 필요)

관측 항목의 **열린 집합(open set)** 확장분 — raw CSV엔 없고 **관측(잎 분석·증상 관찰)** 이 필요하나,
개선된 진단로직(증상→원인·이동성 국소화·감별)이 입력으로 소비하는 항목이다. 정의는 knowledge로 소급하며,
자동 판정 불가 항목은 진단에서 **"관측 필요(requires observation)"** 로 표기한다(무음 손실 방지).

| id | 정의 | 근거 지식 |
|---|---|---|
| `OBS_TISSUE` | 조직 함량(잎 분석: N/P/K/Ca/Mg% · Fe/B/Cu ppm) — 원소 결핍/과잉 임계 대조 | `../knowledge/nutrients/**` (PDF2 p2/p3, 조직 임계) |
| `OBS_SYMPTOM_PART` | 증상 발현 **부위**(노엽/하위엽·신엽/상위엽·생장점·뿌리·과실) — 이동성 국소화 | `../knowledge/diagnosis-method/inspection-protocol/**` (PDF3 p6), `symptom-cause-table/**` (PDF2 표4-1) |
| `OBS_SYMPTOM_PATTERN` | 증상 **양상**(황화·엽맥간황화·괴사·적변·기형·시들음·반점) — 증상→원인 후보화 | `../knowledge/diagnosis-method/symptom-cause-table/**` (PDF2 p21~23) |
| `OBS_ROOT` | 뿌리 증상(갈변·썩음·세근 부재·활력저하) — 근권 장해 게이트 | `../knowledge/diagnosis-method/root-symptom-checklist/**` (PDF1 p107) |
| `OBS_SPRAY_HISTORY` | 최근 약제·조절제·제초제 살포 이력(표류 포함) — 약해 배제 문진 | `../knowledge/diagnosis-method/differential-checklist/**` (PDF3 p7) |
| `OBS_NONNUTRIENT` | 비영양 원인 배제 문진(급격 기상변화·대기오염 O3/SO2·난방 고장·에틸렌 장비·비일상 처리) | `../knowledge/diagnosis-method/differential-checklist/**` (PDF3 p7) |
| `OBS_CROWN_CUT` | 크라운 절단 관찰(중심주 적갈변→근부병 / 엽병 갈색병반·도관 갈변→위황병) — 결정적 감별 | `../knowledge/diagnosis-method/nutrient-vs-disease/nitrogen-excess-vs-vascular-disease.md` (PDF2 p60) |
| `OBS_MICROBE_TEST` | 세균 vs 곰팡이 간이검정(절단 크라운 수침 유백색 세균실→청고병 / 비닐봉지 균사→위황병) | `../knowledge/diagnosis-method/nutrient-vs-disease/bacterial-vs-fungal-test.md` (PDF2 p60) |
| `OBS_EXTENT_TREND` | 발생 범위(영향 포기 수)·경향(품종·상토 집중·발현 시점)·진행 형태(부위·방향·속도) | `../knowledge/diagnosis-method/inspection-protocol/extent-trend-progression.md` (PDF3 p6) |
| `OBS_STAGE` | 생육단계(활착/초기/중기/후기) — 단계별 우세 진단 prior | `../knowledge/diagnosis-method/stage-disorder-matrix/growth-stage-ranking.md` (PDF1 p54) |
| `OBS_SEASON` | 재배시기·계절 — 시기별 생리장해·병해충 prior | `../knowledge/diagnosis-method/stage-disorder-matrix/seasonal-disorder.md` (PDF2 p58) |
| `OBS_CULTIVAR` | 품종(설향 등)·병해/양분 감수성 | `../knowledge/cultivars/seolhyang.md` (CV_SEOLHYANG, PDF1 p111) |
| `OBS_PEST` | 해충 관찰(성충·약충·피해흔·밀도/계수) — 해충 진단 확정 | `../knowledge/pests/**` (PDF1 p94~106) |
| `OBS_IMAGE` | 증상 이미지 관찰(부위·색·병징) — 이미지 기반 진단 근거 | 각 knowledge 문서 `## 원본 이미지 · 연결 근거` · `assets/pdf_images/` |

**소비 계층(consumed by)**: `OBS_STAGE`·`OBS_SEASON`→`../rules/stage-season-prior.md`; `OBS_CROWN_CUT`·
`OBS_MICROBE_TEST`·`OBS_NONNUTRIENT`→`../rules/differential-exclusion.md`; `OBS_EXTENT_TREND`→관찰
프로토콜(`../knowledge/diagnosis-method/inspection-protocol/**`); `OBS_PEST`→해충 진단
(`../rules/extended-diagnosis-branches.md`); `OBS_IMAGE`→이미지 진단 근거; `OBS_CULTIVAR`→품종 감수성 grounding.

> 이동성(mobility) 국소화: `OBS_SYMPTOM_PART`가 노엽이면 mobile(N·P·K·Mg), 신엽이면 immobile
> (Ca·B·Fe·Mn) 결핍 후보로 좁힌다 (PDF3 p6). 상세 규칙은 `../rules/nutrient-localization.md`.
