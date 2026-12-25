---
type: term
title: "Nighttime relative humidity"
category: "feature"
summary: "The mean relative humidity (%) from 18:00 to 06:00, a derived feature that explains diseases by day and night"
order: 5
---
# Nighttime relative humidity

## Definition

The nighttime relative humidity is the mean relative humidity (%) from 18:00 to 06:00, a feature derived by the split into day
and night (diurnal). It serves to explain the diseases of the pattern of low humidity by day and high humidity by night.

## Use

- **Canonical id**: `FT_NIGHT_RH`.
- **Computation**: the mean of `inside_humidity_pct` where `18 <= hour or hour < 6`, stated in section 2.1 of
  [`../entities/features.md`](../entities/features.md).
- **Used in**: [`../rules/diurnal-conditions.md`](../rules/diurnal-conditions.md). The deterministic classifier does not use it.

## Sources

none
