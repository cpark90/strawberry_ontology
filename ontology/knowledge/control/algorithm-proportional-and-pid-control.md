---
id: CTL_ALGORITHM_PROPORTIONAL_AND_PID_CONTROL
type: knowledge
title: "Proportional band, PI and PID control of ventilation and heating"
status: draft
domain: control
sources: [W549, W550, W552]
confidence: low
indirect: crop
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, es]
relations:
  related_to: [CTL_METHOD_VENTILATION_CONTROL, CTL_ALGORITHM_ON_OFF_AND_STEP_CONTROL, CTL_ALGORITHM_FUZZY_CONTROL, CTL_ALGORITHM_TEMPERATURE_AND_HUMIDITY_DECOUPLING, CTL_ALGORITHM_MEASURES_OF_CONTROL_QUALITY, CTL_ALGORITHM_MODEL_PREDICTIVE_CONTROL, ENV_FAC_VENTILATION, ENV_CONTROL_VENTILATION_AND_DEHUMIDIFICATION]
---
# Proportional band, PI and PID control of ventilation and heating

## Summary

A proportional controller moves an actuator in proportion to the deviation from the set point; the integral and the derivative
term add the past deviation and its change. The proportional band is the usual logic of commercial greenhouse controllers
[W552.q12], and a Korean strawberry farm ventilated by it [W552.q07]. A PID control with fixed gains held a Korean glasshouse within 2.2 °C of
the set point but moved the vents more than a fuzzy control did [W550.q03] [W550.q04].

## Proportional band of a vent

1. The band turns the excess over the desired temperature into an opening angle of the window [W552.q07].
2. The controller of the Korean strawberry farm computed the opening in percent from a ventilation load, which it derived from
   the outside temperature, the wind direction, the wind speed and the solar radiation by linear coefficients [W552.q03].
3. Such logic asks the grower for many settings, which is not easy [W552.q12].
4. In the strawberry house the linear rule opened several windows on the sharp rise after sunrise [W552.q16], and the cold air
   that entered made the temperature fall sharply between 6 and 7 o'clock [W552.q18].

## PID in its step form

The Korean trial computed the change of the vent opening at step k from the control error E, the inside temperature minus the
set temperature [W550.q06]:

`ΔU(k) = Kp{E(k) − E(k−1)} + KI·E(k) + KD{E(k) − 2E(k−1) + E(k−2)}`

| element | value in the trial | ground |
|---|---|---|
| house | single-span glasshouse, 9.4 m by 24 m, ridge 5.5 m | [W550.q05] |
| gains after tuning in the field | Kp 0.0194, KI 0.0479, KD 0.0338 | [W550.q07] |
| control period | 3 minutes, in which 65% of the fall of temperature was reached | [W550.q17] |
| order of the vents | roof vent first, side vent after the roof vent is fully open; closing in the reverse order | [W550.q14] |

The gains belong to that house and its vents. The article states that the gains need adjustment with the force and the direction
of the wind [W550.q12], and that the PID control opened too far and moved back and forth when the difference between inside and
outside was large [W550.q11].

## PI for heating and dehumidification

A simulation for a house of 877 m2 in Almería, Spain, shows the steps of a tuning by model [W549.q04] [W549.q05].

1. Step tests of each actuator give a gain, a time constant and a dead time; for the heating pipes on air temperature they were
   0.07455 °C per °C, 720 s and 180 s [W549.q20].
2. The lambda method with λ of 0.3 times the open-loop time constant gives the gains [W549.q11].
3. The results were a gain of 24.39 °C per °C and an integral time of 720 s for the pipes, and −14.96% per % and 771.9 s for the
   dehumidifier [W549.q12].

## Windup, cascade and feedforward

| element | what it does | ground |
|---|---|---|
| anti-windup | accounts for the operating limits of an actuator; the tracking constant was the square root of the integral time | [W549.q13] |
| cascade | an inner loop opened the three-way valve to reach a desired water temperature of the pipes, and the outer loop set that temperature | [W549.q07] |
| feedforward from the weather | left out for the night, since the outside variables change slowly and the feedback compensates them | [W549.q14] |

## Limits

- The models of the Spanish house have to be identified again at intervals, since the climate can change every few weeks and with
  it the gains of the controller [W549.q18].
- A Korean study states that PID is hard to apply in a greenhouse, since its coefficients must be tuned [W552.q15].
- The PID trial names no crop, and the PI study is a simulation; neither gives gains for a strawberry house.
- The Korean article reports from a book of 1996 that Dutch greenhouses adjust the gains by the wind speed and the difference
  between inside and outside temperature, which prevents frequent movements of the vents [W550.q22]. No trial of such an
  adjustment was read.
