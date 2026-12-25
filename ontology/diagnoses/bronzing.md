---
id: DX_BRONZING
type: diagnosis
title: "Bronzing of the fruit surface"
status: draft
sources: [W470, W486]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  grounded_in: [PHY_BRONZING]
---
# Bronzing of the fruit surface

## Summary

This diagnosis holds the conditions of bronzing of the fruit surface, grounded in the unit of knowledge `PHY_BRONZING` ([`../knowledge/physiological/bronzing.md`](../knowledge/physiological/bronzing.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- A net-like russet stands between the achenes in patches, the type of feeding, mostly by thrips [W470.q22] [W470.q20]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Bronzing stands only where a spray touched the fruit [W470.q24]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- The whole surface is evenly dull and brownish, the type of environmental stress [W470.q26]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- High temperature, low humidity and intense sun go with the environmental type [W470.q28]. Requires observation (`OBS_NONNUTRIENT`).
- A recent spray with sulfur or surfactants precedes the spray type [W470.q25]. Requires observation (`OBS_SPRAY_HISTORY`).
- Western flower thrips on flowers precede the feeding type [W470.q20]. Requires observation (`OBS_PEST`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=net-like-russet-patches` | mean | undetermined | n/a | n/a | none | `form` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=bronzing-only-where-spray-touched` | mean | undetermined | n/a | n/a | none | `form` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=even-dull-brown-surface` | mean | undetermined | n/a | n/a | none | `form` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=hot-dry-sunny-weather` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_SPRAY_HISTORY=recent-sulfur-or-surfactant-spray` | mean | strong | elicited | W470.q25 | most often | `C5` |
| `C6` | supports | `obs:OBS_PEST=thrips-in-flowers` | mean | strong | elicited | W470.q20 | most often | `C6` |

The ground records that state the rows: `C1` [W470.q22] [W470.q20]; `C2` [W470.q24]; `C3` [W470.q26]; `C4` [W470.q28]; `C5` [W470.q25]; `C6` [W470.q20].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | overhead cooling in heat, sprays of approved products only and none in hot dry periods | [W470.q31] [W470.q32] [W470.q30] |

## Differential

- Sunscald gives a bronzed and blistered fruit in hot, dry weather [W486.q01]; see [sunscald.md](sunscald.md).

## Limits

- Type 1 is less than 1% of the damage [W470.q23].
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
