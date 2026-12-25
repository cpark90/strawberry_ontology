---
id: CTL_ALGORITHM_RULE_BASED_CONTROL
type: knowledge
title: "Rule-based control of a greenhouse: a worked set of rules and its weakness"
status: draft
domain: control
sources: [W554, W556]
confidence: low
indirect: crop
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [nl]
relations:
  related_to: [CTL_ALGORITHM_ON_OFF_AND_STEP_CONTROL, CTL_ALGORITHM_REINFORCEMENT_LEARNING, CTL_ALGORITHM_FUZZY_CONTROL, ENV_CONTROL_CLIMATE_STRATEGY_BY_STAGE]
---
# Rule-based control of a greenhouse: a worked set of rules and its weakness

## Summary

A rule-based controller encodes the strategy of a grower as conditions and actions. A benchmark for greenhouse control prints a
full set of rules for lamps, carbon dioxide, heating, vents and screens of a Dutch tomato house. In that simulation the fixed
rules earned less than learned controllers, and the authors state that tuned rules would compete better [W554.q09] [W554.q11].

## The set of rules

The values are those of a simulated tomato crop and no targets for strawberry.

| actuator | condition and action | ground |
|---|---|---|
| lamps | on from 00:00 to 18:00, off when the outside radiation exceeds 400 W/m2 or when the forecast radiation sum of the day is above 10 MJ/m2 | [W554.q03] |
| carbon dioxide | injected in the light period below 800 ppm | [W554.q04] |
| heating | on below 19.5 °C in the light period and below 16.5 °C in the dark period | [W554.q05] |
| roof vents | open at 5 °C above the set point or above 85% relative humidity; closed at 1 °C below the set point | [W554.q06] |
| thermal screen | closed below 5 °C outside by day and below 10 °C by night; opened at 4 °C above the set point or above 85% relative humidity | [W554.q07] |
| blackout screen | closed when the lamps are on in the dark period | [W554.q20] |

Heating, carbon dioxide and vents act in proportion to the deviation, so the rules decide when and a proportional control
decides how much [W554.q04] [W554.q05] [W554.q06].

## What the set shows for the design of rules

1. Each actuator needs an opening and a closing condition; the vent rule keeps a gap of 6 °C between them, computed from the two
   thresholds [W554.q06].
2. High humidity opens vents and screens whatever the temperature is [W554.q06] [W554.q07].
3. A forecast enters a rule as a threshold, as in the rule of the lamps [W554.q03].
4. A fixed rule does not foresee a delay: the authors name the delayed effect of the vents on humidity as a possible
   cause of the many violations of the limits [W554.q15].

## Use beside other methods

- The rules serve as the baseline against which a learned controller is measured [W554.q18].
- The teams of the second Autonomous Greenhouse Challenge on tomato used rules beside predictive and learned algorithms
  [W556.q03].

## Limits

- The comparison is a simulation of 60 days with one weather record [W554.q13] [W554.q16].
- The authors state that tuned rules give a stronger baseline [W554.q11], and the light cost more than it earned at the prices of
  the simulation [W554.q10].
- No source read prints a tested set of rules for a strawberry house.
