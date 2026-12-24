---
type: term
title: "Typed relation"
category: "system"
summary: "A relation between documents that is named only by a word of a fixed vocabulary, such as grounded_in and triggers"
order: 8
---
# Typed relation

## Definition

A typed relation is a relation between two documents that is named by a word of a fixed vocabulary: `grounded_in`, `triggers`,
`consumes`, `broader`, `antagonizes`, `conflicts_with`, `supersedes`, `resolved_by` and `related_to`. A relation stands in the
block `relations` of the head, and each relation is bound to the types of the document it starts from and of the document it
points at. A name outside the vocabulary is rejected, and the reverse direction is not stored: the tool derives it.

## Use

- **Used in**: [`../ONTOLOGY.md`](../ONTOLOGY.md) (section Relations), which defines the relations, and
  [`../../tools/kb.py`](../../tools/kb.py) (`RELATIONS`), which checks them with `python3 tools/kb.py validate` and derives the
  reverse direction with `python3 tools/kb.py impact <id>`.

## Sources

- [`../ONTOLOGY.md`](../ONTOLOGY.md) (section Relations) states the vocabulary, the types a relation joins and its meaning.
