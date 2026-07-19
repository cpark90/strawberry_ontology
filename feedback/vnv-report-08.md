# vnv 리포트 08 — 진단 분기조건(branching condition) 후보 요소 구상

- 작성: vnv (관측·제안. ontology 미수정 — 채택·authoring은 orchestrator, 설계 갈림길은 user)
- 요청: "진단을 위한 분기조건으로 사용될 수 있는 요소들 구상".
- **파일명 주의**: `vnv-report-06`(open-set 재정리 검증)·`07`(원소 18+로직 5 확장 회귀, 동시 작성)은 선점됨 →
  본 구상은 **08로 신규**(덮어쓰기 무음 손실 회피).
- 방법: **가용 신호(entities/features + raw CSV) × diagnostics knowledge 조건**의 교집합으로 후보 도출.
  **이미 쓰는 것과 중복을 피하고**, (A) 가용하나 미사용 신호, (B) 아직 없는 복합·파생 신호에 초점.
- 현행 분기 기계(중복 회피 기준선): `rules/decision-tree.md`(crisp 8) · `fuzzy-decision.md`(7 퍼지 변수·
  F1~F17) · `nutrient-localization.md`(이동성) · `differential-exclusion.md` · `symptom-cause-mapping.md` ·
  `stage-season-prior.md` · (report-07) 원소 결핍11/과잉7 진단쌍 + `diagnosis-pipeline.md`.

---

## 0. 분기 요소를 보는 4개 축

진단 분기는 단일 임계뿐 아니라 **신호의 종류·시간구조·공간구조·교차관계**로 확장된다:
1. **상태량(state)** — 시점/기간 평균 (현재 대부분). 예: 배지 EC.
2. **시간구조(temporal)** — 추세·주야편차·후기 급변 (거의 미사용).
3. **공간구조(spatial)** — zone 간 분산·국소성 (PZ만 부분 사용).
4. **교차·괴리(cross/mismatch)** — 공급 vs 실측, 제어노력 vs 달성상태 (미사용).

---

## 1. [A] 가용하나 분기에 안 쓰는 상태량 신호 (raw CSV/feature 존재 → 즉시 검증가능 후보)

| 신호(feature) | 소스 | 현 용도 | 분기 후보 — 무엇을 가르나 | 근거 knowledge |
|---|---|---|---|---|
| `FT_RWC`(배지 함수율) | R_rootzone | 라벨만 | **과습**(→ `DX_PHYTOPHTHORA`·`DX_CROWN_ROT`·`DX_ROOT_POOR`) vs **수분부족**(→ `DX_DEFORM` 백분과·`DX_HARD_FRUIT`) | 과습(PDF1 p85/p90)·수분부족(p72) |
| `FT_CO2`(CO2 ppm) | E_env | 라벨만 | **광합성 제한**(저CO2 지속 → `DX_LOW_SUGAR`·`DX_POOR_COLOR`·생육정체 보강) | 저CO2→광합성산물 부족 |
| `FT_DLEAF`(엽수 Δ) | G_growth | 미사용 | **신엽 정지**(Δ≈0 → `DX_GROWTH_ARREST` 심지현상·`DX_ROOT_POOR`) | growth-arrest "신엽 출현 정지"(p66) |
| `FT_DCROWN`(관부경 Δ) | G_growth | 미사용 | **관부 위축**(Δ<0 → `DX_PLANT_FATIGUE`·뿌리활력 저하) vs 정상 비대 | plant-fatigue/root-disorder |
| `FT_EC_SUPPLY`(급액 EC) | A_actuator | 미사용 | `FT_REC`(배지 EC)와의 **괴리**(§4) | 공급단≠배지(features §2.6) |

## 2. [A] 제어(actuator) 신호 — 라벨만, 인과 분기로 미승격

actuator 7종(`FT_FCU_FAN`·`FT_FCU_PUMP`·`FT_CIRC_FAN`·`FT_CO2_SUPPLY`·`FT_NUTRIENT`·`FT_SHADE`·`FT_CURTAIN`)은
현재 라벨(FCU 장시간 등)로만 쓰인다. **제어노력 신호 자체**를 §4 mismatch의 입력으로 승격 권고. raw CSV라 검증가능.

## 3. [B] 관측 기반 분기 신호 (OBS_*) — 지식 진단의 핵심 게이트

feature 분류기가 못 가르는 지식 진단(병해·해충·생리·원소) 다수는 **관측 신호로만 분기**된다.
레지스트리(features §2.7)에 이미 예비 — 분기 규칙 1급 입력으로 승격 권고:
- `OBS_SYMPTOM_PART`(부위) → **이동성 국소화**: 노엽=mobile(N·P·K·Mg), 신엽=immobile(Ca·B·Fe·Mn).
  결핍 진단군 최상위 분기(`nutrient-localization.md` 소비). PDF3 p6. — report-07 원소 18진단의 **주 분기축**.
- `OBS_SYMPTOM_PATTERN`(황화·엽맥간황화·괴사·적변·기형·시들음·반점) → 증상→원인 후보화(`symptom-cause-mapping`).
- `OBS_ROOT`(갈변·썩음·세근부재) → **근권 장해 게이트**: `DX_ROOT_POOR`·`DX_PHYTOPHTHORA`·`DX_WILT` 보강.
- `OBS_SPRAY_HISTORY`(약제 이력) → **약해 배제 문진**: `DX_CHEMICAL_INJURY` 게이트/타 진단 배제.
- `OBS_TISSUE`(조직 함량 N/P/K/Ca/Mg%·Fe/B/Cu ppm) → 결핍/과잉 **정량 임계 대조**(원소 진단 확정). PDF2 조직 임계.

