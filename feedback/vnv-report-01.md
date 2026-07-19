# vnv 검증 리포트 01 — ontology 규칙 정답셋 실행 검증

- 작성: vnv (검증·관측 전용, ontology 미수정)
- 대상: `ontology/rules/decision-tree.md`, `entities/features.md`, `rules/label-thresholds.md`, `grounding/*`
- 정답셋: `reference/online2/answers/reference_answers/score90/*` (example_set 35 farm)
- 재현 스크립트: `scratchpad/vnv_verify.py`(재현율), `vnv_numeric.py`(수치), `vnv_labels.py`(라벨), `vnv_grounding.py`(근거)
- 실행: `python3 scratchpad/vnv_verify.py` 등으로 재실행 가능

---

## 1. 진단 재현율 — **35/35 (100%)**

ANALYSIS §2 계산식으로 35 farm의 feature(주/야 온도·RH·CO2·배지온·함수율·EC zone평균/최대·초장Δ·기간말초장)를
raw CSV에서 계산 → `rules/decision-tree.md` R1~R6 적용 → score90 `종합 진단은 '...'`와 대조.

- **불일치 0건**. R1(동해 3), R2(영양생장 과다 3), R3a(뿌리 발육 부진 3), R3b(영양생장 부족 3),
  R4a(기형과 4), R4b(칼슘부족 5), R5a(탄저 4), R5b(흰가루 3), R5c(잿빛곰팡이 3), R6(정상 4) — 전 룰 경로 발화 확인.
- `FT_LASTH`는 **zone별 기간말 초장의 farm 평균**으로 계산 시 R2/R3 경계가 정확히 재현됨(예: 영양생장 과다 farm lastH 40.5~41.5, 정체 farm 10.2~10.9).

### OPEN-1 (R5 18~19℃ 고습 사각지대) — example_set 영향 **없음**
- daytemp 18~19℃ farm(F541562 18.53, F188026 18.52, F981237 18.53, F596090 19.09)은 **모두 R4(고EC)에서 선-확정**되어
  R5 blind spot에 도달하지 않음. R6(정상)로 오분류된 케이스 0건 → 재현율 무영향.
- 단 problem_set엔 고EC 아닌 18~19℃ 고습 케이스가 있을 수 있으므로 트리 사각지대 자체는 잔존. **관측 note로 유지** 권고.

## 2. 수치 계산식 일치 — **표본 30+ 필드 전부 Δ<0.05 완전 일치**

표본 farm 3개 인용 수치 vs 재계산:
- **F135380**(동해): env(주간/야간/RH/CO2)·root(배지온/수분/EC)·ctrl(FCU/순환팬/CO2공급/차광)·growth(초장Δ/엽수Δ/관부Δ) Z1~Z4 인용 28필드 전부 Δ≤0.005.
- **F814133**(기형과)·**F385790**(탄저): env 인용(주간/야간/RH/CO2) 전부 Δ≤0.005.
- 결론: ANALYSIS §2 계산식(day/night 시각분해 `6≤hour<18`, on-ratio `mean/201*100`, shade/curtain `mean`, growth `last−first`) **역설계 완전 일치 재확인**. ontology `entities/features.md` 계산 정의 정확.

## 3. 라벨 임계 후보 정확도 — 8/10 정확, **2건 정정 권고 + 1건 파싱 주의**

### 검증 방법 주의 (재현자 필독)
- score90 [상태 진단] 인용은 `Zx(라벨; 값...)` 구조. 라벨 세그먼트를 `[^;]*`로 잡으면 growth 섹션→[원인 분석] 재인용까지 **정규식이 다리를 놓아** 허위 "unlabeled" 32건 발생(초기 오류).
  → **라벨 세그먼트는 `[^;()]*`로 괄호 배제 + `[상태 진단]` 블록만 파싱**해야 정확. 수정 후 결과가 아래다.

