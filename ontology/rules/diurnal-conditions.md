---
type: rule
title: "주야 조건 표현 (diurnal condition representation)"
status: draft
relations:
  related_to: [DX_POWDERY, DX_ANTHRAX, DX_GRAY_MOLD]
---

# rules/diurnal-conditions (draft)

> 출처: X-0001 결정 반영 (`../../feedback/to_user/X-0001.md`), 2026-07-19.
> 목적: 규칙과 reference가 **외견상 모순**되는 병해 조건을, **시간대(주야) 위상으로 분해**해
> 정합시키는 표현 방법.

## 배경 — 왜 필요한가

흰가루병 규칙은 **고습**(`rh > 79`)에서 발화하지만, reference는 흰가루병을 **고온건조·저습(RH<60%)**
으로 서술한다(PDF1 p87·p86·p51·p21). 전기간 평균 습도 하나로만 보면 **모순**이다.

user 판단(X-0001): 흰가루병은 실제로 **낮 동안 고온건조 + 밤 동안 고습**한 조건(온도교차·습도교차가
큰 상태)에서 발생한다. 즉 두 서술은 **다른 시간대를 가리키므로 모순이 아니다** — 조건을 **주야로 함께
명시**하면 해소된다. reference 자체가 이를 뒷받침한다: PDF1 p87 "**밤낮의 온도편차가 심할때**".

## 표현 방법 — phase-qualified condition

조건을 시간대 위상(phase) 한정자로 분해하고, 필요한 병해는 **국면의 논리곱(AND)** 으로 기술한다.

- phase: `낮(day, 06–18)` / `밤(night, 18–06)` / `전기간(all)`.
- 위상별 feature: `FT_DAY_RH`·`FT_NIGHT_RH`·`FT_DAYTEMP`·`FT_NIGHTTEMP`(`../entities/features.md`).
- 조건 표기: `phase:지표 방향` 을 AND로 연결. 예)
  `흰가루병 = 낮:(온도 고 ∧ RH 저) ∧ 밤:(RH 고) ∧ 온도교차 큼`.

### 결정론 분류기와의 관계 (중요)

- **결정론 decision tree(`decision-tree.md` R5b, `rh>79`)는 이 노트에서 변경하지 않는다** —
  diurnal 조건은 그 위에 얹는 **설명·근거 정합 계층**이다(수치 분류가 아니라 서술·grounding
  정합용). 즉 "무엇으로 분류하나"(rule)는 그대로, "왜/어떤 조건인가"(설명·근거)를 주야로 정밀화한다.
  트리 자체는 ANALYSIS 역설계 + 재배 지식 파생 규칙이며 지식 근거로 개선될 수 있다(reference answer는
  참고자료).
- 향후 `FT_DAY_RH`/`FT_NIGHT_RH`로 규칙을 정밀화할 여지는 열어두되, 채택은 vnv가 reference answer를
  참고 벤치마크로 모사 충실도(fidelity)를 대조한 후.

## 병해 3종의 phase 조건 (grounding 정합)

| 진단 | 낮(day) | 밤(night) | 근거 |
|---|---|---|---|
| `DX_ANTHRAX` (탄저병) | 고온다습 | 고온다습 | 주야 공통 고온다습 — PDF1 p89 "28℃ 전후 고온다습" |
| `DX_POWDERY` (흰가루병) | **고온건조**(`FT_DAYTEMP`↑, day_rh↓) | **고습**(night_rh↑) | 온도·습도 교차 — PDF1 p87 "밤낮 온도편차 심할때"·"실내습도 60%이하 낮을때" + 라벨 `고습`(야간/전기간) |
| `DX_GRAY_MOLD` (잿빛곰팡이병) | 저온다습 | **고습(야간과습)** | PDF1 p2 "**야간과습**시 급증"·p86 "저온다습" |

- 이 표는 `DX_POWDERY`의 규칙(고습)↔reference(고온건조) 충돌을 해소한다: reference의 "고온건조"는
  **낮** 국면, 규칙·라벨의 "고습"은 **밤/전기간** 국면 → 둘 다 참.

## 일반화

동일 패턴(전기간 평균으로는 모순, 주야 분해로 해소)이 다른 진단·라벨에도 나타나면 이 phase 표기를
적용한다. outlier·모호 케이스는 `../../feedback/to_user/`(X 채널)로 보고(무음 손실 금지).
