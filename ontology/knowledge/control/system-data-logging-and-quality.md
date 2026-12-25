---
id: CTL_SYSTEM_DATA_LOGGING_AND_QUALITY
type: knowledge
title: "Logging of climate and root-zone data: intervals, storage, quality and use"
status: draft
domain: control
sources: [W520, W523, W529, W532, W521, W525]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [all]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [kr, us]
relations:
  related_to: [CTL_SYSTEM_SENSOR_ACCURACY_AND_CALIBRATION, CTL_SYSTEM_ROOT_ZONE_SENSORS, CTL_SYSTEM_INTERFACE_STANDARDS_KOREA, MKT_SMART_FARM_ADOPTION_AND_EFFECT]
---
# Logging of climate and root-zone data: intervals, storage, quality and use

## Summary

Data help when they are kept long enough, carry their unit and are free of faulty values. The sources read name an interval of a
minute for light and of 15 minutes for the substrate, and the Korean standard for the nutrient unit asks for a year of storage. In the
survey of 2025, 29.0 percent of the Korean smart farms with protected crops collect data.

## Intervals and storage

| data | interval or duration | ground |
|---|---|---|
| light, for the daily light integral | once a minute or more often | [W529.q04] |
| substrate moisture, for the start of the irrigation in a strawberry trial | every 15 minutes | [W532.q03] |
| data of the nutrient unit, Korean standard KS B 7955 | stored for at least one year | [W520.q23] |
| data of a step controller | stored for up to 7 days | [W525.q15] |

The storage of a step controller therefore holds no whole season.

## Quality

- A low-cost carbon dioxide sensor needs a digital filter; its values within a minute spread by about 166 ppm.
  [W521.q10]
- The Korean sensor standard stores a status with the value and reports a needed replacement or calibration.
  [W520.q21]
- The standards do not lay down how missing data are handled. [W520.q32]
- On a long RS-485 line with many nodes the interval between two readings of a node grows. [W520.q30]
- Equipment of several makers stores data in several forms: of the difficulties with standards that suppliers name, 41.2 percent
  are that data are hard to bring together. [W523.q31]

## Use on Korean farms

- Of 1,309 smart farms with protected crops 29.0 percent collect data. [W523.q27] They are 379 farms; 274 analyse the data
  and 210 use them. [W523.q29]
- Of the 379 farms 55.4 percent collect the data themselves. [W523.q28]
- The 64 farms that do not use the analysed data say most often that they have no need of them, 42.2 percent, or lack the skill, 34.4
  percent. [W523.q30]

## Limits

- No source read states an interval for the temperature, the humidity and the carbon dioxide of a commercial house.
- The interval of 15 minutes is that of one trial and no recommendation.
- The survey does not give the use of data for strawberry alone in the parts read, and it holds no estimate for all farms.
  [W523.q01]
