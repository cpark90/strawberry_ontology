---
id: CTL_ALGORITHM_MEASURES_OF_CONTROL_QUALITY
type: knowledge
title: "Measures of control quality: error, settling time, actuator movement and coverage"
status: draft
domain: control
sources: [W549, W550, W552, W555, W559]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, es, nl]
relations:
  related_to: [CTL_ALGORITHM_PROPORTIONAL_AND_PID_CONTROL, CTL_ALGORITHM_FUZZY_CONTROL, CTL_ALGORITHM_MODEL_PREDICTIVE_CONTROL, CTL_ALGORITHM_SENSOR_FAULT_DETECTION]
---
# Measures of control quality: error, settling time, actuator movement and coverage

## Summary

A control is judged by how far the climate stays from the set point, how fast it settles and how much the actuators move. The
sources read use different measures, so their figures compare only within one study. In a Korean trial two controls with a similar
course of temperature [W550.q25] differed by more than half in the accumulated movement of the vents [W550.q04], which shows that the error alone does not
suffice.

## Measures

| measure | meaning | example | ground |
|---|---|---|---|
| root mean square error to the target | typical deviation, with large deviations weighted more | 2.45 °C against 3.01 °C in two strawberry houses in Korea, six days in May | [W552.q10] |
| integral of the absolute error | deviation summed over time | summed from 18:00 to 10:30 for a simulated night | [W549.q22] |
| error in steady state | deviation after the control has settled | 0.6 to 1.3 °C for a fuzzy and 1.0 to 2.2 °C for a PID vent control | [W550.q09] |
| settling time | time until the change within a control period stays within 1 °C | 4.2 to 18.3 minutes in the same trial | [W550.q19] [W550.q09] |
| number of movements, reversals and accumulated movement of a vent | energy and service life of the actuator | 9.2 movements, 2.7 reversals and 40.7% of accumulated opening on average for the fuzzy control in steady state | [W550.q23] [W550.q10] |
| relative root mean square error | error of a model against the mean of the measured value | 10% or less counts as a good fit of a greenhouse model | [W555.q09] |
| coverage at 90% | share of the observed values within the predicted interval of 90% | 0.914 for temperature in a strawberry house; a value close to 0.90 shows a true interval | [W559.q12] [W559.q06] [W559.q18] |

## How to compare two controls on a farm

1. The same quantity is measured in the same period; the Korean trial counted the movements over 60 minutes from the start of the
   control [W550.q15] and alternated the two controls under like weather [W550.q16].
2. The movements of the vents are read beside the error: a finer control of six windows in a strawberry house moved them more
   often [W552.q11], while a fuzzy control of a glasshouse moved them less [W550.q04].
3. The error of a prediction and the error of a control are kept apart: a model with an error of 0.78 °C [W552.q08] gave a control
   with an error of 2.45 °C [W552.q10].

## Limits

- None of the figures is a limit value for strawberry; no source read states which deviation costs yield or quality.
- The errors of the studies hold for their own set points, weather and lengths.
