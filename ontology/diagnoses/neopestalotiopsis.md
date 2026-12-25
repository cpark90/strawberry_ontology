---
id: DX_NEOPESTALOTIOPSIS
type: diagnosis
title: "Neopestalotiopsis risk"
status: draft
sources: [W309, W569, W582]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us, kr]
relations:
  grounded_in: [DIS_NEOPESTALOTIOPSIS]
  consumes: [terms]
---
# Neopestalotiopsis risk

## Summary

This diagnosis holds the conditions of Neopestalotiopsis leaf spot, fruit rot and crown rot, grounded in the unit of knowledge `DIS_NEOPESTALOTIOPSIS` ([`../knowledge/diseases/neopestalotiopsis.md`](../knowledge/diseases/neopestalotiopsis.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Temperatures above 10 °C favor the disease, with an optimum of 25 to 30 °C [W309.q10]. Requires observation (`OBS_NONNUTRIENT`).
- Consecutive and prolonged rain favors the disease [W309.q10]. Requires observation (`OBS_NONNUTRIENT`).
- Fruit show dry, light tan, slightly sunken spots, later with black glossy spore droplets [W309.q07]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Leaves show brown spots with dark fruiting bodies in the tan centre of old tissue [W309.q08] [W309.q09]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Roots darken and the crown shows orange-brown necrosis, with stunting after transplanting [W309.q04] [W569.q02]. Requires observation (`OBS_CROWN_CUT`).
- The transplants of an outbreak share a nursery source [W309.q02]. Requires observation (`OBS_EXTENT_TREND`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `any:air-temp.neopesta-optimum & obs:OBS_NONNUTRIENT=prolonged-rain-on-foliage` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C2` | supports | `obs:OBS_NONNUTRIENT=prolonged-rain-on-foliage` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=tan-fruit-spots-with-black-droplets` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=brown-leaf-spots-with-black-fruiting-bodies` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_CROWN_CUT=orange-brown-necrosis` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_EXTENT_TREND=affected-plants-share-nursery-source` | mean | undetermined | n/a | n/a | none | `C6` |

The ground records that state the rows: `C1` [W309.q10]; `C2` [W309.q10]; `C3` [W309.q07]; `C4` [W309.q08] [W309.q09]; `C5` [W309.q04] [W569.q02]; `C6` [W309.q02].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.neopesta-optimum` | `air-temp` | trapezoid | 10 | 25 | 30 | undetermined | source | W309.q10 | the optimum of the disease |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | disease-free transplants; no work in wet plants; affected fields last; diseased plants removed with crown and roots | [W309.q13] [W309.q14] [W582.q09] [W582.q10] |
| conventional | multi-site protectants; isolates are resistant to strobilurins; no label against the disease in Florida at the reading date | [W309.q16] [W309.q17] [W309.q18] |

## Differential

- Anthracnose fruit rot gives a similar fruit spot [W309.q06]; a diagnosis needs a moist chamber or culture [W582.q02]; see [anthracnose.md](anthracnose.md).

## Limits

- The disease stayed within 5% in the Korean fields observed [W569.q04]; no record gives a prior by season in Korea.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
