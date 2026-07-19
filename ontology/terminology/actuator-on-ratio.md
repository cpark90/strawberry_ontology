---
type: term
title: "actuator 가동률 (actuator on-ratio)"
category: "feature(관측 지표)"
summary: "제어기 on/off 로그를 0~100%로 환산한 가동 비율"
order: 11
---

# actuator 가동률 (actuator on-ratio)

actuator 가동률(actuator on-ratio)은 제어기(actuator)의 on/off 로그(원값 0 또는 201)를
`on-ratio% = mean/201*100`으로 환산한 가동 비율(%)이다.

- 정규 id: `FT_CIRC_FAN`(순환팬)·`FT_CO2_SUPPLY`(CO2공급)·`FT_FCU_FAN`(FCU)·`FT_SHADE`(차광)·`FT_CURTAIN`(보온 커튼) 등 — `entities/features.md` §2.3.
- 사용처: 라벨 `LB_CTRL_CO2_LOW`·`LB_CTRL_FCU_LONG`·`LB_CTRL_CIRC_LOW`, ctrl 축 zone 인용.
