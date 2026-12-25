---
type: term
title: "Substrate EC zone max"
category: "feature"
summary: "The maximum of the substrate electrical conductivity among the zones (dS/m)"
order: 10
---
# Substrate EC zone max

## Definition

The substrate EC zone max is the maximum (dS/m) of the substrate electrical conductivity among the four zones; it captures a local
high EC of one zone.

## Use

- **Canonical id**: `FT_REC_MAX`.
- **Computation**: the maximum of `substrate_ec_ds_m` over the zones, stated in section 2.2 of
  [`../entities/features.md`](../entities/features.md).
- **Used in**: [`../rules/decision-tree.md`](../rules/decision-tree.md), for the judgement of high EC.

## Sources

none
