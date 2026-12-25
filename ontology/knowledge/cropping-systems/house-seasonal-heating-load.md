---
id: CROP_HOUSE_SEASONAL_HEATING_LOAD
type: knowledge
title: "Estimating the heat a plastic house needs over a season"
status: draft
domain: cropping-systems
sources: [W173, W706]
confidence: low
indirect: crop
applies_to:
  system: [undetermined]
  practice: [all]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  related_to: [CROP_WATER_CURTAIN_HEATING, ENV_HEATING_ENERGY_BY_SYSTEM, ENV_FAC_HEATING, ENV_FAC_INSULATION]
---
# Estimating the heat a plastic house needs over a season

## Summary

The heat a plastic house needs over a month or a season follows from four quantities: the area of its cover, a heat coefficient of the cover with its curtains, the degree-hours between the set temperature and the outside air, and a factor for the sun. A Korean study measured the factor in three houses at 0.64 to 0.85 and met the measured heat of a fourth house within 5 %. This unit states the method, the factor by hours of sunshine and one worked case.

## Method

1. The heat loss through the cover, through leaks and into the ground is taken together in one mean coefficient per area of cover [W706.q02].
2. The degree-hours are the sum over the hours of the difference between the set temperature and the outside temperature [W706.q03].
3. The sun covers part of the need of the day. The share that remains, the reduction factor, was 0.64 to 0.85 and falls in a straight line with the hours of sunshine [W706.q01].
4. The heat load is the product of the coefficient, the area of the cover, the degree-hours and the adjustment factor of the table below, after the degree-day method of the agricultural engineers of the United States [W706.q18].

| mean sunshine per day | reduction factor | adjustment factor, with 3,600 seconds per hour included | ground |
|---|---|---|---|
| 3.0 h | 0.84 | 3,020 | [W706.q04] |
| 4.5 h | 0.78 | 2,820 | [W706.q05] |
| 6.0 h | 0.73 | 2,620 | [W706.q06] |
| 7.5 h | 0.67 | 2,420 | [W706.q07] |
| 9.0 h | 0.62 | 2,220 | [W706.q08] |

5. For the load of a whole year the mean factor of 0.75 serves; for a single month or a place with other sunshine the factor of the table is used [W706.q09].
6. With the coefficient in W per square metre and °C and the adjustment factor of the last column, the result stands in joules.

## A worked case

The test house with three spans at Cheonan had two aluminium screens; its mean coefficient was 3.42, in W per square metre and °C [W706.q15] [W706.q17].

| period | sunshine per day | degree-hours | heat measured | heat estimated | error | ground |
|---|---|---|---|---|---|---|
| January | 4.5 h | 11,800 °C h | 479 GJ | 484 GJ | 1.2 % | [W706.q13] |
| January to March | 6.0 h | 28,399 °C h | 1,122 GJ | 1,083 GJ | -3.5 % | [W706.q14] |

The method met the monthly heat of this house with an error of 1.2 to 5.0 % [W706.q10].

## What the method shows a strawberry grower

1. The set temperature acts through the degree-hours, the curtain through the coefficient, and the two multiply.
2. Wind raises the load: the house on reclaimed land by the sea at Buan needed more heat than the others [W706.q11].
3. The water curtain works on the same loss: most of its heat goes to check the loss of the house [W173.q03].

## Limits

- The four houses grew tomato on substrate with hot-water heating [W706.q12]. Their mean night temperature was 13.5 to 17.2 °C [W706.q16], against 8 to 10.3 °C in a strawberry house under a water curtain [W173.q10], so the values of heat are no values of a strawberry house. The method itself names no crop.
- The coefficient of 3.42 holds for one house with two aluminium screens. No source read gives the coefficient of a strawberry house with a multi-layer curtain or a water curtain.
- The symbols and units of the equations were lost when the source was read; the product in step 4 and the unit of the coefficient follow from the words of the method and from the size of the adjustment factor.
- The statement on set temperature and curtain is a reading of the method by the author of this unit.
