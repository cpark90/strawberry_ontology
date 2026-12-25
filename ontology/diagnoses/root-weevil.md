---
id: DX_ROOT_WEEVIL
type: diagnosis
title: "Root weevil risk"
status: draft
sources: [W301, W611]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  grounded_in: [PEST_ROOT_WEEVIL]
---
# Root weevil risk

## Summary

This diagnosis holds the conditions of damage by root weevils and root beetles, grounded in the unit of knowledge `PEST_ROOT_WEEVIL` ([`../knowledge/pests/root-weevil.md`](../knowledge/pests/root-weevil.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- C-shaped legless grubs stand in the crown or roots of weak plants [W301.q65] [W301.q58]. Requires observation (`OBS_PEST`).
- Large scallops are cut from leaf margins [W301.q61] [W611.q02]. Requires observation (`OBS_PEST`).
- Rootlets are devoured and the cortex of larger roots is destroyed [W301.q60]. Requires observation (`OBS_ROOT`).
- The planting is in its second year or the soil was not fumigated [W301.q55]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_PEST=c-shaped-grubs-at-roots` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_PEST=notched-leaf-margins` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_ROOT=rootlets-eaten-cortex-destroyed` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=second-year-or-unfumigated-field` | mean | strong | elicited | W301.q55 | mainly | `C4` |

The ground records that state the rows: `C1` [W301.q65] [W301.q58]; `C2` [W301.q61] [W611.q02]; `C3` [W301.q60]; `C4` [W301.q55].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | annual planting, rotation to a nonhost, rapid removal after harvest | [W301.q64] [W301.q62] |
| organic | Heterorhabditis bacteriophora above about 16 °C of soil temperature | [W611.q03] |
| conventional | preplant fumigation | [W301.q66] |

## Differential

- Cold also reddens plants, so the roots are examined [W301.q65].

## Limits

- Root beetles are an occasional problem in California [W301.q55].
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
