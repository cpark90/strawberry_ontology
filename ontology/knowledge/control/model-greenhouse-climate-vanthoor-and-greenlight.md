---
id: CTL_MODEL_GREENHOUSE_CLIMATE_VANTHOOR_AND_GREENLIGHT
type: knowledge
title: "Greenhouse climate models of energy, vapour and carbon balance: Vanthoor and GreenLight"
status: draft
domain: control
sources: [W555, W554, W553]
confidence: low
indirect: crop
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [nl]
relations:
  related_to: [CTL_ALGORITHM_MODEL_PREDICTIVE_CONTROL, CTL_ALGORITHM_REINFORCEMENT_LEARNING, CTL_MODEL_CROP_TRANSPIRATION_STANGHELLINI_AND_PENMAN_MONTEITH, ENV_FAC_HEATING, ENV_FAC_INSULATION]
---
# Greenhouse climate models of energy, vapour and carbon balance: Vanthoor and GreenLight

## Summary

A process-based climate model computes temperature, humidity and carbon dioxide from the balances of energy, vapour and carbon
[W555.q01]. GreenLight extends the model of Vanthoor by lamps and a blackout screen and is open source [W555.q02] [W555.q03]
[W555.q12]. Against 112 days of a Dutch tomato house it met the air temperature within 1.74 to 2.04 °C and the heating
demand within 1 to 12% [W555.q06] [W555.q07] [W555.q08].

## States and inputs

| model | states | inputs | ground |
|---|---|---|---|
| Vanthoor | 13 temperatures of cover, air, screen, canopy, pipes, floor and soil layers, beside vapour and carbon dioxide | actuators from 0, no action, to 1, full capacity | [W555.q02] [W555.q04] |
| GreenLight | 4 more temperatures: top-lights, inter-lights, grow pipes, blackout screen | the same form | [W555.q03] [W555.q04] |
| GreenLight-Gym, a faster version for learning control | 28 states of climate and crop | 8 inputs, 10 weather variables, 208 parameters | [W554.q08] [W554.q17] |
| model of Van Henten as used for lettuce | 4: dry weight, carbon dioxide, temperature, humidity | carbon dioxide, ventilation, heating | [W553.q08] [W553.q03] |

## Validation of GreenLight

The crop was tomato in Bleiswijk, the Netherlands, in two compartments [W555.q05].

| quantity | high-pressure sodium lamps | light-emitting diodes | ground |
|---|---|---|---|
| root mean square error of air temperature, °C | 2.04 | 1.74 | [W555.q07] |
| root mean square error of relative humidity, % | 8.50 | 5.52 | [W555.q07] |
| root mean square error of carbon dioxide, ppm | 347 | 361 | [W555.q07] |
| heating measured, MJ/m2 | 435 | 785 | [W555.q08] |
| heating simulated, MJ/m2 | 486 | 778 | [W555.q08] |

## Use

- Such a model serves the analysis and the design of a house and the support of decisions [W555.q13].
- The heating demand of a season is met better than the humidity or the carbon dioxide at a given hour [W555.q08] [W555.q07].
- The parameters of the structure were changed to those of the house under study before use [W555.q14].

## Limits

- The model overestimated the humidity in both compartments [W555.q10].
- The error of carbon dioxide was about 34% of the mean [W555.q07]; the injection rate had not been recorded [W555.q11].
- The crop part of these models is tomato or lettuce. No source read validates one with a strawberry canopy on benches or in a
  Korean film house with water curtain or multi-layer curtains.
