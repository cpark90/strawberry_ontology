---
type: rule
title: "Graded evidence: from conditions to a ranked list with ignorance"
status: draft
relations:
  consumes: [terms, features]
---
# Graded evidence: from conditions to a ranked list with ignorance

## Summary

This rule turns the rows of the diagnoses into a ranked list of candidates for one case. It grades each condition by the membership
of the measured values in the terms of [`../entities/terms.md`](../entities/terms.md), weighs each row by the strength of its
relation and by the confidence of its unit, accumulates the rows per diagnosis into belief, disbelief and ignorance, and orders the
diagnoses by a score that a base rate completes. It keeps the set of diagnoses open: each diagnosis is judged on its own, several
can hold together, and the mass that no diagnosis holds is shown as the unknown. The scheme and its fields are stated in
[`../ONTOLOGY.md`](../ONTOLOGY.md), section Uncertainty; the reasons for each choice and the literature stand in
[`../../docs/research/uncertainty-frameworks.md`](../../docs/research/uncertainty-frameworks.md). The tool
`python3 tools/graded.py` carries the rule out and reads the two tables below from this document.

## Verbal table

The table `verbal-table-1` maps the wording of a source to a level, and a level to the mass that the fully satisfied condition,
taken alone, commits to the diagnosis. The rest of the mass stays uncommitted; it does not go to the negation. The points of the
frequency wordings are anchored on two scaling studies of verbal probability expressions; the intensity wordings are a convention
of this project with the origin `assumed` (default `D-INTENSITY`). The Korean expressions of each level stand in
`../ko/verbal-expressions.tsv`.

| level | point | low | high | frequency wording | intensity wording |
|---|---|---|---|---|---|
| `decisive` | 0.95 | 0.90 | 1.00 | always, without fail, certainly | a sign that defines the diagnosis |
| `strong` | 0.80 | 0.65 | 0.90 | in most cases, mainly, generally, on the whole, often, frequently | occurs heavily, increases sharply, dies rapidly |
| `moderate` | 0.50 | 0.35 | 0.65 | about half, presumably | increases, is promoted |
| `weak` | 0.20 | 0.10 | 0.35 | sometimes, at times, occasionally | increases slightly |
| `slight` | 0.05 | 0.00 | 0.10 | rarely, hardly | none |

The modifier "very" moves a wording one level up, and a negation mirrors it. A wording that the table does not hold gives
`undetermined`, never the nearest level by a guess.

## Defaults

The table `defaults-1` holds every default of the computation. Each value has the origin `assumed`: no source states it, and a
result that a default entered names `assumed` among its origins.

| id | default | value |
|---|---|---|
| `D-MARGIN` | distance of an undetermined breakpoint from its sourced neighbour | the column `margin` of the quantity in the registry of terms |
| `D-STRENGTH` | level of a row whose strength is `undetermined` | `moderate` |
| `D-BASE` | base rate of a diagnosis whose base rate is `undetermined` | 0.10 |
| `D-PRIOR` | factor on the odds of the base rate per level of a prior | `much-higher` 4; `higher` 2; `baseline` 1; `lower` 0.5; `much-lower` 0.25; `excluded` 0 |
| `D-DISCOUNT` | factor on the mass of a row per confidence grade of the unit | `high` 1.0; `moderate` 0.8; `low` 0.6; `very-low` 0.3 |
| `D-INTENSITY` | the placing of the intensity wordings in `verbal-table-1` | the column of the table |
| `D-WEIGHT` | prior weight of the mapping from counts to a strength at calibration | 2 |

## Computation

1. **Statistics.** For each phase (`day`, 06 to 18 h; `night`, 18 to 06 h; `all`) compute the statistic of each quantity over the
   period of the case.
2. **Membership.** The degree `mu` of a clause is the membership of its statistic in its term. A degree strictly between 0 and 1
   raises a notice that names the value and the transition. A clause whose term has the shape `word`, whose quantity was not
   measured or whose observation was not recorded is not evaluated, and neither is its row.
3. **Row.** The degree of a row is the minimum over its clauses; a clause with the phase `any` is evaluated in the phases `day`
   and `night` with the other `any` clauses of its row, and the row takes the larger result. The mass of the row is
   `x = s * mu * c`: the point of its strength, its degree and the discount of the confidence of its unit.
4. **Groups.** Rows of one diagnosis that share a group read the same evidence, and the group contributes its largest mass.
5. **Accumulation.** The supporting groups accumulate to `S = 1 - product(1 - x)`, the opposing groups to `T` in the same way.
6. **Belief.** `b = S (1 - T)`, `d = T (1 - S)`, `u = 1 - b - d`. The mass `S T`, on which support and opposition conflict, goes
   to the ignorance `u` and is not normalized away.
7. **Base rate.** `a` is the base rate of the diagnosis with the factors of the matching rows of its `Priors` applied to its odds.
8. **Score.** `P = b + a u`. The computation is repeated with the low and with the high end of every level, which gives the
   interval of `P`. A ranking that changes between the ends is marked `rank-unstable`.
9. **Outside the set.** The unknown mass of the case is `1 - max(b)` over the diagnoses. An abnormal observation that no row of
   any diagnosis reads is listed as unexplained, and a case with such a list is marked `outside-set-suspected`.

## Output

| per | field | meaning |
|---|---|---|
| diagnosis | `P` with its interval | the score that orders the list; `uncalibrated` until its degrees are calibrated |
| diagnosis | `b`, `d`, `u` | belief, disbelief and ignorance |
| diagnosis | rows evaluated of rows defined | how much of the evidence the data of the case reaches |
| diagnosis | rows that require observation | what a person looks at next to confirm or to rule out |
| diagnosis | origins | the origins of the degrees that entered; a result is grounded only with `source` and `calibrated` alone |
| case | unknown mass | the mass that no listed diagnosis holds |
| case | notices | each value inside a transition, and each default that entered |

A score orders candidates and confirms none. A diagnosis is confirmed by the observations that its unit names under its
differential, and the confirmation is recorded as an event of the tool `farmdata/`, which is what calibration later counts.

## Calibration

A degree with the origin `elicited` or `assumed` is replaced by a `calibrated` one only from confirmed and ruled-out cases of real
farms: the breakpoints of a term by a fit of the confirmed outcome on the value of the quantity, the strength of a row from the
counts of cases in which its condition held, and the base rate from the share of confirmed cases per stage, season and system. The
synthetic data under `reference/online2/data/` is no such evidence. No degree of this knowledge base is calibrated yet.

## Limits

- The points and bands of `verbal-table-1` come from studies of verbal probability expressions in general, not of agronomic texts;
  the order of the levels is stable in that literature and the numbers are not.
- The intensity wordings ("occurs heavily") state how severe an outcome is, not how often a condition leads to it. Reading them as
  a strength is an assumption of this project.
- The accumulation over groups treats the groups as independent given the diagnosis. Groups that read correlated weather overstate
  the belief; the grouping of rows by sensor and phase removes only the plainest dependence.
- The discount by confidence and the base rate 0.10 are defaults. A ranking near a tie rests on them and is marked `rank-unstable`.
- From sensor data alone the ranking does not reproduce the labels of the example farms (`python3 tools/graded.py benchmark`). The
  thresholds of the sources differ from those that were fitted to the synthetic data for the classifier, and most rows need an
  observation. A ranking without observations is a list of what to look at, not a diagnosis.
