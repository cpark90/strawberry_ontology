---
id: DX_POOR_COLOR
type: diagnosis
title: "Poor color"
status: draft
aliases: [DGN_POOR_COLOR]
sources: [PDF1, PDF2]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PHY_POOR_COLOR]
  consumes: [terms]
---
# Poor color

## Summary

`DX_POOR_COLOR` is poor color of the fruit. Its conditions are grounded in the unit
[`../knowledge/physiological/poor-color.md`](../knowledge/physiological/poor-color.md) (`PHY_POOR_COLOR`). The diagnosis rests
on knowledge conditions and is evaluated when its observations and conditions hold. The whole fruit does not show red and takes
on only a pale pink [PDF1.p077.q05]. The disorder occurs when the maturation of the fruit is too fast or when assimilates are
few [PDF1.p077.q01] [PDF1.p077.q03], and when the day and night temperature and the soil temperature are managed low in winter
[PDF1.p050.q04].

## Conditions

- **Early end of maturation and shortage of assimilates**: the disorder occurs when the maturation of the fruit is too fast or
  when assimilates are few, on plants with severe overgrowth, and when the enlargement ends early under management at extremely
  high temperature [PDF1.p077.q01] [PDF1.p077.q03]. It occurs frequently on fruit that is covered by leaves [PDF1.p077.q03].
- **Low temperature in winter and acid soil** (`FT_DAYTEMP` low, `FT_NIGHTTEMP` low, `FT_RT` low): the disorder occurs when the
  day and night temperature and the soil temperature are managed low in winter, and when too much organic matter is applied and
  in acid soil [PDF1.p050.q04].
- **Poor color at the tip (calcium shortage) and waxy fruit (low temperature and short days)**: the calcium-shortage symptom,
  in which the tip colors less, is told apart from the white-wax symptom, in which the fruit is covered with wax after coloring
  and mottling forms [PDF1.p077.q02] [PDF1.p077.q05]. Waxy fruit occurs from December to March, under conditions of low
  temperature and short days [PDF1.p077.q02] [PDF1.p077.q04].
- **Symptom on the fruit (requires observation)**, `OBS_SYMPTOM_PATTERN`: the whole fruit does not show red and takes on only a
  pale pink, and enlargement and maturation do not proceed properly [PDF1.p077.q05]. Poor color divides into fermented fruit,
  which colors little even when mature and smells strongly, and mottled fruit, whose coloring itself is indistinct
  [PDF1.p050.q10].
