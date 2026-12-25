---
id: CTL_METHOD_IRRIGATION_RADIATION_WITH_FIXED_SUPPLY
type: knowledge
title: "Irrigation control: supply by radiation joined with fixed supplies, and the choice of the trigger"
status: draft
domain: control
sources: [W185, W186, W534, W537]
confidence: moderate
applies_to:
  system: [elevated-hydroponic]
  practice: [undetermined]
  cropping_type: [forcing]
  stage: [vegetative, flowering, fruiting, harvest]
  cultivar: [CV_SEOLHYANG]
  region: [jp, kr]
relations:
  related_to: [CROP_HYDROPONIC_IRRIGATION_CONTROL_BY_RADIATION_AND_MOISTURE, CROP_HYDROPONIC_IRRIGATION_VOLUME_AND_DRAINAGE, CROP_HYDROPONIC_SUPPLY_EC_BY_STAGE, ENV_WATER, CTL_METHOD_CHECKING_AND_TUNING_FROM_LOGS]
---
# Irrigation control: supply by radiation joined with fixed supplies, and the choice of the trigger

## Summary

A supply triggered by radiation alone gives too little on dull days, when the plant still takes up solution [W537.q02]. The
experiment station of Wakayama, Japan, joins one supply for each 1.5 to 1.8 MJ per m2 with three fixed supplies a day [W537.q03]; against a timer the drainage
fell, more than 80% of the nutrients were used, and the yield tended to be slightly higher [W537.q05] [W537.q06]. The unit compares this rule with the
triggers of the Korean trials.

## Uptake by the plant

1. The uptake of solution rises with the radiation of the day and lay between 40 and 300 mL per plant and day in Marihime on elevated beds
   [W537.q01].
2. A plant with more leaves than the 10 of the trial needs more solution [W537.q09].

| month | supply set in the trial, mL per plant and day | ground |
|---|---|---|
| October | 150 to 250 | [W537.q08] |
| November | 100 to 150 | [W537.q08] |
| December | 100 to 125 | [W537.q08] |
| January | 100 to 150 | [W537.q08] |
| February | 150 to 200 | [W537.q08] |
| March | 200 to 250 | [W537.q08] |
| April | 250 or more | [W537.q08] |

## Rules of supply side by side

| rule | trigger | dose per plant | guard | cultivar and country | ground |
|---|---|---|---|---|---|
| radiation with fixed supply | 1.5 to 1.8 MJ per m2, equal to 150 to 180 J per cm2 | 25 mL | 3 fixed supplies a day, 50 mL in all | Marihime, Japan | [W537.q03] |
| radiation by season | 200 J per cm2 in December and January, 150 in February and March | 40 mL | 30 minutes between two supplies | Seolhyang, Korea | [W185.q06] [W185.q05] [W185.q07] |
| radiation with moisture | 100, 150 or 250 J per cm2 | 50 mL | one forced supply below 60% substrate moisture before noon | Seolhyang, Korea | [W186.q05] [W186.q06] [W186.q07] |
| timer | 4 to 13 times a day | 25 mL | none | Marihime, Japan | [W537.q04] |

## Result in Wakayama

| comparison | timer | radiation with fixed supply | ground |
|---|---|---|---|
| yield, t per 10 a, December to April | 4.30 | 4.54, a tendency | [W537.q07] [W537.q06] |
| use of the nutrients | lower | more than 80% | [W537.q05] |

The controller for radiation costs about 200,000 to 300,000 yen per unit in Japan, as the sheet of the prefecture on research of 2023 to 2025 states,
read on 2026-12-25 [W537.q12].

## Choosing a trigger

- With a timer only: fewer supplies on a dull day, set by hand [W185.q09].
- With a radiation sensor: a trigger by radiation plus a floor of fixed supplies [W537.q02].
- With a sensor in the substrate: a forced supply below a moisture limit [W186.q07].
- The program of Yamaguchi asks for an even soil moisture in strawberry whichever trigger is used [W534.q05].

## Limits

- The Japanese sheet does not say whether the radiation was measured inside or outside the house; the Korean trials measured outside
  [W185.q05]. The thresholds are therefore not equal in effect.
- The values are for peat moss or for the substrates of the Korean trials. No source read gives a trigger by the drained volume alone.
- The Korean trials and the drainage targets stand in CROP_HYDROPONIC_IRRIGATION_CONTROL_BY_RADIATION_AND_MOISTURE and
  CROP_HYDROPONIC_IRRIGATION_VOLUME_AND_DRAINAGE.
