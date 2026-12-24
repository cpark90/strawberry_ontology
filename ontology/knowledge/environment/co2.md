---
id: ENV_CO2
type: knowledge
title: "CO2"
status: draft
domain: environment
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
---
# CO2

## Summary

CO2 applied at 900 to 1,200 ppm in the morning improves growth, promotes fruit enlargement and raises quality
[PDF1.p011.q04]. Application starts with the emergence of the second flower cluster, about 70 days after transplanting
[PDF1.p024.q04], and stops during ventilation at high temperature [PDF1.p024.q07]. Over the growing period the total yield
rises by 15% [PDF1.p024.q10] and the rate of marketable fruit is 18% higher [PDF1.p024.q11].

## Criteria

- **Concentration in the morning**: application at 900 to 1,200 ppm in the morning improves growth, promotes fruit enlargement
  and raises quality [PDF1.p011.q04].
- **Concentration by weather (early growth period)**: CO2 is applied at 1000 ppm on clear days and at 500 ppm on cloudy days
  [PDF1.p024.q03].
- **Start (early growth period)**: application starts at the emergence of the second flower cluster, about 70 days after
  transplanting [PDF1.p024.q04].
- **Duration (middle growth period)**: CO2 is applied for 2 to 3 hours, from 30 minutes after sunrise until full ventilation
  begins [PDF1.p024.q05]. When ventilation is kept low, it is applied for 3 to 4 hours [PDF1.p024.q06].
- **Duration (late growth period)**: CO2 is applied for about 2 hours a day and is stopped during ventilation at high
  temperature [PDF1.p024.q07].
- **Season (under the heading of the establishment period)**: from December to February the application promotes fruit
  enlargement and growth [PDF1.p024.q08]. The effect of application is high especially in the closed environment of winter
  [PDF1.p024.q09].

## Effect

- **Fruit weight**: the mean weight per fruit is 20 g, an increase of 3% (PDF1 p24).
- **Yield**: the total yield over the growing period rises by 15% [PDF1.p024.q10].
- **Marketable fruit**: the rate of marketable fruit is 18% higher [PDF1.p024.q11].

## Constraints and disorders

- **Ventilation after transplanting (establishment period)**: when the house is ventilated after transplanting, the effect of
  CO2 application is rather small [PDF1.p024.q12].
- **Right after the start of insulation (establishment period)**: application right after the start of insulation makes the
  stems overly luxuriant, so it is omitted [PDF1.p024.q13].
- **Natural source**: when rice-straw organic matter is applied, CO2 arises naturally from the soil and fruit enlargement goes
  well [PDF1.p023.q01].

## Management

- **Uniformity (middle growth period)**: ventilation fans make the concentration and the temperature uniform inside the house
  [PDF1.p024.q14].
- **Overwintering period**: the house is heated early in the morning and CO2 is applied [PDF1.p041.q04]. Gas injury from
  hot-air blowers and warm-air heaters is prevented [PDF1.p041.q05].

## Related features

- **Features**: `FT_CO2` (concentration in ppm) and `FT_CO2_SUPPLY` (supply in %).
- **Conditions grounded by this unit**: a low CO2 concentration read on `FT_CO2` and a low CO2 supply read on `FT_CO2_SUPPLY`.
- **Conflict with ventilation**: CO2 application conflicts with ventilation (`FT_CIRC_FAN`); during ventilation the effect falls
  and the application is stopped.

## Limits

- The statement on the mean fruit weight (20 g, an increase of 3%) has no ground id; it is cited by its page.
- The statements on December to February and on the closed environment of winter stand under the heading of the establishment
  period in the Korean file; the attribution to that heading is kept as given.
