---
type: issue
title: "Open items of the knowledge base"
status: open
---
# Open items of the knowledge base

## Summary

This document holds the items that are still open for the knowledge base: a condition with no quantitative source, a conflict
between sources, and a blind spot of a rule. Each row states what is open and what would close it, and it names the id the item
had in the Korean original of the knowledge base. The relation `resolved_by` of the head names the document that closes an item
([`ONTOLOGY.md`](ONTOLOGY.md)).

## Items

| id | former id | kind | what is open | what would close it | severity |
|---|---|---|---|---|---|
| `OI-01` | `OPEN-1` | blind spot of a rule | Rule R5 of [`rules/decision-tree.md`](rules/decision-tree.md) evaluates R5a, R5b and R5c in order, and their bands of `FT_DAYTEMP` are above 23.5 °C, above 19 °C and below 18 °C. A farm with `18 °C ≤ FT_DAYTEMP ≤ 19 °C` and high humidity matches no disease branch, and the tree sends it to R6, `DX_NORMAL`. How such a case is handled is open | A case in this interval whose diagnosis is known, which shows where the interval belongs; the former item asked whether the benchmark holds such a case and how it is classified there. The graded evidence of [`rules/graded-evidence.md`](rules/graded-evidence.md) does not close the gap of the crisp tree: for a case in this interval it ranks the diagnoses whose rows the data reaches, with belief, disbelief and ignorance for each and a notice for a value inside a transition, and the crisp tree keeps the gap | undetermined |
| `OI-02` | `OPEN-G5` | condition with no quantitative source | The quantitative EC thresholds (dS/m) of the crisp rules have no ground in a source: R3a and R4 of [`rules/decision-tree.md`](rules/decision-tree.md) read `FT_REC > 0.9 dS/m` and `FT_REC_MAX > 1.8 dS/m`. `PDF2` holds no target value of the root-zone EC for the strawberry either, since its tables are damaged by the OCR ([`sources/pdf2.md`](sources/pdf2.md)). The only basis of the EC values is a back-calculation from the answers of the benchmark, so they have the origin `assumed`. The graded evidence takes no number from them: the terms of the substrate EC in [`entities/terms.md`](entities/terms.md) hold the numbers of ground records, and the quantitative ground of the crisp thresholds stays absent | A source that states a quantitative threshold of the root-zone EC for the strawberry, entered as a ground record; the damaged tables of `PDF2` are first compared with the page images. The former item named a recalculation over all zones of the benchmark as its next step | medium |

## Limits

- **Conflict between sources**: no conflict between sources is open in this table. The conflict on powdery mildew between the
  rule, which reads high humidity, and the source, which states hot and dry conditions, was settled by the split into day and
  night ([`rules/diurnal-conditions.md`](rules/diurnal-conditions.md)).
- **Thresholds of `OI-02`**: the Korean original names the EC thresholds of the rules and of the former labels in general. The
  thresholds of R3a and R4 are named here as the ones it means; this identification is a reading. The knowledge branches of
  section 1B-2 of [`rules/decision-tree.md`](rules/decision-tree.md) cite pages for their own EC thresholds and are not part of
  the item.
- **What would close an item**: the Korean originals name only a next step for each item; the closing conditions of the table
  are derived from what each item lacks.
- **Benchmark**: the benchmark data under `reference/online2/data/` are synthetic and are not evidence about a real farm; a value
  recalculated from them is not a ground from a source.
- **Scope**: the table holds the items of the Korean originals that concern the knowledge base. An open point that a single rule
  or unit states in its own section `## Limits` stands there and not in this table.
- **Severity of `OI-01`**: the Korean original states no severity for it.
