---
type: term
title: "Actuator on-ratio"
category: "feature"
summary: "The ratio of operation of an actuator, converted from its on/off log to a value of 0 to 100%"
order: 11
---
# Actuator on-ratio

## Definition

The actuator on-ratio is the ratio of operation of an actuator, in %. It is converted from the on/off log of the actuator, whose
raw value is 0 or 201, by `on-ratio% = mean/201*100`.

## Use

- **Canonical ids**: `FT_CIRC_FAN` (circulation fan), `FT_CO2_SUPPLY` (CO2 supply), `FT_FCU_FAN` (FCU), `FT_SHADE` (shading),
  `FT_CURTAIN` (thermal curtain) and the other actuator features, in section 2.3 of
  [the feature registry](../entities/features.md).
- **Conditions read on it**: a low CO2 supply (`FT_CO2_SUPPLY`), a long operation of the FCU (`FT_FCU_FAN`) and a low operation
  of the circulation fan (`FT_CIRC_FAN`).

## Sources

none
