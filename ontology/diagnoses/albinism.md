---
id: DX_ALBINISM
type: diagnosis
title: "Albinism of fruit"
status: draft
sources: [W470, W475]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [undetermined]
relations:
  grounded_in: [PHY_ALBINISM]
---
# Albinism of fruit

## Summary

This diagnosis holds the conditions of albinism, pale soft fruit at ripeness, grounded in the unit of knowledge `PHY_ALBINISM` ([`../knowledge/physiological/albinism.md`](../knowledge/physiological/albinism.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- The flesh of ripe fruit stays pale and glassy, soft, with sunken achenes [W470.q37]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- A high supply of nitrogen is held to be the main cause [W470.q41]. Requires observation (`OBS_NONNUTRIENT`).
- Shade raises the share of albino fruit [W470.q43]. Requires observation (`OBS_NONNUTRIENT`).
- Low temperature during fruit development inhibits pigment synthesis and high temperature speeds its breakdown [W470.q44]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=pale-soft-ripe-fruit` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_NONNUTRIENT=high-nitrogen-supply` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=shaded-plants-or-low-light` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=temperature-stress-during-fruit-development` | mean | undetermined | n/a | n/a | none | `C4` |

The ground records that state the rows: `C1` [W470.q37]; `C2` [W470.q41]; `C3` [W470.q43]; `C4` [W470.q44].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | less nitrogen or leaching of the excess, more potassium in proportion during fruiting, boron and calcium sprays | [W470.q46] [W470.q47] [W470.q48] |

## Differential

- White cultivars are no case of albinism [W470.q45].
- White-tip fruit is pale at the tip only [W475.q04]; see [white-tip-fruit.md](white-tip-fruit.md).

## Limits

- The evidence stands on one review (W470).
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
