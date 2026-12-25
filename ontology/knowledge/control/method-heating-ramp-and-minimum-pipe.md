---
id: CTL_METHOD_HEATING_RAMP_AND_MINIMUM_PIPE
type: knowledge
title: "Heating control: ramps, minimum pipe temperature and its cost"
status: draft
domain: control
sources: [W411, W438, W448, W534, W535, W538, W539, W542]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [undetermined]
  cropping_type: [forcing]
  stage: [vegetative, flowering, fruiting, harvest]
  cultivar: [undetermined]
  region: [jp, gb, nl, nz]
relations:
  related_to: [ENV_FAC_HEATING, ENV_CONTROL_HEATING_SET_POINTS_AND_CROWN_HEATING, CROP_JAPAN_METHOD_ENVIRONMENTAL_CONTROL_AND_LIGHTING, CTL_METHOD_CONDENSATION_AT_SUNRISE, CTL_METHOD_HUMIDITY_CONTROL, CTL_METHOD_MEAN_TEMPERATURE_AND_INTEGRATION]
---
# Heating control: ramps, minimum pipe temperature and its cost

## Summary

The heating set point of the strawberry programs rises on a ramp before sunrise [W534.q21] [W535.q35], and a hot-water system may add a minimum pipe temperature that gives heat without a
need of temperature [W539.q28]. The minimum pipe costs fuel each hour: 10 °C more pipe temperature for 6 hours takes 2,250 kWh of fuel per hectare
[W539.q29]. In strawberry the heating before dawn is tied to condensation and to the size of the fruit on the plant, and two sources differ on
its worth for the yield.

## Ramps

| ramp | value | ground |
|---|---|---|
| before and after sunrise, Yamaguchi, Japan | 11 to 15 °C on a straight line from 2 hours before to 1 hour after sunrise | [W534.q21] |
| before sunrise, Ibaraki, Japan | from 3 hours before sunrise, about 2 °C per hour | [W535.q35] |
| all changes, check sheet of New Zealand | about 1 °C in 45 to 60 minutes | [W538.q01] |
| evening, Yamaguchi | 15 to 11 °C from 1 hour before to 2 hours after sunset | [W534.q22] |
| trial of integration with pelargonium | 1 °C per hour, with a larger saving than the faster rise of the year before | [W542.q04] [W542.q05] |

When the house has to cool, the heating set point falls before the ventilation set point, so that the house cools by itself and
no heat leaves through the vents [W539.q12].

## Heating before dawn: gain and cost

- In Yamaguchi it is a mark of the master growers of strawberry and tomato [W534.q01], and in Ibaraki it prevents condensation on the
  fruit [W535.q35].
- In Aichi, Japan, heating in the early morning enlarged the fruit for a time and had almost no effect on growth and total yield
  [W411.q12]. A night with 12 °C or more from 4:00 to 8:00 gave 92% of the yield of the usual
  regime to mid April [W411.q14] [W411.q13].
- In a Dutch research house the heating from 8 to 17.5 °C before sunrise left almost no share for the sun [W448.q22].

## Minimum pipe

A minimum pipe temperature gives heat that the temperature does not ask for: to lower the humidity, or to empty the heat store before sunrise
so that the boiler can give carbon dioxide by day [W539.q28].

| relative humidity | minimum pipe temperature | ground |
|---|---|---|
| 75% | 25 °C | [W539.q15] |
| 85% | 35 °C | [W539.q15] |
| 90% and 95% | 40 °C | [W539.q15] |

1. A pipe gives about 300 kW per hectare for each 10 °C above the house temperature [W539.q27].
2. At one nursery the pipe ran at 60 °C on average from midnight to 7:00 with open vents, although the minimum pipe was set lower [W539.q01]: the
   humidity influence had drawn the set points of heating and ventilation together [W539.q02]. The extra 25 °C for 7 hours took
   7,650 kWh of gas per hectare and night [W539.q03].
3. In Dutch strawberry vertical fans can replace the minimum pipe that keeps the crop active [W438.q05], and an upper limit of the pipe
   temperature lowers the peak of fuel in cold spells [W438.q06].

A house with an air heater has no pipe; the program of Yamaguchi switches its heater on at intervals by the difference from the target [W534.q25].

## Limits

- The table of the minimum pipe is that of one poinsettia nursery in the United Kingdom and no target for strawberry.
- The two forms of the morning ramp differ in speed: about 1.3 °C per hour follows from the line of Yamaguchi, and Ibaraki states about 2 °C.
- No source read states a ramp of the heating tested on Seolhyang or the fuel that a ramp costs in a Korean plastic house.
- The unit ENV_CONTROL_HEATING_SET_POINTS_AND_CROWN_HEATING holds the levels of the set points.
