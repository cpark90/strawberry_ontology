---
id: DX_WHITE_TIP_FRUIT
type: diagnosis
title: "White-tip fruit"
status: draft
sources: [W470, W475, W476]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [jp, kr]
relations:
  grounded_in: [PHY_WHITE_TIP_FRUIT]
  consumes: [terms]
---
# White-tip fruit

## Summary

This diagnosis holds the conditions of white-tip and tip mottled fruit, grounded in the unit of knowledge `PHY_WHITE_TIP_FRUIT` ([`../knowledge/physiological/white-tip-fruit.md`](../knowledge/physiological/white-tip-fruit.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- The tip of ripe fruit lacks color [W475.q04]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Low temperature by day is the main condition in Saga i9 [W475.q03]. Requires observation (`OBS_NONNUTRIENT`).
- A day maximum of 20 °C raised the disorder against a house of 23 to 27 °C in Skyberry [W476.q11] [W476.q08]. Requires observation (`OBS_STAGE`).
- A soil of pH 4.5 and a low rate of fertilizer raised the share [W475.q10] [W475.q07]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=uncolored-fruit-tip` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_NONNUTRIENT=low-day-temperature-in-cold-season` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `day:air-temp.white-tip-cool-day & obs:OBS_STAGE=fruiting` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=acid-soil-or-low-fertilizer` | mean | undetermined | n/a | n/a | none | `C4` |

The ground records that state the rows: `C1` [W475.q04]; `C2` [W475.q03]; `C3` [W476.q11] [W476.q08]; `C4` [W475.q10] [W475.q07].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.white-tip-cool-day` | `air-temp` | left | n/a | n/a | 20 | 23 | source | W476.q11 | a house at most 20 °C by day against 23 to 27 °C |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | warmer days in the severe cold season; a low soil pH and a short supply of fertilizer are avoided | [W475.q03] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | winter | higher | elicited | W475.q03 | low temperature by day in the severe cold season |

## Differential

- Albinism gives pale soft flesh of the whole fruit [W470.q37]; see [albinism.md](albinism.md).

## Limits

- The sources differ by cultivar: nitrogen had no effect in Skyberry [W476.q05].
- PDF1 names a high night temperature, a low soil temperature, water and calcium shortage as causes (PDF1 p72); no row renders this page.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
