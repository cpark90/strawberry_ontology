---
id: DX_CHARCOAL_ROT
type: diagnosis
title: "Charcoal rot risk"
status: draft
sources: [W300, W564]
agreement: [W300, W564]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  grounded_in: [DIS_CHARCOAL_ROT]
  consumes: [terms]
---
# Charcoal rot risk

## Summary

This diagnosis holds the conditions of charcoal rot caused by Macrophomina, grounded in the unit of knowledge `DIS_CHARCOAL_ROT` ([`../knowledge/diseases/charcoal-rot.md`](../knowledge/diseases/charcoal-rot.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- The foliage wilts and the older leaves die while the youngest central leaves stay green [W300.q10]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- The cut crown shows dark to orange or reddish-brown dead tissue along the margins and the woody ring [W300.q12] [W564.q02]. Requires observation (`OBS_CROWN_CUT`).
- A temperature of about 30 °C favors infection [W564.q03] [W300.q13]. Requires observation (`OBS_NONNUTRIENT`).
- Low soil moisture and sandy soil favor infection [W564.q03].
- The disease is most severe in a plant stressed by weather, water, poor soil or a heavy fruit load [W300.q13]. Requires observation (`OBS_NONNUTRIENT`).
- The symptoms first show after the plants begin to bear fruit or are stressed [W300.q11]. Requires observation (`OBS_EXTENT_TREND`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=wilting-old-leaves-youngest-green` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_CROWN_CUT=reddish-brown-margins-and-woody-ring` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `any:air-temp.charcoal-hot & obs:OBS_NONNUTRIENT=water-or-fruit-load-stress` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `all:substrate-water.charcoal-dry` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=water-or-fruit-load-stress` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_EXTENT_TREND=onset-after-fruiting-begins` | mean | undetermined | n/a | n/a | none | `C6` |

The ground records that state the rows: `C1` [W300.q10]; `C2` [W300.q12] [W564.q02]; `C3` [W564.q03] [W300.q13]; `C4` [W564.q03]; `C5` [W300.q13]; `C6` [W300.q11].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.charcoal-hot` | `air-temp` | trapezoid | undetermined | 30 | 30 | undetermined | source | W564.q03 | about 30 °C favors infection |
| `substrate-water.charcoal-dry` | `substrate-water` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | low soil moisture; no number |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | stress is managed first: irrigation by demand and control of mites | [W300.q21] [W300.q22] |
| conventional | preplant fumigation; the pathogen stays at the bed shoulders after drip application; the register of the country is checked | [W300.q17] [W300.q19] |

## Differential

- The dieback and crown color equal those of Fusarium wilt; a laboratory confirms [W300.q14]; see [wilt.md](wilt.md).
- With Fusarium wilt the inner tissues of the main roots are typically not discolored [W300.q34].

## Limits

- No source read reports the disease in a Korean field.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
