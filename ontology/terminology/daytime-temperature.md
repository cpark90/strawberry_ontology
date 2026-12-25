---
type: term
title: "Daytime temperature"
category: "feature"
summary: "The mean air temperature inside the facility from 06:00 to 18:00, in °C"
order: 1
---
# Daytime temperature

## Definition

Daytime temperature is the mean air temperature inside the facility from 06:00 to 18:00, in °C.

## Use

- **Canonical id**: `FT_DAYTEMP`.
- **Computation**: the mean of `inside_temp_c` where `6<=hour<18`, in section 2.1 of
  [the feature registry](../entities/features.md), which is the original of the definition.
- **Used in**: [the decision tree](../rules/decision-tree.md), as an input of the diagnosis rules.

## Sources

none
