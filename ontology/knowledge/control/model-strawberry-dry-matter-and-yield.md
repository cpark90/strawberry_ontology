---
id: CTL_MODEL_STRAWBERRY_DRY_MATTER_AND_YIELD
type: knowledge
title: "Dry matter model of strawberry growth and yield in forcing culture"
status: draft
domain: control
sources: [W557]
confidence: moderate
applies_to:
  system: [elevated-hydroponic]
  practice: [undetermined]
  cropping_type: [forcing]
  stage: [vegetative, flowering, fruiting, harvest]
  cultivar: [undetermined]
  region: [jp]
relations:
  related_to: [CTL_MODEL_STRAWBERRY_YIELD_FROM_FLOWER_AND_FRUIT_COUNTS, ENV_FLOWER_CALENDAR, ENV_TARGETS_DAILY_LIGHT_INTEGRAL, ENV_CO2]
---
# Dry matter model of strawberry growth and yield in forcing culture

## Summary

A Japanese model computes the yield of strawberry from the light that the leaves intercept, the temperature sum and the date of
the first flower of each inflorescence [W557.q01]. With the cultivar Benihoppe in a real greenhouse it met the cumulative yield of
two seasons with a relative error of 0.11 to 0.15 [W557.q11] [W557.q12]. It overestimated the yield in December and April, the
start and the end of harvest [W557.q13].

## Inputs

| input | how it was obtained | ground |
|---|---|---|
| mean daily temperature and solar radiation in the house | measured in the house | [W557.q23] |
| date of the first flower of each inflorescence | recorded two to three times a week | [W557.q19] |
| leaf area index, or the light-intercepting leaf area from pictures | destructive samples of 2 to 4 plants at set stages of growth, or a web camera 1.2 m above the plants once a week | [W557.q24] [W557.q16] |

## Equations

1. Growth by light: `PAR = 0.5·Sr`, `I = PAR·(1 − exp(−k·LAI))` or `I = PAR·iLAI`, `ΔDM = I·LUE`, summed over the days [W557.q03].
2. Growth of a fruit cluster by temperature: `RFG = 1/(1 + 4615.91·exp(−0.011·TF))`, where TF is the temperature sum since the
   first flower [W557.q04].
3. Share of the fruit: `AF = GS/(VS + GS)`, the sink strength of the clusters against that of the leaves, crown and stalks
   [W557.q05]. The sinks follow the growth increments of the leaves and the clusters on that day [W557.q18].
4. Yield: the dry weight of each cluster divided by the dry matter content, summed, times the plant density [W557.q06].

| parameter | value for Benihoppe | ground |
|---|---|---|
| light extinction coefficient k | 0.85 | [W557.q07] |
| light use efficiency LUE | 2.75 g/MJ | [W557.q07] |
| dry matter content of the fruit | 0.10 g/g | [W557.q07] |
| plant density | 7.05 plants/m2 | [W557.q07] |
| expected final weight of a fruit cluster | 250 g fresh, 25 g dry | [W557.q08] |
| temperature sum between two leaves | 160 °C | [W557.q09] |

The temperature sum adds the daily mean temperatures without a base temperature [W557.q22]. By equation 2 a cluster
reaches half of its yield at a sum of about 767 °C from the first flower, which is about 51 days at a mean of 15 °C; both figures
are computed by this unit from the printed constants [W557.q04].

## Validation

| season and leaf input | R2 | relative error | error, kg/m2 | ground |
|---|---|---|---|---|
| 2021 to 2022, camera | 0.97 | 0.14 | 0.23 | [W557.q11] |
| 2021 to 2022, destructive | 0.99 | 0.11 | 0.18 | [W557.q11] |
| 2022 to 2023, destructive | 0.99 | 0.15 | 0.20 | [W557.q12] |

Of the new dry matter 0.54 went to the fruit from flowering to the start of the first harvest, and 0.80 during the harvests of
the second and third cluster [W557.q17].

## Limits

- The model was built and validated with one June-bearing cultivar at one place, with two seasons of validation [W557.q02]
  [W557.q10]. The parameters can differ between cultivars [W557.q15]; no source read gives them for Seolhyang.
- The light use efficiency is a constant for a carbon dioxide concentration of 400 ppm, so the model does not show the effect of
  enrichment [W557.q14].
- The daily mean stayed between 9.8 and 25.5 °C [W557.q20], in a house ventilated from 25 °C and heated below 6 °C [W557.q21]; the
  model holds no response to temperatures beyond the optimum.
- The date of flowering is an input and not a prediction, and a high fit of a cumulative curve hides errors of single weeks.
