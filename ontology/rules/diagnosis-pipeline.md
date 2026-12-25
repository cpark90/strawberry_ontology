---
type: rule
title: "Diagnosis pipeline orchestration"
status: draft
relations:
  consumes: [features, terms]
  related_to: [rules/decision-tree, graded-evidence, extended-diagnosis-branches, cross-signal-branches, stage-season-prior]
---
# Diagnosis pipeline orchestration

A feature is referenced by its entity id; its definition stands in the registry [`../entities/features.md`](../entities/features.md).
A diagnosis id is referenced only in the prose. The ground of the method is the index
[`../knowledge/diagnosis-method/README.md`](../knowledge/diagnosis-method/README.md) (PDF3 p6 to p7) (PDF2 p54 to p60) (PDF1 p54)
(PDF1 p107).

As an orchestration the rule consumes every feature and every observation item `OBS_*` of the layers below it; the document of
each layer lists them. The head names the registries under `consumes`, because a single feature is not a node of the graph.

## 0. Role

This document is an overview of the orchestration: it states the order, the roles and the boundaries of the layers of the
diagnosis logic. It defines no threshold of its own and binds the rule documents of the layers in the order in which they are
consumed. The source itself defines the method as exclusion, not as confirmation: the table from symptom to cause is no single
decision but a list that narrows the candidates
([`../knowledge/diagnosis-method/symptom-cause-table/README.md`](../knowledge/diagnosis-method/symptom-cause-table/README.md))
(PDF2 p21). The procedure that observes every part of the plant first and then interprets the part by mobility is grounded in
the source as well
([`../knowledge/diagnosis-method/inspection-protocol/whole-plant-inspection.md`](../knowledge/diagnosis-method/inspection-protocol/whole-plant-inspection.md))
(PDF3 p6).

## 1. Invariant: non-exclusive, an open set

No layer overrides another. The crisp classifier, the graded evidence and the confirmation by observation treat the diagnoses
uniformly, without tiers, and their results stand side by side: where the classifier names one diagnosis and the graded list
orders another first, both are shown and neither is corrected by the other. The set of diagnoses is open. Each diagnosis is
judged on its own, several can hold together, and the result of a case always carries the mass that no listed diagnosis holds.
Diagnoses whose regions of conditions overlap, for example `DX_N_EXCESS` and `DX_VEG_OVER`, or `DX_CA_DEF` and `DX_POOR_COLOR`,
are presented in parallel with neither above the other. This agrees with the non-exclusive principle of
[`extended-diagnosis-branches.md`](extended-diagnosis-branches.md) and with the table from symptom to cause, which is a
many-to-many mapping that gives several causes for one symptom
([`symptom-cause-table/README.md`](../knowledge/diagnosis-method/symptom-cause-table/README.md)) (PDF2 p21).

## 2. Order and roles of the layers

| order | layer | rule | input | output |
|---|---|---|---|---|
| 1 | the crisp classifier | [`decision-tree.md`](decision-tree.md) | the farm features (`FT_*`) | one of ten diagnoses by early exit |
| 2 | the graded evidence | [`graded-evidence.md`](graded-evidence.md) | the features by phase of the day, the recorded observations and the context of the case | a ranked list: belief, disbelief, ignorance and a score with its interval per diagnosis, the unknown mass of the case, and the rows that require observation |
| 3 | the confirmation by observation | [`symptom-cause-mapping.md`](symptom-cause-mapping.md), [`nutrient-localization.md`](nutrient-localization.md), [`differential-exclusion.md`](differential-exclusion.md) | what a person observes on the plant, in the root zone and in the history of the crop | a candidate confirmed or ruled out |

### 2.1 The crisp classifier

The tree of [`decision-tree.md`](decision-tree.md) maps the features of a farm to one of ten diagnoses. It is a regression
benchmark on synthetic data: `python3 tools/classifier_check.py` runs it on the example farms of the benchmark and fails when one
of them receives another diagnosis than its label. Its thresholds were tuned on the answers of that benchmark and are read in no
source, so each has the origin `assumed`. A full match shows that the tree is unchanged; it is no evidence about a real farm, and
no other layer takes a number from the tree.

### 2.2 The graded evidence

`python3 tools/graded.py rank` carries out [`graded-evidence.md`](graded-evidence.md). It reads the rows of the tables
`Conditions` and `Priors` of every diagnosis under `../diagnoses/` and the terms of
[`../entities/terms.md`](../entities/terms.md). A row holds a strength with its origin, and rows that read the same evidence
share a group. The computation grades each row by the membership of the measured values in its terms, accumulates the groups of
a diagnosis into belief, disbelief and ignorance, completes the score by the base rate of the diagnosis in the context of the
case, and shows the unknown mass, which is the mass that no listed diagnosis holds. A row that the data of the case does not
reach is listed as a row that requires observation or data. The documents below state parts of this layer.

