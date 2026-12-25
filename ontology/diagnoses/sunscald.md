---
id: DX_SUNSCALD
type: diagnosis
title: "Sunscald of fruit"
status: draft
sources: [W302, W480, W485, W486, W487]
agreement: [W486, W487]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us, kr]
relations:
  grounded_in: [PHY_SUNSCALD]
---
# Sunscald of fruit

## Summary

This diagnosis holds the conditions of sunscald and heat injury of fruit, grounded in the unit of knowledge `PHY_SUNSCALD` ([`../knowledge/physiological/sunscald.md`](../knowledge/physiological/sunscald.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- The surface on the sun side turns salmon, pink or off-grey and later bronzed and blistered [W487.q04] [W486.q01] [W486.q02]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Fruit on the south or west side of the row and without leaf cover is exposed [W487.q05] [W487.q07]. Requires observation (`OBS_EXTENT_TREND`).
- A ripening fruit in the sun heats to as much as 8 °C above the air, which can lead to sunscald [W480.q04].
- Beds that are too dry carry more of the damage [W486.q04] [W485.q06]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=pale-or-bronzed-blistered-sun-side` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_EXTENT_TREND=exposed-south-or-west-fruit-only` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=dry-beds` | mean | undetermined | n/a | n/a | none | `C3` |

The ground records that state the rows: `C1` [W487.q04] [W486.q01] [W486.q02]; `C2` [W487.q05] [W487.q07]; `C3` [W486.q04] [W485.q06].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | short irrigation runs in the hot hours, lower nitrogen, sprays early in the morning | [W486.q05] [W486.q03] [W486.q07] |

## Differential

- Leather rot smells and tastes bitter [W302.q18]; see [leather-rot.md](leather-rot.md).

## Limits

- No record states a solar radiation or an air temperature that causes the injury.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
