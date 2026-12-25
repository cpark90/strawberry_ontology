---
id: DX_LYGUS_BUG
type: diagnosis
title: "Lygus bug risk"
status: draft
sources: [W301, W989]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  grounded_in: [PEST_LYGUS_BUG]
---
# Lygus bug risk

## Summary

This diagnosis holds the conditions of damage by the western tarnished plant bug, grounded in the unit of knowledge `PEST_LYGUS_BUG` ([`../knowledge/pests/lygus-bug.md`](../knowledge/pests/lygus-bug.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Fruit are cat-faced with large hollow straw-colored seeds [W301.q38] [W301.q39]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Adults or pale green fast nymphs are beaten from plants into a tray [W301.q36] [W301.q37] [W301.q47]. Requires observation (`OBS_PEST`).
- Weeds along borders carry the eggs and nymphs [W301.q43] [W301.q44]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=cat-faced-fruit-with-hollow-seeds` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_PEST=lygus-adults-or-nymphs` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=weedy-borders` | mean | undetermined | n/a | n/a | none | `C3` |

The ground records that state the rows: `C1` [W301.q38] [W301.q39]; `C2` [W301.q36] [W301.q37] [W301.q47]; `C3` [W301.q43] [W301.q44].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | weed control in March and early April | [W301.q43] [W301.q44] |
| organic | natural predators, insecticidal soap, azadirachtin, Isaria or Beauveria | [W301.q42] [W301.q54] [W301.q53] |
| conventional | sprays by degree days at the early nymphal instars; resistance occurs | [W301.q50] [W301.q52] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | summer | higher | elicited | W301.q35 | a serious pest where strawberries are grown past May and through the summer |

## Differential

- Poor pollination leaves small undeveloped seeds [W301.q39]; see [deformed-fruit.md](deformed-fruit.md).
- The nubbiness of the tarnished plant bug is almost always at the distal end of the berry [W989.q01].

## Limits

- The species of the sources is Lygus hesperus of California; no record covers a Korean species.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
