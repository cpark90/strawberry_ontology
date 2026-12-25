---
id: DX_LEAF_BLIGHT
type: diagnosis
title: "Phomopsis leaf blight risk"
status: draft
sources: [W302, W584]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  grounded_in: [DIS_LEAF_SCORCH_LEAF_BLIGHT]
---
# Phomopsis leaf blight risk

## Summary

This diagnosis holds the conditions of leaf blight caused by Phomopsis obscurans, grounded in the unit of knowledge `DIS_LEAF_SCORCH_LEAF_BLIGHT` ([`../knowledge/diseases/leaf-scorch-leaf-blight.md`](../knowledge/diseases/leaf-scorch-leaf-blight.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Circular reddish-purple spots become V-shaped lesions that follow the major veins [W302.q47] [W302.q48]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Ripening fruit show round, pink, water-soaked spots that turn brown [W302.q30] [W584.q08]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Long wet periods of 15 hours or more favor the disease [W302.q33]. Requires observation (`OBS_NONNUTRIENT`).
- The disease is most destructive to older leaves [W302.q49]. Requires observation (`OBS_SYMPTOM_PART`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=v-shaped-lesion-along-veins` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=round-pink-water-soaked-fruit-spots` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=long-leaf-wetness` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_SYMPTOM_PART=older-leaves` | mean | undetermined | n/a | n/a | none | `C4` |

The ground records that state the rows: `C1` [W302.q47] [W302.q48]; `C2` [W302.q30] [W584.q08]; `C3` [W302.q33]; `C4` [W302.q49].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | certified plants and removal of old infected leaves; no resistant cultivar is reported | [W302.q34] [W302.q35] [W302.q51] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | summer | higher | elicited | W302.q49 | most destructive to older leaves in late summer |

## Differential

- Early leaf blight can hardly be told from common leaf spot [W584.q06].

## Limits

- No record gives a temperature range; temperature matters less than wetness duration [W302.q33].
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
