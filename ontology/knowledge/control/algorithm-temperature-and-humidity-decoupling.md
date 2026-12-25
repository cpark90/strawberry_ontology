---
id: CTL_ALGORITHM_TEMPERATURE_AND_HUMIDITY_DECOUPLING
type: knowledge
title: "Decoupled control of temperature and humidity at night"
status: draft
domain: control
sources: [W549]
confidence: low
indirect: crop
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [es]
relations:
  related_to: [CTL_ALGORITHM_PROPORTIONAL_AND_PID_CONTROL, CTL_ALGORITHM_MEASURES_OF_CONTROL_QUALITY, ENV_CONTROL_VENTILATION_AND_DEHUMIDIFICATION, ENV_RH, ENV_TARGETS_HUMIDITY_AND_VAPOUR_PRESSURE_DEFICIT]
---
# Decoupled control of temperature and humidity at night

## Summary

Heating and dehumidification act on both temperature and humidity, so two separate loops disturb each other. A decoupler feeds
the action of one loop forward into the other [W549.q09]. A study with a heat-pump dehumidifier and pipe heating showed the best
overall result for the decoupled pair, in a simulation with weather data of a greenhouse in Almería, Spain [W549.q01]
[W549.q17]. No crop is named, and no real house was controlled.

## Why the loops disturb each other at night

1. Vents are closed at night to hold the temperature [W549.q02].
2. Heating lowers the relative humidity, yet without ventilation the water vapour stays in the house [W549.q03].
3. Ventilation lowers the humidity at night only under certain outside weather [W549.q21].

## Method

1. The analysis of the interactions pairs the heating pipes with the air temperature and the dehumidifier with the humidity
   [W549.q08].
2. Each actuator gets a PI controller with anti-windup [W549.q01].
3. Two decouplers carry the interaction, where G11 and G12 are the effects of the pipes and of the dehumidifier on temperature and
   G21 and G22 those on humidity: `D12(s) = −G12(s)/G11(s)` and `D21(s) = −G21(s)/G22(s)` [W549.q10].
4. A filter on the decouplers gives smoother control signals at the cost of a small remaining error [W549.q19].

## Result of the simulated night

The set point of humidity went from 80 to 60% at 02:00, that of temperature from 14 to 12 °C at 03:00 [W549.q15]. The integral
of the absolute error was summed from 18:00 to 10:30 [W549.q22].

| control | error of temperature | error of humidity | sum | ground |
|---|---|---|---|---|
| temperature only | 18,780 | 288,700 | 307,500 | [W549.q16] |
| humidity only | 155,800 | 342,900 | 498,700 | [W549.q16] |
| both, decoupled | 21,930 | 137,500 | 159,400 | [W549.q16] |

The decoupled control halves the error of humidity against heating alone, computed from the table [W549.q16]. The error of
temperature rises slightly.

## Limits

- The study is a simulation on a linear model whose mean absolute error was 0.91 °C and 3% relative humidity in validation
  [W549.q06].
- Saturated actuators prevent a perfect cancellation [W549.q17].
- The sum adds errors of two different units, so it is a measure of comparison within this study alone.
- The set points of the simulation are no targets for strawberry; the targets stand in the domain `environment`.
