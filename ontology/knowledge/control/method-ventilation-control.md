---
id: CTL_METHOD_VENTILATION_CONTROL
type: knowledge
title: "Ventilation control: set point, proportional band and limits by wind, rain and cold"
status: draft
domain: control
sources: [W147, W172, W324, W534, W535, W536, W538, W539, W952, W482]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [undetermined]
  cropping_type: [forcing]
  stage: [vegetative, flowering, fruiting, harvest]
  cultivar: [undetermined]
  region: [jp, kr, gb, nz]
relations:
  related_to: [ENV_FAC_VENTILATION, ENV_CONTROL_VENTILATION_AND_DEHUMIDIFICATION, ENV_CONTROL_SUMMER_HOUSE_COOLING, CTL_METHOD_SET_POINTS_BY_TIME_OF_DAY, CTL_METHOD_HUMIDITY_CONTROL, CTL_METHOD_COORDINATION_AND_PRIORITIES]
---
# Ventilation control: set point, proportional band and limits by wind, rain and cold

## Summary

A vent opens by the distance of the house temperature from the ventilation set point, over a proportional band that widens or narrows
with the weather [W538.q10], and rain, wind and cold air limit the opening. A program for strawberry and tomato in Yamaguchi, Japan, states most limits in numbers
[W534.q14] [W534.q16] [W534.q17]. In a field case with strawberry the side vent moved 12 to 75 times a day on three logged days
[W535.q08] [W535.q10].

## Set point and band

1. The usual way to set the ventilation is a proportional band, the range of temperature over which the vent goes from closed to open; it
   adapts to the conditions [W538.q10].
2. In cold air or strong wind a small opening is enough. In warm air or weak wind the vent has to open fast [W538.q09].
3. The program of Yamaguchi opens and closes by the difference from the target, with a control of the type PID [W534.q25],
   and corrects the opening by the outside temperature and by the direction and the speed of the wind [W534.q08].
4. The vent on the side away from the wind opens first; the vent on the windward side opens only when the first stands at
   two thirds of its range [W538.q11].
5. The two vents of a house are set apart from each other: in two Korean research houses with Seolhyang the roof vent opened
   above 21 °C and the side vent above 23 °C, each value followed in the article by a second value 0.5 °C higher in
   parentheses that the article does not explain [W952.q01]. The roof vent therefore opens 2 °C below the side vent.
6. The level of the set point follows the season. The national table of Japan asks to lower the temperature at which
   ventilation starts in February and March, so that the plant stays as long as possible in the state in which flower buds
   differentiate [W482.q09], and to lower the day ventilation temperature as far as possible in the late harvest period, when
   high temperature shortens the ripening and makes the fruit small [W482.q08] [W482.q11].

## Gap to the heating set point

| gap | use | ground |
|---|---|---|
| at least 0.2 °C at all times, also under high humidity | keeps heating and ventilation from running against each other | [W539.q04] |
| 0.5 °C | common among tomato growers with a constant need of humidity control | [W539.q07] |
| 1 °C | warming up of the house in the morning | [W539.q13] |
| wider by at least 0.5 °C when the relative humidity falls from 85 to 80% | stops ventilation that nobody needs | [W539.q08] |

In the programs for strawberry the gap is far wider: 9 °C heating and 28 °C ventilation at night in one [W536.q01] [W536.q02], and 15 °C and 22 to
26 °C by day in the other [W534.q11] [W534.q22]. In the Korean trial the boiler switched between 7.5 and 8.5 °C while the
roof vent opened at 21 °C, a gap of about 13 °C [W952.q02] [W952.q01]; the trial names 8 °C as the lowest temperature
recommended for the growth of strawberry and 18 to 24 °C as the optimum range of the air that it takes from the literature
[W952.q02] [W952.q14].

## Limits by weather, Yamaguchi, winter

| condition outside | action | ground |
|---|---|---|
| rain, or strong wind, after 30 seconds of the signal | rain closes the valley vent; strong wind closes the valley and the side vents | [W534.q14] |
| wind of 1 m per second or more by its direction, with 15 °C or less outside | the valley vent of the north or the south side closes | [W534.q15] |
| 5 °C or less | valley vent at most 20% open | [W534.q16] |
| 10 °C or less | at most 40% | [W534.q16] |
| wind of 3 m per second or more and 15 °C or less | at most 50% | [W534.q17] |
| 15 °C or less | at most 60% | [W534.q17] |

In a storm the Korean administration closes all vents and seals the house [W172.q21].

## What the logs of a strawberry house show

A house of Tochiotome in Ibaraki, Japan, ventilated by one side vent under a controller [W535.q01].

| day | movements of the vent | observation | measure of the source | ground |
|---|---|---|---|---|
| January 19, clear, weak wind | 12 | temperature close to the set point; sharp rises came from the burner for carbon dioxide | none | [W535.q08] |
| January 27, sun then cloud | 19 | below the set point after a sudden cloud | a higher sensitivity or a higher set temperature | [W535.q09] |
| March 13, changing cloud | 75 | above the set point with the vent fully open | a larger maximum opening, or the other side as well | [W535.q10] [W535.q11] |

On days of changing light or strong wind the vent moves more often and leaves the set point at times [W535.q12].

## Speed

Ventilation in winter goes slowly, so that the temperature does not rise abruptly [W324.q04]. A minimum opening of the vents against
humidity is used sparingly [W539.q32]; the unit CTL_METHOD_HUMIDITY_CONTROL holds its values. A fan that runs 20% slower takes 50% less energy [W538.q15].

## Limits

- The words that explain the proportional band are those of this unit; the check sheet names the band without a definition.
- No source read states the width of a proportional band in degrees for a strawberry house, nor a wind speed at which a plastic house closes
  its vents: the program of Yamaguchi names the strong-wind alarm without its value. The Korean trial prints a second value
  0.5 °C above each opening temperature in parentheses and says of it neither that it is a band nor that it is a switching
  difference [W952.q01], so this unit reads no band from it.
- The Korean values are those of two research houses of 184.8 m2 in Daegu in one winter [W952.q10]; no Korean extension source
  read states a vent-opening temperature by growth stage. The Korean manual of 2011 gives the day temperature of the harvest
  season as about 25 °C with the note to watch the ventilation [W147.q71], which is a target of the air and not a set point of
  the vent.
- The limits by weather are those of one program for houses with valley vents; a house with side vents only needs its own.
- The gaps of 0.2 to 1 °C come from glasshouses with hot-water pipes in the United Kingdom, not from strawberry.
