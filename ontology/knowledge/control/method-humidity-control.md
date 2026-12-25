---
id: CTL_METHOD_HUMIDITY_CONTROL
type: knowledge
title: "Humidity control: heating against ventilation, humidity influences and control by the vapour pressure deficit"
status: draft
domain: control
sources: [W324, W327, W337, W338, W411, W448, W538, W539, W540, W435, W844]
confidence: low
indirect: crop
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [undetermined]
  cropping_type: [forcing]
  stage: [vegetative, flowering, fruiting, harvest]
  cultivar: [undetermined]
  region: [kr, jp, gb, nl, nz, us]
relations:
  related_to: [ENV_RH, ENV_TARGETS_HUMIDITY_AND_VAPOUR_PRESSURE_DEFICIT, ENV_CONTROL_VENTILATION_AND_DEHUMIDIFICATION, CROP_NETHERLANDS_METHOD_HUMIDITY_TIPBURN_AND_MILDEW, CTL_METHOD_CONDENSATION_AT_SUNRISE, CTL_METHOD_VENTILATION_CONTROL, CTL_METHOD_SCREENS, ENV_CONTROL_HEAT_PUMP_HEATING_AND_DEHUMIDIFICATION]
---
# Humidity control: heating against ventilation, humidity influences and control by the vapour pressure deficit

## Summary

Humidity falls by ventilation, by heat, or by both, and the method decides the cost: heat and open vents at the same time waste
energy. The sources ask for ventilation first and heat only as the temperature needs it [W538.q05], for a gap between the two set points that
moves with the humidity [W539.q08], and for a sparing use of a fixed small opening [W539.q32]. Dry air by day is
corrected by mist that starts on the vapour pressure deficit and on its speed of rise [W338.q06].

## Too much humidity

1. Ventilation starts first, and the heating follows by itself to hold the temperature [W538.q05].
2. The lines of heating and ventilation are checked for a crossing that nobody intends [W538.q06].
3. The ventilation set point moves with the humidity: at least 0.5 °C higher when the relative humidity falls from 85 to 80%
   [W539.q08]. A larger step saves more and can make the control unstable [W539.q09].
4. A screen opens by a gap before the vents open [W539.q10].
5. With an even temperature in the house a humidity set point of 80% or more is possible [W538.q14].
6. A minimum opening of the vents is used sparingly and is smaller in cold weather [W539.q32].

| relative humidity | humidity deficit | minimum opening of the vents | ground |
|---|---|---|---|
| 85% | 2.7 g per m3 | 0% | [W539.q05] [W539.q31] |
| 90% | 2.3 g per m3 | 2% | [W539.q05] [W539.q31] |

The opening is halved, to 1% at most, as the outside air falls from 12 to 8 °C [W539.q06].

In Korea the administration names for winter the ventilation together with a rise of 1 to 2 °C, which lowers the relative humidity by 5 to
10% [W327.q11], and ventilation fans that run with the circulation fans while the ventilation goes slowly [W324.q04].

## Cost of a drier night

| strategy in two equal glasshouses, one mild night | relative humidity at night | energy | ground |
|---|---|---|---|
| active humidity control | 85% on average | 0.9 kWh per m2 | [W539.q24] [W539.q25] |
| none | 90% on average | 0.2 kWh per m2 | [W539.q24] [W539.q25] |

The source calls it a worst case, since a mild night needs little heat for the temperature [W539.q26]. In a simulation with chrysanthemum a humidity
set point that moves saved 18% of the energy of a year against a fixed 80% [W540.q03].

A cold night makes drying hard: cold air holds little water, which a Dutch research house found with a dehumidifier in strawberry
[W448.q17].

## Air too dry by day

| start of the mist | value | ground |
|---|---|---|
| yield trial, Japan | deficit above 7 hPa and rising faster than 0.1 hPa per minute, with a third threshold on the change of that speed; 1 minute of mist, 2 minutes of wait | [W337.q06] [W337.q07] |
| later system, Japan | deficit above 8.0 hPa and rising faster than 0.069 hPa per minute, with a third threshold on the change of that speed | [W338.q06] |

The speed of rise is used because the authors assume that the fruit stalk shrinks under a fast rise even below 8 hPa [W338.q07]. In winter in Aichi mist works where the mean
relative humidity by day is 50% or less and has almost no effect above that [W411.q10] [W411.q11].
With the side vents fully open and warm air the mist did not humidify [W337.q09].

## Choice of the control variable

Relative humidity changes with temperature at an equal content of water, so a house that is left to swing in temperature swings in
relative humidity as well [W540.q01]. The Japanese sources on strawberry control the mist by the deficit [W337.q06] [W338.q06].

## Humid night on purpose

Against tipburn a house in Arizona held 95%, a deficit of 0.09 kPa at 15 °C, for 3 hours by mist below the troughs, 5 minutes in every 20 for 3 to 4
hours after sunset [W844.q04]. In the Netherlands the dehumidifier was driven by the humidity deficit [W435.q27], and most night readings lay at 2 to 3 g
per m3 [W435.q26]. The first aims at calcium in young tissue, the second at mildew and energy.

## Limits

- The values of the minimum opening and of the influence come from heated glasshouses in the United Kingdom without strawberry.
- The night deficit of 0.09 kPa comes from a dry climate, and the Dutch range is a reading and not a set point. No source read states a set point for the
  night in a Korean strawberry house or the energy of dehumidification in a
  Korean plastic house.
- The first half sentence under the last heading is a consequence of the definition of relative humidity; the source states the swing.
- The targets stand in the unit ENV_TARGETS_HUMIDITY_AND_VAPOUR_PRESSURE_DEFICIT, and the measures against disease in
  ENV_CONTROL_VENTILATION_AND_DEHUMIDIFICATION.
