---
id: CTL_MODEL_MICROCLIMATE_PREDICTION_BY_MACHINE_LEARNING
type: knowledge
title: "Prediction of temperature, humidity and carbon dioxide in strawberry houses by machine learning"
status: draft
domain: control
sources: [W559, W552]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  related_to: [CTL_ALGORITHM_MODEL_PREDICTIVE_CONTROL, CTL_ALGORITHM_SENSOR_FAULT_DETECTION, CTL_ALGORITHM_MEASURES_OF_CONTROL_QUALITY, ENV_RH, ENV_CO2]
---
# Prediction of temperature, humidity and carbon dioxide in strawberry houses by machine learning

## Summary

Two Korean studies predicted the climate of real strawberry houses from sensor and actuator records. A network for a house in
Nonsan predicted three hours ahead with an error of 1.4 °C, 2.73% relative humidity and 43.54 ppm carbon dioxide [W559.q04]
[W559.q05]; another predicted the temperature 30 minutes ahead with an error of 0.78 °C [W552.q05] [W552.q08]. The horizons and
the seasons differ, so the errors do not rank the methods.

## The two models

| element | three hours ahead | 30 minutes ahead | ground |
|---|---|---|---|
| data | one season, 2023-09-21 to 2024-04-26 | March to May 2018 | [W559.q01] [W552.q14] |
| interval | hourly values | undetermined | [W559.q02] |
| inputs | 45 features: inside climate, weather, vents and curtains, time | 15: sensors and history of the controller | [W559.q03] [W559.q17] [W552.q17] |
| length of the past used | 24 hours was best | undetermined | [W559.q07] |
| output | temperature, humidity, carbon dioxide, each with its uncertainty | temperature | [W559.q05] [W552.q05] |
| use | prediction only | vent control in a field test | [W559.q05] [W552.q10] |

## What a user can take from it

1. The inside climate of the past hours weighs most in the prediction, before the weather and the actuators [W559.q13].
2. A prediction with an interval says when not to trust it: about 91% of the temperatures, 89% of the humidities and 90% of the
   carbon dioxide values fell into the interval of 90% [W559.q06] [W559.q12].
3. The uncertainty grew where the data were few [W559.q11].
4. Records of the vents and the curtains have to be stored with the climate; both studies used the state of the actuators as inputs
   [W559.q17] [W552.q17].

## Limits

- The model for three hours used one season in one region, and its authors state that its use for other houses, seasons and crops
  is limited [W559.q10].
- Its samples were shuffled before the split into training and test; the authors judge that this limits the leakage between the
  two [W559.q16]. An error for a new season is not reported.
- The model for 30 minutes learned from spring data only [W552.q14]; no source read tests it in winter, and its
  authors claim better control only for the house of the training [W552.q20].