| document | part |
|---|---|
| [`extended-diagnosis-branches.md`](extended-diagnosis-branches.md) | which diagnoses are evaluated by conditions of the knowledge, and which of their conditions require observation |
| [`diurnal-conditions.md`](diurnal-conditions.md) | the phase of the day of a clause: a condition is read by day, by night or over the whole period, never on a mean that hides the opposite course of day and night |
| [`stage-season-prior.md`](stage-season-prior.md) | how a statement on the growth stage, the season, the system or the cultivar becomes a level on the base rate of a diagnosis |
| [`cross-signal-branches.md`](cross-signal-branches.md) | the companion signals from the state quantities and from the mismatches between features that no row reads yet |

### 2.3 The confirmation by observation

A score orders candidates and confirms none. A candidate is confirmed or ruled out by what a person observes: the part and the
pattern of the symptom generate and narrow the candidate causes ([`symptom-cause-mapping.md`](symptom-cause-mapping.md),
[`nutrient-localization.md`](nutrient-localization.md)), and the gate of exclusion and differentiation tells a nutrient disorder
from a disease, from chemical injury and from another cause outside nutrition
([`differential-exclusion.md`](differential-exclusion.md)). The section `Differential` of each diagnosis names the observations
that separate it from its look-alikes. A recorded finding returns to the graded evidence as the clause `obs:` of the rows that
read it, and a confirmed or ruled-out diagnosis is recorded as an event of the tool `farmdata/`, which is what calibration later
counts.

### 2.4 Boundaries between the layers

- **A threshold stands in one place**: a threshold of the crisp tree stands in [`decision-tree.md`](decision-tree.md), and a
  breakpoint of a term stands in the registry of terms or in the table `Terms` of its diagnosis, with the ground record that
  states it. No layer defines the number of another again.
- **Side by side**: the diagnosis of the classifier and the ranked list of the graded evidence are presented together. The
  classifier decides by early exit and has blind zones at its boundaries; the graded evidence gives a degree for every diagnosis
  that the data reaches and raises a notice for each value inside a transition.
- **A prior confirms nothing**: a level by growth stage or season acts only through the mass that the evidence leaves
  uncommitted ([`stage-season-prior.md`](stage-season-prior.md)).
- **No silent loss**: a condition that cannot be judged from the data is marked "requires observation" and is listed with its
  diagnosis; an abnormal observation that no row reads is listed as unexplained.

## 3. Shared observation items

The observation items that the layers consume are the open set of the fertigation sensors (section 2.6) and of the
knowledge-grounded observation items (section 2.7) in [`../entities/features.md`](../entities/features.md): `FT_PH`,
`OBS_SYMPTOM_PART`, `OBS_SYMPTOM_PATTERN`, `OBS_TISSUE`, `OBS_ROOT` and `OBS_SPRAY_HISTORY`, and the extensions of the input of
the diagnosis: `OBS_NONNUTRIENT` (the interview for the non-nutrient exclusion), `OBS_CROWN_CUT` and `OBS_MICROBE_TEST` (decisive
differentiation), `OBS_EXTENT_TREND` (extent, trend and progression of the occurrence), `OBS_STAGE` and `OBS_SEASON` (the context
of the priors), `OBS_PEST`, `OBS_CULTIVAR` and `OBS_IMAGE`. The raw CSV files do not hold them: they need an observation (leaf
analysis, observation of symptoms, interview, image). Their definitions trace back to section 2.7 of
[`../entities/features.md`](../entities/features.md). A row of a diagnosis reads an item as `obs:<item>=<finding>`.

## 4. Extension

- **A new diagnosis**, such as the deficiency or the excess of an element, is added under `../diagnoses/` with its tables
  `Conditions` and `Priors`. The graded evidence reads it from then on; the crisp classifier is not changed, so the layers do not
  interfere. This agrees with [`extended-diagnosis-branches.md`](extended-diagnosis-branches.md).
- **A new observation item** is entered in [`../entities/features.md`](../entities/features.md), and a new quantity or a general
  term in [`../entities/terms.md`](../entities/terms.md); the document that reads it then refers to the registry under
  `consumes`.

## Limits

- The form in which a case provides its observations (an image, a description, or nothing) is undetermined. Where they are
  absent, the pipeline gives the result of the classifier and the ranked list from the features alone and names the rows that
  require observation, so that nothing is lost silently.
- The scores of the graded evidence are uncalibrated: no degree of the knowledge base is fitted from confirmed cases of real
  farms yet, and the defaults of [`graded-evidence.md`](graded-evidence.md) enter every result.
- When the classifier and the graded list disagree, for example `DX_NORMAL` from the classifier against a candidate deficiency
  of an element, both are shown; the wording of such a parallel presentation is undetermined.
- The slope over time and the variance across zones of [`cross-signal-branches.md`](cross-signal-branches.md) are not
  introduced yet; they wait for data.
- The grounds are page references; no ground id is recorded for them.
