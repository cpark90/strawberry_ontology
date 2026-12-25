---
type: term
title: "Grounding"
category: "system"
summary: "The link that traces every statement about a diagnosis, a cause or a measure back to a concrete place in a source"
order: 1
---
# Grounding

## Definition

Grounding is the link that traces every statement about a diagnosis, a cause or a measure back to a concrete place, a page or a
section, in a source under `reference/`. A generalization or an estimate without a ground is not stored.

## Use

- **Form**: a statement ends with the ground id of the source statement it renders, or with a page reference in parentheses; the
  wording of the source stands in a ground record under [`reference/ground/`](../../reference/ground/).
- **Related relation**: `grounded_in`, from a diagnosis or a rule to a unit of knowledge.
- **Used in**: the diagnoses under [`diagnoses/`](../diagnoses/) and the schema [`ONTOLOGY.md`](../ONTOLOGY.md), which defines
  the relations.

## Sources

none
