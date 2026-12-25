---
id: DX_SPOTTED_WING_DROSOPHILA
type: diagnosis
title: "Spotted wing drosophila risk"
status: draft
sources: [W301]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  grounded_in: [PEST_SPOTTED_WING_DROSOPHILA]
  consumes: [terms]
---
# Spotted wing drosophila risk

## Summary

This diagnosis holds the conditions of damage by the spotted wing drosophila, grounded in the unit of knowledge `PEST_SPOTTED_WING_DROSOPHILA` ([`../knowledge/pests/spotted-wing-drosophila.md`](../knowledge/pests/spotted-wing-drosophila.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Ripe fruit carry small depressions of the egg sting [W301.q08]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- White legless maggots feed inside soft brown fruit [W301.q04] [W301.q09]. Requires observation (`OBS_PEST`).
- Flies with a black spot on the male wing are caught in bait traps [W301.q02]. Requires observation (`OBS_PEST`).
- The flies are most active at 20 °C, activity falls above 30 °C and egg laying stops at about 33 °C [W301.q06].
- Extended harvest intervals leave overripe fruit and raise the damage [W301.q15]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=small-sting-depressions-on-ripe-fruit` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_PEST=white-maggots-in-ripe-fruit` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_PEST=flies-with-spotted-wing-in-trap` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | opposes | `any:air-temp.swd-hot` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=long-harvest-intervals-or-overripe-fruit-left` | mean | undetermined | n/a | n/a | none | `C5` |

The ground records that state the rows: `C1` [W301.q08]; `C2` [W301.q04] [W301.q09]; `C3` [W301.q02]; `C4` [W301.q06]; `C5` [W301.q15].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.swd-hot` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | above 86 °F activity falls and at about 91 °F egg laying stops; the source states Fahrenheit, so no breakpoint in °C is stored |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | short harvest intervals, removal and destruction of ripe and rotten fruit, traps checked weekly | [W301.q14] [W301.q15] [W301.q13] |
| conventional | malathion, pyrethroids and spinosyns where monitoring shows the fly; the register of the country is checked | [W301.q16] |

## Differential

- Sap beetles bore circular holes and are seen as beetles; see [sap-beetle.md](sap-beetle.md).

## Limits

- No source read reports the damage rate of the fly in Korean strawberry.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
