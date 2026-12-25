# Current state

This document states where the project stands on 2026-12-25. The plan is [`plan.md`](plan.md) and the coverage by domain
[`coverage.md`](coverage.md). A count is not stored here: the command beside a statement prints it.

## Judgement of readiness

The knowledge base is a sourced draft and is not ready for unsupervised use in practice. An advisor can use it to look up what a
source states and where; a grower does not act on it alone. Three facts stand behind this judgement.

| fact | how it is seen |
|---|---|
| No unit is confirmed by the review of rule R-54; the batches were compared with their sources by a second agent and stay `draft` | `python3 tools/kb.py stats` |
| The units of the first sources rest on one lecture material and two publications on nutrient disorders | the head field `sources`; `python3 tools/kb.py confidence` |
| No degree of the graded evidence is calibrated, and the classifier is measured on synthetic data only | [`../../ontology/rules/graded-evidence.md`](../../ontology/rules/graded-evidence.md), section Calibration |

## Stage S0, the restructuring

| part | state |
|---|---|
| harness | adopted, pinned to an unreleased commit (question D10 of `questionnaires/Q-0003.md`) |
| knowledge base in English | translated and compared with the Korean source; what stays open is listed in [`../research/translation-review.md`](../research/translation-review.md) |
| ground records | the Korean wording of the cited statements stands under `reference/ground/`; `python3 tools/kb.py ground` checks it |
| graded evidence | the scheme, the rule, the tool `tools/graded.py` and the rows of every diagnosis but normal operation stand, each batch checked against the ground records; from sensor data alone the ranking seldom puts the label of an example farm first (`python3 tools/graded.py benchmark`), so it serves as a list of what to observe |
| data tool | `farmdata/` stores, exports and shows the data; its tests are gate `farmdata` |
| commit | the restructuring and the extension of the knowledge are merged into `main` by a pull request (D23-a) |

## Stage S1, the new knowledge

Every domain of the coverage that was absent holds units from public sources (D7-a). Further surveys added tissue culture plants and
the system of disease-free plants (D14-a), the growing methods of Japan (D15-a) and those of the Netherlands (D16-a). A second agent
fetched the sources of each batch again and corrected the units; what stays open is listed in
[`../research/new-knowledge-review.md`](../research/new-knowledge-review.md). The units stay `draft`.

The domains nutrients, physiological disorders and root zone received
independent second sources (D18-a). Every domain was then audited, deepened and extended
(D19-a), and the domain `control` was added (D20-a). Bacterial wilt has no unit: two surveys were stopped by a safeguard of the model.
Four readers put 40 questions each to the knowledge base before the last round of additions; their result stands in
[`../research/reader-test.md`](../research/reader-test.md). Some documents were registered as two or more source units by separate surveys; they share a `family`, so they
count as one source.

## Open

- The decisions D10 to D12 of the user in `questionnaires/Q-0003.md`.
- The open points of the graded evidence in [`../research/graded-evidence-review.md`](../research/graded-evidence-review.md).
- The open items of the knowledge base in [`../../ontology/open-items.md`](../../ontology/open-items.md).
- The stages S2 to S5 of the plan.
