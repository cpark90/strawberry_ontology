---
type: index
title: "Entity registries"
---
# Entity registries

This layer holds the registries that define the nouns of the knowledge base, its entities. The rules, its verbs, stand in
[`../rules/README.md`](../rules/README.md), the diagnoses in [`../diagnoses/README.md`](../diagnoses/README.md) and the sources
in [`../sources/README.md`](../sources/README.md). Each entity has a stable id: an id is never used again and never changes its
meaning, and the registries change only by addition. The entities, such as the observation items and the diagnoses, are an open
set that knowledge extends.

The registries are [`features.md`](features.md), the features computed from the data of a farm and the observation items;
[`zones.md`](zones.md), the farm and its zones; and [`terms.md`](terms.md), the quantities and the graded terms.

## Registries

The table below is generated from the heads of the documents by `python3 tools/kb.py index` and is never edited by hand.

<!-- generated:registries -->
| id | document | title | status |
|---|---|---|---|
| none | [features.md](features.md) | Feature registry | draft |
| none | [terms.md](terms.md) | Quantities and graded terms | draft |
| none | [zones.md](zones.md) | Farm and zone registry | draft |
<!-- /generated -->
