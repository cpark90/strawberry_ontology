---
id: CTL_ALGORITHM_SENSOR_FAULT_DETECTION
type: knowledge
title: "Detection of sensor faults and of outliers in climate data"
status: draft
domain: control
sources: [W561, W559, W551]
confidence: low
indirect: method
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [jp, kr, ec]
relations:
  related_to: [CTL_SYSTEM_SENSOR_ACCURACY_AND_CALIBRATION, CTL_ALGORITHM_MEASURES_OF_CONTROL_QUALITY, CTL_MODEL_MICROCLIMATE_PREDICTION_BY_MACHINE_LEARNING, ENV_TEMP_LIMIT, ENV_RH]
---
# Detection of sensor faults and of outliers in climate data

## Summary

Many greenhouses control each climate variable by one sensor [W561.q01], so a failed sensor misleads the control. A Japanese
agency compared three sensors per variable, dropped the one that deviated and went on with the mean of the other two
[W561.q05] [W561.q07]. The test took place in a laboratory with simulated faults of temperature and humidity sensors.

## What a sensor fault does

| fault | effect | ground |
|---|---|---|
| failed air temperature sensor in summer, vents stay closed by day | the house exceeds 40 °C and the crop takes great damage | [W561.q02] |
| worn sensor that reads too low in winter | more heating energy is used than needed | [W561.q03] |
| humidity sensor without protection from water | a report found a reading up to 4% too low after 3 months | [W561.q04] |
| mean of several sensors without a check, or a single sensor | a fault distorts the value and with it the control | [W561.q15] |

## Comparison of three sensors

1. Three sensors measure the same variable, and their mean is the measured value [W561.q16].
2. A sensor is judged faulty when the absolute difference to the others exceeds a threshold [W561.q05]: 1 °C for temperature and
   5% relative humidity in the test [W561.q06].
3. The mean of the two sound sensors replaces the value [W561.q07], and a warning lamp lights up [W561.q17].
4. The coefficient of variation of the three readings rose with the fault and serves as a sign of ageing [W561.q10]. A limit of it
   is set per type of sensor, and the sensor is replaced before its accuracy falls far [W561.q12].

In the test at 20 °C one sensor was heated, and the corrected value stayed at 20 °C [W561.q09] [W561.q14].

## Outliers in the record of a strawberry house

The data of a strawberry house in Nonsan, Korea, held errors such as a carbon dioxide reading of 5 ppm [W559.q15]. The study
removed the daily pattern and the trend, treated a rest of more than five standard deviations as an outlier [W559.q08] and filled
the gap by linear interpolation [W559.q09]. On average 3% of the records of the actuators were missing [W559.q14].

## Practice

- A sensor in a ventilated tube with an air speed of 2.5 to 5.0 m/s measures without the influence of the sun [W561.q13].
- Sensors that age alike hide their drift from a comparison; different makes or models for one variable show it better
  [W561.q11].
- A drop of voltage gave false peaks of pH in a fuzzy irrigation of strawberry [W551.q12].

## Limits

- The comparison assumes that no two sensors fail at the same time [W561.q08].
- The thresholds of 1 °C and 5% are choices of a laboratory test [W561.q06]; a point in a house with uneven climate needs its own.
- The method was not tested in a greenhouse with a crop, and the interpolation serves the training of a model and not a running
  control.
- No source read treats the detection of faults of actuators such as a vent motor or a valve.
