---
id: DX_ROOT_KNOT_NEMATODE
type: diagnosis
title: "Root-knot nematode risk"
status: draft
sources: [W604, W605, W606]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us, kr]
relations:
  grounded_in: [PEST_ROOT_KNOT_NEMATODE]
---
# Root-knot nematode risk

## Summary

This diagnosis holds the conditions of damage by root-knot nematodes, grounded in the unit of knowledge `PEST_ROOT_KNOT_NEMATODE` ([`../knowledge/pests/root-knot-nematode.md`](../knowledge/pests/root-knot-nematode.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Galls form near the root tips with dense branching at and above them [W604.q06] [W605.q05]. Requires observation (`OBS_ROOT`).
- Plants wilt on hot days and are stunted and chlorotic [W604.q06]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- The planting stock comes from a field without fumigation or without a check of the nursery ground [W604.q12] [W606.q05]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_ROOT=galls-near-root-tips` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=wilting-on-hot-days-stunted-chlorotic` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=uncertified-planting-stock` | mean | undetermined | n/a | n/a | none | `C3` |

The ground records that state the rows: `C1` [W604.q06] [W605.q05]; `C2` [W604.q06]; `C3` [W604.q12] [W606.q05].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | certified stock, check of the nursery ground, clean equipment and water, hot water treatment, rotation and fallow | [W604.q12] [W606.q05] [W604.q10] [W604.q11] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| system | nursery | lower | elicited | W606.q01 | incidence of 3 % in nursery soil samples against 36 % in fruiting houses |

## Differential

- Signs above ground are not diagnostic [W604.q03]; roots are dug up and a laboratory sample follows.
- Root-lesion nematodes make lesions and no galls; see [root-lesion-nematode.md](root-lesion-nematode.md).

## Limits

- Sampling finds 30 to 50 % of the species present [W604.q09].
- The prior of the nursery compares two Korean surveys of different years [W605.q02] [W606.q01].
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
