---
id: DX_FRUIT_CRACKING
type: diagnosis
title: "Fruit cracking and water soaking"
status: draft
sources: [W470, W743]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [de, us]
relations:
  grounded_in: [PHY_FRUIT_CRACKING]
  consumes: [terms]
---
# Fruit cracking and water soaking

## Summary

This diagnosis holds the conditions of cracking and water soaking of fruit, grounded in the unit of knowledge `PHY_FRUIT_CRACKING` ([`../knowledge/physiological/fruit-cracking.md`](../knowledge/physiological/fruit-cracking.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Long or cross cracks stand in the neck of the fruit below the calyx [W470.q12]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Ripe fruit show watery, pale, translucent, dull patches [W470.q06]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Microscopic cracks increase with the relative humidity, above all beyond 75% [W743.q01]. Requires observation (`OBS_STAGE`).
- Liquid water on the skin triggers the disorder; a short shower starts cracking [W470.q07] [W470.q16]. Requires observation (`OBS_NONNUTRIENT`).
- Fruit that stays dry shows less damage [W470.q17]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=cracks-below-calyx` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=watery-translucent-patches-on-ripe-fruit` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `any:rh.cracking-high & obs:OBS_STAGE=fruiting` | mean | undetermined | n/a | n/a | none | `water` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=fruit-wetted-by-rain-or-irrigation` | mean | undetermined | n/a | n/a | none | `water` |
| `C5` | opposes | `obs:OBS_NONNUTRIENT=fruit-kept-dry-under-cover` | mean | undetermined | n/a | n/a | none | `C5` |

The ground records that state the rows: `C1` [W470.q12]; `C2` [W470.q06]; `C3` [W743.q01]; `C4` [W470.q07] [W470.q16]; `C5` [W470.q17].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `rh.cracking-high` | `rh` | right | 75 | undetermined | n/a | n/a | source | W743.q01 | cracks rise above all beyond 75% RH |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | cover, drip irrigation, short irrigation cycles, open canopy, ventilation, harvest before wet weather | [W470.q09] [W470.q18] [W743.q05] |
| conventional | calcium chloride sprays reduced water soaking | [W470.q19] |

## Differential

- Environmental bronzing gives a dull brownish cast over the whole berry [W470.q26]; see [bronzing.md](bronzing.md).

## Limits

- No record states a number of hours of wetness that starts cracking.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
