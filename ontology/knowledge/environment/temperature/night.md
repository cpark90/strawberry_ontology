---
id: ENV_TEMP_NIGHT
type: knowledge
title: "Nighttime temperature"
status: draft
domain: environment
sources: [PDF1, W320, W323, W324, W333, W626, W837, W839, W846, W172]
agreement: [PDF1, W626]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us, jp]
relations:
  related_to: [ENV_TARGETS_AIR_TEMPERATURE_BY_STAGE, ENV_TEMP_DAY, ENV_TEMP_LIMIT, ENV_CONTROL_HEATING_SET_POINTS_AND_CROWN_HEATING, ENV_CONTROL_HEAT_PUMP_HEATING_AND_DEHUMIDIFICATION]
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

## Second sources

| source | night temperature | ground |
|---|---|---|
| national table of Korea for forcing culture | 10 to 13 °C in growth promotion, 8 to 10 °C at bud emergence, 5 to 8 °C in flowering, 5 to 7 °C in enlargement, 5 °C in harvest | [W323.q01] |
| the same, hydroponic culture | lowest 8 °C or above | [W323.q03] |
| the same agency, start of insulation | below 13 °C | [W323.q02] |
| the same agency, cold wave | 5 °C or above | [W324.q01] |
| the same agency, table for winter | optimum 5 to 10 °C | [W626.q01] |
| Korean research article citing the agency | 7 °C or above | [W333.q12] |
| extension resource of the United States | 10 to 12 °C | [W320.q05] |
| Tochigi Prefecture, Japan, with a heater | lowest 8 °C | [W837.q01] |
| Chiba Prefecture, Japan, Tochiotome | 12 °C for 3 hours after sunset, then 5 °C | [W846.q01] |

- **5 against 8 °C in one trial**: with warm afternoons and long dosing of carbon dioxide, Tochiotome gave 1,293 g per plant at a night of 5 °C and
  1,341 g at 8 °C [W839.q01] [W839.q03] [W839.q04]. The usual house at 8 °C gave 1,150 g [W839.q02] [W839.q05].
- **Warm evening**: the heat after sunset [W846.q01] agrees with the standard of 13 °C for the evening of the first source [PDF1.p008.q10].
- **Agreement**: the range of 5 to 10 °C [PDF1.p016.q12] and the minimum of 5 °C [PDF1.p016.q14] stand in the Korean sources
  too [W626.q01] [W324.q01].
- **Difference**: the United States hold the night warmer and accept less than 10 °C only when the day makes up for it,
  because a low 24-hour mean reduces growth [W320.q05].
- **Warm nights**: above 16 to 18 °C the acid of the fruit rises and the ratio of sugar to acid falls [W320.q06]. The first
  source names poor roots [PDF1.p014.q18] and runners [PDF1.p048.q01] for warm nights.

## Limits

- The statement on a high night temperature with no day-night difference has no ground id; it is cited by its page
  (PDF1 p36).
- The night criteria differ between sections of the source (8 to 10 °C, 5 to 10 °C, a minimum of 8 °C, a minimum of 10 °C in
  the early insulation period); no unified criterion is chosen.
- The minimum of the night in harvest differs by system in Korea: 5 °C in the table [W323.q01] and 8 °C in hydroponic
  culture [W323.q03].
- The night value of 5 to 8 °C at flowering in the table for forcing culture [W323.q01] lies below the lowest limit temperature
  of 10 °C at flowering that a general table of the same administration gives [W172.q07]; the general table names no cropping
  type. The limits stand in ENV_TEMP_LIMIT.
