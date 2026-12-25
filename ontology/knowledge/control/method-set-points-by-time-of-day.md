---
id: CTL_METHOD_SET_POINTS_BY_TIME_OF_DAY
type: knowledge
title: "Temperature set points by the time of day: four to six periods with ramps"
status: draft
domain: control
sources: [PDF1, W323, W534, W535, W536, W537]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [undetermined]
  cropping_type: [forcing]
  stage: [vegetative, flowering, fruiting, harvest]
  cultivar: [undetermined]
  region: [jp, kr]
relations:
  related_to: [ENV_TEMP_DAY, ENV_TEMP_NIGHT, ENV_TARGETS_AIR_TEMPERATURE_BY_STAGE, ENV_CONTROL_CLIMATE_STRATEGY_BY_STAGE, CROP_JAPAN_METHOD_ENVIRONMENTAL_CONTROL_AND_LIGHTING, CTL_METHOD_MEAN_TEMPERATURE_AND_INTEGRATION, CTL_METHOD_VENTILATION_CONTROL, CTL_METHOD_CONDENSATION_AT_SUNRISE, CTL_METHOD_CHECKING_AND_TUNING_FROM_LOGS]
---
# Temperature set points by the time of day: four to six periods with ramps

## Summary

A controller divides the day into periods, gives each a set point for heating and one for ventilation, and joins them by ramps. Three
programs for strawberry in Japan state such periods for winter [W534.q09] [W535.q02] [W536.q01], and a Korean lecture material divides the
day into morning, afternoon, early evening and night [PDF1.p011.q08]. The programs differ in the afternoon: the Korean lecture material lets
the house cool from noon, and the program of Yamaguchi holds it warm until one hour before sunset.

## Program tied to sunrise and sunset, Yamaguchi, winter

The program renders the management of master growers of strawberry and tomato: stepwise heating from before dawn, a gentle course of
temperature and a rather high temperature held towards sunset [W534.q01] [W534.q02].

| period | ventilation target | ground |
|---|---|---|
| 2 hours after sunset to 2 hours after sunrise | 17 °C or below | [W534.q09] |
| 2 hours after sunrise to 30 minutes before solar noon | stepwise rise towards 22 °C | [W534.q10] |
| 30 minutes before to 1 hour after solar noon | 22 to 26 °C, stepped by the radiation | [W534.q11] |
| 1 hour after solar noon to 1 hour before sunset | held within 22 to 26 °C | [W534.q12] |
| 1 hour before to 2 hours after sunset | stepwise fall towards 17 °C | [W534.q13] |

| period | heating target | ground |
|---|---|---|
| 2 hours after sunset to 2 hours before sunrise | 11 °C or more | [W534.q21] |
| 2 hours before to 1 hour after sunrise | straight line from 11 to 15 °C | [W534.q21] |
| 1 hour after sunrise to 1 hour before sunset | 15 °C or more | [W534.q22] |
| 1 hour before to 2 hours after sunset | straight line from 15 to 11 °C | [W534.q22] |

The night value of the heater is a target for tomato [W534.q23]. For strawberry the program aims at a constant daily mean of 15 °C in
winter, which it links to continuous flower formation [W534.q04]. It ran in strawberry houses at three places of the prefecture [W534.q26].

## Program by clock hours, elevated beds, November to January

| start of ventilation | start of heating | carbon dioxide | ground |
|---|---|---|---|
| 28 °C from 17:00 to 6:30; 27.5 °C to 12:30; 25.5 °C to 13:00; 26 °C to 16:00; 27 °C to 17:00 | 9 °C from 17:00 to 6:30; 12 °C to 8:00; 14 °C to 17:00 | about 7:30 to 17:30 | [W536.q01] [W536.q02] [W536.q03] |

The table holds for winter [W536.q10]. The authors call the values standard and ask for a change to the climate of the region [W536.q08].

## Program of a grower with Tochiotome, soil culture

The ventilation target is set at up to eight points of the day, joined by straight lines [W535.q07].

| time of year | course of the ventilation target | ground |
|---|---|---|
| December to January | 20 °C until 9:00, a rise to 25 °C at 11:00, 25 °C until 13:00, about 27.5 °C from 14:00 to 15:30, a fall to 20 °C at 18:00 | [W535.q02] |
| January to February | 20 °C until 9:00, a rise to about 27 °C at 13:00, 25 °C at 15:00, 20 °C from 16:00 | [W535.q03] |
| from late February | 15 °C until 6:00, a rise to 20 °C at 11:00, 20 °C until 14:00, about 18 °C at 17:00, 15 °C from 17:30 | [W535.q04] |

## Range in a trial with Marihime

The experiment station of Wakayama, Japan, set the ventilation between 23 and 28 °C by day and the heating between 3 and 9 °C at night by
the time of the season [W537.q11].

## Program of the Korean lecture material

| period | value | ground |
|---|---|---|
| morning | 20 to 25 °C | [PDF1.p011.q08] [PDF1.p014.q11] |
| afternoon | 15 to 18 °C on one page, 18 to 20 °C on another | [PDF1.p011.q08] [PDF1.p014.q11] |
| early evening, when nutrients move | 12 to 13 °C on one page, 13 to 15 °C on another | [PDF1.p011.q08] [PDF1.p014.q12] |
| night | 6 to 8 °C, with about 8 to 10 °C called suitable | [PDF1.p011.q08] |

## Adjustment by radiation and weather

1. The program of Yamaguchi raises the ventilation target by 2 °C when the radiation sum at solar noon is 5 MJ per m2 or more, and by 4 °C
   when it is 7 MJ or more one hour after solar noon [W534.q18].
2. The guide of Ibaraki puts the peak into the time of strong light, 11:00 to noon, and keeps the house warm after it so that the sugars
   move to the fruit [W535.q37].
3. On a dull or rainy day the targets are lower, and after sunset they lie somewhat below those of a clear day, against losses by
   respiration [W535.q38] [W535.q39].
4. With carbon dioxide by day the guide manages the temperature higher [W535.q40].
5. The stage or the season sets the level of the curve; the unit ENV_TARGETS_AIR_TEMPERATURE_BY_STAGE holds these levels.

## Where the parts of a program stand

- The level by stage, for example 23 to 25 °C by day and 5 to 8 °C at night in flowering in Korea [W323.q01]:
  ENV_TARGETS_AIR_TEMPERATURE_BY_STAGE.
- The gap between heating and ventilation: CTL_METHOD_VENTILATION_CONTROL.
- The speed of the morning ramp: CTL_METHOD_CONDENSATION_AT_SUNRISE.
- The check of the curve against the logged temperature: CTL_METHOD_CHECKING_AND_TUNING_FROM_LOGS.

## Limits

- The courses of the afternoon differ: 15 to 18 °C or 18 to 20 °C in the Korean lecture material [PDF1.p011.q08] [PDF1.p014.q11] and 22 to 26 °C in
  the program of Yamaguchi [W534.q12]. No source read compares the two in one trial.
- The hours of W536 and the values of W535 were read from graphs and are rounded.
- No program read states periods for semi-forcing or summer production, and none was tested on the cultivar Seolhyang.
