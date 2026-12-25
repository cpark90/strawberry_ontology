---
id: DX_PLANT_FATIGUE
type: diagnosis
title: "Plant fatigue under heavy load and low light"
status: draft
sources: [PDF1, W170, W251]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PHY_PLANT_FATIGUE]
---
# Plant fatigue under heavy load and low light

## Summary

This diagnosis holds the conditions of the fatigue of the plant in the cold season with a heavy fruit load, grounded in the unit of knowledge `PHY_PLANT_FATIGUE` ([`../knowledge/physiological/plant-fatigue.md`](../knowledge/physiological/plant-fatigue.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- The growth is extremely poor under low temperature and weak light and the plant looks without strength [PDF1.p040.q03]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- The vigor declines and the flower clusters emerge late or weakly (PDF1 p40). Requires observation (`OBS_SYMPTOM_PATTERN`).
- The roots age and few new roots emerge [PDF1.p041.q02]. Requires observation (`OBS_ROOT`).
- It occurs from late December through January [PDF1.p040.q01]. Requires observation (`OBS_NONNUTRIENT`).
- An excessive fruit set on the first and second clusters lowers the uptake of the roots (PDF1 p40); in a trial the roots of plants without thinning grew less, the assimilate going to the fruit [W251.q23] [W251.q21]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=weak-growth-under-cold-and-low-light` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=delayed-or-weak-flower-clusters` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_ROOT=few-new-roots` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=late-december-to-january` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=heavy-fruit-load-on-first-clusters` | mean | undetermined | n/a | n/a | none | `C5` |

The ground records that state the rows: `C1` [PDF1.p040.q03]; `C2` (PDF1 p40); `C3` [PDF1.p041.q02]; `C4` [PDF1.p040.q01]; `C5` (PDF1 p40) [W251.q23] [W251.q21].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | thinning of flowers and fruit, no fall of night and soil temperature, slight morning heating | [W170.q32] [PDF1.p040.q02] [PDF1.p040.q04] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | winter | much-higher | elicited | PDF1.p040.q01 | late December through January, extreme cold and little sunshine |

## Differential

- Cold injury shows burnt or deformed tissue after a single cold event; see [cold-injury.md](cold-injury.md).
- Root rot shows browned roots; see [root-development-failure.md](root-development-failure.md).

## Limits

- PDF1 page 40 names the fatigue and page 41, which the row of the roots renders, describes the care of the overwintering period; no sensor threshold is stated for the low light.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
