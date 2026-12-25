---
id: DX_RHIZOPUS_ROT
type: diagnosis
title: "Rhizopus rot risk"
status: draft
sources: [W300]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  grounded_in: [DIS_RHIZOPUS_ROT]
  consumes: [terms]
---
# Rhizopus rot risk

## Summary

This diagnosis holds the conditions of Rhizopus rot and Mucor fruit rot, grounded in the unit of knowledge `DIS_RHIZOPUS_ROT` ([`../knowledge/diseases/rhizopus-rot.md`](../knowledge/diseases/rhizopus-rot.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Discolored water-soaked spots show on the fruit, which becomes limp and leaks [W300.q44] [W300.q76]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- White mycelium with black spherical sporangia covers the berry under high humidity [W300.q45]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Rhizopus enters through wounds [W300.q47], and discarded berries and refuse are removed [W300.q49]. Requires observation (`OBS_NONNUTRIENT`).
- Rhizopus stops growing below 8 to 10 °C [W300.q48].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=water-soaked-leaking-fruit` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=white-mould-with-black-heads-on-fruit` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=wounded-or-overripe-fruit-left` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | opposes | `any:air-temp.rhizopus-cold` | mean | undetermined | n/a | n/a | none | `C4` |

The ground records that state the rows: `C1` [W300.q44] [W300.q76]; `C2` [W300.q45]; `C3` [W300.q47] [W300.q49]; `C4` [W300.q48].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.rhizopus-cold` | `air-temp` | left | n/a | n/a | 8 | 10 | source | W300.q48 | below 46 to 50 °F (8 to 10 °C) the fungus stops growing |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | rapid cooling after harvest, removal of ripe fruit and refuse, picking of the whole fruit | [W300.q48] [W300.q49] [W300.q50] |
| conventional | fungicide applications are not recommended | [W300.q51] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | summer | higher | elicited | W300.q47 | most active in the warmer months of late summer |

## Differential

- Mucor sporangia look wet and sticky and those of Rhizopus dry [W300.q46].

## Limits

- Some species of Mucor are not inhibited by cold [W300.q52], so the opposing row does not exclude a Mucor rot.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
