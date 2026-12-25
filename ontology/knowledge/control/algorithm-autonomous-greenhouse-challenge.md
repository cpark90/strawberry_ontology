---
id: CTL_ALGORITHM_AUTONOMOUS_GREENHOUSE_CHALLENGE
type: knowledge
title: "Autonomous Greenhouse Challenge, second edition: remote control of real tomato compartments"
status: draft
domain: control
sources: [W556]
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
  related_to: [CTL_ALGORITHM_MODEL_PREDICTIVE_CONTROL, CTL_ALGORITHM_REINFORCEMENT_LEARNING, CTL_ALGORITHM_RULE_BASED_CONTROL, CROP_HYDROPONIC_IRRIGATION_CONTROL_BY_RADIATION_AND_MOISTURE]
---
# Autonomous Greenhouse Challenge, second edition: remote control of real tomato compartments

## Summary

Five teams controlled real greenhouse compartments with cherry tomato from a distance by their own algorithms, and Dutch growers
ran a sixth compartment by hand as a reference [W556.q01] [W556.q02] [W556.q16]. Every team reached a higher net profit than the
reference, 3.19 to 6.86 against 3.10 €/m2 [W556.q06] [W556.q07]. No team ran fully autonomously: humans stayed in the loop
[W556.q09]. The crop was tomato, so the figures are no result for strawberry.

## Set-up

| element | value | ground |
|---|---|---|
| place | Bleiswijk, the Netherlands, six compartments of 96 m2 | [W556.q01] |
| harvest | 2020-02-13 to 2020-05-29 | [W556.q05] |
| exchange of set points and data | every 5 minutes | [W556.q04] |
| algorithms | rules, data-enabled predictive control, recurrent networks, reinforcement learning, imitation learning | [W556.q03] |
| preparation | training in a virtual greenhouse before the crop | [W556.q19] |

## Economic result

| compartment | costs, €/m2 | income, €/m2 | net profit, €/m2 | ground |
|---|---|---|---|---|
| 306, winning team | 26.07 | 37.22 | 6.86 | [W556.q06] |
| 302 | 25.04 | 35.27 | 6.27 | [W556.q06] |
| 305 | 28.64 | 35.09 | 3.59 | [W556.q06] |
| 304 | 25.36 | 33.00 | 3.35 | [W556.q06] |
| 301 | 29.58 | 36.73 | 3.19 | [W556.q06] |
| 303, growers | 29.38 | 35.56 | 3.10 | [W556.q06] |

The growers used much heat, water and nutrients [W556.q08]. The irrigation supply differed between the teams from 533 to 832 L/m2
[W556.q18].

## Structure of the winning control

1. The scheme had three levels: strategic, tactical and operational [W556.q10].
2. The strategic level fed the tactical level, which made set points for 24 hours from the weather forecast and the measured climate [W556.q11].
3. Irrigation followed the sum of solar radiation and the gradient of the water content in the slab since the last irrigation
   [W556.q12].
4. The split follows the speed of the processes: the climate and photosynthesis respond fast, growth and production slowly
   [W556.q17].

## What the analysis found

- In a simulation of the six crops, with the climate model KASPRO and the crop model INTKAM [W556.q21], net profit reacted far more
  to artificial light than to carbon dioxide or temperature [W556.q13].
- The lack of objective crop data holds back such algorithms [W556.q14].
- One compartment showed a peak of the electrical conductivity of the drain, which the authors put down to an algorithm that neglected it for a time
  [W556.q15].

## Limits

- Each strategy ran in one compartment without a repetition, under the prices of the challenge.
- The columns do not subtract to the net profit: 37.22 minus 26.07 is 11.15 and not 6.86 [W556.q06]. The source read does not
  explain the difference in the parts read.
- The text names 33.0 €/m2 as the cost of team 302, the table 25.04 [W556.q20] [W556.q06].
- No source read reports such a challenge with strawberry.
