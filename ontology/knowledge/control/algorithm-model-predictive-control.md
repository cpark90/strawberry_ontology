---
id: CTL_ALGORITHM_MODEL_PREDICTIVE_CONTROL
type: knowledge
title: "Model predictive control: principle, a field test in a Korean strawberry house and the economic form"
status: draft
domain: control
sources: [W552, W553, W554]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, nl]
relations:
  related_to: [CTL_ALGORITHM_PROPORTIONAL_AND_PID_CONTROL, CTL_ALGORITHM_REINFORCEMENT_LEARNING, CTL_MODEL_MICROCLIMATE_PREDICTION_BY_MACHINE_LEARNING, CTL_MODEL_GREENHOUSE_CLIMATE_VANTHOOR_AND_GREENLIGHT, ENV_FAC_VENTILATION]
---
# Model predictive control: principle, a field test in a Korean strawberry house and the economic form

## Summary

Model predictive control computes the best actions over a horizon with a model, applies the first action and repeats the
computation at the next step [W553.q01]. A field test of six days in two strawberry houses in Korea compared a neural network
that predicted the temperature 30 minutes ahead with the proportional control of the farm: the root mean square error to the target
was 2.45 °C against 3.01 °C [W552.q10]. The economic form that maximizes profit was read for lettuce in simulation alone.

## Parts of the method

| part | in the strawberry test | in the lettuce simulation | ground |
|---|---|---|---|
| model | neural network with 15 inputs, inside temperature after 30 minutes | equations with four states: dry weight, carbon dioxide, temperature, humidity | [W552.q17] [W552.q05] [W553.q08] |
| objective | smallest difference between the predicted and the target temperature | revenue of the crop minus the costs of heating and carbon dioxide | [W552.q06] [W553.q02] |
| actions | opening of three roof and three side windows | carbon dioxide, ventilation, heating | [W552.q04] [W553.q03] |
| step | undetermined | 30 minutes | [W553.q07] |

## Field test in strawberry houses

1. The farm had three single-span film houses of about 500 m2 each, 7 m wide and 70 m long [W552.q01] [W552.q02].
2. The model learned from two months of records of the proportional control, March to May 2018 [W552.q14]. In validation its
   temperature had a root mean square error of 0.78 °C [W552.q08].
3. A simulation of 11 May gave an error to the target of 1.54 °C against about 2.50 °C for the conventional control [W552.q09].
4. The new control moved the windows more often or more finely than the conventional one [W552.q11].
5. The small on-site computer needed about 1.1 s at full load per decision and could not monitor at the same time, so a server
   was added [W552.q13] [W552.q19].

## Economic form

The objective of the lettuce study is `EPI = r·x1(tf) − Σ(c1·u1 + c3·u3)·Δt`: the price r times the final dry weight, minus the
cost of carbon dioxide u1 and of heating u3 [W553.q03] [W553.q18]. A steady set point is not wanted there, since the best
economic operation changes temperature, humidity and carbon dioxide all the time [W553.q16].

| constraint | value for lettuce | ground |
|---|---|---|
| carbon dioxide | 500 to 1,600 ppm | [W553.q05] |
| temperature | 10 to 20 °C | [W553.q05] |
| relative humidity | at most 80%, tightened to 78% under uncertainty | [W553.q05] [W553.q14] |
| change of an actuator per step | at most one tenth of its range | [W553.q06] |

Limits on the climate stand in the objective as penalties and not as hard limits [W553.q04]. In the case without uncertainty the horizon mattered most below four
hours: beyond it, plain predictive control matched the version guided by a learned policy [W553.q09].

## Limits

- The strawberry test ran in May for six days with one house per control, and measured temperature alone. It reports no yield, no
  energy use and no statistical test [W552.q10].
- The authors state that their network controls better only in the greenhouse in which it was trained [W552.q20].
- The lettuce study assumes that the weather and all states, the dry weight included, are known [W553.q12] [W553.q13]. In a real house
  the grower has no direct access to the dry weight of the crop [W553.q19].
- Predictive control needs high computing effort, more so with detailed models and long horizons [W554.q01].
- No source read reports a saving of energy or a gain in yield by predictive control in a real strawberry house.
