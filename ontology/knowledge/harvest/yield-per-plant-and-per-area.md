---
id: HARV_YIELD_PER_PLANT_AND_PER_AREA
type: knowledge
title: "Yield per plant and per area of greenhouse strawberries in Korea"
status: draft
domain: harvest
sources: [W251, W252, W253, W286, W987]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [all]
  cropping_type: [forcing]
  stage: [harvest]
  cultivar: [undetermined]
  region: [kr]
relations:
  related_to: [HARV_FLOWER_CLUSTER_SEQUENCE_AND_FRUIT_LOAD, CROP_PLANTING_DENSITY, CV_SEOLHYANG, MKT_LABOR_HOURS_BY_WORK_STEP, HARV_PICKING_RATE_AND_MISSED_FRUIT, MKT_AREA_PRODUCTION_AND_YIELD_KOREA]
---
# Yield per plant and per area of greenhouse strawberries in Korea

## Summary

The income survey of the Rural Development Administration of Korea states the yield of greenhouse strawberries per 10 a
and per crop for soil culture and for hydroponic culture, together with the price and the income. One Korean trial states
the yield per plant of the cultivar Seolhyang over its first four flower clusters. The unit holds both, each with its
year, and the national area and production that the same agency states.

## Yield per 10 a in the income survey

The figures are those of the page of farm income information of the portal Nongsaro, read 2026-12-25, for the whole
country and the year the page labels 2025. The unit of the table is one crop a year on 10 a [W253.q01], and its columns
are gross receipts, yield, price, operating cost and income [W253.q02].

| crop item of the survey | yield (kg per 10 a) | price (won per kg) | gross receipts (won) | operating cost (won) | income (won) | source |
|---|---|---|---|---|---|---|
| greenhouse strawberry, soil culture | 3,323 | 9,276 | 30,820,372 | 18,225,867 | 12,594,504 | [W253.q03] |
| greenhouse strawberry, hydroponic culture | 3,844 | 10,622 | 40,830,905 | 24,414,176 | 16,416,729 | [W253.q04] |

## Yield per plant in one trial

- Seolhyang in forcing culture on elevated hydroponic benches gave 572.3 g per plant from its first four clusters without
  flower thinning, and 531.9 g, 487.1 g and 438.6 g at fruit loads of 30, 25 and 20 fruit per plant [W251.q08].
- The share of fruit of 20 g or more was 40.1 % without thinning and 64 % at the load of 20 fruit [W251.q09].
- The trial picked the four clusters over about 5 months [W251.q16].

## National area and production

- The agency stated in 2020 an area of about 6,000 ha and a production of 200,000 t a year for Korea [W252.q01].
  The official statistic counts 5,683 ha and 163,646 t for 2020 [W286.q14].
- Elevated hydroponic culture has a harvest period that is more than a month longer than that of soil culture, and a
  higher productivity [W252.q05].

## Second sources

### What is known of the yield by month

- No source read states the yield of a forcing crop by month. The Ministry of Agriculture, Food and Rural Affairs of Korea
  states the shipment of the whole country as the daily mean of the arrivals at the markets: 100 t a day in December 2024
  against 108 t a day in December 2025, 8.6 percent more [W987.q06] [W987.q01], and January 2026 was forecast 2.5 percent
  above January 2025 [W987.q02].
- The shape of the curve inside the season follows the clusters. The ministry states that production falls for a time at
  each change from one flower cluster to the next [W987.q07] and that the shipment comes into full flow again after the
  middle of January, when the second flower cluster is shipped [W987.q05]. The sequence and the interval of the clusters
  stand in the unit HARV_FLOWER_CLUSTER_SEQUENCE_AND_FRUIT_LOAD, and the fall of the price that follows the rise of volume
  stands in the unit MKT_WHOLESALE_PRICE_THROUGH_THE_SEASON.

## Limits

- The shipment figures of [W987] are the daily mean of the arrivals at the markets of the whole country and no yield per
  10 a; the value for January is a forecast, and the release names no cultivar and no region. No source read states a
  monthly shipment curve of a forcing crop in kilograms per plant or per area.
- The page of [W253] labels its year 2025 and its source the 2025 collection of farm income data; the page does not say
  in which season the surveyed crop was grown, and it names no cultivar and no planting density.
- The page of [W253] shows no value for the items forcing strawberry and semi-forcing strawberry in 2024 and 2025; a
  yield by cropping type is therefore not stated by a source read.
- The yield per plant of [W251] covers the first four clusters of one season and one site; it is no yield of a whole
  season, and the trial does not convert it to an area.
- The labor hours per 10 a and the share of harvest in them stand in the unit MKT_LABOR_HOURS_BY_WORK_STEP.
- A price and an income are dated market facts of the survey year and are read again after the cycle of the source.
- The production of 200,000 t is a round figure of a magazine page [W252.q01] and stands about 22 percent above the statistic of 2020 [W286.q14], computed here. The statistic is used where
  a number is needed.
