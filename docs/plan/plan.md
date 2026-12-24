# Plan — a sourced knowledge base of the strawberry and what it offers

Written: 2026-12-25, at the restructuring of the repository (D5-a). This document is the original of the knowledge of this
repository about itself. The purpose, the consumers and the flows F1 to F7 are in [`../../INTENT.md`](../../INTENT.md), the
coverage by domain in [`coverage.md`](coverage.md), the present state in [`current-state.md`](current-state.md), the rules in the
register [`../rules/README.md`](../rules/README.md) and the authoring rules in [`../rules/authoring.md`](../rules/authoring.md). The
orchestrator revises this document and the current state. Empty values come in three kinds: `none`, `n/a` and `undetermined`
(R-10).

## 1. The offering

The offering is what a consumer outside the role sessions receives: knowledge about the strawberry that names its sources, its
scope of application and its confidence; graded conditions and rules that turn observations into ranked candidate diagnoses; and a
tool that keeps the data of a farm. The role sessions, the questionnaires, the register and this plan are means, not deliverables.

### 1.1 Deliverables

| id | deliverable | consumer | acceptance | state |
|---|---|---|---|---|
| P1 | The units of knowledge `ontology/knowledge/`, each with its sources, its facets of application and its confidence | growers, advisors, agents | every domain of [`coverage.md`](coverage.md) is `covered`, and gate `kb-graph` passes | unmet: the state of each domain stands in the coverage |
| P2 | The diagnoses `ontology/diagnoses/`: one unit per diagnosis with its graded conditions, its differential and its measures by practice | advisors, agents, the data tool | every condition names its feature or its observation, its membership values with their origin, and its source; a reviewer confirmed each unit | unmet: the units exist from the first three sources, none confirmed |
| P3 | The rules `ontology/rules/` and the registry of features `ontology/entities/`: the classifier, the graded evaluation and the combination into a ranked list with a mass for the unknown | the data tool, agents | gate `classifier` passes on the benchmark, and the combination of the scheme is computed by a tool on stored data | partly met: the classifier matches the synthetic benchmark; no tool computes the graded ranking |
| P4 | The sources: one source unit per source under `ontology/sources/`, the text of the first sources under `reference/text/`, and the ground records `reference/ground/` | a reader who traces a statement; a reviewer | every ground id that a unit cites exists, and every ground record of a source with a stored text is found in that text (gate `kb-ground`) | met for the first three sources |
| P5 | The Korean labels `ontology/ko/`: the Korean name of each concept, diagnosis and term | Korean growers and advisors; an agent that answers in Korean | every id of a diagnosis, a term and a unit of knowledge has one Korean label with its source | partly met: the labels of the units that existed before the translation |
| P6 | The tool `farmdata/`: storage of the measurements of sensors, actuators and growth and of the events of cultivation, and a local dashboard | a grower, an advisor, the flow of data interpretation | the reference data ingests twice with no new value the second time, and the dashboard shows each metric of a farm | the state stands in the current state |
| P7 | The entry by question: indexes from a symptom, a stage, a task and a way of growing to the units that answer | growers, advisors, agents | each competency question of section 3 is answered by a path of at most three links from an index | unmet |
| P8 | The cycle that reads the sources again, with the list of the units that are due | this repository, for every consumer | a command lists the source units by their `read` date and their cycle, and one cycle ran | unmet |
| P9 | A place and a form for the finding of a consumer | a consumer of P1 to P7 | one finding went from its record to a corrected unit | unmet |

### 1.2 Conditions of completeness

The offering is complete when C1 to C4 hold as a state check and `harness/scripts/check.sh` passes.

| id | condition | judged by |
|---|---|---|
| C1 | Every deliverable has a named consumer and a loop that ran once from its start to its feedback | section 2, each loop with the record of its run |
| C2 | Every domain of the coverage is `covered` | [`coverage.md`](coverage.md) |
| C3 | Every unit is `confirmed` by a reviewer that did not write it, and no degree stands without its origin | gate `kb-graph` |
| C4 | The knowledge base follows its sources by a stated cycle | loop F6 of section 2 |

## 2. Closed loops

| loop | deliverable | steps | ran once | missing |
|---|---|---|---|---|
| F1 diagnose | P2, P3, P7 | a symptom or a feature → the index → candidate diagnoses with degrees → the differential → the measure | no | the indexes of P7, and a tool that computes the ranking |
| F2 manage | P1, P7 | the way of growing, the stage and the season → the units that apply → the targets and the work | no | the facets on every unit, and the indexes by stage and by way of growing |
| F3 prescribe | P1, P2 | a diagnosis → the measures → the ones the practice permits → the read date of each regulated fact | no | the domain of practice and certification, and the read dates |
| F4 interpret data | P3, P6 | the files of a farm → `farmdata ingest` → features → graded conditions → candidate diagnoses | up to the storage and the charts | the computation of features and conditions on stored data |
| F5 choose and trade | P1 | a question on a cultivar, a transplant, a standard or a channel → the units that answer | no | the domains of cultivars, propagation, harvest, postharvest, distribution and market |
| F6 trace and keep true | P4, P8 | a statement → its ground record → its source; the sources due → each read again → the corrected units | the trace, on the first three sources | the cycle and its command |
| F7 feed back | P9 | the finding of a consumer → a record → a corrected unit, rule or plan | no | the place and the form |

