---
id: ENV_TEMP_NIGHT
type: knowledge
title: "Nighttime temperature"
status: draft
domain: environment
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
---
# Nighttime temperature

## Summary

The night is kept at 8 to 10 °C to reduce the consumption of nutrients [PDF1.p014.q17]. The adequate night temperature is 5 to
10 °C as a standard, with 10 °C for fruit enlargement [PDF1.p016.q12], and the minimum temperature of management at night is
5 °C [PDF1.p016.q14]. A night temperature that is too high worsens root formation [PDF1.p014.q18], and at 5 °C or below at
night the pollen loses its ability to fertilize [PDF1.p036.q02].

## Criteria

- **Night range**: the night is kept at 8 to 10 °C to reduce the consumption of nutrients [PDF1.p014.q17].
- **Standard and fruit enlargement**: the adequate night temperature is 5 to 10 °C as a standard, and 10 °C is set for fruit
  enlargement [PDF1.p016.q12].
- **Under overgrowth**: when overgrowth is strong, the temperature is lowered slightly, to 8 °C [PDF1.p016.q13].
- **Minimum of management**: the minimum temperature of management at night is 5 °C [PDF1.p016.q14].
- **Middle growth period**: the minimum night temperature is managed at about 8 °C [PDF1.p015.q11]. The difference between
  the daytime and the nighttime temperature is kept at 8 to 10 °C [PDF1.p015.q10].
- **Late growth period**: the minimum temperature at dawn has to be about 7 °C [PDF1.p015.q13].
- **Heater management**: the evening hours, when nutrients move, have a standard of 13 °C [PDF1.p008.q10]. The night
  temperature is managed at a minimum of 8 °C [PDF1.p008.q11].
- **Early insulation period**: the night temperature is held at a minimum of 10 °C, with attention to the management of
  insulation [PDF1.p034.q01].

## Constraints and disorders

- **High night temperature**: when the night temperature is too high, root formation worsens [PDF1.p014.q18].
- **Excess runners**: runners occur in quantity under growth-promoting management at a night temperature of 17 °C or above
  [PDF1.p048.q01].
- **Poor fertilization**: at 5 °C or below at night the pollen loses its ability to fertilize [PDF1.p036.q02].
- **Low vigor**: under the heading of low vigor, the source lists the case of a high night temperature with no difference
  between the daytime and the nighttime temperature (PDF1 p36).

## Management

- **Cloudy days**: when the amount of light is small on a cloudy day, the night temperature is lowered [PDF1.p012.q08].
- **Early growth period**: on cloudy and rainy days the night temperature is lowered [PDF1.p015.q17].
- **Evening**: in the evening the house is kept warm for the translocation of assimilates, and the temperature is lowered
  gradually [PDF1.p016.q15].

## Related features

- **Feature**: `FT_NIGHTTEMP` (nighttime temperature in °C, 18 <= hour or hour < 6).
- **Condition grounded by this unit**: low nighttime temperature read on `FT_NIGHTTEMP`.
- **Control**: the insulation control `FT_CURTAIN` and the heating `FT_FCU_FAN`.

## Limits

- The statement on a high night temperature with no day-night difference has no ground id; it is cited by its page
  (PDF1 p36).
- The night criteria differ between sections of the source (8 to 10 °C, 5 to 10 °C, a minimum of 8 °C, a minimum of 10 °C in
  the early insulation period); no unified criterion is chosen.
