---
type: rule
title: "Growth-stage and season prior weighting"
status: draft
relations:
  consumes: [features]
  related_to: [graded-evidence, diagnosis-pipeline]
---
# Growth-stage and season prior weighting

## Summary

A prior is a level on the base rate of a diagnosis in the context of a case: its growth stage, its season, its cultivation
system, its practice and its cultivar. It is stored as a row of the table `Priors` of that diagnosis, with its origin, its basis
and its wording ([`../ONTOLOGY.md`](../ONTOLOGY.md), section Uncertainty). This rule states how a statement of a source becomes
such a row and where the statements on the growth stage and on the season stand. It holds no level, no factor and no list of
weighted diagnoses of its own: the levels stand in the diagnoses, and the factor of each level is the default `D-PRIOR` of
[`graded-evidence.md`](graded-evidence.md).

## How a prior acts

- **On the base rate**: the computation of [`graded-evidence.md`](graded-evidence.md) applies the factors of the matching rows
  to the odds of the base rate of the diagnosis, and the result is the base rate `a` of the case.
- **Only through the uncommitted mass**: the score is `P = b + a u`. A prior enters only through `u`, the mass that the evidence
  of the case leaves uncommitted, so evidence overrides it and a case without evidence returns it.
- **No confirmation**: a prior reorders candidates. It confirms no diagnosis and removes none from the list; the level
  `excluded` takes the share of the base rate away and leaves the belief that the evidence commits.
- **Matching**: a row matches when the context of the case names its value for its facet (`stage`, `season`, `system`,
  `practice` or `cultivar`). The growth stage and the season of a case are the observation items `OBS_STAGE` and `OBS_SEASON` of
  [`../entities/features.md`](../entities/features.md). A case without a context takes the base rate unchanged.

## From a statement to a level

A level is read from the form of the statement of the source and is never chosen. Its origin is `elicited`, its basis the ground
id of the statement and its wording the English rendering of the words that carry it.

| form of the statement | level |
|---|---|
| the first entry of a list that the source orders from many to few | `much-higher` |
| a further entry of such a list | `higher` |
| a word of season, of cultivation system or of susceptibility ("in the cold season", "in soil culture", "a susceptible cultivar") | `higher` |
| the negation of such a word | `lower` |
| a statement that the diagnosis cannot occur in the context | `excluded` |
| no statement | no row; the base rate stays as it is |

## Growth stage

The source ranks, for each of four growth stages, the disorders, the diseases and the pests from many to few [PDF1.p054.q02]. The
unit
[`growth-stage-ranking.md`](../knowledge/diagnosis-method/stage-disorder-matrix/growth-stage-ranking.md) renders the lists; the
table below names the ground record of each list and the value of the facet `stage` that a row takes for it.

| stage of the source | state of growth | value of the facet `stage` | list of disorders | list of diseases | list of pests |
|---|---|---|---|---|---|
| establishment | [PDF1.p054.q04] | `establishment` | [PDF1.p054.q05] | [PDF1.p054.q06] | [PDF1.p054.q07] |
| early growth | [PDF1.p054.q08] | `vegetative` and `flowering` | [PDF1.p054.q09] | [PDF1.p054.q10] | [PDF1.p054.q11] |
| mid growth | [PDF1.p054.q12] | `fruiting` | [PDF1.p054.q13] | [PDF1.p054.q14] | [PDF1.p054.q15] |
| late growth | [PDF1.p054.q16] | `harvest` | [PDF1.p054.q17] | [PDF1.p054.q18] | [PDF1.p054.q19] |

- **One row per entry and value**: a diagnosis whose disorder, disease or pest stands in a list receives a row for each value of
  the stage of that list. The level follows the place of the entry, the basis is the ground id of the list, and the wording names
  the place and the list.
- **Entries without a diagnosis**: an entry that no diagnosis renders gives no row. The link from an entry to a diagnosis is a
  statement of the unit of knowledge, not of the source.
- **Lists are separate**: the source orders the entries inside one list. It states no order between the lists of disorders, of
  diseases and of pests, so the first entries of two lists carry the same level and are not ranked against each other.

## Season

- **The passage of the source**: the source announces a table of the main physiological disorders by time of cultivation
  [PDF2.p058.q01] [PDF2.p058.q05] and states that the nutritional state differs with the period of growth, the cultivar and the
  way of cultivation [PDF2.p058.q02]. The body of the table stands on the following page as an image that the stored text does
  not hold, and its legible fragments name no season. No row of a prior is drawn from this passage
  ([`seasonal-disorder.md`](../knowledge/diagnosis-method/stage-disorder-matrix/seasonal-disorder.md)).
- **What the passage states instead**: a physiological disorder shows its symptoms only some time after the conditions worsened
  [PDF2.p058.q03], and nitrogen is the exception, whose deficiency shows comparatively fast [PDF2.p058.q04]. The two statements
  concern the delay between a condition and its symptom; they are no level on a base rate and stay in the unit of knowledge.
- **A row by season**: a diagnosis receives a row of the facet `season` only from a ground record of its own that names a season
  or a time of the year. The record is the basis of the row, and the value is a value of the facet as
  [`../ONTOLOGY.md`](../ONTOLOGY.md) states it.

## Other facets

A row of the facet `system`, `practice` or `cultivar` follows the same method: a ground record of the diagnosis names the
cultivation system, the practice or the cultivar, the form of the statement gives the level, and the value is a value of the
vocabulary of [`../ONTOLOGY.md`](../ONTOLOGY.md) or the id of a cultivar unit.

## Limits

- **Assumed effect**: the level of a row is read from a source, and its effect is not. The base rate of a diagnosis without a
  counted share is the default `D-BASE`, and the factor of a level is the default `D-PRIOR`; both have the origin `assumed`, and
  a result that a prior entered names it.
- **Stages of the source**: the source names four stages of its own. The mapping of early growth to `vegetative` and
  `flowering`, of mid growth to `fruiting` and of late growth to `harvest` is a reading of this rule from the state of growth that
  the source gives for each stage; the source does not use the vocabulary of stages.
- **Stage of a case**: how the growth stage of a case is determined from the data of a farm is undetermined. It is an
  observation, or it is given with the case.
- **One source**: the lists by growth stage come from one source of tier T3 and from one page of it. A second source that ranks
  disorders by stage is absent.
- **Root necrosis**: the first entry of the list of diseases at establishment renders the Korean name of the source
  [PDF1.p054.q06]; no unit of knowledge holds a disease of that name. A row that rests on this entry rests on the link that the
  unit of the ranking states, not on a statement of the source.
- **Season**: the passage of PDF2 p58 lists no disorder by season of the year. The legible fragments of its table name the
  classes "within 20 days" and "within 30 days"; whether they count the days of cultivation or the days until a symptom appears
  is undetermined.
