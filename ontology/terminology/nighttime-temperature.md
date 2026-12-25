---
type: term
title: "Nighttime temperature"
category: "feature"
summary: "The mean air temperature (°C) inside the facility from 18:00 to 06:00"
order: 2
---
# Nighttime temperature

## Definition

The nighttime temperature is the mean air temperature (°C) inside the facility from 18:00 to 06:00.

## Use

- **Canonical id**: `FT_NIGHTTEMP`.
- **Computation**: the mean of `inside_temp_c` where `18 <= hour or hour < 6`, stated in section 2.1 of
  [`../entities/features.md`](../entities/features.md).
- **Used in**: [`../rules/decision-tree.md`](../rules/decision-tree.md).
- **Condition**: night cold, a low nighttime temperature, is read from `FT_NIGHTTEMP`.

## Sources

none
