---
type: term
title: "Daytime relative humidity"
category: "feature"
summary: "The mean relative humidity from 06:00 to 18:00, in %; a derived feature for the explanation of diseases by day and night"
order: 4
---
# Daytime relative humidity

## Definition

Daytime relative humidity is the mean relative humidity from 06:00 to 18:00, in %. It is a feature derived by the split into day
and night, which explains without contradiction a disease whose conditions by day and by night are opposite, for example powdery
mildew with low humidity by day and high humidity by night.

## Use

- **Canonical id**: `FT_DAY_RH`.
- **Computation**: the mean of `inside_humidity_pct` where `6<=hour<18`, in section 2.1 of
  [the feature registry](../entities/features.md).
- **Used in**: the rule [diurnal condition representation](../rules/diurnal-conditions.md), the layer that explains a condition
  and keeps it consistent with its grounds. The deterministic classifier does not use this feature.

## Sources

none
