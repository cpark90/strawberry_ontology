---
type: term
title: "Substrate EC zone mean"
category: "feature"
summary: "The mean of the substrate electrical conductivity over the zones (dS/m)"
order: 9
---
# Substrate EC zone mean

## Definition

The substrate EC zone mean is the mean (dS/m) of the substrate electrical conductivity over the four zones. It is the key input of
the diagnoses of high EC: root development failure, calcium deficiency and deformed fruit.

## Use

- **Canonical id**: `FT_REC`.
- **Computation**: the mean of `substrate_ec_ds_m` over the zones, stated in section 2.2 of
  [`../entities/features.md`](../entities/features.md).
- **Used in**: [`../rules/decision-tree.md`](../rules/decision-tree.md), in the rules `R3a` and `R4` for the judgement of high EC.
- **Condition**: a low substrate EC and a high substrate EC are read from `FT_REC`.

## Sources

none
