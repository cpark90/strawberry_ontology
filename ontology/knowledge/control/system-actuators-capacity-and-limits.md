---
id: CTL_SYSTEM_ACTUATORS_CAPACITY_AND_LIMITS
type: knowledge
title: "Actuators of the house: what each one can reach and where it stops"
status: draft
domain: control
sources: [W528, W326, W520, W525, W523, W531, W521]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [all]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [kr, us]
relations:
  related_to: [ENV_FAC_VENTILATION, ENV_FAC_HEATING, ENV_FAC_INSULATION, ENV_FAC_SHADE, ENV_CONTROL_SUMMER_HOUSE_COOLING, ENV_CONTROL_CROWN_AND_ROOT_ZONE_COOLING, CTL_SYSTEM_CONTROLLERS]
---
# Actuators of the house: what each one can reach and where it stops

## Summary

A set point is only as good as the device behind it. Evaporative cooling stops at the wet bulb temperature of the outside air, a
fan and pad house is warmer at the fan end, and an actuator either opens by position or only switches on and off. The unit gathers
the reach of the devices; the use of heating, shading and ventilation in strawberry stands in the units of the facilities.

## Two kinds of actuator

| kind | devices in the Korean standard | commands | ground |
|---|---|---|---|
| opening and closing | roof vent, side vent, thermal curtain, shade screen | forward, off, reverse | [W520.q09] |
| switching | exhaust fan, circulation fan, irrigation motor, irrigation valve, heater and cooler | on, off | [W520.q10] |

- At the highest level of the Korean standard the controller sets a vent or a screen to a position between 0 and 100 percent.
  [W520.q22]
- For good cooling a house with vents needs a controller that varies their opening. [W525.q13]
- A motor with a high starting current needs a starter or contactor that the relay of the controller switches. [W525.q07]
- A time delay between the stages keeps the equipment from switching on and off in quick succession. [W525.q10]

## Reach of the cooling devices

| device | reach | ground |
|---|---|---|
| any evaporative cooling | the wet bulb temperature is the lowest value that evaporation alone reaches | [W528.q01] |
| fan and pad, well managed | air enters at 3 to 4 °F (1.7 to 2.2 °C) above the wet bulb temperature | [W528.q02] |
| evaporative cooling, well designed and run | efficiency up to 85 percent of the difference between dry and wet bulb | [W528.q04] |
| the same at 90 °F (32.2 °C) and 50 percent humidity outside | 76.5 °F (24.7 °C) behind the pad | [W528.q05] |
| fog in Korea | up to 6 °C lower air temperature | [W326.q07] |
| circulation fan blowing vertically | 4.5 °C lower than natural ventilation, 2 °C lower than horizontal fans | [W326.q10] |
| circulation fan turned upwards together with exhaust fans | up to 6.4 °C lower | [W326.q11] |

- High-pressure fog can be run to keep the temperature and the humidity more uniform than fan and pad [W528.q06] and costs more [W528.q07].

## Limits of fan and pad

- On sunny summer days the air warms by up to 1 °F every 10 feet (about 0.6 °C per 3 m) on its way to the fans.
  [W528.q03]
- The distance from pad to fan never exceeds 200 feet (61 m). [W528.q11] The single-span strawberry house of a Korean trial is 100 m
  long. [W521.q01]
- The fans move at least one air change per minute. [W528.q10]
- The house is kept as tight as possible, since air enters through each gap instead of the pad. [W528.q08]
- A pad loses efficiency through minerals, algae and decay. [W528.q09]
- The pump stops before the last fan, so that the pad dries. [W528.q17]

## Heat pumps and energy

- An air-source heat pump halves the heating cost against oil and ordinary electric heaters. [W326.q08]
- A ground-source heat pump performs more steadily than an air-source one. [W326.q09]
- A monitoring system that shows the energy use of each device saves 10 percent of the cost of heating and cooling.
  [W326.q12]

## Heating and cooling against each other

- The cooling thermostat is set 5 to 10 °F (2.8 to 5.6 °C) above the heating thermostat. [W528.q12]
- The stages of heating and cooling do not overlap. [W531.q09]

## What Korean smart farms own

Share of 1,309 farms of protected crops in the survey of 2025: side vent opener 68.6 percent [W523.q18], circulation fan 66.0
[W523.q19], roof vent opener 63.9 [W523.q20], exhaust fan 54.5 [W523.q21], multi-layer thermal curtain 41.4
[W523.q22], carbon dioxide supply 20.1 [W523.q23] and supplemental lamps 8.8 [W523.q24].

## Limits

- The values of the fan and pad system come from Florida. The reach depends on the wet bulb
  temperature of the place and the hour; no source read measures it in a Korean strawberry house.
- The reductions of the Korean table carry no trial, no outside temperature and no crop, and are the best case where the source says
  up to.
- The survey counts farms of all protected crops, not of strawberry alone.
- No source read states the time a vent, a screen or a heater needs from the command to the effect.
