---
id: DX_BUD_ROT
type: diagnosis
title: "Rhizoctonia bud rot risk"
status: draft
sources: [W567]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [jp]
relations:
  grounded_in: [DIS_BUD_ROT]
  consumes: [terms]
---
# Rhizoctonia bud rot risk

## Summary

This diagnosis holds the conditions of bud rot caused by Rhizoctonia solani, grounded in the unit of knowledge `DIS_BUD_ROT` ([`../knowledge/diseases/rhizoctonia-bud-rot.md`](../knowledge/diseases/rhizoctonia-bud-rot.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Soft flower buds, new shoots and stipules are attacked [W567.q09] [W567.q10]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- The fungus grows best at 22 to 25 °C and damage is severe in humid conditions [W567.q11].
- Repeated cropping of the nursery bed and deep or dense planting favor it [W567.q08] [W567.q06]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=rotting-buds-new-shoots-or-stipules` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `any:air-temp.bud-rot-optimum & any:rh.excess` | mean | undetermined | n/a | n/a | none | `humid-period` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=repeated-nursery-bed-or-deep-dense-planting` | mean | undetermined | n/a | n/a | none | `C3` |

The ground records that state the rows: `C1` [W567.q09] [W567.q10]; `C2` [W567.q11]; `C3` [W567.q08] [W567.q06].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.bud-rot-optimum` | `air-temp` | trapezoid | undetermined | 22 | 25 | undetermined | source | W567.q11 | the optimum of growth of the fungus |

## Measures by practice

| practice | measure | source |
|---|---|---|
| pesticide-free | no repeated nursery bed, drainage and ventilation, neither deep nor dense planting | [W567.q08] [W567.q07] [W567.q06] |

## Limits

- The term `rh.excess` states about 85 % for diseases in general; no record of this disease states a humidity.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
