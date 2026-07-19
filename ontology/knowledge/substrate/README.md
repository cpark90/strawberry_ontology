---
type: index
title: "상토·근권 화학 (substrate)"
---
# substrate — 상토·근권·EC·pH·시비관리 지식 (draft)

> 상태: **draft** (vnv의 PDF 대조 검증 전)
> 소스: `scratchpad/ref_text/pdf2_clean.txt` (주 소스: 상토 EC/pH 관리 상세),
> `scratchpad/ref_text/pdf3.txt` (보조). 인용의 `p{N}`은 clean text의 `PDF{n} PAGE {N}` 마커.
> grounding-first: 모든 서술은 `PDF{n} p{N}: "직접 인용"`으로 소급한다. 근거 없는 항목은 "근거 없음"으로 명시한다.
> OCR 정리본이므로 판독 불명확 구간은 인용하지 않았다. EC/pH 수치는 원문 그대로 유지한다.
> 출처: `../(원본 substrate/, 분할 후 제거)`를 주제(SUB_*)별 개별 문서로 분할한 것. 원본 문서는 보존한다.

상토(경량상토)의 근권 화학 상태 — EC(총 염 농도)·pH·양분 유효성 — 를 측정·해석·교정하는 재배
지식을 담는다. raw 수치(`FT_REC`·`FT_REC_MAX` 배지 EC 등)에 의미·인과·처방을 잇는 knowledge layer로,
`LB_ROOT_EC_LOW`/`LB_ROOT_ECHIGH` 라벨의 인과 배경과 교정시비 서술의 grounding을 제공한다.

## 하위 문서

| 문서 | entity | 내용 요약 | 주요 feature/label 연관 |
|---|---|---|---|
| [ec.md](ec.md) | `SUB_EC` | 가용성 염 농도(EC) 정의·원인/증상·교정·정량 해석표·삼투퍼텐셜·배수율·이중관수 | `FT_REC`·`FT_REC_MAX`·`LB_ROOT_EC_LOW`·`LB_ROOT_ECHIGH`·`FT_RWC` |
| [ph.md](ph.md) | `SUB_PH` | pH 정의·적정범위(경량상토 5.6~6.3)·양분 유효성·관개수 알칼리도·교정 | `FT_REC`/`LB_ROOT_EC*`·`NUT_FE`·`NUT_MN`·`NUT_B` |
| [nutrient-availability.md](nutrient-availability.md) | `SUB_NUTRIENT_AVAIL` | CEC/AEC·용탈/불용화·길항·상조·석회 요구량·완충능 | `FT_REC`/`LB_ROOT_EC*`·`NUT_P`·`NUT_FE`·`NUT_ZN`·`NUT_CU` |
| [measurement.md](measurement.md) | `SUB_MEASURE` | 현장 pH·EC 3법(PourThru·1:2·압착)·식물체 분석·분석주기 | `FT_REC`/`FT_REC_MAX` 측정 프로토콜 근거·`LB_ROOT_EC*` bias |
| [fertilization.md](fertilization.md) | `SUB_FERT` | 시비량↔생장 반응곡선·저온 흡수저해·관비·교정시비 일반원칙 | `FT_REC`·`LB_ROOT_EC*`·환경 feature 교차 인과 |
| [salt-injury.md](salt-injury.md) | `SUB_SALT_INJURY` | 염류장해: 과다시비·염류 집적·EC 상한 위조·삼투 피해 (생리 아니라 EC 기반이라 상토 소속) | `FT_REC`·`LB_ROOT_ECHIGH`·`DX_SALT_INJURY` |

## OCR 손상·근거 없음 명시

- **딸기 특이 근권 EC(dS/m) 목표 수치: 근거 없음** — PDF2·PDF3에 딸기 전용 목표는 부재. §SUB_EC 해석표(PDF3 p16)는 "혼합상토·대부분의 재배작물" 일반 기준이며, EC 0.30dS/m 이하(포화추출법) 결핍 하한(PDF3 p3)만 작물 비특이 정량으로 존재한다.
- **딸기 특이 근권 pH 목표 수치: 근거 없음** — 경량상토 일반 최적 5.6~6.3(PDF2 p12)만 존재.
- PDF2 p14·15·17·37·38: 회전된 밀집 표/그림의 OCR 잡음으로 복원 불가 — 해당 구간 인용하지 않음(석회요구량 표 2-4 일부 값 포함).
