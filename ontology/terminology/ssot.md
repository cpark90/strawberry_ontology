---
type: term
title: "Single source of truth (SSOT)"
category: "system"
summary: "The principle that the original of each definition stands in one place, which prevents duplication and disagreement"
order: 9
---
# Single source of truth (SSOT)

## Definition

The single source of truth (SSOT) is the principle that the original of each definition stands in exactly one place, which
prevents duplication and disagreement. Every other document refers to the original. The head of a document is the original that
the tools read: the tables of an index are generated from the heads and are never written by hand.

## Use

- **Examples**: the types, the head fields, the relations and the facets stand in [`../ONTOLOGY.md`](../ONTOLOGY.md); the
  definition of a feature stands in [`../entities/features.md`](../entities/features.md); the knowledge about EC stands in
  [`../knowledge/substrate/ec.md`](../knowledge/substrate/ec.md); the wording of a source in its own language stands in its ground
  record under [`../../reference/ground/`](../../reference/ground/); the Korean name of a concept stands in
  [`../ko/labels.tsv`](../ko/labels.tsv).
- **Used in**: [`../ONTOLOGY.md`](../ONTOLOGY.md).

## Sources

- [`../ONTOLOGY.md`](../ONTOLOGY.md) states that it is the original of every type, head field, value, relation and facet.
- [`../../docs/rules/authoring.md`](../../docs/rules/authoring.md) states that the tables between the `generated` markers are
  written by `python3 tools/kb.py index` and never by hand.
