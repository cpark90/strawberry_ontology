---
type: index
title: "시설·제어 (facilities)"
---

# environment/facilities — 시설·제어(actuator) (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

딸기 재배 **시설·제어(actuator)** 지식을 장치별로 나눈 대항목이다. 하위 항목(보온·난방·
환기·차광)이 여럿이라 서브디렉토리로 재귀 분해했다. 각 문서는 원본 `(원본 environment/, 분할 후 제거)`의
`## 시설·제어: <장치>` 섹션을 근거·수치·feature 연관까지 **그대로** 옮긴 것이다. 이 층은
core 온톨로지의 actuator feature와 직접 대응한다.

## 하위 목록

| 문서 | entity | 한 줄 설명 | feature 매핑 |
|---|---|---|---|
| [insulation.md](insulation.md) | ENV_FAC_INSULATION | 보온(커튼·수막·다중부직포)·과습 부작용 | `FT_CURTAIN` (→`FT_NIGHTTEMP`↑·`FT_RH`↑) |
| [heating.md](heating.md) | ENV_FAC_HEATING | 난방·가온(온풍기·엑셀호스·온수순환·지중가온) | `FT_FCU_FAN`·`FT_FCU_PUMP` (→`FT_NIGHTTEMP`·`FT_RT`, `FT_RH`↓) |
| [ventilation.md](ventilation.md) | ENV_FAC_VENTILATION | 환기·순환팬(습도·온도·CO2 균일화)·과다환기 장해 | `FT_CIRC_FAN` (→`FT_RH`↓·`FT_DAYTEMP`·`FT_CO2`) |
| [shade.md](shade.md) | ENV_FAC_SHADE | 차광(활착 촉진·고온 방지)·광부족 상충 | `FT_SHADE` (→`FT_DAYTEMP`·`FT_RT`↓) |
