---
id: CTL_SYSTEM_SENSOR_PLACEMENT_AND_NUMBER
type: knowledge
title: "Climate sensors in the house: position, number and shielding"
status: draft
domain: control
sources: [W521, W196, W524, W525, W528, W529, W531, W951, W952]
agreement: [W524, W528]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [all]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [kr, us]
relations:
  related_to: [CTL_SYSTEM_SENSOR_ACCURACY_AND_CALIBRATION, CTL_SYSTEM_ROOT_ZONE_SENSORS, CTL_SYSTEM_CONTROLLERS, ENV_FAC_VENTILATION]
---
# Climate sensors in the house: position, number and shielding

## Summary

A controller holds the climate of the place where its sensor hangs. The Korean guides place at least one sensor in the
middle of the house, near the growing point of the crop and away from the door and the structure; guides of the United States
add the plant level, a radiation shield and distance from heat sources. A trial in a
single-span strawberry house finds one point enough for the humidity by day, and asks for more points at sunrise, at sunset and
for the humidity at night.

## Position

| point | value | ground |
|---|---|---|
| inner sensors, number | at least 1 per greenhouse, in the middle | [W196.q10] |
| inner sensors, distance from the entrance | about 10 m | [W524.q04] |
| inner sensors, height | near the growing point of the crop, on a mount that can be moved up and down | [W524.q04] |
| inner sensors on a fixed mount | about 1.5 m above the ground | [W524.q05] |
| outer sensors | 1.5 m above the ground, where nearby facilities have no influence | [W196.q10] |

- The sensors keep clear of the structures inside and outside, so that these do not change the reading. [W196.q11]
- A thermostat or humidistat stands at plant level and never on an outside wall. [W528.q15]
- A thermostat is not exposed to a nearby source of heat. [W531.q11]
- The control box can stand on an end wall or in the headhouse while the sensor hangs among the plants, up to 100 feet (30 m)
  away. [W525.q05]
- A light sensor stands above the other instruments, so that they do not shade it. [W529.q05]
- An outdoor weather station stands on flat ground away from buildings, pavement and trees. [W529.q08]

## Shield and moving air

- Sensors of temperature and relative humidity stand in a radiation shield. [W529.q06]
- An aspirated sensor box holds a small fan that draws air over the sensors, which gives an average temperature of the
  greenhouse. [W525.q11]

## Number: trial in a single-span strawberry house

The house is a single-span arched plastic greenhouse 10 m wide, 100 m long and 3.6 m high at the ridge, in Cheongju with the
cultivar `Seolhyang`. [W521.q01] It held 45 sensor modules from 2019-06-08 to 2019-06-23. [W521.q02] [W521.q03]

| factor | finding | ground |
|---|---|---|
| temperature | the value between two points is harder to predict along the house than over the height | [W521.q05] |
| temperature at about 08:00 and 18:00 in June | more measuring points are needed than in the rest of the day | [W521.q06] |
| humidity by day | one sensor is enough | [W521.q07] |
| humidity at night | at least two sensors per section are expected to be needed | [W521.q08] |
| carbon dioxide | a point does not predict another; coefficient of determination below 0.3 | [W521.q11] |
| light | a point 0.2 m above the ground is left out; the best place in the upper part, where structures interfere least, still needs a study | [W521.q12] |

- For the humidity the paper considers two sensors, one at the upper and one at the lower part of the crop. [W521.q09]
- For the open house of summer the paper calls four sensors efficient: at 30 and 70 m of the length, two at each, at 2 and 8 m
  of the width [W521.q13], 1.1 m above the ground [W521.q17], the height at which the crop grows on its bench [W521.q15].
- The paper states that its positions cannot be generalized to houses of another type, size or season. [W521.q16]
- An earlier Korean study that the paper cites found differences of up to 3.36 °C and 13.27 percent relative humidity between
  points of one house. [W521.q04]
- More sensors measure more precisely and raise the cost of the house. [W521.q14]

## Second sources: two layouts of a strawberry house

| study | layout | what it found | ground |
|---|---|---|---|
| W951, single-span plastic house in Jeonju, four winter months | temperature and humidity at the centre, the north and the south near the level of the crop; radiation and photon flux at five points, 1.35 m above the ground | temperature and humidity were uniform, with a deviation of 0.1 to 1.7 °C and of 0.2 to 7.7%, while the radiation differed from 214.6 W per m2 on the south to 103.8 on the north | [W951.q14] [W951.q10] [W951.q05] [W951.q07] |
| W952, two gothic houses in Daegu, one winter | three sensors of temperature and humidity per row, at the front, the middle and the end, 1.54 m above the floor | the two covers differed by 3 to 5 percentage points of humidity in the mean, the maximum and the minimum of the winter | [W952.q17] [W952.q04] [W952.q05] [W952.q11] |

1. The winter measurement of W951 agrees with the finding of W521 that one point is enough for the humidity by day
   [W521.q07] and adds that the north-south difference of the temperature stays small in a closed winter house [W951.q05].
   W951 measured no carbon dioxide, so it says nothing about the point where W521 found no agreement between places
   [W521.q11].
2. The light is the parameter that a single point represents worst in both houses: W951 found a reduction of the radiation
   from 42.2% on the south to 68.1% on the north of one house [W951.q08], and W521 left out the point 0.2 m above the ground
   [W521.q12].
3. Of the two strawberry studies only W952 states a height for its sensors of temperature and humidity, 1.54 m above the
   floor [W952.q17], which is above the 1.1 m of the trial on the bench [W521.q17]; W951 places them near the level of the
   crop without a height [W951.q14] and gives 1.35 m for its sensors of radiation and photon flux alone [W951.q10].

## Limits

- The minimum of one sensor per house [W196.q10] and the four sensors of the trial [W521.q13] answer different questions:
  the first is a minimum for control, the second a layout that shows the spread within a 100 m house.
- The trial ran in June with open side vents and without a crop in harvest; it holds no value for a closed, heated winter house. The paper
  measured at 2, 5 and 7 m of the width and recommends 2 and 8 m, without a word on the difference.
- The fixed height of 1.5 m [W524.q05] is general for protected crops; the 1.1 m of the trial [W521.q17] is the height of the crop
  on the bench of that one house. No source read states a height for a soil bed.
- No source read states where a sensor of the leaf or of the crown temperature is set.
