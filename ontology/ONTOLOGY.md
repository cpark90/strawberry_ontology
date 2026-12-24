---
type: meta
title: "The schema of the knowledge base"
---
# The schema of the knowledge base

This document is the original of every type, head field, value, relation and facet of the documents under `ontology/`, and of the
scheme by which the knowledge base stores uncertainty. The checker `tools/kb.py` reads the same vocabulary; a change here is a
change there. How a document is written is stated in [`../docs/rules/authoring.md`](../docs/rules/authoring.md), and the survey
behind the scheme of uncertainty in
[`../docs/research/uncertainty-frameworks.md`](../docs/research/uncertainty-frameworks.md).

## Types

| type | place | id | states |
|---|---|---|---|
| `knowledge` | `knowledge/<domain>/<name>.md` | a domain prefix and a name, `DIS_GRAY_MOLD` | `draft`, `confirmed`, `retired` |
| `diagnosis` | `diagnoses/<name>.md` | `DX_<NAME>` | `draft`, `confirmed`, `retired` |
| `rule` | `rules/<name>.md` | none; the rule ids inside it | `draft`, `confirmed`, `retired` |
| `registry` | `entities/<name>.md` | none; the ids of its rows (`FT_*`, `OBS_*`) | `draft`, `confirmed`, `retired` |
| `term` | `terminology/<term>.md` | none; the file name | n/a |
| `source` | `sources/<id>.md` | `PDF<n>` for a stored document, `W<nnn>` for a source of the web | `current`, `due`, `retired` |
| `issue` | `open-items.md` | none; the ids of its rows (`OI-*`) | `open`, `resolved` |
| `index` | `README.md` of a directory | none | n/a |
| `meta` | this document | none | n/a |

An id is never changed and never used again. A retired id of a diagnosis stands in the head field `aliases` of the unit that
replaced it. A unit is `draft` until a reviewer that did not write it runs `python3 tools/kb.py confirm <path>`; the command writes
`status: confirmed` and `reviewed`, the first 12 hexadecimal digits of the SHA-256 of the file without its lines `status`,
`reviewed` and `confidence`. A confirmed unit whose content changed fails the check until it returns to `draft`.

## The head

The head is a restricted subset of YAML between two lines `---`: a scalar `key: value`, a title in double quotes, a flow list
`key: [a, b]`, and the two blocks `applies_to:` and `relations:` whose entries are flow lists indented by two spaces.

| field | types | value |
|---|---|---|
| `id` | knowledge, diagnosis, source | the id of the document |
| `type` | every type | a type of the table above |
| `title` | every type | one double-quoted string in English |
| `status` | every type with states | a state of the type |
| `reviewed` | knowledge, diagnosis, rule, registry | the fingerprint that `kb.py confirm` writes |
| `domain` | knowledge | the directory below `knowledge/` |
| `sources` | knowledge, diagnosis | the ids of the source units whose statements the document renders |
| `confidence` | knowledge, diagnosis | `high`, `moderate`, `low`, `very-low` or `undetermined` (section Confidence) |
| `agreement` | knowledge, diagnosis; optional | the ids of two or more sources that a reviewer found to state the same; it carries step 2 of the confidence grade |
| `indirect` | knowledge, diagnosis; optional | `none`, `crop`, `system`, `climate`, `cultivar`, `method` or `undetermined`: the facet in which the source speaks of something else than the unit applies to |
| `applies_to` | knowledge, diagnosis | the six facets below |
| `relations` | every type; optional | the relations below |
| `aliases` | diagnosis; optional | retired ids that resolve to this unit |
| `base_rate`, `base_rate_origin`, `base_rate_basis` | diagnosis; optional | a number in (0, 1) with its origin and its basis, or `undetermined`, `n/a`, `n/a` |
| `tier`, `read` | source | the tier `T1` to `T4`, and the date the source was read |
| `url` or `file`, `text`, `publisher`, `language`, `published`, `cycle_days`, `family` | source; optional | where the source is, who publishes it, its language, the days after which it is read again, and the family that two dependent sources share |
| `category`, `summary`, `order` | term | the category of the index, one sentence, and the place in the category |

## Facets of application

