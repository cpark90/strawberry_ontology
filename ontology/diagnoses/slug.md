---
id: DX_SLUG
type: diagnosis
title: "Slug risk"
status: draft
aliases: [DGN_SLUG]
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
  grounded_in: [PEST_SLUG]
---
# Slug risk

## Summary

`DX_SLUG` is the risk of an occurrence of slugs, which are active at night and favored by over-wet conditions and by organic
matter. Its threshold conditions are grounded in the unit [`../knowledge/pests/slug.md`](../knowledge/pests/slug.md)
(`PEST_SLUG`). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. Slugs
hide in the shade during the day, are active at night and cause damage then [PDF1.p104.q02], and they occur in quantity when a
large amount of organic matter is applied [PDF1.p104.q04]. A feature is referenced by its entity id; its definition stands in
the registry [`../entities/features.md`](../entities/features.md).

## Conditions

- **Activity at night, over-wetting and a large input of organic matter**: slugs hide in the shade during the day, are active
  at night and cause damage then [PDF1.p104.q02]; they occur in quantity when a large amount of organic matter is applied
  [PDF1.p104.q04]; they are frequent where the amount of irrigation is large and in heated fields [PDF1.p104.q05].
- **Activity in winter in heated fields**: in heated fields, slugs are vigorously active even in winter
  [PDF1.p104.q01].
- **Form of the slug** (requires observation, `OBS_PEST`): the body length is 60 mm and the color is light brown
  [PDF1.p104.q03].
- **Feeding marks** (requires observation, `OBS_PEST`): slugs make irregular feeding marks on leaves, flowers and fruit, and
  these become a cause of disease [PDF1.p104.q06].
- **Damage in the nursery period** (requires observation, `OBS_PEST`): mainly in the nursery period, slugs feed on tender
  parts such as leaves and new shoots, and in severe cases these parts become net-like [PDF1.p104.q07].
- **Damage on the fruit** (requires observation, `OBS_PEST`): after the start of heat retention, slugs gnaw the strawberries,
  which lose their marketability [PDF1.p104.q08].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_PEST=slugs-active-at-night` | mean | undetermined | n/a | n/a | none | slugs-seen |
| C2 | supports | `obs:OBS_PEST=light-brown-slugs-about-60-mm-long` | mean | undetermined | n/a | n/a | none | slugs-seen |
| C3 | supports | `obs:OBS_NONNUTRIENT=large-organic-matter-input` | mean | strong | elicited | PDF1.p104.q04 | occurs heavily | C3 |
| C4 | supports | `obs:OBS_NONNUTRIENT=large-irrigation-amount & obs:OBS_NONNUTRIENT=heated-field` | mean | undetermined | n/a | n/a | frequent | heated-field |
| C5 | supports | `obs:OBS_NONNUTRIENT=heated-field & obs:OBS_SEASON=winter` | mean | undetermined | n/a | n/a | vigorously | heated-field |
| C6 | supports | `obs:OBS_PEST=irregular-feeding-marks-on-leaves-flowers-fruit` | mean | undetermined | n/a | n/a | none | feeding-marks |
| C7 | supports | `obs:OBS_PEST=tender-parts-eaten-by-slugs & obs:OBS_STAGE=nursery` | mean | strong | elicited | PDF1.p104.q07 | mainly | feeding-marks |
| C8 | supports | `obs:OBS_PEST=fruit-gnawed-after-heat-retention-start` | mean | undetermined | n/a | n/a | none | feeding-marks |

The ground records that state the conditions of the rows: C1 [PDF1.p104.q02]; C2 [PDF1.p104.q03]; C3 [PDF1.p104.q04]; C4
[PDF1.p104.q05]; C5 [PDF1.p104.q01]; C6 [PDF1.p104.q06]; C7 [PDF1.p104.q07]; C8 [PDF1.p104.q08].

## Mechanism

- **Vector of gray mold**: slugs carry the pathogen of gray mold [PDF1.p104.q09]; the disease is the unit `DIS_GRAY_MOLD`
  ([`../knowledge/diseases/gray-mold.md`](../knowledge/diseases/gray-mold.md)).

## Measures

- **Irrigation**: excess moisture is prevented by precise irrigation inside the field [PDF1.p104.q10].
- **Luring**: slugs are lured with rinds of watermelon or melon or with leaves of Chinese cabbage, then caught and killed
  [PDF1.p104.q11].
- **Bait**: a bait product on sale is used, for which the source names one product [PDF1.p104.q12]. A product name is a
  regulated fact and is checked against the pesticide register of the country before use.
- **Natural enemy**: entomopathogenic nematodes are used as a natural enemy [PDF1.p104.q13].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | runner-propagation | higher | elicited | PDF1.p104.q07 | mainly in the nursery period |

## Limits

- No quantitative basis exists for a threshold of temperature or of humidity: the source gives only the qualitative
  conditions of over-wetting, a large amount of irrigation and a heated field.
- The vectoring of gray mold (`DIS_GRAY_MOLD`) is a causal relation; it is added by extending `grounded_in` with the unit of
  knowledge of the disease.
- The trade name of the bait in [PDF1.p104.q12] is not rendered in this unit; the ground record holds the wording of the
  source.
- The Korean originals name no observation id for this diagnosis; `OBS_PEST` is the observation of pests of the registry of
  features, and it is named here for the count of adults and of traces of damage that the originals require.
- Every row stays with observation. The word "mainly" of the row C7 qualifies the period of the damage [PDF1.p104.q07], and the
  prior of the stage rests on the same word.
- The prior reads the nursery period of the source as the value `runner-propagation` of the facet `stage`.
