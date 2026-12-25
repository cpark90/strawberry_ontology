---
id: ENV_CO2
type: knowledge
title: "CO2"
status: draft
domain: environment
sources: [PDF1, W320, W332, W411, W618, W623]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, jp, us, au]
relations:
  related_to: [ENV_TARGETS_CO2_ENRICHMENT, CTL_METHOD_CARBON_DIOXIDE_DOSING, ENV_PHOTOSYNTHESIS_BY_LIGHT_TEMPERATURE_AND_CO2, ENV_FAC_VENTILATION]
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

## Second sources

- **Concentration in the closed house**: in a Korean winter trial with Seolhyang the house without enrichment held 200 to
  600 ppm between 06 and 11 h and the enriched house 800 to 1,100 ppm [W623.q01]. After sunrise the concentration fell to
  210 ppm [W623.q09]. This supports the application from after sunrise [PDF1.p024.q05].
- **Yield**: the total yield rose by 17% [W623.q04], close to the 15% of the first source [PDF1.p024.q10]. The burner also
  warmed the air by 2 to 3 °C from 06 to 10 h [W623.q02], so the gain is not that of the gas alone.
- **Growth**: plant height, leaf size and weight did not differ between the two houses [W623.q03]; the first source names
  better growth [PDF1.p011.q04].
- **Fruit weight**: the mean fruit weight of 21.3 g against 20.5 g did not differ significantly, and the number of fruits
  did [W623.q05].
- **Target**: another Korean trial found 1,000 ppm best when the cost is weighed [W332.q15]; an extension resource of the
  United States names 1,000 to 1,500 ppm as the usual range [W320.q21]; a Japanese manual recommends 700 ppm by day
  [W411.q02]. The first source gives 900 to 1,200 ppm [PDF1.p011.q04]. A pooled review sets saturation at a mean of 869 ppm
  [W618.q02].
- **Cold house**: at 18 °C the leaf saturated at 600 ppm and at 29 °C at 800 ppm [W618.q07]; the review gives a
  physiological ground for warming the house before the application [PDF1.p041.q04].
- **Stop at ventilation**: the trial set ventilation at 25 °C [W623.q07]. The stop during ventilation agrees with the first
  source [PDF1.p024.q07]; during ventilation the Japanese manual holds the 400 ppm of the outside air [W411.q02].
- **Gas from a burner**: one hour of burning liquefied petroleum gas without a break raised the concentration to 3,390 ppm
  [W623.q06], and incomplete burning can produce harmful gas [W623.q08]. This agrees with the caution on gas injury of the
  first source [PDF1.p041.q05].

## Limits

- The statement on the mean fruit weight (20 g, an increase of 3%) has no ground id; it is cited by its page.
- The statements on December to February and on the closed environment of winter stand under the heading of the establishment
  period in the Korean file; the attribution to that heading is kept as given.
- The targets of the sources run from 700 ppm [W411.q02] to 1,500 ppm [W320.q21]; the countries, the houses and the weighing
  of the cost differ, and no single target is chosen.