Each unit of knowledge and each diagnosis states where it holds. A facet holds values of its vocabulary, `all` (the source states
that it holds everywhere) or `undetermined` (the source does not say). A facet is never filled by a guess.

| facet | vocabulary |
|---|---|
| `system` | `open-field`, `soil-greenhouse`, `elevated-hydroponic`, `nursery` |
| `practice` | `conventional`, `gap`, `pesticide-free`, `organic` |
| `cropping_type` | `forcing`, `semi-forcing`, `open-field-season`, `summer-autumn` |
| `stage` | `mother-plant`, `runner-propagation`, `flower-induction`, `transplanting`, `establishment`, `vegetative`, `flowering`, `fruiting`, `harvest`, `postharvest` |
| `cultivar` | the id `CV_*` of a cultivar unit |
| `region` | a lower-case ISO 3166-1 alpha-2 code of the country the source speaks for |

## Relations

| relation | from | to | meaning | counts for `impact` |
|---|---|---|---|---|
| `grounded_in` | diagnosis, rule | knowledge | the unit of knowledge that grounds a condition | yes |
| `triggers` | rule | diagnosis | the rule can raise the diagnosis | yes |
| `consumes` | rule, diagnosis | registry | the document reads rows of the registry | yes |
| `broader` | knowledge, term | knowledge, term | the more general document | yes |
| `antagonizes` | knowledge | knowledge | two nutrients or factors that suppress each other | no |
| `conflicts_with` | knowledge, diagnosis | knowledge, diagnosis | the sources of the two units disagree; each names the other | no |
| `supersedes` | knowledge, diagnosis, rule, source | the same types | the document replaces a retired one | no |
| `resolved_by` | issue | any type | the document that closes the item | yes |
| `related_to` | any type | any type | a reader of one profits from the other | no |

Knowledge never points at a diagnosis or at a rule. The set of diagnoses is open: no rule forces a case into one of them, and a
result always carries the mass that no listed diagnosis holds.

## Citations

A statement ends with the ground id of the statement of the source that it renders. `[PDF1.p086.q12]` is record 12 of page 86 of
the source `PDF1`; `[W140.q02]` is record 2 of the source `W140`. The record is a row of `../reference/ground/<source id>.tsv` with
the wording of the source in its own language. A page reference `(PDF1 p110)` stands where a statement has no record. The source of
every ground id of a unit stands in its head field `sources`.

## Uncertainty

The knowledge base meets five kinds of uncertainty, and each has its own field and its own formalism. One number never mixes them.

| kind | example | formalism | stored as |
|---|---|---|---|
| vagueness of a condition | "cool and humid", "the EC is high" | a fuzzy set with a piecewise linear membership function | a term with breakpoints and their origins, in [`entities/terms.md`](entities/terms.md) |
| strength of a relation | "occurs mainly under", "in most cases" | an ordinal level that a named table turns into a mass of support | a level with its origin, its basis and its wording, in a row of a diagnosis |
| reliability of a source and confidence in a unit | a lecture handout against two agency manuals | a tier of the source and a grade of the unit derived by fixed steps | `tier` on the source unit, `confidence` on the unit |
| combination of evidence | humid nights, a symptom and a stage together | belief, disbelief and ignorance per diagnosis, with a base rate | nothing; it is computed by [`rules/graded-evidence.md`](rules/graded-evidence.md) |
| a cause outside the set | a disorder that no unit describes | the mass that no listed diagnosis holds, and the list of unexplained observations | nothing; it is computed |

### The rule of origin

A degree is a breakpoint of a term, a strength, a base rate, a level of a prior or a default.

1. A degree is stored only together with its origin and its basis.
2. A degree that cannot be determined is stored as `undetermined` with origin `n/a` and basis `n/a`. No number stands in its place.
   The computation takes the named default and reports the degree as `assumed`.
3. A result is presented as grounded only when every degree that entered it has the origin `source` or `calibrated`. Any other
   result names the origins that entered it.

| origin | meaning | basis | value |
|---|---|---|---|
| `source` | the number stands in the source | the ground id whose record holds the number | a number |
| `elicited` | a level mapped from the wording of the source by the table `verbal-table-1` | the ground id whose record holds the wording | a level |
| `calibrated` | fitted from the data of farms | the id of a data set record, which names the farms, the period, the count of cases and the method | a number |
| `assumed` | a default or a decision, named as such | the id of a default (`D-*`) or the reference of a decision (`D<n>-<letter>`) | a number or a level |

