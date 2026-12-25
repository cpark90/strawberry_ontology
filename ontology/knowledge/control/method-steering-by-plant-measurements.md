---
id: CTL_METHOD_STEERING_BY_PLANT_MEASUREMENTS
type: knowledge
title: "Steering the climate by plant measurements: height, leaves between clusters and the response"
status: draft
domain: control
sources: [W449, W534, W535]
confidence: moderate
applies_to:
  system: [soil-greenhouse]
  practice: [undetermined]
  cropping_type: [forcing]
  stage: [vegetative, flowering, fruiting, harvest]
  cultivar: [undetermined]
  region: [jp, nl]
relations:
  related_to: [CROP_NETHERLANDS_METHOD_PLANT_BALANCE_AND_STEERING, ENV_STAGE_CHECKLIST, ENV_CONTROL_CLIMATE_STRATEGY_BY_STAGE, CTL_METHOD_MEAN_TEMPERATURE_AND_INTEGRATION, CTL_METHOD_CHECKING_AND_TUNING_FROM_LOGS]
---
# Steering the climate by plant measurements: height, leaves between clusters and the response

## Summary

The set points follow the plant: a grower measures the vigour and the balance every one or two weeks, compares them with a target and moves
temperature, carbon dioxide, water and nitrogen [W535.q16] [W535.q21] [W535.q22]. The guide of Ibaraki, Japan, gives the targets for two cultivars. The same change
acts differently by season: a higher 24-hour mean weakens the plant in autumn and spring [W535.q21].

## What is measured

| measure | target | reading | ground |
|---|---|---|---|
| plant height at the start of harvest | Ibarakiss 15 to 20 cm, Tochiotome 20 cm | taller is more vigorous | [W535.q17] |
| leaves between two flower clusters | 4 to 5 | more leaves mean vegetative growth | [W535.q18] [W535.q19] |
| length of the third leaf at the start of harvest | held constant | a steady yield in Yamaguchi | [W534.q06] |

## How the climate answers

| to weaken the plant | to strengthen the plant | ground |
|---|---|---|
| 24-hour mean higher in autumn and spring, lower in deep winter | 24-hour mean lower in autumn and spring, higher in deep winter | [W535.q21] |
| less carbon dioxide | more carbon dioxide | [W535.q22] |
| less water and fewer supplies | more water and more supplies | [W535.q22] |
| less nitrogen | more nitrogen | [W535.q22] |

Below about 6 °C the plant hardly grows [W535.q23].

## Season of Ibarakiss as an example

| period | day temperature | ground |
|---|---|---|
| start of insulation to late December | 20 to 23 °C | [W535.q24] |
| late December to late January | 25 to 28 °C, against a standstill of growth | [W535.q24] |
| late January to late February | 23 to 25 °C | [W535.q24] |
| late February to late March | 20 to 23 °C, to restrain growth | [W535.q24] |

## Cycle

1. Every one to two weeks the data of growth, yield, climate, cost and work are read together [W535.q16].
2. The climate is judged apart for bright and for dull days [W535.q20].
3. The management is revised from these data, and the cycle starts again [W535.q16].

Dutch measures for the balance, such as a later first irrigation, stand in CROP_NETHERLANDS_METHOD_PLANT_BALANCE_AND_STEERING.

## Limits

- The targets are for Ibarakiss and Tochiotome; no source read here gives them for Seolhyang.
- The table of the answers is guidance of a prefectural centre without a trial beside it.
- No sensor known to Dutch researchers shows the division of assimilates in the plant as a destructive harvest does [W449.q12].
