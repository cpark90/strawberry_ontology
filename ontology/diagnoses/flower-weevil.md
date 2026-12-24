---
id: DX_FLOWER_WEEVIL
type: diagnosis
title: "Flower weevil risk"
status: draft
aliases: [DGN_FLOWER_WEEVIL]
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
  grounded_in: [PEST_FLOWER_WEEVIL]
---
# Flower weevil risk

## Summary

`DX_FLOWER_WEEVIL` is the risk that the strawberry flower weevil occurs; its adults overwinter in the soil. The diagnosis is
based on conditions of knowledge: it is evaluated when its observations and conditions hold. Its threshold conditions are
grounded in the unit [`../knowledge/pests/flower-weevil.md`](../knowledge/pests/flower-weevil.md) (`PEST_FLOWER_WEEVIL`). The
adults occur at their maximum in July to August [PDF1.p100.q03]. A feature is referenced by its entity id; its definition
stands in the registry [`../entities/features.md`](../entities/features.md).

## Conditions

- **Adults that overwinter in the soil, with a peak in July to August** (requires observation, `OBS_PEST`): the adults
  overwinter near the soil [PDF1.p100.q01]. 500 eggs are laid in the soil around the crop [PDF1.p100.q02]. The adults occur at
  their maximum in July to August [PDF1.p100.q03].
- **Cycle of hatching and larval development** (requires observation, `OBS_PEST`): the eggs hatch after 10 days and the larvae
  damage the roots [PDF1.p100.q04]. The larvae become pupae after 1 month [PDF1.p100.q05].
- **Damage on the leaves** (requires observation, `OBS_PEST`): the adults gnaw the leaves in the shape of round rings and the
  leaves dry out [PDF1.p100.q06].
- **Damage on the roots** (requires observation, `OBS_PEST`): the larvae gnaw the fine roots and move gradually to the thick
  roots [PDF1.p100.q07].
- **Damage on the whole plant** (requires observation, `OBS_PEST`): healthy plants wilt suddenly, then gradually dry out and
  die [PDF1.p100.q08].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_PEST=flower-weevil-adults-present` | mean | undetermined | n/a | n/a | none | C1 |
| C2 | supports | `obs:OBS_PEST=leaves-gnawed-in-round-rings` | mean | undetermined | n/a | n/a | none | C2 |
| C3 | supports | `obs:OBS_PEST=larvae-gnaw-roots` | mean | undetermined | n/a | n/a | none | C3 |
| C4 | supports | `obs:OBS_PEST=healthy-plants-wilt-suddenly-and-die` | mean | undetermined | n/a | n/a | none | C4 |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | summer | higher | elicited | PDF1.p100.q03 | the adults occur at their maximum in July to August |

## Differential

- **Leaf beetle**: the conditions of this diagnosis overlap with those of the strawberry leaf beetle, `DX_LEAF_BEETLE`
  ([`leaf-beetle.md`](leaf-beetle.md)), because the source text of the two pests is identical (see Limits).

## Measures

- **Before transplanting**: a soil insecticide is applied before transplanting [PDF1.p100.q09].
- **After transplanting**: about 10 days after transplanting an insecticide is drenched to keep the occurrence of larvae to a
  minimum [PDF1.p100.q10].
- **Adults**: a foliar spray is applied at the beginning of adult occurrence [PDF1.p100.q11].
- **Registration**: no product is registered, so control follows conventional practice [PDF1.p100.q12].

## Limits

- The source gives no quantitative basis for a threshold of temperature or humidity. It gives only the period of occurrence
  (July to August) and the number of eggs.
- The body text of the three items of PDF1 p99 (strawberry leaf beetle), p100 (strawberry flower weevil) and p101 repeats as
  an identical string in the text of the source. Either the source holds no description that distinguishes the species, or
  the recognition of the text duplicated the passage. A check against the original PDF is needed.
- Every condition of this diagnosis stays with observation; no sensor of a farm reaches it.
- The rows of this diagnosis hold for the strawberry leaf beetle in the same words, the description of the adult included, so they
  do not separate the two pests.