## 3. Competency questions

The knowledge base is judged by the questions it answers. Each question names its flow; a question enters this list by a task and
leaves it only by a decision of the user.

| id | flow | question |
|---|---|---|
| CQ-01 | F1 | Which causes fit a stated symptom on a stated part of the plant, in which order, and what tells them apart? |
| CQ-02 | F1 | Which diagnoses does a set of feature values of a farm support, with which degree, and how much stays unexplained? |
| CQ-03 | F2 | Which targets of temperature, humidity, carbon dioxide, light and root zone hold for a stated stage, way of growing and cultivar? |
| CQ-04 | F2 | Which work does a stated month ask for in a stated cropping type? |
| CQ-05 | F3 | Which measures against a stated disease or pest does organic or pesticide-free practice permit, and when was each read? |
| CQ-06 | F3 | Which corrective fertilization answers a stated deficiency or excess, and under which condition of pH and EC? |
| CQ-07 | F5 | Which cultivars fit a stated cropping type and market, and in which traits do they differ? |
| CQ-08 | F5 | What makes a transplant good, and how is it produced? |
| CQ-09 | F5 | At which maturity is the fruit picked for a stated channel and season, and how is it cooled, graded, packed and stored? |
| CQ-10 | F5 | Through which channels is the fruit sold, and how do price and volume move over the season? |
| CQ-11 | F6 | Where does a stated claim come from, how reliable is its source, and do other sources agree? |
| CQ-12 | F4 | Which measurements does a stated feature need, and how is it computed? |

## 4. Stages

A stage is proposed with the loop it closes or shortens, the deliverable it changes and its acceptance, and it ends only when that
acceptance is met as a state check.

| stage | what | acceptance | state |
|---|---|---|---|
| S0 | The restructuring: the harness, the English knowledge base with ground records, the removal of the report layer, the authoring rules, the probabilistic scheme, the data tool (D1-b, D2-c, D3-a, D4-a, D5-a, D8-a) | `check.sh` passes; no Hangul outside `reference/` and `ontology/ko/`; every former citation of a source stands in a ground record or as a page reference | the state stands in the current state |
| S1 | The first units of the absent domains from sources of tier T1 and T2, tissue culture and disease-free plants and the growing methods of Japan and the Netherlands included (D6-a, D7-a, D14-a, D15-a, D16-a) | each absent domain of the coverage is `seeded`, each unit with its source unit and its ground records | the state stands in the current state |
| S2 | The review: each unit confirmed by a reviewer that did not write it; the facets and the confidence on every unit | C3 | not started |
| S3 | The second sources for the single-source domains, with the conflicts stored | each such domain `covered` | not started |
| S4 | The entry by question and the computation of the graded ranking on stored data | P7 and the missing part of F1 and F4 | not started |
| S5 | The cycle of the sources and the place of findings | P8 and P9 | not started |

## 5. Sources

| source | what it offers | how it is read |
|---|---|---|
| `reference/about_strawberry1.pdf` (`PDF1`) | the lecture material of an advisor on forcing culture of the cultivar Seolhyang: growth, environment, disorders, diseases, pests | from its text `reference/text/pdf1_clean.txt` by page; each cited statement stands in `reference/ground/PDF1.tsv` |
| `reference/about_strawberry2.pdf` (`PDF2`) | a publication of the National Institute of Horticultural and Herbal Science on the diagnosis of nutrient disorders and corrective fertilization, a scan | from its OCR text `reference/text/pdf2_clean.txt`; a damaged passage is compared with the page image |
| `reference/about_strawberry3.pdf` (`PDF3`) | slides on the diagnosis of nutrient disorders | from its text `reference/text/pdf3.txt` |
| `reference/online2/data/` | synthetic farm data of the contest `online2`: environment, root zone, actuators, growth, images | as the benchmark of the classifier and as sample data of `farmdata`; never as evidence about real farms |
| public sources of tier T1 and T2 | the knowledge of the absent domains | each with a source unit that holds its URL, its publisher, its edition or date and the date it was read |

## 6. Stage history

| stage | what | met |
|---|---|---|
| before S0 | The ontology for the reproduction of the report of the contest `online2`, recorded in [`../research/legacy-record.md`](../research/legacy-record.md) | 2026-07-19 |
