---
id: DX_LEAF_SCORCH
type: diagnosis
title: "Leaf scorch risk"
status: draft
sources: [W302, W584]
agreement: [W302, W584]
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
  consumes: [terms]
---
# Leaf scorch risk

## Summary

This diagnosis holds the conditions of leaf scorch caused by Diplocarpon earliana, grounded in the unit of knowledge `DIS_LEAF_SCORCH_LEAF_BLIGHT` ([`../knowledge/diseases/leaf-scorch-leaf-blight.md`](../knowledge/diseases/leaf-scorch-leaf-blight.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Numerous small irregular purplish spots show on the upper leaf surface and coalesce [W302.q44] [W302.q45]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- The centres of the blotches stay purple or turn to a small brownish centre [W584.q04]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Long leaf wetness, frequent rain and 15 to 25 °C favor the disease [W584.q05]. Requires observation (`OBS_NONNUTRIENT`).
- With free water the spores infect within 24 hours [W302.q46]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=many-small-purple-blotches-on-upper-leaf` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=blotch-centres-purple-or-small-brown` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `any:air-temp.leaf-scorch-range & obs:OBS_NONNUTRIENT=long-leaf-wetness` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=long-leaf-wetness` | mean | undetermined | n/a | n/a | none | `C4` |

The ground records that state the rows: `C1` [W302.q44] [W302.q45]; `C2` [W584.q04]; `C3` [W584.q05]; `C4` [W302.q46].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.leaf-scorch-range` | `air-temp` | trapezoid | undetermined | 15 | 25 | undetermined | source | W584.q05 | temperatures that favor leaf scorch |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | resistant cultivars, certified plants, removal of old infected leaves | [W302.q50] [W302.q34] [W302.q35] |

## Differential

- Phomopsis leaf blight makes circular spots that become V-shaped along veins [W302.q47] [W302.q48]; see [leaf-blight.md](leaf-blight.md).
- The blotch centres separate the disease from common leaf spot [W584.q04]; see [snake-eye.md](snake-eye.md).

## Limits

- No record names a fungicide for the disease.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
