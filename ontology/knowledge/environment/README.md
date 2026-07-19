---
type: index
title: "환경·생육관리 (environment)"
---

# environment — 재배환경·생육관리 지식 (draft)

> 상태: **draft** (vnv 검증 전 — PDF 원본 대조 필요)
> 소스: `scratchpad/ref_text/pdf1_clean.txt`(주: 딸기 재배 일반), `scratchpad/ref_text/pdf2_clean.txt`(보조: 지온-양분흡수)
> 규칙: 모든 서술은 `PDF{n} p{N}: "직접 인용"`으로 grounding. 근거 없는 항목은 "근거 없음" 명시. 수치는 원문 유지.
> 분할: 원본 `../(원본 environment/, 분할 후 제거)`의 각 `## <주제>` 섹션을 개별 문서로 그대로 이관. 온도·시설은 하위가 많아 서브디렉토리로 재귀 분해. 원본 파일은 보존.

이 디렉토리는 딸기 재배의 **환경(온도·습도·CO2·광·수분)** 과 **생육단계별·시설 제어(actuator)** 지식을
page-anchored 근거로 담는다. core 온톨로지의 feature(`FT_*`)·라벨(`LB_ENV_*`)과 교차 링크된다.

## 하위 목록

| 항목 | 형태 | 한 줄 설명 | feature 매핑 |
|---|---|---|---|
| [temperature/](temperature/) | 대항목(디렉토리) | 온도: 주간·야간·지온·한계·화아분화 | `FT_DAYTEMP`·`FT_NIGHTTEMP`·`FT_RT` |
| [humidity.md](humidity.md) | 항목 [ENV_RH] | 공중습도 적정·과습 병해·제습/가습 | `FT_RH` (·`LB_ENV_HUMID`) |
| [co2.md](co2.md) | 항목 [ENV_CO2] | 탄산가스 시용 농도·시기·효과·환기 상충 | `FT_CO2`·`FT_CO2_SUPPLY` (·`LB_ENV_CO2_LOW`·`LB_CTRL_CO2_LOW`) |
| [light.md](light.md) | 항목 [ENV_LIGHT] | 광합성·일조·전조·차광, 조도 raw 미직결 | (대리) `FT_SHADE` (→`FT_DLEAF`·`FT_DCROWN`) |
| [water.md](water.md) | 항목 [ENV_WATER] | 관수·토양수분·배수·과습/건조 장해 | `FT_RWC` (·`FT_REC`·`FT_REC_MAX`) |
| [growth-stages.md](growth-stages.md) | 항목 [ENV_STAGE] | 정식·활착·초기·중기·후기·수확·보온개시 | `FT_DCROWN`·`FT_DLEAF`·`FT_LASTH` (기준선 이동) |
| [nursery-schedule.md](nursery-schedule.md) | 항목 [ENV_NURSERY] | 모주 육묘 타임라인(3/1~9월)·정식시기(고설 9/10·토경 9/20)·육묘상 관수개시 | (기간·정식일 배경) |
| [flower-cluster-calendar.md](flower-cluster-calendar.md) | 항목 [ENV_FLOWER_CALENDAR] | 화방 출현 시기(1~7화방)·2/3화방 지연·연속화방 EC 1.0~1.2 | `FT_DCROWN`·`FT_DLEAF`·`FT_LASTH` |
| [stage-management-checklist.md](stage-management-checklist.md) | 항목 [ENV_STAGE_CHECKLIST] | 육묘~수확 단계별 관리 자가진단 체크리스트 | (관리 이력 역추적) |
| [facilities/](facilities/) | 대항목(디렉토리) | 시설·제어: 보온·난방·환기·차광 | `FT_CURTAIN`·`FT_FCU_FAN`·`FT_FCU_PUMP`·`FT_CIRC_FAN`·`FT_SHADE` |

## core 온톨로지 교차 링크(요약)

| environment entity | core 연결 |
|---|---|
| ENV_TEMP_NIGHT·ENV_TEMP_LIMIT | `FT_NIGHTTEMP`, `LB_ENV_NIGHT_COLD` |
| ENV_RH | `FT_RH`, `LB_ENV_HUMID` |
| ENV_CO2 | `FT_CO2`·`FT_CO2_SUPPLY`, `LB_ENV_CO2_LOW`·`LB_CTRL_CO2_LOW` |
| ENV_TEMP_SOIL·ENV_WATER | `FT_RT`·`FT_RWC`·`FT_REC`, 지온-양분흡수(PDF2 p9) |
| ENV_FLOWER_INDUCTION·ENV_STAGE·ENV_FLOWER_CALENDAR | 생육 Δ `FT_DCROWN`·`FT_DLEAF`·`FT_LASTH` |
| ENV_NURSERY | 육묘·정식 일정(기간 배경), 품종 `CV_SEOLHYANG`(`../cultivars/`) 교차 |
| ENV_FAC_* (보온·난방·환기·차광) | actuator `FT_CURTAIN`·`FT_FCU_FAN`·`FT_FCU_PUMP`·`FT_CIRC_FAN`·`FT_SHADE` |

## 미결·검증 필요(vnv)

- PDF2 표3-1(지온별 양분흡수)은 **토마토** 데이터임 — 딸기 직접 적용 여부는 원문 맥락 대조 필요(PDF2 p9: `"딸기와 관련한 자료를 확보할 수 없어"` 유사 서술 존재).
- 온도 기준이 문서 내 여러 절에서 미세하게 다름(예 주간 낮 20~25℃ vs 23~26℃) — 절별 맥락(개관/적온관리/생육기별)에 따른 차이이며, 라벨 임계값 확정 시 vnv가 reference answer를 참고 벤치마크로 대조해 통합 기준 선정.
- 광(일조·조도)은 관측 raw feature에 직접 대응 없음 가정 → 차광 제어(`FT_SHADE`)로 대리. raw CSV에 조도 컬럼 존재 시 재매핑 필요.
