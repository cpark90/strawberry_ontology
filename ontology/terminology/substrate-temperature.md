---
type: term
title: "Substrate temperature"
category: "feature"
summary: "The mean temperature (°C) of the substrate (the root zone) over the whole period"
order: 7
---
# Substrate temperature

## Definition

The substrate temperature is the mean temperature (°C) of the substrate (the root zone) over the whole period; it corresponds to
the soil temperature. It governs nutrient uptake and root vigor.

## Use

- **Canonical id**: `FT_RT`.
- **Computation**: the mean of `substrate_temp_c` over the whole period, stated in section 2.2 of
  [`../entities/features.md`](../entities/features.md).
- **Used in**: [`../rules/decision-tree.md`](../rules/decision-tree.md), as the low-temperature axis of cold injury and of root
  development failure.
- **Condition**: a cold root zone is read from `FT_RT`.

## Sources

- The optimum temperature for the growth of the underground part is 18 to 20 °C, the low-temperature limit is 12 to 13 °C and the
  high-temperature limit is 30 °C (PDF1 p17).
