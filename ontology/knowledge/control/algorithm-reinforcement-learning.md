---
id: CTL_ALGORITHM_REINFORCEMENT_LEARNING
type: knowledge
title: "Reinforcement learning for greenhouse control: results from simulation"
status: draft
domain: control
sources: [W553, W554, W556]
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
  related_to: [CTL_ALGORITHM_MODEL_PREDICTIVE_CONTROL, CTL_ALGORITHM_RULE_BASED_CONTROL, CTL_ALGORITHM_AUTONOMOUS_GREENHOUSE_CHALLENGE, CTL_MODEL_GREENHOUSE_CLIMATE_VANTHOOR_AND_GREENLIGHT]
---
# Reinforcement learning for greenhouse control: results from simulation

## Summary

Reinforcement learning trains a controller offline on many interactions with a simulated greenhouse [W554.q02]. In a simulated
tomato house two such controllers earned more than a fixed set of rules [W554.q09]; in a simulated lettuce house without
uncertainty the learned controller did worse than predictive control [W553.q10]. Both studies are simulations, and none treats
strawberry.

## How it is set up

1. The reward of the tomato study is the revenue of fruit growth minus the cost of heating, carbon dioxide and light
   [W554.q14], less a penalty for leaving the limits of the climate [W554.q19].
2. The simulator is a full climate and crop model; the tomato study used 28 states, 8 inputs and 10 weather variables
   [W554.q17].
3. A learned controller can also guide a predictive control, by a cost and a limit at the end of its horizon [W553.q21]; in the simulation
   the pair did better than either alone at short horizons [W553.q15].

## Results side by side

| study | crop and length | comparison | result | ground |
|---|---|---|---|---|
| GreenLight-Gym | tomato, 60 days | two learned controllers and fixed rules | the learned ones earned more at every level of uncertainty of the crop parameters | [W554.q13] [W554.q09] |
| RL-guided predictive control, no uncertainty | lettuce, 40 days | learned, predictive and combined control | the learned one was worst, since it handled the limits poorly | [W553.q17] [W553.q10] |
| the same, with uncertain parameters | lettuce, 40 days | the same | the learned one earned more than the others at short horizons, yet its total with the penalties for the limits was the lowest at every horizon | [W553.q11] [W553.q20] |

The two studies differ in crop, model, prices and baseline, so the results stand side by side and do not contradict each other.
In the tomato study the learned controllers used the lamps little, since the electricity cost more than the light earned
[W554.q10].

## Limits

- The authors of the tomato study call their result an upper limit, since perfect measurements and a known weather were assumed
  [W554.q12]; training and test used the same weather record [W554.q16].
- The rules that served as the baseline were not tuned [W554.q11].
- One or more teams of the Autonomous Greenhouse Challenge tried reinforcement learning on real tomato, and no team ran without
  humans in the loop [W556.q03] [W556.q09].
- No source read reports a learned controller that ran a real strawberry house.
