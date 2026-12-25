---
id: DX_VERTICILLIUM_WILT
type: diagnosis
title: "Verticillium wilt risk"
status: draft
sources: [W300, W302]
agreement: [W300, W302]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  grounded_in: [DIS_VERTICILLIUM_WILT]
  consumes: [terms]
---
# Verticillium wilt risk

## Summary

This diagnosis holds the conditions of Verticillium wilt, grounded in the unit of knowledge `DIS_VERTICILLIUM_WILT` ([`../knowledge/diseases/verticillium-wilt.md`](../knowledge/diseases/verticillium-wilt.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- The outer leaves brown at the margins and between the veins and collapse while the inner leaves stay green [W300.q25] [W302.q39]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Cool overcast weather interspersed with warm bright days favors the disease [W302.q37]. Requires observation (`OBS_NONNUTRIENT`).
- Infection and development can take place at a soil temperature of 21 to 24 °C [W302.q37]. Requires observation (`OBS_NONNUTRIENT`).
- Inoculum is high after a susceptible crop, and high nitrogen raises the severity [W300.q27]. Requires observation (`OBS_NONNUTRIENT`).
- The first symptoms of a new planting show when runners form, and of an older one just before picking [W302.q38]. Requires observation (`OBS_EXTENT_TREND`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=outer-leaves-brown-inner-green` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_NONNUTRIENT=cool-overcast-then-warm-bright-weather` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `all:substrate-temp.verticillium-range & obs:OBS_NONNUTRIENT=cool-overcast-then-warm-bright-weather` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=susceptible-preceding-crop-or-high-nitrogen` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_EXTENT_TREND=onset-at-runner-formation-or-before-picking` | mean | strong | elicited | W302.q38 | often | `C5` |

The ground records that state the rows: `C1` [W300.q25] [W302.q39]; `C2` [W302.q37]; `C3` [W302.q37]; `C4` [W300.q27]; `C5` [W302.q38].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `substrate-temp.verticillium-range` | `substrate-temp` | trapezoid | undetermined | 21 | 24 | undetermined | source | W302.q37 | soil temperature of infection |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | clean field and planting stock, rotation with broccoli and its residue, tolerant cultivars | [W300.q28] [W300.q29] [W300.q30] |
| conventional | preplant fumigation | [W300.q28] |
| organic | solarization of beds under hot weather | [W300.q31] |

## Differential

- Inner leaves that stay green sometimes help to tell the disease from Phytophthora crown rot [W300.q25]; see [phytophthora.md](phytophthora.md).

## Limits

- No source read reports the disease in a Korean strawberry field.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
