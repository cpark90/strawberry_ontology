---
id: CTL_METHOD_LIGHTING_BY_DAILY_LIGHT_INTEGRAL
type: knowledge
title: "Lighting control by the daily light integral: lamps and shade towards one target"
status: draft
domain: control
sources: [W321, W336, W534, W546, W547]
confidence: low
indirect: crop
applies_to:
  system: [elevated-hydroponic]
  practice: [undetermined]
  cropping_type: [forcing]
  stage: [vegetative, flowering, fruiting, harvest]
  cultivar: [undetermined]
  region: [us, jp]
relations:
  related_to: [ENV_LIGHT, ENV_TARGETS_DAILY_LIGHT_INTEGRAL, ENV_CONTROL_SUPPLEMENTAL_LIGHTING, ENV_CONTROL_DAY_EXTENSION_LIGHTING, CROP_NETHERLANDS_METHOD_LIGHTING_AND_DAY_LENGTH, CTL_METHOD_COORDINATION_AND_PRIORITIES]
---
# Lighting control by the daily light integral: lamps and shade towards one target

## Summary

Control by the daily light integral switches lamps by the light that is still missing from the target of the day, not by the light of the moment [W546.q06]. A
rule set from Cornell in the United States keeps the lamps off as long as the rest of the day, lamps included, can still reach the target
[W546.q06], and closes a shade when the day is about to exceed it [W546.q08]. The target for strawberry of at least 12 mol per m2 and day
is that of an extension resource of the United States [W321.q10].

## Rules for lamps

1. In bright months the lamps stay off in the first hours after sunrise, since sun is expected [W546.q03].
2. If the sum at solar noon is below a quarter of the target, the lamps are allowed at once [W546.q04].
3. When the sum of the sun meets the target course of the hour, the lamps go off [W546.q05].
4. When lamps started one hour later could still reach the target without any more sun, the lamps wait [W546.q06].
5. As much lighting as possible is moved into the hours of cheap electricity [W546.q07].

The rules aim at one equal sum each day [W546.q01] and use no weather forecast [W546.q02].

## Rule for the shade

From two hours after sunrise to one hour before sunset the controller projects the sum to the end of the day. The shade closes when the
projection exceeds the target and opens otherwise [W546.q09] [W546.q08].

## Fit to strawberry

| point | statement | ground |
|---|---|---|
| target | at least 12 mol per m2 and day from sun and lamps | [W321.q10] |
| light added by 100 to 200 micromoles per m2 and second | 4.68 to 9.36 mol in 13 hours | [W321.q08] [W321.q09] |
| limit by day length | 12 hours of light suited Fukuoka S6 in forcing; the hours follow the photoperiodic type of the cultivar | [W336.q04] [W321.q11] |
| when lamps add little | days with more than 20 MJ per m2 of solar radiation | [W547.q04] |

On Ishigaki Island, Japan, lamps by day raised the fruits per plant from 45.3 to 56.2 under the same climate control [W547.q03].

Lighting against dormancy has another purpose than the light sum; the program of Yamaguchi holds it as a separate action [W534.q24], and the unit ENV_CONTROL_DAY_EXTENSION_LIGHTING holds it.

## Limits

- The rule set comes from a patent on lettuce with lamps that are on or off, and its length of the delay after sunrise is not a number that holds
  for another place. The abstract of the patent names weather data among its inputs, and its description states that the algorithm relies on none
  [W546.q02].
- The rules move light into the hours of cheap electricity [W546.q07] and know no photoperiod of strawberry; the hours of light have to fit the
  photoperiodic type of the cultivar [W321.q11].
- No source read reports a strawberry trial of a control by the daily light integral or its cost in Korea.
