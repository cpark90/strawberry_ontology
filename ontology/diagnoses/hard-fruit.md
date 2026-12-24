---
id: DX_HARD_FRUIT
type: diagnosis
title: "Hard fruit"
status: draft
aliases: [DGN_HARD_FRUIT]
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PHY_HARD_FRUIT]
  consumes: [terms]
---
# Hard fruit

## Summary

`DX_HARD_FRUIT` is the disorder of hard fruit. The diagnosis is based on conditions of knowledge: it is evaluated when its
observations and conditions hold. Its conditions are grounded in the unit
[`../knowledge/physiological/hard-fruit.md`](../knowledge/physiological/hard-fruit.md) (`PHY_HARD_FRUIT`). Hard fruit occurs
through high temperature inside the facility in spring [PDF1.p076.q01] [PDF1.p076.q07].

## Conditions

- **High temperature inside the facility in spring**: hard fruit occurs through high temperature inside the facility in spring
  [PDF1.p076.q01] [PDF1.p076.q07].
- **Weakened plant vigor and pest damage** (requires observation, `OBS_PEST`): it occurs when the plant vigor weakens and pests
  cause damage [PDF1.p076.q02] [PDF1.p076.q07]. It is fruit damaged by thrips [PDF1.p076.q02] [PDF1.p076.q08].
- **Poor ventilation**: under the disorder symptoms of poor enlargement, the source states that they occur frequently with
  reduced plant vigor and poor ventilation inside the facility [PDF1.p076.q03].
- **Symptom on the fruit** (requires observation, `OBS_IMAGE`): the enlargement of the fruit is poor, and the fruit has become
  a hard, yellowish brown fruit [PDF1.p076.q08]. The sucking damage of thrips makes the enlargement of the fruit poor, and the
  fruit becomes a small fruit that is hardened and yellowish brown (PDF1 p76).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `any:air-temp.hard-fruit-high` | mean | undetermined | n/a | n/a | none | C1 |
| C2 | supports | `obs:OBS_SYMPTOM_PATTERN=weak-vigor & obs:OBS_PEST=pest-damage-present` | mean | undetermined | n/a | n/a | none | pest-damage |
| C3 | supports | `obs:OBS_PEST=thrips-damage-on-fruit` | mean | undetermined | n/a | n/a | none | pest-damage |
| C4 | supports | `obs:OBS_SYMPTOM_PATTERN=weak-vigor & obs:OBS_NONNUTRIENT=insufficient-ventilation` | mean | strong | elicited | PDF1.p076.q03 | occurs heavily | C4 |
| C5 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-hard-and-yellowish-brown` | mean | undetermined | n/a | n/a | none | C5 |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.hard-fruit-high` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | hard fruit occurs through high temperature inside the facility in spring, PDF1.p076.q01; the source gives no number |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | spring | higher | elicited | PDF1.p076.q01 | occurs in spring |

## Differential

- **Pests and physiological disorders**: the sucking damage of thrips is the direct cause of hard fruit, so the diagnosis
  touches the group of diseases and pests; the unit of knowledge classes it as a physiological disorder (poor enlargement).
  Its mark is a small fruit that cannot enlarge and hardens yellowish brown.
- **After the observation**: the diagnosis is differentiated by
  [`../rules/differential-exclusion.md`](../rules/differential-exclusion.md).

## Measures

- **Ventilation, topdressing and removal**: a proper temperature is maintained by the management of ventilation, topdressing
  for the management of fruiting is applied, and severely affected fruit is removed [PDF1.p076.q09].
- **Fertilization**: nutrients are applied in balance, and fertilizer that contains trace components is drenched
  [PDF1.p076.q09].

## Limits

- No source gives a quantitative threshold: PDF1 p76 states no temperature or numeric criterion specific to hard fruit. It
  states only the qualitative conditions of high temperature inside the facility in spring, weakened plant vigor and poor
  ventilation.
- The sentence on the sucking damage of thrips and the small hardened fruit is a reading of the two statements of
  [PDF1.p076.q08]; it carries a page and no ground id.
- The term `air-temp.hard-fruit-high` has the shape `word` and is not evaluated, so the sensors of a farm reach no row
  of this diagnosis and every other row requires observation.
- The statement on reduced plant vigor and poor ventilation [PDF1.p076.q03] stands in the source over the disorders of poor
  enlargement as a group, of which hard fruit is one.
- The ventilation stands under `OBS_NONNUTRIENT`, the item that asks for the growing environment.
