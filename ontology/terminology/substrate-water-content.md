---
type: term
title: "Substrate water content"
category: "feature"
summary: "The mean water content (%) of the substrate over the whole period"
order: 8
---
# Substrate water content

## Definition

The substrate water content is the mean water content (%) of the substrate over the whole period. Excess moisture and excess
dryness affect root vigor and the salt concentration of the root zone (osmotic potential and matric potential).

## Use

- **Canonical id**: `FT_RWC`.
- **Computation**: the mean of `substrate_water_content_pct` over the whole period, stated in section 2.2 of
  [`../entities/features.md`](../entities/features.md).
- **Used in**: [`../rules/decision-tree.md`](../rules/decision-tree.md).
- **Condition**: a low substrate water content is read from `FT_RWC`.

## Sources

none
