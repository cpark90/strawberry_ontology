---
type: term
title: "Relative humidity"
category: "feature"
summary: "The mean relative humidity (%) inside the facility over the whole period"
order: 3
---
# Relative humidity

## Definition

Relative humidity is the mean (%) of the relative humidity inside the facility over the whole period. At present the deterministic
classifier uses only this mean of the whole period for the judgement of diseases.

## Use

- **Canonical id**: `FT_RH`.
- **Computation**: the mean of `inside_humidity_pct` over the whole period, stated in section 2.1 of
  [`../entities/features.md`](../entities/features.md).
- **Used in**: [`../rules/decision-tree.md`](../rules/decision-tree.md), as the humidity axis of anthracnose, powdery mildew and
  gray mold.
- **Condition**: high humidity is read from `FT_RH`.

## Sources

none
