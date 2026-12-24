---
type: term
title: "Normalized expression"
category: "system"
summary: "The one form in which the knowledge base names a concept: one English term and one canonical id"
order: 10
---
# Normalized expression

## Definition

A normalized expression is the one form in which the knowledge base names a concept: one English term, which is the title of its
term document or of its unit, and one canonical id (`DX_*`, `FT_*`, `OBS_*` and the like). A rule and a sentence of prose refer to
the concept by its canonical id, not by a wording. The Korean name of the concept stands in
[`../ko/labels.tsv`](../ko/labels.tsv).

## Use

- **Used in**: every layer: `entities/`, `rules/`, `diagnoses/`, `knowledge/` and `terminology/`.

## Sources

- The rule that a concept has one English term and that its Korean name stands in `ontology/ko/labels.tsv` is stated in
  [`../../docs/rules/authoring.md`](../../docs/rules/authoring.md) (section Rules for every document).
- The ids of the types are stated in [`../ONTOLOGY.md`](../ONTOLOGY.md) (section Types).
