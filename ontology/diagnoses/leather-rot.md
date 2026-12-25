---
id: DX_LEATHER_ROT
type: diagnosis
title: "Leather rot risk"
status: draft
sources: [W300, W302, W587]
agreement: [W302, W587]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  grounded_in: [DIS_LEATHER_ROT]
  consumes: [terms]
---
# Leather rot risk

## Summary

This diagnosis holds the conditions of leather rot of fruit caused by Phytophthora cactorum, grounded in the unit of knowledge `DIS_LEATHER_ROT` ([`../knowledge/diseases/leather-rot.md`](../knowledge/diseases/leather-rot.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Diseased fruit turn brown to purple and leathery [W300.q38]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Affected berries have an unpleasant odor and a bitter taste [W302.q18]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Infection needs free water and is optimal at 17 to 25 °C [W302.q22] [W587.q03]. Requires observation (`OBS_NONNUTRIENT`).
- One hour of free water on the fruit suffices for infection; poorly drained sites and fruit on the soil favor it [W302.q22] [W302.q19]. Requires observation (`OBS_NONNUTRIENT`).
- Splashing water of rain or overhead irrigation spreads it [W302.q21]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=brown-leathery-fruit` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-rot-with-off-odor-and-bitter-taste` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `any:air-temp.leather-optimum & obs:OBS_NONNUTRIENT=standing-water-or-fruit-on-soil` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=standing-water-or-fruit-on-soil` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=overhead-irrigation-or-rain-splash` | mean | undetermined | n/a | n/a | none | `C5` |

The ground records that state the rows: `C1` [W300.q38]; `C2` [W302.q18]; `C3` [W302.q22] [W587.q03]; `C4` [W302.q22] [W302.q19]; `C5` [W302.q21].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.leather-optimum` | `air-temp` | trapezoid | undetermined | 17 | 25 | undetermined | source | W302.q22 | optimum temperature of infection |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | drainage, mulch that keeps fruit off the soil, drip irrigation, removal of diseased fruit | [W300.q42] [W302.q26] |
| conventional | mefenoxam, fosetyl-aluminum or phosphorous acid before splashing rain, by eastern United States data; the register of the country is checked | [W300.q43] |

## Differential

- Sun scald is the main look-alike [W587.q02]; see [sunscald.md](sunscald.md).

## Limits

- No record covers a protected bench crop; the disease is uncommon on annual plantings in California [W300.q41].
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
