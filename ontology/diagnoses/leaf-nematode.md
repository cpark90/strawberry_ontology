---
id: DX_LEAF_NEMATODE
type: diagnosis
title: "Leaf nematode risk"
status: draft
aliases: [DGN_LEAF_NEMATODE]
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PEST_LEAF_NEMATODE]
  consumes: [terms]
---
# Leaf nematode risk

## Summary

This diagnosis holds the conditions of the risk of an occurrence of the leaf nematode under hot, dry conditions and continuous cropping, grounded in the unit of knowledge `PEST_LEAF_NEMATODE` ([`../knowledge/pests/leaf-nematode.md`](../knowledge/pests/leaf-nematode.md)). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. The pest multiplies rapidly inside a hot, dry facility [PDF1.p105.q01], and the frequency of occurrence rises in continuously cropped fields [PDF1.p105.q06].

## Conditions

- **Hot and dry, high-temperature management**: the pest multiplies rapidly inside a hot, dry facility and is a pest that is hard to control [PDF1.p105.q01]; it multiplies rapidly under high-temperature management [PDF1.p105.q02].
- **Start of infection**: infection tends to start from the nursery bed [PDF1.p105.q03].
- **Generation and egg laying**: one generation takes 25 to 30 days [PDF1.p105.q04], and one adult lays 500 to 600 eggs [PDF1.p105.q05].
- **Continuous cropping, immature compost and root disorder**: the frequency of occurrence rises in continuously cropped fields [PDF1.p105.q06]; the nematode is transmitted with immature livestock-manure compost [PDF1.p105.q07]; the occurrence is promoted when the roots are impaired [PDF1.p105.q09].
- **Movement**: the nematode moves during tractor tillage [PDF1.p105.q08].
- **Damage on the roots**: requires observation (`OBS_PEST`). The nematode parasitizes the roots and forms galls [PDF1.p105.q10].
- **Damage on the leaves**: requires observation (`OBS_PEST`). The leaves yellow from the sucking [PDF1.p105.q11], and the leaves begin to droop at midday [PDF1.p105.q13].
- **Fruit**: requires observation (`OBS_PEST`). Deformed fruit such as curved fruit increases [PDF1.p105.q12].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `any:air-temp.leaf-nematode-hot & any:rh.leaf-nematode-dry` | mean | undetermined | n/a | n/a | none | `hot-dry-period` |
| `C2` | supports | `any:air-temp.leaf-nematode-hot` | mean | undetermined | n/a | n/a | none | `hot-dry-period` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=continuously-cropped-field` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=immature-livestock-manure-compost` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_ROOT=roots-impaired` | mean | moderate | elicited | PDF1.p105.q09 | is promoted | `C5` |
| `C6` | supports | `obs:OBS_PEST=root-galls` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `obs:OBS_PEST=leaves-yellowed-by-sucking` | mean | undetermined | n/a | n/a | none | `C7` |
| `C8` | supports | `obs:OBS_PEST=leaves-droop-at-midday` | mean | undetermined | n/a | n/a | none | `C8` |
| `C9` | supports | `obs:OBS_PEST=curved-or-deformed-fruit` | mean | undetermined | n/a | n/a | none | `C9` |

The ground records that state the conditions of the rows: `C1` [PDF1.p105.q01]; `C2` [PDF1.p105.q02]; `C3` [PDF1.p105.q06]; `C4` [PDF1.p105.q07]; `C5` [PDF1.p105.q09]; `C6` [PDF1.p105.q10]; `C7` [PDF1.p105.q11]; `C8` [PDF1.p105.q13]; `C9` [PDF1.p105.q12].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.leaf-nematode-hot` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a hot facility, or management at high temperature; the source gives no number |
| `rh.leaf-nematode-dry` | `rh` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a dry facility; the source gives no number |

## Measures

- **Compost**: fully fermented compost is used [PDF1.p105.q14].
- **Flooding**: the soil is flooded during the fallow period [PDF1.p105.q15].
- **Soil disinfection**: the soil is disinfected with calcium cyanamide [PDF1.p105.q16].
- **Hot water**: before the mother plants are transplanted, they are dipped in water of 48 °C for 10 minutes [PDF1.p105.q17].
- **Green manure**: a green manure crop that repels nematodes is grown; the source names the crop Nemahwang in parentheses [PDF1.p105.q18].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | fruiting | higher | elicited | PDF1.p054.q15 | fifth of the pests of mid growth |
| stage | harvest | higher | elicited | PDF1.p054.q19 | third of the pests of late growth |

## Limits

- No quantitative basis exists for a threshold of temperature or of humidity: the source gives only the qualitative condition "hot and dry", the length of a generation (25 to 30 days) and the number of eggs (500 to 600).
- The name of the green manure crop in [PDF1.p105.q18] is romanized from the Korean name; the source gives no species.
- The Korean originals name no observation id for this diagnosis; `OBS_PEST` is the observation of pests of the registry of features, and it is named here for the count of adults and of traces of damage that the originals require.
- The terms of the hot, dry facility have the shape `word` and are not evaluated; the other conditions stay with observation. The start of the infection in the nursery bed, the length of a generation, the number of eggs and the movement during tillage have no row, because they name no condition under which the occurrence rises.
- The registry of features holds no observation item for the history of fertilization, irrigation, cropping and harvest. The rows on that history name `OBS_NONNUTRIENT`, whose question on an unusual treatment is the nearest item.
