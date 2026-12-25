---
id: DX_SAP_BEETLE
type: diagnosis
title: "Sap beetle risk"
status: draft
sources: [W319, W614]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  grounded_in: [PEST_SAP_BEETLE]
---
# Sap beetle risk

## Summary

This diagnosis holds the conditions of damage by sap beetles, grounded in the unit of knowledge `PEST_SAP_BEETLE` ([`../knowledge/pests/sap-beetle.md`](../knowledge/pests/sap-beetle.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Circular, soft, sunken holes stand in ripe fruit near the soil [W614.q03] [W614.q02]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Small beetles or larvae are in the fruit [W319.q05] [W319.q03]. Requires observation (`OBS_PEST`).
- Rotting and overripe fruit lie in the field [W319.q06] [W319.q10]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=circular-sunken-holes-in-ripe-fruit` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_PEST=sap-beetles-in-fruit` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=long-harvest-intervals-or-overripe-fruit-left` | mean | undetermined | n/a | n/a | none | `C3` |

The ground records that state the rows: `C1` [W614.q03] [W614.q02]; `C2` [W319.q05] [W319.q03]; `C3` [W319.q06] [W319.q10].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | removal of rotten and overripe fruit, traps along field edges | [W319.q10] [W319.q08] |
| organic | field sanitation is the only effective organic control | [W319.q11] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | harvest | higher | elicited | W319.q02 | migrate into fields about the time the fruit ripens |

## Differential

- Slug holes have cleaner edges and an irregular shape [W614.q03]; see [slug.md](slug.md).

## Limits

- No source read reports sap beetles on Korean strawberry.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
