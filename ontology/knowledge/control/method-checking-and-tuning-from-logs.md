---
id: CTL_METHOD_CHECKING_AND_TUNING_FROM_LOGS
type: knowledge
title: "Checking and tuning a climate control from its logged data"
status: draft
domain: control
sources: [W535, W538, W539]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [undetermined]
  cropping_type: [forcing]
  stage: [vegetative, flowering, fruiting, harvest]
  cultivar: [undetermined]
  region: [jp, gb, nz]
relations:
  related_to: [MKT_SMART_FARM_ADOPTION_AND_EFFECT, CTL_METHOD_VENTILATION_CONTROL, CTL_METHOD_HUMIDITY_CONTROL, CTL_METHOD_STEERING_BY_PLANT_MEASUREMENTS, CTL_METHOD_SET_POINTS_BY_TIME_OF_DAY]
---
# Checking and tuning a climate control from its logged data

## Summary

A set point is not a climate: the logged curves show whether the house follows it. The energy agency of New Zealand lists nine settings that
a grower reviews on graphs [W538.q07] [W538.q08], and an advisory series of the United Kingdom shows faults that only a graph reveals, such as hot
pipes under open vents for a whole night [W539.q01]. A field case with strawberry in Japan gives the reading and the correction for a
vent that misses its set point [W535.q09] [W535.q11].

## Faults and what the curves show

| sign in the log | likely cause | correction | ground |
|---|---|---|---|
| pipe hot and vents open together | a humidity influence draws the two set points together | the ventilation set point stays at least 0.2 °C above the heating | [W539.q01] [W539.q02] [W539.q04] |
| temperature below the set point after a sudden cloud | the vent closes too late | a higher sensitivity, or a higher set temperature | [W535.q09] |
| temperature above the set point with the vent fully open | the opening is too small | a larger maximum opening, or a second side | [W535.q10] [W535.q11] |
| many movements of the vent | changing cloud or strong wind | none stated | [W535.q12] |
| sharp steps of temperature by day | the burner for carbon dioxide starts | none stated | [W535.q08] |
| plant temperature at the dew point in the morning | the day set point comes in too early | a more gradual rise of the ventilation set point | [W539.q21] [W539.q22] |
| vents open before dawn to reach a low temperature | the heating falls too late | the heating set point falls first | [W539.q12] |
| unstable control after a change | the influence is too strong | small steps, for example 0.5 °C | [W539.q09] [W539.q08] |

## Settings to review

The list of the energy agency holds the gap between heating and ventilation, the minimum pipe, the proportional band, the dead zone, the timing, the
acceleration, the discharge, the boiler control and strong fluctuation [W538.q08].

## Before the settings: sensors and devices

1. Sensors hang in the centre of the crop canopy, are calibrated before they are installed and are checked at intervals [W535.q41].
2. A temperature sensor that is dry or dirty reads wrongly and is cleaned [W538.q13].
3. The vents open, close and do not stick [W538.q12].
4. An alarm for faults and protection against lightning and leakage of current are named as essential by a grower of the field case
   [W535.q15].

## Reading the log

1. The log of one bright and of one dull day is read, then the week, then the season [W535.q20].
2. Every one or two weeks the climate is laid beside growth, yield and cost [W535.q16].
3. Graphs are reviewed as a habit, since a setting that looks good on paper can be overridden [W539.q11] [W539.q02].

## What a tuned control gave

In the house with Tochiotome the automatic control reached about 8.5 t per 10 a, about equal to the plot that was ventilated by hand
[W535.q13]. It saved an estimated 9.5 hours of work for ventilation and 21.95 hours for carbon dioxide per 10 a [W535.q14]. In the
economic calculation of the same case in Japan the cost of the devices exceeded these gains, and the net return fell [W535.q47].

## Limits

- No source read gives a tolerance for the deviation from the set point or a limit for the number of movements of a vent.
- The word for a dry sensor in W538 is that of the Korean edition; it fits a wet-bulb sensor, which the sheet does not name.
- The causes in the second and the third row are read from the correction that the source gives.
- The theory of the tuning of a PID control is no topic of this unit.
