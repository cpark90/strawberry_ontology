---
id: DX_SENSOR_FAULT
type: diagnosis
title: "Fault of a climate or fertigation sensor"
status: draft
sources: [W527, W528, W529, W551, W559, W561]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [nl, kr, us]
relations:
  grounded_in: [CTL_ALGORITHM_SENSOR_FAULT_DETECTION, CTL_SYSTEM_SENSOR_ACCURACY_AND_CALIBRATION]
---
# Fault of a climate or fertigation sensor

## Summary

This diagnosis holds the conditions of a wrong reading of a sensor, to be excluded before a log anomaly is read as a plant problem, grounded in the unit of knowledge `CTL_ALGORITHM_SENSOR_FAULT_DETECTION` ([`../knowledge/control/algorithm-sensor-fault-detection.md`](../knowledge/control/algorithm-sensor-fault-detection.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Of three sensors of one variable one differs by more than a threshold, 1 °C or 5 % relative humidity in the operation test of a Japanese study [W561.q05] [W561.q06]. Requires observation (`OBS_NONNUTRIENT`).
- The coefficient of variation between the sensors rises after one of them fails [W561.q10]. Requires observation (`OBS_NONNUTRIENT`).
- A record holds an impossible value or a jump against the daily pattern [W559.q15] [W559.q08]. Requires observation (`OBS_NONNUTRIENT`).
- A drop of voltage gives false peaks of pH [W551.q12]. Requires observation (`OBS_NONNUTRIENT`).
- A humidity sensor without protection from water reads wrong after some months [W561.q04]. Requires observation (`OBS_NONNUTRIENT`).
- Humidity meters and light sensors drift and are checked against standards [W528.q13] [W529.q01]; a sensor that agrees with the standard speaks against a fault. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_NONNUTRIENT=redundant-sensors-disagree` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_NONNUTRIENT=rising-spread-between-sensors` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=implausible-value-or-spike-in-log` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=supply-voltage-drop` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=humidity-sensor-exposed-to-water` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | opposes | `obs:OBS_NONNUTRIENT=reference-check-agrees` | mean | undetermined | n/a | n/a | none | `C6` |

The ground records that state the rows: `C1` [W561.q05] [W561.q06]; `C2` [W561.q10]; `C3` [W559.q15] [W559.q08]; `C4` [W551.q12]; `C5` [W561.q04]; `C6` [W528.q13] [W529.q01].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | three sensors with a comparison, different makes, a ventilated measuring tube, a humidity check over saturated salt, scheduled calibration | [W561.q16] [W561.q11] [W561.q13] [W527.q03] [W529.q01] |

## Differential

- A comparison of three sensors singles out the one that differs [W561.q05] and misses sensors that age alike [W561.q11].

## Limits

- Sensors that age alike hide their drift from a comparison [W561.q11].
- No field study of the rate of sensor faults in strawberry houses was read.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
