---
id: DX_LEAF_BEETLE
type: diagnosis
title: "Leaf beetle risk"
status: draft
aliases: [DGN_LEAF_BEETLE]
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
  grounded_in: [PEST_LEAF_BEETLE]
---
# Leaf beetle risk

## Summary

This diagnosis holds the conditions of the risk of an occurrence of the strawberry leaf beetle, a pest whose adults overwinter in the soil, grounded in the unit of knowledge `PEST_LEAF_BEETLE` ([`../knowledge/pests/strawberry-leaf-beetle.md`](../knowledge/pests/strawberry-leaf-beetle.md)). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. The adults overwinter near the soil [PDF1.p099.q01] and occur at their maximum in July to August [PDF1.p099.q04].

## Conditions

- **Adults that overwinter in the soil, peak in July to August**: the adults overwinter near the soil [PDF1.p099.q01], 500 eggs are laid in the soil around the crop [PDF1.p099.q03], and the adults occur at their maximum in July to August [PDF1.p099.q04].
- **Cycle of hatching and of the larvae**: the eggs hatch after 10 days and the larvae damage the roots [PDF1.p099.q02]; the larvae become pupae after 1 month [PDF1.p099.q05].
- **Damage on the leaves**: requires observation (`OBS_PEST`). The adults gnaw the leaves in the shape of round rings and the leaves dry out [PDF1.p099.q06].
- **Damage on the roots**: requires observation (`OBS_PEST`). The larvae gnaw the fine roots and move gradually to the thick roots [PDF1.p099.q07].
- **Whole plant**: requires observation (`OBS_PEST`). Healthy plants wilt suddenly, then gradually dry out and die [PDF1.p099.q08].
- **Fruit**: requires observation (`OBS_PEST`). The pest damages the fruit that touches the ground [PDF1.p099.q09].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_PEST=leaves-gnawed-in-round-rings` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_PEST=larvae-gnaw-roots` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_PEST=healthy-plants-wilt-suddenly-and-die` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_PEST=fruit-damaged-at-ground-contact` | mean | undetermined | n/a | n/a | none | `C4` |

The ground records that state the conditions of the rows: `C1` [PDF1.p099.q06]; `C2` [PDF1.p099.q07]; `C3` [PDF1.p099.q08]; `C4` [PDF1.p099.q09].

## Measures

- **Before transplanting**: a soil insecticide is applied before transplanting [PDF1.p099.q10].
- **Nursery bed**: an insecticide is drenched in the nursery bed before the plants are transplanted, which prevents the early damage [PDF1.p099.q11].
- **After transplanting**: an insecticide is drenched about 10 days after transplanting to minimize the occurrence of larvae [PDF1.p099.q12].
- **Adults**: a foliar spray is applied at the beginning of adult occurrence [PDF1.p099.q13].
- **Registration**: no product is registered, so control follows conventional practice [PDF1.p099.q14].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | summer | higher | elicited | PDF1.p099.q04 | occur at their maximum in July to August |

## Limits

- No quantitative basis exists for a threshold of temperature or of humidity: the source gives only the time of occurrence (July to August) and the number of eggs.
- OCR caution: the body text is repeated as the same string in three entries of the source, PDF1 p99 (strawberry leaf beetle), p100 (strawberry flower weevil) and p101 (a third beetle, whose Korean name reads literally as the small black leaf-rolling weevil). The source holds no description that separates the species, or the repetition is an OCR duplication; the original PDF needs to be checked again. The conditions of this diagnosis overlap with those of the strawberry flower weevil ([`DX_FLOWER_WEEVIL`](flower-weevil.md)).
- The English name of the third beetle on p101 is a literal rendering of the Korean common name.
- The Korean originals name no observation id for this diagnosis; `OBS_PEST` is the observation of pests of the registry of features, and it is named here for the count of adults and of traces of damage that the originals require.
- Every condition stays with observation. The overwintering, the number of eggs and the times of hatching and of pupation describe the life cycle and are no findings of a case, so they have no row.
