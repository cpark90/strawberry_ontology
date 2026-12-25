---
id: DX_RED_STELE
type: diagnosis
title: "Red stele risk"
status: draft
sources: [W565, W567, W573]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us, jp]
relations:
  grounded_in: [DIS_RED_STELE]
  consumes: [terms]
---
# Red stele risk

## Summary

This diagnosis holds the conditions of red stele, the Phytophthora root rot, grounded in the unit of knowledge `DIS_RED_STELE` ([`../knowledge/diseases/red-stele.md`](../knowledge/diseases/red-stele.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- The core of the root turns brick red [W573.q02]. Requires observation (`OBS_ROOT`).
- The plants are stunted and new leaves have a bluish hue [W573.q03]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- The disease develops best in water-saturated soil in cool weather [W565.q10].
- It is seen most after long periods of saturated soil in cool wet spring or autumn [W573.q05]. Requires observation (`OBS_NONNUTRIENT`).
- The pathogen is usually brought in with planting material [W573.q04]. Requires observation (`OBS_EXTENT_TREND`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_ROOT=brick-red-stele` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=stunted-with-bluish-new-leaves` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `all:substrate-water.red-stele-saturated` | mean | undetermined | n/a | n/a | none | `wet` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=long-saturated-soil` | mean | undetermined | n/a | n/a | none | `wet` |
| `C5` | supports | `obs:OBS_EXTENT_TREND=affected-plants-share-nursery-source` | mean | undetermined | n/a | n/a | none | `C5` |

The ground records that state the rows: `C1` [W573.q02]; `C2` [W573.q03]; `C3` [W565.q10]; `C4` [W573.q05]; `C5` [W573.q04].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `substrate-water.red-stele-saturated` | `substrate-water` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | water-saturated soil; no number |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | certified transplants, raised beds, neither too much nor too little water | [W565.q15] [W565.q11] [W565.q12] |
| pesticide-free | no dense planting; diseased plants are discarded | [W567.q12] [W567.q13] |
| organic | control by cultural measures | [W565.q14] |
| conventional | systemic dips, sprays or soil applications where the history indicates risk | [W565.q16] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | cold-season | higher | elicited | W567.q14 | root rot occurs in the cool season (Japan) |

## Differential

- Signs above ground do not separate it from black root rot; the roots are cut [W573.q07]; see [black-root-rot.md](black-root-rot.md).

## Limits

- No source read states a temperature in numbers for the disease.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
