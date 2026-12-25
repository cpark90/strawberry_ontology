---
type: term
title: "CO2 concentration"
category: "feature"
summary: "The mean CO2 inside the facility over the whole period, in ppm"
order: 6
---
# CO2 concentration

## Definition

CO2 concentration is the mean CO2 inside the facility over the whole period, in ppm.

## Use

- **Canonical id**: `FT_CO2`.
- **Computation**: the mean of `co2_ppm` over the whole period, in section 2.1 of [the feature registry](../entities/features.md).
- **Used in**: [the decision tree](../rules/decision-tree.md), on the axis of insufficient vegetative growth. A low value of
  `FT_CO2` is the condition of CO2 shortage.

## Sources

none