### Terms

A term is a fuzzy set over one quantity. Its degree is 0 outside `[a, d]`, 1 inside the core `[b, c]` and linear between. The
shapes are `trapezoid` (a range), `triangle` (one number), `right` (a bound "x or above": `a` and `b`; `c` and `d` are `n/a`),
`left` (a bound "x or below": `c` and `d`; `a` and `b` are `n/a`) and `word` (the source gives no number; the term is not
evaluable). The core comes from the source; a breakpoint that the source does not give is `undetermined`, and the computation
places it at the default margin `D-MARGIN` of the quantity from its neighbour. A term is evaluated on the statistic of one phase of
the day (`day`, 06 to 18 h; `night`, 18 to 06 h; `all`), never on a mean that hides the opposite course of day and night. A value
whose degree lies strictly between 0 and 1 raises a notice that names the value and the transition.

### Rows of a diagnosis

A diagnosis holds its evidence in two tables with fixed headers.

The section `## Conditions` holds the table `cond | polarity | terms | stat | strength | origin | basis | wording | group`.

| column | value |
|---|---|
| `cond` | an id unique in the unit, `C1`, `C2` |
| `polarity` | `supports` or `opposes` |
| `terms` | clauses joined by ` & `; a clause is `<phase>:<term id>` with the phase `day`, `night`, `all` or `any`, or `obs:<observation id>=<finding>`, an observation of the registry with a finding in lower case and hyphens; the clauses of a row are a conjunction, evaluated as the minimum |
| `stat` | `mean`, `min` or `max` of the phase |
| `strength` | a level `decisive`, `strong`, `moderate`, `weak`, `slight`; a number in (0, 1) that a source states; or `undetermined` |
| `origin`, `basis` | as the rule of origin states; a level has the origin `elicited` or `assumed` |
| `wording` | the English rendering of the words of the source that qualify the relation; `none` where the sentence has no such word |
| `group` | rows that read the same sensor in the same phase share one group; a group contributes its largest mass |

The section `## Priors` holds the table `facet | value | level | origin | basis | wording`: the facet is `stage`, `season`,
`system`, `practice` or `cultivar`, the value a value of the facet (for `season` a month range or `cold-season`, `warm-season`),
and the level `much-higher`, `higher`, `baseline`, `lower`, `much-lower`, `excluded` or `undetermined`. A prior reorders candidates
and confirms nothing: it acts only through the mass that the evidence leaves uncommitted.

### Confidence

The grade of a unit is derived, not chosen: `python3 tools/kb.py confidence --write` stores it, and the check fails on a stored
grade that differs from the derived one.

| step | rule |
|---|---|
| 1. start | the best tier among the sources of the unit: T1 or T2 gives `moderate`, T3 gives `low`, T4 or an undetermined tier gives `very-low` |
| 2. agreement | one grade up when the head field `agreement` names at least two independent sources; two sources are independent when their source units name different families |
| 3. ceiling by tier | `high` for T1 and T2, `moderate` for T3, `low` for T4 |
| 4. conflict | one grade down while the unit names an unresolved conflict under `conflicts_with` |
| 5. indirectness | one grade down when `indirect` names a facet |
| 6. recency | one grade down when a source unit is past its cycle |
| 7. review | at most `moderate` while the unit is not confirmed |

A unit whose grade nobody derived yet holds `undetermined`, which the computation reads as `very-low`. Conflicting sources are never
merged: each statement keeps its ground record, the two units name each other under `conflicts_with`, and a term that holds two
numbers for one boundary keeps both as the ends of its transition.

### What is computed and what it means

The computation, the table `verbal-table-1` and the defaults `defaults-1` stand in
[`rules/graded-evidence.md`](rules/graded-evidence.md), and `python3 tools/graded.py` carries them out. Its result per diagnosis is
a belief `b`, a disbelief `d`, an ignorance `u` and a score `P` with an interval; per case it gives the mass of the unknown and the
unexplained observations. A score orders candidates. It is labelled `uncalibrated` and is not a frequency until the degrees behind
it are calibrated from confirmed cases that the tool `farmdata/` records.