### 라벨별 관측 band vs ontology `[L,U]` (수정 후 파서)
| label | 방향 | ontology [L,U] | 관측 분리 band | 일치 | 전-zone(140) 전이구간 outlier |
|---|---|---|---|---|---|
| `LB_ENV_CO2_LOW` | 값< | [495.4,508.4] | [495.37,508.39] clean | ✅ | 2/140 (1.4%) |
| `LB_ENV_HUMID` (고습) | 값> | [64.8,72.1] | **OVERLAP** (labeled 64.77 ↔ unlabeled 72.09) | band ✅/비고 ✗ | **42/140 (30.0%)** |
| `LB_ENV_NIGHT_COLD` | 값< | [6.67,8.96] | [6.67,8.96] clean | ✅ | 5/140 (3.6%) |
| `LB_ROOT_WC_LOW` | 값< | [44.0,미정] | 인용 zone 전부 라벨, max 43.96 | ✅ | (상한 미정 — 확인불가) |
| `LB_ROOT_EC_LOW` | 값< | [0.46,0.51] | [0.46,0.51] clean | ✅ | 11/140 (7.9%) |
| `LB_ROOT_COLD` (근권 저온) | 값< | [11.61,12.09] | [11.61,12.09] clean | ✅ | 3/140 (2.1%) |
| `LB_ROOT_ECHIGH` (배지 EC 높음) | 값> | [1.21,1.51] | [1.21,1.51] **clean** | ✅ | **1/140 (0.7%)** |
| `LB_CTRL_CO2_LOW` | 값< | [미정,1.19] | 인용 zone 전부 라벨 | ✅ | (하한 미정 — 확인불가) |
| `LB_CTRL_FCU_LONG` (FCU 장시간) | 값> | [47.9,64.3] | [47.9,64.3] **clean** | ✅ | **7/140 (5.0%)** |
| `LB_CTRL_CIRC_LOW` | 값< | [1.49,5.06] | [1.49,5.06] clean | ✅ | 6/140 (4.3%) |

### orchestrator 정정 권고 (수치 근거)
- **`LB_ROOT_ECHIGH`**: ontology 비고 "0.30(겹침) soft(넓), outlier 잦음" → **실제 zone평균 EC 기준 CLEAN band [1.21,1.51], 전-zone outlier 0.7%**. 겹침 아님. **near-hard로 격하** 권고.
  (라벨 결정 필드는 zone평균 `FT_REC` — 근권 인용값이 zone평균과 정확히 일치하므로 확정. `FT_REC_MAX`는 라벨 결정에 미사용.)
- **`LB_CTRL_FCU_LONG`**: 비고 "16.4(겹침) soft(넓), outlier 잦음" → **실제 CLEAN band [47.9,64.3], 전-zone outlier 5.0%**. 겹침 아님. **near-hard로 격하** 권고.
- **`LB_ENV_HUMID`(고습)**: 비고 "겹침 없으나 구간 넓음" → **실제 OVERLAP 존재**(labeled 64.77 ↔ unlabeled 72.09), 전-zone outlier **30.0%** → 10개 라벨 중 **유일하게 진짜 soft-wide**. soft 유지는 맞음, 비고 "겹침 없음"만 정정.
- 결론: ontology가 soft-넓 4종(wc/ec_high/co2s/fcu)으로 분류했으나, **실측상 진짜 soft-wide는 고습(rh) 1종뿐**. ec_high·fcu는 near-hard, wc·co2s는 cited-only 편향으로 상/하한 미정(확인불가).

## 4. grounding 대조 — 표본 **12/12 실재 (허위·오page 0건)**

`ontology/grounding/*` 직접 인용을 `scratchpad/ref_text/`와 대조:
- **PDF1 7건**(p1·p2·p6·p16·p17·p42·p88) 전부 인용 **정확 page에 실재**(pdf1.txt form-feed page 기준).
- **PDF3 3건**(p27·p28·p29) 전부 정확 page 실재.
- **PDF2 2건**(p13·p33) 텍스트 **존재 확인**(단 pdf2 OCR본은 form-feed 없어 **page 단위 검증 불가** — 존재만).
- 교차검증: `LB_ROOT_COLD` [11.61,12.09] ↔ PDF1 p17 "저온한계 지온 12~13℃로 생육이상" — **인용 실재 + 임계 정합** 동시 확인.

### 관측 제약 (권고)
- **PDF2 page 인용은 현재 검증 불가**(`pdf2_clean.txt`·`pdf2.txt`에 페이지 마커 없음, OCR 연결). PDF2 인용의 page 정확도를 vet하려면 **페이지 마커 보존 재추출** 필요. 현재 PDF2 인용 다수(수백 건)의 page 신뢰도는 미검증 상태로 남음 → 무음 손실 방지 위해 명시.

---

## 요약 상태
| 항목 | 결과 |
|---|---|
| 진단 재현율 | **35/35 (100%)**, 불일치 0 |
| 수치 계산식 | 표본 30+ 필드 Δ<0.05, 완전 일치 |
| 라벨 임계 | band 10/10 ontology와 일치, 비고 정정 3건(ec_high·fcu near-hard, 고습 overlap 명기) |
| grounding | 표본 12/12 실재, 허위 0. PDF2 page 검증 불가(제약) |

## feedback vet
- `feedback/inbox/`에 미처리 `F-####` **없음** → 이번 승격/드롭 없음.
