---
type: index
title: "Rule index"
---
# Rule index

Every rule of this directory is a draft. The rules are derived from a benchmark and from cultivation knowledge; the benchmark is
reference material and not something to be preserved, and a rule can be improved on the ground of knowledge. The entity ids are those
of [`../entities/README.md`](../entities/README.md). The rules consume and document the deterministic layer; they do not invent
it again. When a rule changes, the fidelity of the classification is compared with the benchmark as reference.

The order of the layers stands in [`diagnosis-pipeline.md`](diagnosis-pipeline.md): the crisp classifier of
[`decision-tree.md`](decision-tree.md), which is a regression benchmark on synthetic data and whose thresholds have the origin
`assumed`; the graded evidence of [`graded-evidence.md`](graded-evidence.md), which `python3 tools/graded.py rank` carries out
over the rows of the diagnoses and which gives belief, disbelief and ignorance per diagnosis, a score completed by a base rate,
and the unknown mass of the case; and the confirmation by observation. No layer overrides another, and the set of diagnoses is
open.

The table below is generated from the heads of the rule documents by `python3 tools/kb.py index` and is never edited by hand.

## Rule documents

<!-- generated:rules -->
| id | document | title | status |
|---|---|---|---|
| none | [cross-signal-branches.md](cross-signal-branches.md) | Cross-signal and state branches | draft |
| none | [decision-tree.md](decision-tree.md) | Diagnosis decision tree | draft |
| none | [diagnosis-pipeline.md](diagnosis-pipeline.md) | Diagnosis pipeline orchestration | draft |
| none | [differential-exclusion.md](differential-exclusion.md) | Non-nutrient exclusion and differential gate | draft |
| none | [diurnal-conditions.md](diurnal-conditions.md) | Diurnal condition representation | draft |
| none | [extended-diagnosis-branches.md](extended-diagnosis-branches.md) | Knowledge-grounded diagnosis evaluation | draft |
| none | [graded-evidence.md](graded-evidence.md) | Graded evidence: from conditions to a ranked list with ignorance | draft |
| none | [nutrient-localization.md](nutrient-localization.md) | Mobility and pH localization filter | draft |
| none | [stage-season-prior.md](stage-season-prior.md) | Growth-stage and season prior weighting | draft |
| none | [symptom-cause-mapping.md](symptom-cause-mapping.md) | Symptom-to-cause candidate mapping | draft |
<!-- /generated -->
