---
type: rule
title: "라벨 임계값 (label thresholds)"
status: draft
relations:
  consumes: [entities/labels, features]
---

# rules/label-thresholds (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md) · **X-0002 결정 반영**(`../../feedback/to_user/X-0002.md`, 2026-07-19).
> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> 정책: 역산 임계 **전부 채택** + 충돌(겹침) 부분은 **확률적(soft) 표현** + zone 값이 전이 구간에
> 들면 **outlier로 user 알림**.

## 4. 라벨 임계값 — 확률적(soft threshold) 모델

라벨 자체는 `../entities/labels.md`. 임계는 정답 보고서 zone 인용 482건 역산(방법: 라벨 유무별
필드 값 분포의 경계). hard cutoff 대신 **전이 구간 [L, U]** 로 표현한다.

### 모델

각 라벨은 방향(`값<` 저측 / `값>` 고측)과 전이 구간 `[L, U]`(= 라벨~비라벨 값의 경계)로 정의:

- **저측 라벨**(`값 < 임계`): `p(label) = 1` (값 ≤ L) · `0` (값 ≥ U) · 선형보간 (L < 값 < U).
- **고측 라벨**(`값 > 임계`): `p(label) = 1` (값 ≥ U) · `0` (값 ≤ L) · 선형보간 (L < 값 < U).
- **outlier**: zone 값이 `L < 값 < U`(즉 `0 < p < 1`) → **판정 모호 = outlier**, `to_user`(X 채널)로 알림.
  구간이 넓은 라벨일수록 outlier 빈도↑. (필요시 선형 대신 로지스틱으로 교체 가능.)

hard 근사가 필요할 땐 중점 `(L+U)/2`을 점임계로 쓰되, 아래 `구간폭`이 좁을수록 근사 오차 작다.

### 라벨별 파라미터 (전부 채택)

| label | 방향 | L | U | 구간폭 | 성격 | 근거·비고 |
|---|---|---|---|---|---|---|
| `LB_ENV_CO2_LOW` (CO2 부족) | 값< | 495.4 | 508.4 ppm | 13 | 거의 hard | 겹침 없음 |
| `LB_ENV_HUMID` (고습) | 값> | 64.8 | 72.1 % | 7.3 | soft(중) | 겹침 없으나 구간 넓음 |
| `LB_ENV_NIGHT_COLD` (야간 저온) | 값< | 6.67 | 8.96 ℃ | 2.3 | 거의 hard | 겹침 없음 |
| `LB_ROOT_WC_LOW` (배지 함수율 낮음) | 값< | 44.0 | (상한 미정) | 넓음 | **soft(넓)** | 인용 zone 전부 라벨 → 상한 불명, outlier 잦음 |
| `LB_ROOT_EC_LOW` (배지 EC 낮음) | 값< | 0.46 | 0.51 dS/m | 0.05 | 거의 hard | 겹침 없음 |
| `LB_ROOT_COLD` (근권 저온) | 값< | 11.61 | 12.09 ℃ | 0.48 | 거의 hard | pdf1 "저온한계 지온 12~13℃" 정합 |
| `LB_ROOT_ECHIGH` (배지 EC 높음) | 값> | 1.21 | 1.51 dS/m | 0.30(겹침) | **soft(넓)** | 겹침 — `FT_REC` vs `FT_REC_MAX` 의심, outlier 잦음 |
| `LB_CTRL_CO2_LOW` (CO2 공급 낮음) | 값< | (하한 미정) | 1.19 % | 넓음 | **soft(넓)** | 인용 zone 전부 라벨 → 변별 약 |
| `LB_CTRL_FCU_LONG` (FCU 장시간 가동) | 값> | 47.9 | 64.3 % | 16.4(겹침) | **soft(넓)** | 겹침 — outlier 잦음 |
| `LB_CTRL_CIRC_LOW` (순환팬 낮음) | 값< | 1.49 | 5.06 % | 3.6 | soft(중) | 겹침 없음 |

- **거의 hard(6개)**: CO2 부족·야간 저온·배지 EC 낮음·근권 저온 (+고습·순환팬은 soft-중). 좁은 구간.
- **soft-넓(4개)**: 배지 함수율 낮음·배지 EC 높음·CO2 공급 낮음·FCU 장시간. 겹침/느슨 → 확률적 표현이
  본질적으로 필요, outlier 알림이 자주 발생 → user 검토 대상.

역산 스크립트: `../../scratchpad/derive_label_thresholds.py`(vnv 재현용).

### 남은 검증 (OPEN-4)

- **채택 확정**(X-0002). 남은 것은 **정확도 검증**: 인용 zone(worst top-2)만 관측한 편향 →
  vnv가 raw CSV **전 zone** 값으로 `[L, U]`를 재역산해 폭을 좁힌다. soft-넓 라벨은 특히 전 zone
  재역산으로 상/하한을 확정해야 outlier 빈도가 실제 수준으로 내려간다.
- `LB_ROOT_ECHIGH`는 `../entities/labels.md`에 추가됨. 배지 EC zone평균(substrate EC zone mean,
  `FT_REC`) vs 배지 EC zone최대(substrate EC zone max, `FT_REC_MAX`) 중 어느 필드가 라벨을
  결정하는지 vnv 확인.
