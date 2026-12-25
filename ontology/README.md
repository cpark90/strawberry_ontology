---
type: index
title: "The knowledge base"
---
# The knowledge base

This directory is the knowledge base of the strawberry: units of knowledge with their sources, diagnoses with their graded
conditions, the rules that turn observations into candidate diagnoses, the registries of the data of a farm, the terms and the
sources. Its types, relations, facets and its scheme of uncertainty are stated in [`ONTOLOGY.md`](ONTOLOGY.md), and the way a
document is written in [`../docs/rules/authoring.md`](../docs/rules/authoring.md). What the knowledge base covers and what it lacks
is stated in [`../docs/plan/coverage.md`](../docs/plan/coverage.md).

## Layers

| directory | type of its documents | holds |
|---|---|---|
| [`knowledge/`](knowledge/README.md) | `knowledge` | the units of knowledge by domain: what a source states about the plant, its growing, its disorders, its handling and its trade |
| [`diagnoses/`](diagnoses/README.md) | `diagnosis` | one unit per diagnosis: its conditions over features and observations, its differential and its measures, grounded in units of knowledge |
| [`rules/`](rules/README.md) | `rule` | the crisp classifier over farm features, the graded evidence that ranks the diagnoses with belief, disbelief and ignorance, the localization of nutrient disorders, the exclusion of look-alikes, the priors by stage and season |
| [`entities/`](entities/README.md) | `registry` | the features computed from the data of a farm, the observations a person makes, the quantities and the graded terms, the farm and its zones |
| [`terminology/`](terminology/README.md) | `term` | one term per document |
| [`sources/`](sources/README.md) | `source` | one unit per source: its tier, its publisher, the date it was read |
| `ko/` | none; a table | `labels.tsv`: the Korean name of each id and term |
| [`open-items.md`](open-items.md) | `issue` | what is open: a condition with no quantitative source, a conflict between sources, a blind spot of a rule |

The wording of each source, in its own language, stands outside this directory in the ground records `../reference/ground/`.

## How the layers depend on each other

A unit of knowledge states what a source states and depends on nothing but its sources. A diagnosis names the units of knowledge
that ground its conditions (`grounded_in`). A rule names the diagnoses it can raise (`triggers`) and the registries it reads
(`consumes`). Knowledge never points at a diagnosis: a new unit of knowledge is the ground for a new diagnosis or a new condition,
not the other way round. The diagnoses are an open set, and no rule forces a farm into one of them.

## Commands

| purpose | command |
|---|---|
| check the whole knowledge base | `python3 tools/kb.py validate` |
| check one document | `python3 tools/kb.py validate <path>` |
| check the ground records | `python3 tools/kb.py ground` |
| write the generated tables of the indexes | `python3 tools/kb.py index` |
| check the form of every term, condition row and prior row | `python3 tools/graded.py check` |
| rank the diagnoses for one case | `python3 tools/graded.py rank --case <file.json>` |
| count the documents by type, state, domain and facet | `python3 tools/kb.py stats` |
| list what depends on a document | `python3 tools/kb.py impact <id>` |
| confirm a unit as its reviewer | `python3 tools/kb.py confirm <path>` |
| list the sources due for a new reading | `python3 tools/kb.py due` |
