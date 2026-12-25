---
id: CTL_SYSTEM_INTERFACE_STANDARDS_KOREA
type: knowledge
title: "Korean standards for the connection of sensors, actuators and nutrient units"
status: draft
domain: control
sources: [W520, W523]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [all]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [kr]
relations:
  related_to: [CTL_SYSTEM_CONTROLLERS, CTL_SYSTEM_DATA_LOGGING_AND_QUALITY, CTL_SYSTEM_ALARMS_STANDBY_POWER_AND_MAINTENANCE, MKT_BUSINESS_RISKS]
---
# Korean standards for the connection of sensors, actuators and nutrient units

## Summary

Korean standards fix the plug, the voltage, the serial communication and the meaning of the data between a sensor or an actuator
and the controller of a greenhouse. An analysis of November 2026 finds that they work up to the communication: a node of another
make can be connected, while the automatic recognition of the device does not work yet, since no public register of the
specifications exists. For a grower the standards decide whether a broken part can be replaced by one of another maker.

## Why they matter

- Protocols and plugs differ between makers. [W520.q02] That raises the cost of maintenance. [W520.q03]
- In equipment outside the standard a replacement means the same maker, or new wiring and new settings of the
  controller. [W520.q29]
- Of the 319 suppliers asked in 2025, 93 have trouble with a lack of standards. [W523.q32]

## The standards

| standard | subject | content | ground |
|---|---|---|---|
| KS X 3265 | actuators | nine kinds of actuator; terminal block; power of DC 5 to 48 V or AC 220 and 380 V | [W520.q06] [W520.q07] [W520.q08] |
| KS X 3266 | sensors | thirteen kinds of sensor; round M13 plug with four pins; signal of 1 to 5 V, a contact for the rain sensor | [W520.q11] [W520.q12] [W520.q13] |
| KS X 3267 | node to controller | Modbus RTU over RS-485, 9,600 bit/s, addresses 1 to 247 | [W520.q15] [W520.q16] |
| KS X 3288 | nutrient unit | extends KS X 3267; four levels of nutrient unit | [W520.q18] |
| KS B 7958 | network | carries KS X 3267 and KS X 3288 over Modbus TCP, since 2024 | [W520.q20] |
| KS X 3268 | data of actuators | position of a vent or a screen from 0 to 100 percent | [W520.q22] |
| KS X 3286 | registration of devices | the map of the registers of a node as a file that a machine reads | [W520.q35] |
| KS B 7955 | data of the nutrient unit | items, units, ranges and installation for a unit with a mixing tank, since 2022 | [W520.q36] |
| KS X 3269 | data of sensors | value with a status, down to replacement and calibration needed | [W520.q21] |

- Among the ranges of KS X 3266 are carbon dioxide from 0 to 3,000 ppm, solar radiation from 0 to 2,000 W/m² and EC from 0 to
  10 dS/m. [W520.q14]
- KS X 3288 names who holds the control: the unit itself, the remote controller or a person by hand. [W520.q19]

## How far it works

- The inspection and the support program check only the physical connection and the communication. [W520.q04]
- No nationally recognised register of the device specifications is public [W520.q27], so the controller relies on a default map
  of the registers. [W520.q17]
- With the default map plug and play works only up to the communication. [W520.q28]
- The demonstration of equipment to the standard reached 159 farms in total. [W520.q05]
- The rule that turns the data of the devices into the data of a platform is not standardised. [W520.q34]

## Advice for a farm

- Each node has an address set by hand with a switch, so two nodes can carry the same address by mistake. [W520.q26]
- The more nodes hang on one RS-485 line, the longer the interval between two readings of a node. [W520.q30]
- Modbus has no authentication and no encryption. [W520.q31]
- Equipment to the standard is put in step by step, at a new installation and at the replacement of old parts.
  [W520.q33]

## Limits

- The standards were read through one paper, which is an analysis of documents without an experiment. [W520.q01] The texts of the
  standards decide.
- The table gives the standards as the paper of 2026-11 states them. A later revision changes the table.
- No source read states which products on the market meet the standards.
