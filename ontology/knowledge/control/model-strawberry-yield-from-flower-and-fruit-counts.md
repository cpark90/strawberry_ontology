---
id: CTL_MODEL_STRAWBERRY_YIELD_FROM_FLOWER_AND_FRUIT_COUNTS
type: knowledge
title: "Machine learning on flower and fruit counts of Seolhyang: a small Korean study and its limits"
status: draft
domain: control
sources: [W558]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [vegetative, flowering, fruiting]
  cultivar: [CV_SEOLHYANG]
  region: [kr]
relations:
  related_to: [CTL_MODEL_STRAWBERRY_DRY_MATTER_AND_YIELD, ENV_FLOWER_CALENDAR, ENV_TEMP_SOIL]
---
# Machine learning on flower and fruit counts of Seolhyang: a small Korean study and its limits

## Summary

A Korean study fitted a Lasso regression to the number of flowers and fruits of 18 plants of Seolhyang on three farms in Sacheon
[W558.q01] [W558.q02]. The data were too few for a separate test [W558.q04], and the study predicts counts and not weight. It
shows a method and the amount of data that is lacking; it is no tool for the forecast of a harvest.

## Method

1. The plants were measured once a week for 16 weeks, from 2019-09-23 to 2020-01-07 [W558.q03].
2. The Lasso regression penalizes the absolute size of the coefficients, so that variables of little weight drop out
   [W558.q12].
3. The model was tested by cross-validation on the same set of 120 records [W558.q04].

## Result

| rule for the number of flowers | flowers per plant | ground |
|---|---|---|
| 19.5 leaves or more, soil below 18.85 °C, shortest plant height 16.6 cm or more, shortest leaf width 7.4 cm or more | 4.14 | [W558.q05] |
| 19.5 leaves or more, soil below 18.9 °C, shortest plant height below 16.6 cm | 1.13 | [W558.q06] |

The rules describe the plants of the data; they do not show that a change of the leaf number or of the soil temperature causes
more flowers.

| quantity | predicted and actual values | ground |
|---|---|---|
| fruits, first four pairs | 7.6 and 7; 7.6 and 8; 8.3 and 9; 6.4 and 7 | [W558.q08] |
| flowers, first four pairs | 1.5 and 1; 1.9 and 2; 2.1 and 3; 1.5 and 2 | [W558.q09] |

## Limits

- The article states an error of 0.511 and 0.488 and reads it as a percent [W558.q07]. Its own table shows larger errors, for
  example 1.52 predicted against 1 flower [W558.q09], so the figure is not used here as an accuracy.
- Usable fruit data came from two of the three farms, and the study generated sample data by machine learning before the analysis
  [W558.q14].
- A yield is measured by the weight of the fruit, as the article states itself [W558.q10], and the small number of data affects
  the prediction [W558.q11].
- The article states that no standard exists for the state of growth at which the yield is best [W558.q13].
- No source read gives a validated forecast of the weekly yield of a Korean strawberry farm.
