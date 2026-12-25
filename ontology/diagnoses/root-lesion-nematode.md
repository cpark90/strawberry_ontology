---
id: DX_ROOT_LESION_NEMATODE
type: diagnosis
title: "Root-lesion nematode risk"
status: draft
aliases: [DGN_ROOT_LESION_NEMATODE]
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
  grounded_in: [PEST_ROOT_LESION_NEMATODE]
---
# Root-lesion nematode risk

## Summary

`DX_ROOT_LESION_NEMATODE` is the risk of an occurrence of the root-lesion nematode under continuous cropping with
high-temperature management. Its threshold conditions are grounded in the unit
[`../knowledge/pests/root-lesion-nematode.md`](../knowledge/pests/root-lesion-nematode.md) (`PEST_ROOT_LESION_NEMATODE`). It
is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. In continuously cropped
fields the nematode multiplies rapidly under high-temperature management and causes sucking damage [PDF1.p106.q02], and it is
transmitted with immature livestock-manure compost [PDF1.p106.q01]. A feature is referenced by its entity id; its definition
stands in the registry [`../entities/features.md`](../entities/features.md).

## Conditions

- **Continuous cropping under high-temperature management**: in continuously cropped fields the nematode multiplies rapidly
  under high-temperature management and causes sucking damage [PDF1.p106.q02]; the frequency of occurrence rises in
  continuously cropped fields [PDF1.p106.q06].
- **Start of infection**: infection tends to start from the nursery bed [PDF1.p106.q03].
- **Generation and egg laying**: one generation takes 25 to 30 days [PDF1.p106.q04], and one adult lays 500 to 600 eggs
  [PDF1.p106.q05].
- **Immature compost and movement by tillage**: the nematode is transmitted with immature livestock-manure compost
  [PDF1.p106.q01], and it moves during tractor tillage [PDF1.p106.q07].
- **Damage on the roots** (requires observation, `OBS_PEST`): the nematode parasitizes the roots and forms galls
  [PDF1.p106.q08].
- **Damage on the leaves** (requires observation, `OBS_PEST`): the leaves yellow from the sucking [PDF1.p106.q09], and the
  leaves begin to droop at midday [PDF1.p106.q11].
- **Fruit** (requires observation, `OBS_PEST`): fruit enlargement is poor and deformed fruit increases [PDF1.p106.q10].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_NONNUTRIENT=continuously-cropped-field & obs:OBS_NONNUTRIENT=high-temperature-management` | mean | undetermined | n/a | n/a | multiplies rapidly | continuous-cropping |
| C2 | supports | `obs:OBS_NONNUTRIENT=continuously-cropped-field` | mean | undetermined | n/a | n/a | the frequency rises | continuous-cropping |
| C3 | supports | `obs:OBS_NONNUTRIENT=immature-livestock-manure-compost` | mean | undetermined | n/a | n/a | none | C3 |
| C4 | supports | `obs:OBS_PEST=root-galls` | mean | undetermined | n/a | n/a | none | C4 |
| C5 | supports | `obs:OBS_PEST=leaves-yellowed-by-sucking` | mean | undetermined | n/a | n/a | none | leaf-damage |
| C6 | supports | `obs:OBS_PEST=leaves-droop-at-midday` | mean | undetermined | n/a | n/a | none | leaf-damage |
| C7 | supports | `obs:OBS_PEST=fruit-enlargement-poor-and-deformed-fruit-increased` | mean | undetermined | n/a | n/a | none | C7 |

The ground records that state the conditions of the rows: C1 [PDF1.p106.q02]; C2 [PDF1.p106.q06]; C3 [PDF1.p106.q01]; C4
[PDF1.p106.q08]; C5 [PDF1.p106.q09]; C6 [PDF1.p106.q11]; C7 [PDF1.p106.q10].

## Differential

- **Leaf nematode**: the statements on the occurrence and on the damage are similar to those of the leaf nematode
  ([`DX_LEAF_NEMATODE`](leaf-nematode.md)).

## Measures

- **Nematicide drench**: a nematicide is drenched about 30 days after transplanting [PDF1.p106.q12].
- **Compost**: fully fermented compost is used [PDF1.p106.q13].
- **Flooding**: the soil is flooded during the fallow period [PDF1.p106.q14].
- **Soil disinfection**: the soil is disinfected with calcium cyanamide [PDF1.p106.q15].
- **Hot water**: before the mother plants are transplanted, they are dipped in water of 48 °C for 10 minutes
  [PDF1.p106.q16].
- **Products at tillage**: the source names three products that are applied at tillage [PDF1.p106.q17]. A product name is a
  regulated fact and is checked against the pesticide register of the country before use.

## Limits

- No quantitative basis exists for a threshold of temperature or of humidity: the source gives only the qualitative condition
  of high-temperature management, the length of a generation (25 to 30 days) and the number of eggs (500 to 600).
- The distinction of the species from the leaf nematode is not verified; it requires a comparison with the original PDF.
- The trade names of the three products in [PDF1.p106.q17] are not rendered in this unit; the ground record holds the wording
  of the source.
- The Korean originals name no observation id for this diagnosis; `OBS_PEST` is the observation of pests of the registry of
  features, and it is named here for the count of adults and of traces of damage that the originals require.
- Every row stays with observation. The start of the infection in the nursery bed, the length of a generation, the number of
  eggs and the movement during tillage have no row, because they name no condition under which the occurrence rises.
- The findings of the rows are the same as those of the leaf nematode wherever the statements of the two pages are the same, so
  these rows do not separate the two diagnoses.
