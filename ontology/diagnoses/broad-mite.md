---
id: DX_BROAD_MITE
type: diagnosis
title: "Broad mite risk"
status: draft
sources: [W594]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us, kr]
relations:
  grounded_in: [PEST_BROAD_MITE]
---
# Broad mite risk

## Summary

This diagnosis holds the conditions of damage by the broad mite, grounded in the unit of knowledge `PEST_BROAD_MITE` ([`../knowledge/pests/broad-mite.md`](../knowledge/pests/broad-mite.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- The growing tips are twisted, hardened and distorted [W594.q07]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- The leaves turn downward and become coppery or purplish [W594.q08]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Mites are found under a lens of tenfold magnification [W594.q09]. Requires observation (`OBS_PEST`).
- Some whiteflies are reported to carry the mite from plant to plant [W594.q06]. Requires observation (`OBS_PEST`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=twisted-hardened-growing-tips` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=downward-coppery-leaves` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_PEST=broad-mites-under-lens` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_PEST=whiteflies-present` | mean | undetermined | n/a | n/a | none | `C4` |

The ground records that state the rows: `C1` [W594.q07]; `C2` [W594.q08]; `C3` [W594.q09]; `C4` [W594.q06].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | insecticidal oils or soaps and predatory mites in greenhouses | [W594.q11] [W594.q12] |

## Differential

- Herbicide injury and boron deficiency give similar distortion [W594.q10]; see [boron-deficiency.md](boron-deficiency.md) and [chemical-injury.md](chemical-injury.md).

## Limits

- No record states a temperature or humidity for the broad mite.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