- **Numeric criteria**: 23 to 25 °C is kept in the daytime and 8 to 10 °C at night, and coloring improves when the temperature
  is varied by time of day [PDF1.p038.q02]. Harvesting fruit that is 80% colored is advantageous [PDF1.p044.q04]. The period
  of waxy fruit is December to March (PDF1 p77). The proper temperature of translocation is 13 °C, and the threshold of a marked
  fall of translocation is 6 °C or below [PDF2.p065.q04].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-pale-pink-not-red` | mean | undetermined | n/a | n/a | none | `fruit-color` |
| C2 | supports | `obs:OBS_SYMPTOM_PATTERN=ripe-fruit-poorly-colored-with-strong-smell` | mean | undetermined | n/a | n/a | none | `fruit-color` |
| C3 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-coloring-indistinct-mottled` | mean | undetermined | n/a | n/a | none | `fruit-color` |
| C4 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-tip-poorly-colored` | mean | undetermined | n/a | n/a | none | `fruit-color` |
| C5 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-covered-with-wax-and-mottled` | mean | undetermined | n/a | n/a | none | `fruit-color` |
| C6 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-maturation-too-fast` | mean | undetermined | n/a | n/a | none | C6 |
| C7 | supports | `obs:OBS_SYMPTOM_PATTERN=severe-overgrowth` | mean | undetermined | n/a | n/a | none | C7 |
| C8 | supports | `obs:OBS_NONNUTRIENT=fruit-covered-by-leaves` | mean | strong | elicited | PDF1.p077.q03 | occurs heavily | C8 |
| C9 | supports | `any:air-temp.poor-color-extreme-high` | mean | undetermined | n/a | n/a | none | `air-temp` |
| C10 | supports | `day:air-temp.poor-color-low & night:air-temp.poor-color-low & all:substrate-temp.poor-color-low` | mean | undetermined | n/a | n/a | none | `air-temp` |
| C11 | opposes | `day:air-temp.coloring-day & night:air-temp.coloring-night` | mean | undetermined | n/a | n/a | none | `air-temp` |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.poor-color-extreme-high` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the enlargement ends early under management at extremely high temperature [PDF1.p077.q01]; the source gives no number |
| `air-temp.poor-color-low` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the day and night temperature is managed low in winter [PDF1.p050.q04]; the source gives no number |
| `substrate-temp.poor-color-low` | `substrate-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the soil temperature is managed low in winter [PDF1.p050.q04]; the source gives no number |
| `air-temp.coloring-day` | `air-temp` | trapezoid | undetermined | 23 | 25 | undetermined | source | PDF1.p038.q02 | the day is kept at 23 to 25 °C for the promotion of coloring; a term of the phase day |
| `air-temp.coloring-night` | `air-temp` | trapezoid | undetermined | 8 | 10 | undetermined | source | PDF1.p038.q02 | the night is kept at 8 to 10 °C for the promotion of coloring; a term of the phase night |

## Mechanism

- **Translocation and temperature**: when the temperature is managed too high, the consumption of photosynthates by respiration
  rises, and when it is managed too low, the amount translocated falls [PDF2.p065.q02].
- **Reddening of the leaves at low temperature**: at low temperatures of 6 °C or below the capacity of translocation falls
  markedly; as a result sugars accumulate in the leaves and anthocyanin accumulates [PDF2.p065.q01].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | `fruiting` | higher | elicited | PDF1.p054.q13 | third entry of the list of disorders in mid growth |
| season | `winter` | higher | elicited | PDF1.p050.q04 | in winter |
| season | `cold-season` | higher | elicited | PDF1.p077.q04 | from December to March, under low temperature and short days |

## Differential

- **Reddening of the leaves at low temperature against phosphorus deficiency**: the reddish purple discoloration of the leaves
  by low temperature is not a symptom of phosphorus deficiency [PDF2.p065.q01] [PDF2.p065.q03]. The reddening of the leaves at
  low temperature is told apart from phosphorus deficiency; the differential stands here as a ground against a
  misclassification.
- **Poor color at the tip and calcium deficiency**: poor color at the tip shares its cause with a shortage of calcium and so
  touches the diagnosis of calcium deficiency ([`DX_CA_DEF`](calcium-deficiency.md)).

## Measures

- **Potassium and nutrient products**: potassium top dressing and nutrient products that affect the enlargement and the
  coloring of the fruit are applied; the roof and the side windows are ventilated to the maximum; the amounts of calcium, boron
  and magnesium applied, which are needed for the vitality of the cells, are raised; and a coloring and enlargement product
  that contains vitamins is sprayed [PDF1.p077.q06].
- **Temperature, light and fertilization**: the management of temperature and light is improved, and fertilization is balanced
  (calcium) [PDF1.p050.q11].

## Limits

- Acid soil is a qualitative condition only; the source gives no pH value for it.
- The observation id of the symptom on the fruit is assigned in this unit; the Korean files name no observation id for it.
- The symptoms on the fruit, the overgrowth and the shading by leaves have no quantitative source and stay with observation. The
  low temperature in winter and the extremely high temperature are words without a number, which the computation does not evaluate.
- The threshold of 6 °C [PDF2.p065.q04] stands in a statement on translocation and on the reddening of the leaves
  [PDF2.p065.q01], not on the color of the fruit, so no row reads it as a condition of poor color.
- The shortage of assimilates [PDF1.p077.q01] has no quantity and no observation in the registry, and neither have the excess of
  organic matter and the acid soil [PDF1.p050.q04]; they stay in the prose.
- The prior `cold-season` renders the statement on waxy fruit alone [PDF1.p077.q04]. The seasons `winter` and `cold-season` overlap;
  a case that names both counts the season twice.
