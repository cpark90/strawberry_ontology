---
id: CTL_ALGORITHM_ON_OFF_AND_STEP_CONTROL
type: knowledge
title: "On-off control and staged step control of heating and ventilation"
status: draft
domain: control
sources: [W548, W550]
confidence: low
indirect: crop
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us, kr]
relations:
  related_to: [CTL_SYSTEM_CONTROLLERS, CTL_ALGORITHM_PROPORTIONAL_AND_PID_CONTROL, CTL_ALGORITHM_RULE_BASED_CONTROL, ENV_FAC_HEATING, ENV_FAC_VENTILATION, ENV_CONTROL_VENTILATION_AND_DEHUMIDIFICATION]
---
# On-off control and staged step control of heating and ventilation

## Summary

On-off control switches equipment at a set temperature with a gap between the on and the off point; a step controller divides
heating and cooling into stages around one set point. The gap of an electronic step controller is ½ to 1 °F to each side against 4 to
8 °F for a mechanical thermostat [W548.q01], and each 1 °F of heating above the set point raises the energy use by 3%
[W548.q02]. The source is a page of the Extension system of the United States on greenhouses in general and reports no trial on
strawberry.

## Principle

1. The simplest step controller has two heating stages, a set point and two or four cooling stages [W548.q03].
2. The set point is a stage between heating and cooling, in which the air circulation can be the only equipment that runs
   [W548.q04].
3. A cooling stage that cannot keep up calls the next one: the fan starts at low speed and then turns to high speed [W548.q05].
4. For ventilation in Korea an article of 2001 names simple on-off control the former method and states that PID control had
   come into practical use [W550.q13].

## Example sequence of seven stages

The source prints the temperatures in °F [W548.q06]; the column in °C is a conversion by this unit. The sequence shows the
form of a program and is no target for strawberry.

| stage | °F | °C, converted | equipment that the stage calls |
|---|---|---|---|
| high heat | 60 | 15.6 | both heaters |
| low heat | 62 | 16.7 | one heater |
| set point | 65 | 18.3 | circulation fans only |
| minimum venting | 70 | 21.1 | shutters open, circulation fans, first fan at low speed |
| intermediate venting | 73 | 22.8 | first fan at high speed |
| maximum venting | 76 | 24.4 | two fans at high speed |
| evaporative cooling | 79 | 26.1 | two fans at high speed and the pad pump |

## Functions to look for in a controller

| function | purpose that the source states | ground |
|---|---|---|
| time delay between stages | prevents rapid cycling of equipment | [W548.q07] |
| temperature sensitivity of ½ to 1 °F | best control | [W548.q08] |
| aspirated sensor box | an average temperature of the house from air drawn over the sensor | [W548.q09] |
| ramping | sets the rate of change between day and night | [W548.q10] |
| override switches | control by hand for special conditions, calibration and service | [W548.q12] |
| lockout of cooling at night | disables one or more ventilation stages after dark | [W548.q13] |

## Limits

- A step controller is less sophisticated than a computer control system and costs less to install [W548.q11].
- The energy figure of 3% per 1 °F is a rule of the source without a trial, a climate or a house type [W548.q02].
- No source read states a gap or a delay between stages tested in a strawberry house.
