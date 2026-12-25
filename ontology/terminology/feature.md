---
type: term
title: "Feature"
category: "system"
summary: "A number (`FT_*`) computed deterministically from raw observations, which is an input of the rules"
order: 3
---
# Feature

## Definition

A feature is a number computed from the raw observations of a farm, stored as CSV files, by a deterministic formula; it is the
input of the diagnosis rules. The knowledge base does not compute the value again: it gives the value its meaning and its causal
reading.

## Use

- **Prefix of the canonical ids**: `FT_*`.
- **Related relation**: `consumes`, from a rule or a diagnosis to a registry.
- **Used in**: [the feature registry](../entities/features.md), which is the original of every feature.

## Sources

none
