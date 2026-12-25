---
type: rule
title: "Diurnal condition representation"
status: draft
relations:
  consumes: [terms, features]
  related_to: [DX_POWDERY, DX_ANTHRAX, DX_GRAY_MOLD, graded-evidence]
---
# Diurnal condition representation

This rule is a way of representation: a condition is decomposed into the phases of the day (day and night), and each clause of a
condition names the phase in which it is read. Where the condition of a disease in a rule and in a source appear to contradict
each other under one mean of the whole period, the decomposition reconciles the two.

## Background

The crisp rule of powdery mildew fires under high humidity (`FT_RH > 79 %`), a threshold that was tuned on the answers of the
benchmark and has the origin `assumed`, whereas the sources describe powdery mildew under hot and dry conditions with low
humidity, an RH of 60 % or below (PDF1 p87) (PDF1 p86) (PDF1 p51) (PDF1 p21). Seen through the one mean humidity of the whole
period, the two contradict each other.

The rule resolves this with the following reading, which is a judgement of the owner of this project
([`../../docs/research/legacy-record.md`](../../docs/research/legacy-record.md)): powdery mildew occurs under days that are hot
and dry together with nights that are humid, a state in which temperature and humidity swing widely between day and night. The
two descriptions point at different times of the day and therefore do not contradict each other; the contradiction dissolves
when the condition states day and night together. The source supports the reading: powdery mildew occurs when the difference of
temperature between day and night is severe (PDF1 p87).

## Form: the phase of a clause

A condition is a row of the table `Conditions` of a diagnosis, and its column `terms` holds clauses joined by ` & `
([`../ONTOLOGY.md`](../ONTOLOGY.md), section Uncertainty). The phase is the first part of a clause over a measured quantity:
`<phase>:<term id>`.

| phase | hours | when a clause takes it |
|---|---|---|
| `day` | 06 to 18 h | the source names the day, or a decision of the owner places the clause in the day |
| `night` | 18 to 06 h | the source names the night, or a decision of the owner places the clause in the night |
| `all` | the whole period | the quantity has only a feature of the whole period, or the source names the whole period |
| `any` | each of day and night in turn | the source names no phase and the quantity has a feature by day and by night |

- **Features per phase**: the registry [`../entities/terms.md`](../entities/terms.md) names, for each quantity, the feature of
  each phase: `FT_DAYTEMP` and `FT_NIGHTTEMP` for the air temperature, and `FT_DAY_RH`, `FT_NIGHT_RH` and `FT_RH` for the
  relative humidity ([`../entities/features.md`](../entities/features.md)).
- **One phase per conjunction**: the clauses of a row with the phase `any` are evaluated together in the day and together in the
  night, and the row takes the larger result. A warm day and a humid night therefore never satisfy a condition that the source
  states for one time ([`graded-evidence.md`](graded-evidence.md), step 3 of the computation).
- **A condition that joins phases** names the phase of each clause, for example a clause of the day on the temperature and the
  humidity together with a clause of the night on the humidity.
- **Examples of the form**: the statement that gray mold increases sharply under excess humidity at night [PDF1.p002.q02] is
  the clause `night:rh.excess`. The statement that gray mold occurs mainly at 15 to 20 °C under cool and humid conditions
  [PDF1.p086.q06] names no phase and is the row `any:air-temp.gray-mold-range & any:rh.excess`.
- **A term serves a phase by its statement**: a term whose statement names the day or the night is read only in that phase, and
  a term whose statement names no phase serves both.

## Relation to the crisp classifier

- **The crisp tree is not changed by this rule**: R5b of [`decision-tree.md`](decision-tree.md), `FT_RH > 79 %`, stays as it
  is and reads the mean of the whole period. The tree is a regression benchmark on synthetic data, and its thresholds have the
  origin `assumed`.
- **The graded evidence reads the phases**: the rows of the diagnoses read `FT_DAY_RH`, `FT_NIGHT_RH`, `FT_DAYTEMP` and
  `FT_NIGHTTEMP` through their terms. The mean of the whole period enters a row only where the source names the whole period.

## Phase conditions of three diseases

| diagnosis | day | night | ground |
|---|---|---|---|
| `DX_ANTHRAX` (anthracnose) | hot and humid | hot and humid | Hot and humid in both phases: the disease occurs under hot and humid conditions around 28 °C (PDF1 p89). |
| `DX_POWDERY` (powdery mildew) | hot and dry (`FT_DAYTEMP` high, `FT_DAY_RH` low) | humid (`FT_NIGHT_RH` high) | Temperature and humidity swing between day and night: the disease occurs when the difference of temperature between day and night is severe and when the humidity indoors is low, 60 % or below (PDF1 p87); the high humidity of the crisp rule applies to the night or to the whole period. |
| `DX_GRAY_MOLD` (gray mold) | cool and humid | humid (excess humidity at night) | The disease increases sharply under excess humidity at night [PDF1.p002.q02] and occurs under cool and humid conditions [PDF1.p086.q19]. |

The table resolves the conflict of `DX_POWDERY` between the crisp rule (high humidity) and the source (hot and dry): the hot and
dry condition of the source is the phase of the day, and the high humidity of the rule is the phase of the night or the whole
period. Both hold.

## Generalization

Where the same pattern appears in another diagnosis, that is, a contradiction under the mean of the whole period that the
decomposition into day and night resolves, the phase of each clause is stated. An outlier or an ambiguous case is recorded and
never dropped silently.

## Limits

- The humid night of powdery mildew is a judgement of the owner of this project; no source states it. The source states the severe
  difference of temperature between day and night and the low humidity indoors (PDF1 p87), and it names no phase for the range of
  temperature and for the low humidity. A clause that places them in the day rests on the same judgement, and the diagnosis that
  holds such a clause says so in its section `Limits`.
- The diurnal condition changes no threshold of the decision tree, which reads the mean humidity of the whole period.
- The features hold the mean of a phase. A condition on the shortest or the longest value of a phase has no feature yet.
- Apart from [PDF1.p002.q02], [PDF1.p086.q06] and [PDF1.p086.q19], the grounds are page references; no ground id is recorded
  for them in this rule.
