# intent — the requirement entry document of this repository

This document is the entry point for finding why this repository exists, whom it serves and what is required of it. It is the one
place that states the purpose; the other entry documents link here. The plan [`docs/plan/plan.md`](docs/plan/plan.md) holds the
deliverables, the loops and the stages, and [`docs/plan/coverage.md`](docs/plan/coverage.md) holds what the knowledge base covers
and what it lacks.

## Ultimate purpose

Collect and order the knowledge about the strawberry along its whole value chain, with a source for every claim, so that a grower,
an advisor or an agent can act on it: seedlings, traits, cultivars, cultivation, harvest, distribution and sales (D6-a). The
knowledge covers the ways of growing that the customers use: open field, soil greenhouse, elevated hydroponics and nursery, under
conventional, GAP, pesticide-free and organic practice (D5-a). A probabilistic scheme is the basis of the knowledge: a condition is
graded, a relation has a strength, a source has a reliability, and no degree stands without its origin (D8-a).

The repository began as an ontology that reproduced the diagnosis reports of the contest `online2` from three Korean source
documents. The reproduction of that report left the goals (D1-b). The rules from sensor features to diagnoses and the raw data of
the contest stay, as one means of the flow of data interpretation.

## Consumers

| consumer | concern |
|---|---|
| a grower | What to do now for the crop at hand: the stage, the way of growing, the practice, and the problem in front of the plant |
| an advisor or an extension worker | A diagnosis with its alternatives and its grounds, and a prescription that the practice of the farm permits |
| a nursery, a breeder or a buyer of plants | The traits of a cultivar, the quality of a transplant and how it is produced |
| a packer, a shipper or a seller | The standards of maturity, grading, packing and storage, the channels and the seasons of the market |
| an agent that answers questions or writes advice | Units small enough to read whole, each with its scope of application, its sources and its degree of confidence |
| a tool that interprets farm data | The registry of features, the graded conditions and the rules that turn measurements into candidate diagnoses |
| the user | A knowledge base whose rules, scope and gaps are visible, built by sessions that ask before they decide |

## Flows of a consumer

The seven flows order the work. The plan holds, per flow, the deliverable that serves it, whether its loop ran once and what it
lacks.

| flow | who | what the consumer does |
|---|---|---|
| F1 diagnose | a grower, an advisor, an agent | starts from a symptom or an anomaly of a sensor, receives ranked candidate causes with their grounds, tells them apart and reaches a measure |
| F2 manage | a grower | looks up what the stage, the way of growing and the season ask for: the targets of the environment, the work of the stage, the calendar of the cropping type |
| F3 prescribe | an advisor, a grower | chooses a measure against a disease, a pest or a disorder that the practice of the farm permits, with the date on which a regulated fact was read |
| F4 interpret data | a tool, an advisor | turns accumulated measurements of sensors, actuators and growth into features, graded conditions and candidate diagnoses |
| F5 choose and trade | a nursery, a buyer, a packer, a seller | compares cultivars and transplants, and follows the standards of harvest, grading, storage, channels and price seasons |
| F6 trace and keep true | a reader, this repository | follows a statement to its source and its review, and reads the sources again by a stated cycle |
| F7 feed back | a consumer | returns a finding from use, and the finding reaches a unit, a rule or the plan |

## Requirements specification of the knowledge base

- **Purpose.** The ultimate purpose above.
- **Scope.** The strawberry as a crop and as a product: botany and traits, cultivars, propagation and transplants, cropping
  types and ways of growing, environment, root zone and nutrition, disorders, diseases and pests with their management, practice
  and certification, harvest, postharvest handling, distribution, market and farm economics, the method of diagnosis, and the
  data of a farm.
- **Out of scope.** Other crops, except where a source compares them; the reproduction of the contest report (D1-b); advice for one
  named farm; a recommendation of a regulated product without the date and the place of its registration.
- **Implementation language.** Markdown units with a YAML head under `ontology/`, in English (D2-c); the Korean label of each
  concept stands in `ontology/ko/`, and the wording of each Korean source stands in a ground record under `reference/ground/`.
- **Intended end-users.** The consumers above.
- **Intended uses.** The flows above.
- **Requirements.**
  - Every claim names its source, and a quoted or paraphrased statement of a source points to its ground record.
  - Every unit states where it applies: the way of growing, the practice, the cultivar, the stage and the cropping type, or that it
    applies to all.
  - Every degree (a threshold, a strength, a prior) carries its origin: stated in the source, elicited by a stated table,
    calibrated from named data, or assumed and named as such.
  - A fact that a regulation or a market changes (a registered product, a standard, a price) carries the date it was read and is due
    for a new reading after its cycle.
  - Conflicting sources stand side by side with their sources; no unit merges them silently.
  - A unit is confirmed by a reviewer that did not write it before its state is `confirmed`.
  - The gates of `harness/scripts/check.sh` judge the form, the links, the relations and the ground records.

## Branches of requirements

| branch | requirement | place |
|---|---|---|
| harness | Two role sessions work through file channels, the user decides through questionnaires, and gates judge every change | [`harness/README.md`](harness/README.md) |
| rules | Rules are finite in the register, each with a judge; the authoring rules state how a document and a unit are written | [`docs/rules/README.md`](docs/rules/README.md) · [`docs/rules/authoring.md`](docs/rules/authoring.md) |
| knowledge base | Units of knowledge, diagnoses, rules, entities, terms and sources, as a graph of typed relations | [`ontology/README.md`](ontology/README.md) · [`ontology/ONTOLOGY.md`](ontology/ONTOLOGY.md) |
| sources | The source documents, their text, and the ground records of their cited statements | `reference/` |
| research | The survey of the theories of uncertainty, the record of the former work, and the surveys of new sources | `docs/research/` |
| tools | The checkers of the knowledge base and the tool that stores and shows farm data | `tools/` · [`farmdata/README.md`](farmdata/README.md) |
| plan | The deliverables, the loops, the coverage and the present state | `docs/plan/` |

## Stakeholders

| stakeholder | concern |
|---|---|
| user | A knowledge base that is robust, complete and helpful along the flows, and from which what serves no flow has left |
| growers and advisors | Advice that names its ground, its scope and its confidence, and that does not present a guess as a fact |
| the agents of this project | Start documents short enough to read whole, one form for every unit, and rules that a gate or a named judge decides |
