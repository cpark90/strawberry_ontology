---
id: CTL_ALGORITHM_FUZZY_CONTROL
type: knowledge
title: "Fuzzy control of vents and of irrigation, with a strawberry case"
status: draft
domain: control
sources: [W550, W551]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, ec]
relations:
  related_to: [CTL_ALGORITHM_PROPORTIONAL_AND_PID_CONTROL, CTL_ALGORITHM_RULE_BASED_CONTROL, CTL_ALGORITHM_MEASURES_OF_CONTROL_QUALITY, CROP_HYDROPONIC_IRRIGATION_CONTROL_BY_RADIATION_AND_MOISTURE, ENV_FAC_VENTILATION]
---
# Fuzzy control of vents and of irrigation, with a strawberry case

## Summary

Fuzzy control turns measured values into degrees such as `small` or `big`, applies if-then rules of experts and turns the result
back into an action [W551.q01] [W551.q13]. In a Korean glasshouse a fuzzy vent control kept the error below 1.3 °C against 2.2 °C
for a PID control, with half the number of vent movements [W550.q03] [W550.q04]. In Ecuador the authors saw more foliage
and larger fruit of hydroponic strawberry under a fuzzy irrigation than under a timer, without a number for either [W551.q11].

## Vent control in a Korean glasshouse

| element | choice | ground |
|---|---|---|
| inputs | the control error and the change of the inside temperature within the control period | [W550.q01] |
| output | the change of the vent opening | [W550.q01] |
| ranges | error up to 3 times and change up to 1.5 times the target error; at most 30% of the full opening per step | [W550.q02] |
| rules | 19 | [W550.q18] |
| control period | 3 minutes | [W550.q17] |

The wind, its direction and the difference to the outside act on the speed at which the inside temperature changes [W550.q21], so
the change stands for them and one inside temperature sensor suffices [W550.q20]. A step that opens too far makes the temperature swing, which is the ground of the cap of 30% [W550.q08].

| run | settling time, min | error in steady state, °C | ground |
|---|---|---|---|
| fuzzy, four runs | 6.4, 16.9, 10.1, 18.3 | 0.6, 0.8, 1.1, 1.3 | [W550.q09] |
| PID, three runs in the table | 14.8, 4.2, 8.3 | 1.0, 2.2, 1.6 | [W550.q09] |

The accumulated movement of the vents was 0.4 times, the number of movements 0.5 times and the number of reversals 0.3 times that
of the PID control [W550.q04]. The fuzzy control took longer to settle and had the smaller error in steady state [W550.q24].

## Irrigation of hydroponic strawberry in Ecuador

| element | controller 1 | controller 2 | ground |
|---|---|---|---|
| inputs | substrate humidity, substrate temperature, air temperature | electrical conductivity and pH | [W551.q05] [W551.q06] |
| output | duration of the irrigation with nutrients | duration of the irrigation with plain water | [W551.q05] [W551.q06] |
| rules | 75 | 20 | [W551.q07] [W551.q08] |
| worked case | air 26 °C, substrate 27 °C, sensor value 663: 502 s | 1,113 µS/cm and pH 5.2: 310 s | [W551.q09] [W551.q10] |

The cultivar was San Andreas [W551.q02]. Two containers had a timer and two the fuzzy control [W551.q04].

## Limits

- The Korean trial took place at an outside temperature of 15 to 23 °C, with four runs per control, and names no crop
  [W550.q16]. The table of settling times prints three runs of the PID control [W550.q09].
- The strawberry case stood in one house of 4 m by 4 m with two containers per treatment [W551.q03] [W551.q04]; the article
  prints no yield, no water use and no statistical test.
- The substrate humidity of the strawberry case is a raw sensor value and not a water content, and the irrigation times hold for
  its pump and its containers [W551.q09].
- Voltage drops of the pH sensor caused peaks in the record, so a rule on pH needs a filtered input [W551.q12].