## 4. [B] 시간·공간·교차 파생 신호 (아직 없는 신규 구상 — 변별력 큼)

### 4-a. 시간구조(temporal)
- **주야 편차**(`FT_DAYTEMP−FT_NIGHTTEMP`, `FT_DAY_RH−FT_NIGHT_RH`): 야간 고온 → `DX_VEG_OVER` 도장
  (F7 부분사용) / 낮저습+밤고습 → `DX_POWDERY`(F3). **편차 변수화**로 F3·F7 명시.
- **후기 급변**(기간 후반 RH·EC slope): 잿빛·역병은 후기 과습 급증에 발화 → 평균이 못 잡음(리포트01 전이 outlier 30%).
- **생육 slope/정체 시점**: 끝−첫 Δ뿐 아니라 **중간 정체**(심지현상, p66) → `DX_GROWTH_ARREST` 변별.

### 4-b. 공간구조(spatial)
- **zone 간 분산**(EC·온도·함수율 Z1~Z4 분산): **국소성↔전신성 게이트**. 분산 큼 → 국소(기형과·칼슘·병해 환부),
  작음 → 전신(동해·영양생장·정상). 현재 PZ는 worst-zone만, 분산은 미사용. diagnoses scope를 **데이터로 뒷받침**.
- **worst-zone 집중도**: 단일 zone 이탈 vs 전 zone 이탈 → PZ 폭·유형 결정.

### 4-c. 교차·괴리(cross/mismatch) — 인과 진단에 강력, 최미개척
- **제어노력 vs 달성상태**: `FT_FCU_FAN`·`FT_CURTAIN`↑인데 `FT_RH` 여전히 다습 → **환기 역부족** → 병해 위험↑.
  난방 신호 대비 `FT_RT`/`FT_NIGHTTEMP`↓ → **난방 실패** = `DX_COLD` 인과 확정(라벨 "난방 실패" 정합).
  `FT_CO2_SUPPLY`↑인데 `FT_CO2`↓ → 공급-환기 상충/누기.
- **공급 vs 배지 괴리**: `FT_EC_SUPPLY` 정상인데 `FT_REC` 고EC → **염류 집적·배수불량**(`DX_SALT_INJURY`·`DX_ROOT_POOR`).
  급액 `FT_PH` 이탈 → 흡수장해(`nutrient-localization` pH 게이트).
- **길항 비율**(OBS_TISSUE): K:Ca:Mg 균형(≈4:2:1, grounding) 이탈 → `DX_NUTRIENT_IMBALANCE`·길항 결핍. 조직 관측.

## 5. [교차축] 사전확률 게이트(prior) — 분기 순서·가중 (stage-season-prior 확장)

절대 임계가 아니라 **가능 진단 집합을 좁히는** 분기:
- **생육단계**: 육묘/정식/화아분화/개화/비대/수확 — 화아분화기 영양부족 → `DX_DOUBLE_SPOT` window, 개화기
  야간고온 → 불수정 `DX_DEFORM`.
- **계절/월**: `DX_MITE`(6~9월 고온, p31)·`DX_WHITEFLY` 발생시기 게이트.
- **품종(설향)**: 칼슘요구 높음·역병 취약(p29/p90) → 사전확률 상향. **X-0003 저항성 충돌 주의**(병기·서술강도 하향).

---

## 요약 — 후보 분기 요소 카탈로그
| 분류 | 요소 | 상태 | 대표 변별 진단 |
|---|---|---|---|
| 상태량(기존) | daytemp·nighttemp·RH·RT·REC·REC_MAX·DH·lastH | **사용중**(crisp+fuzzy) | 핵심군 |
| 상태량(미사용) | **RWC·CO2·DLEAF·DCROWN·EC_SUPPLY** | 가용·미분기 | 과습/광합성/신엽정지/관부위축/염류 |
| 제어(미사용) | actuator 7종 | 라벨만 | mismatch 인과(§4c) |
| 관측(예비) | OBS_SYMPTOM_PART/PATTERN·ROOT·SPRAY·TISSUE | 레지스트리O·분기승격 | 병해·해충·생리·원소 18 |
| 시간구조(신규) | 주야편차·후기급변·생육slope | 미도입 | 도장·병해전이·생육정지 |
| 공간구조(신규) | zone 분산·집중도 | 미도입 | 전신성↔국소성 게이트 |
| 교차·괴리(신규) | 제어vs달성·공급vs배지·길항비율 | 미도입 | 난방실패·환기역부족·염류·불균형 |
| prior(확장) | 생육단계·계절·품종 | 부분(stage-season) | 발생시기·window 게이트 |

## 채널·검증 우선순위(vnv)
- 본 리포트는 vnv **구상 제안**(관측 산출). 채택·authoring은 orchestrator, 임계·소속함수 값은 fuzzy OPEN-F1대로
  vnv가 reference 벤치마크로 튜닝. **결정론 경계**: 신규 상태량 임계도 X-0004대로 gap/soft 표기 권고.
- **검증성 순서**: ① [A] 미사용 상태량(RWC·CO2·DLEAF·DCROWN·EC_SUPPLY)·§4c 괴리 신호는 raw CSV로 **즉시
  정답셋 검증가능** → 먼저. ② OBS·시간 slope는 시계열/관측 데이터 확보 후 → 그 전엔 "관측 필요" 정직표기.
- 신규 분기는 **non-exclusive 동반 평가**로 추가(핵심 벤치마크 트리 불변) → vnv가 도입 시 회귀 확인.
