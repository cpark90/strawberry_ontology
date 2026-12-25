---
id: ENV_FLOWER_INDUCTION
type: knowledge
title: "Flower induction"
status: draft
domain: environment
sources: [PDF1, W147, W323, W333, W628, W629]
agreement: [PDF1, W333]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [flower-induction]
  cultivar: [undetermined]
  region: [kr, jp]
relations:
  related_to: [BOT_FLOWER_INDUCTION, PROP_FLOWER_BUD_INDUCTION, ENV_FLOWER_CALENDAR, ENV_NURSERY, ENV_RIPENING_TIME_AND_FRUIT_WEIGHT_BY_TEMPERATURE]
---
# Flower induction

## Summary

The strawberry grows vegetatively at high temperature and differentiates flower buds under low temperature and short days
[PDF1.p001.q07]. High temperature, long days, early transplanting and excess nitrogen delay the differentiation
[PDF1.p011.q10] [PDF1.p035.q14]. The second flower cluster differentiates in September, so a state of low temperature, short
days and low nitrogen has to be created [PDF1.p006.q21].

## Criteria for induction

- **Adaptation to temperature**: the strawberry grows vegetatively at high temperature and differentiates flower buds under
  low temperature and short days [PDF1.p001.q07].
- **Successive flower clusters**: flower bud differentiation has to be achieved properly under low temperature and short days
  for successive flower clusters to come out [PDF1.p002.q07].
- **Nursery conditions**: the flower buds differentiate under the low-temperature, short-day conditions of seedling raising
  [PDF1.p037.q03].
- **Second flower cluster**: the second flower cluster differentiates in September, so a state of low temperature, short days
  and low nitrogen has to be created [PDF1.p006.q21].
- **Separate induction**: the first and the second flower cluster arise under separate low temperature and short days
  [PDF1.p035.q13].
- **Accumulated temperature**: from flowering to maturity an accumulated temperature of 600 to 1000 °C is needed, and the
  fruit is harvested about 40 days after flowering [PDF1.p037.q04].

## Conditions that delay differentiation

- **High temperature**: when vegetative growth increases under high temperature, flower bud differentiation is delayed too
  [PDF1.p011.q09].
- **High temperature and long days**: under high temperature and long days the daughter plants overgrow and flower bud
  differentiation is delayed [PDF1.p011.q10].
- **Second flower cluster**: the delay of differentiation of the second flower cluster comes from early transplanting at high
  temperature and from excess nitrogen [PDF1.p035.q14].
- **Early transplanting**: early transplanting in late August is bad for the flower bud differentiation and the bud emergence
  of the first flower cluster, so it is avoided [PDF1.p006.q20].

## Management

- **Shading of the field**: the transplanting field has to be shaded beforehand so that the soil temperature is as low as
  possible [PDF1.p006.q24].
- **Start of insulation**: when insulation starts early, the differentiation of the second flower cluster is delayed
  [PDF1.p032.q07].

## Related features

- **Temperature and day length**: temperature (`FT_DAYTEMP`, `FT_NIGHTTEMP`, `FT_RT`) together with day length (light).
- **Low nitrogen**: low nitrogen relates to `FT_REC` and `FT_NUTRIENT`.
- **Growth deltas**: the growth delta features (`FT_DCROWN`, `FT_DLEAF`) are linked to the emergence of the flower clusters.

## Second sources

- **Temperature and day length in numbers**: a Korean research article cites 10 to 20 °C and a day of 8 hours as the optimum
  of flower bud differentiation [W333.q05]. A national manual names nights of 10 to 24 °C [W147.q42] and a day of 8 hours
  [W147.q41]. The first source names low temperature and short days without a number [PDF1.p001.q07].
- **Nitrogen**: the less nitrogen in the plant, the better the differentiation [W147.q43]. This agrees with the first source
  [PDF1.p035.q14].
- **Measures in the nursery**: the night is lowered to 24 °C or below [W147.q38], the nitrogen in the plant is lowered and a
  shade of 30 to 50% is put on [W147.q40].
- **Insulation**: at its start the day stays below 30 °C and the night below 13 °C, because the next cluster is
  differentiating [W323.q02]. This agrees with the delay by early insulation [PDF1.p032.q07] and adds the numbers.
- **Accumulated temperature to ripeness**: Japanese sheets name a base: about 245 °C above 7 °C in Sagahonoka [W628.q01] and
  419 °C of effective temperature in Ibarakiss [W629.q01]. Summed above 0 °C, Sagahonoka needed 593 °C in December and 438
  °C in June [W628.q03]. The 600 to 1000 °C of the first source [PDF1.p037.q04] lie above all of these.

## Limits

- The source gives the accumulated temperature as 600 to 1000 degrees without stating the base temperature or the unit of
  accumulation [PDF1.p037.q04].
- The upper end of the night temperature for differentiation is 24 °C in the guide W147 [W147.q42] and the optimum ends at
  20 °C in W333 [W333.q05]; one is a range that still works, the other an optimum.
