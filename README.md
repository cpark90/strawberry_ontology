# strawberry-ontology — a sourced knowledge base of the strawberry

This repository collects and orders the knowledge about the strawberry along its whole value chain (seedlings, traits, cultivars,
cultivation, harvest, distribution and sales) with a source for every claim, and it holds a tool that keeps the data of a farm.
Its purpose, its consumers and their flows are stated once, in [`INTENT.md`](INTENT.md).

| place | holds |
|---|---|
| [`INTENT.md`](INTENT.md) | why this repository exists, whom it serves and what is required of it |
| [`AGENTS.md`](AGENTS.md) · [`CLAUDE.md`](CLAUDE.md) | the working rules of the agents |
| [`docs/rules/README.md`](docs/rules/README.md) · [`docs/rules/authoring.md`](docs/rules/authoring.md) | the register of rules, and how a document and a unit are written |
| [`docs/plan/`](docs/plan/plan.md) | the plan, the [coverage](docs/plan/coverage.md) by domain and the [current state](docs/plan/current-state.md) |
| [`docs/research/`](docs/research/legacy-record.md) | the survey of the theories of uncertainty and the record of the former work |
| [`ontology/`](ontology/README.md) | the knowledge base: units of knowledge, diagnoses, rules, registries, terms and sources |
| `reference/` | the source documents, their text and the ground records of their cited statements; Korean |
| `assets/pdf_images/` | the symptom images of the source documents |
| `tools/` | the checkers of the knowledge base |
| [`farmdata/`](farmdata/README.md) | the Rust tool that stores and shows the data of a farm |
| [`harness/`](harness/README.md) · [`questionnaires/`](questionnaires/README.md) | the harness of the two role sessions, and the decisions of the user |

## Start

```bash
./harness/scripts/run-interpreter.sh     # terminal A: the user talks here
./harness/scripts/run-orchestrator.sh    # terminal B: carries out the work
./harness/scripts/check.sh               # the gates; a commit needs `check passed`
```

The gates need Bazel (the version of `.bazelversion`), `python3` and `cargo`. The harness module is fetched over SSH from its
repository by the commit that `MODULE.bazel` names.

## The knowledge base in three commands

```bash
python3 tools/kb.py stats       # what the knowledge base holds
python3 tools/kb.py validate    # its form, its relations and its citations
python3 tools/kb.py ground      # every cited statement of a stored source text is found in that text
```

## The data of a farm

```bash
cd farmdata && cargo build --release
./target/release/farmdata init
./target/release/farmdata ingest ../reference/online2/data
./target/release/farmdata serve          # the dashboard at http://127.0.0.1:8787
```
