---
id: CTL_SYSTEM_ALARMS_STANDBY_POWER_AND_MAINTENANCE
type: knowledge
title: "Alarms, standby power and maintenance of the control system"
status: draft
domain: control
sources: [W526, W531, W196, W525, W520, W523, W836, W837, W850]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [all]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [us, kr, jp, ca]
relations:
  related_to: [CTL_SYSTEM_CONTROLLERS, CTL_SYSTEM_SENSOR_ACCURACY_AND_CALIBRATION, ENV_FAC_HEATING, ENV_FAC_INSULATION, ENV_CONTROL_HEATING_FAILURE_AND_COLD_EVENT]
---
# Alarms, standby power and maintenance of the control system

## Summary

An automatic house fails with its power. The extension service of Florida states what a standby generator has to carry, how it is
tested and which alarm reports a failure; the Korean guide asks for a controller that calls the grower and for a board above the
water. The checklist of Florida asks for a yearly inspection before the heating season.

## Alarm

- A device tells the grower at home that the power is off. [W526.q12]
- On a three-phase supply the alarm watches all three phases. [W526.q13]
- The controller sends an alarm in an emergency. [W196.q07] A step controller can be connected to an alarm.
  [W525.q16]
- The Korean standards report a fault and leave open what follows: the switch to another node and the handling of missing data are not
  laid down. [W520.q32]

## Size of the generator

- Not all equipment needs standby power; the essential part is chosen first. [W526.q01]
- The capacity is about three times the wattage of the largest motor to be started [W526.q03], or at least 2 kW for each
  horsepower [W526.q02].
- A motor draws two to seven times its running current at the start. [W526.q04] A single-phase motor of 1 horsepower needs
  4,000 W to start and 1,000 W to run. [W526.q06]
- The largest motor starts first. [W526.q05] Time delay relays start the motors one after the other, which allows a smaller
  generator. [W526.q08]
- A system is fully automatic where the critical equipment cannot be without power for more than a short time. [W526.q07]
- A generator on a tractor needs two horsepower for each kilowatt. [W526.q09]

## Safety

- An approved double-throw switch moves the load to the generator. [W526.q14] A professional electrician wires the unit and the
  switch. [W526.q17]
- Exhaust fumes harm plants and people and are led outside. [W526.q15]
- The distribution board hangs 100 to 180 cm above the floor. [W196.q08]

## Checks

| part | check | interval | ground |
|---|---|---|---|
| generator | start it; recharge the battery | at least monthly, by one document | [W526.q10] |
| generator | start and run it | weekly, by another | [W531.q02] |
| automatic transfer switch | test it | weekly | [W526.q11] |
| generator fuel | drain and refill the tank | yearly, before the heating season | [W531.q03] [W531.q01] |
| alarm | test its operation | frequently, by one document | [W526.q16] |
| alarm | test its operation | yearly, before the heating season, by another | [W531.q04] [W531.q01] |
| vents | test for free movement | yearly, before the heating season | [W531.q05] [W531.q01] |
| thermal curtain | run a complete cycle; check that the seals close | yearly, before the heating season | [W531.q06] [W531.q07] [W531.q01] |
| forced-air heater | check the heat exchanger for cracks and soot, and the supply of outside air | yearly, before the heating season | [W531.q12] [W531.q13] [W531.q01] |
| thermostat | compare with a thermometer; check that it stands at plant level | yearly, before the heating season | [W531.q08] [W531.q10] [W531.q01] |

In Korea the cost of maintenance is the difficulty that farms with an integrated control system name most often, 26.5 percent of
756 farms. [W523.q25]

## Power cut in winter: steps from Japan

1. Before the event the grower lists the devices that stop without power [W837.q05] and secures power and auxiliary heaters [W836.q04].
2. The generator carries three times the rated power of a motor, since the start draws more [W837.q04]. This agrees with Florida [W526.q03].
3. The generator starts as soon as the outage is confirmed, and the settings of the controller are checked, since the controller can return to its
   initial state [W836.q10].
4. In hydroponics a tank holds water, and a generator or an engine pump supplies it [W837.q06].
5. Doors open as little as possible [W837.q07], and after the power returns each device is checked [W837.q09].

A frost alarm stands in the low spot where the air is coldest: a weather station at shoulder height reads two to three degrees warmer than the
crop [W850.q05].

## Limits

- The two documents on the generator are of the same publisher and differ: at least once a month [W526.q10] and weekly
  [W531.q02]. Both intervals stand; the first also asks for a weekly test of the transfer switch.
- The starting power is for single-phase motors at 120 and 240 V in the United States; no source read states them for
  Korea.
- No source read measured how long a strawberry house stays above a harmful temperature after the heating fails; the unit
  ENV_CONTROL_HEATING_FAILURE_AND_COLD_EVENT holds the nearest values.
- No Korean official source on standby power for a strawberry house was found.
