<!-- agent-harness 0.1.8: CLAUDE.md, rendered from the template; edit only the project section -->
# CLAUDE.md — how to work in this project

@AGENTS.md

The working rules are in [`AGENTS.md`](AGENTS.md), the register of rules is [`docs/rules/README.md`](docs/rules/README.md), and the
protocol of the two role sessions is [`harness/README.md`](harness/README.md).

1. Work in a role. The sessions start with `./harness/scripts/run-interpreter.sh` (the user talks here) and
   `./harness/scripts/run-orchestrator.sh` (carries out the work). A role session reads [`harness/core.md`](harness/core.md) and its
   guide under `harness/agents/` first.
2. A session that no start script started is no role session. It follows the write boundary of the role whose work it does (R-04),
   and it writes no channel message by hand.
3. After a change run `./harness/scripts/check.sh`; a commit needs its PASS (R-05). On a failure fix the output, not the gate.
4. The read-only roots are never written; this project names none (`guard_roots` is empty). The hook `harness/scripts/guard.py` enforces it (R-06).
5. Every decision of the user is a questionnaire under `questionnaires/` (R-02, form in
   [`questionnaires/README.md`](questionnaires/README.md)).
6. Stored text is English; the user is spoken to in Korean (R-03). The files that R-03 excepts may hold another language.
7. Do not load the whole project or a reference into the context (R-11). If `git log` is empty at the start of a session, recommend a
   commit to the user first.
8. A file that `harness/.harness-manifest` lists belongs to the harness: in a document edit only the project section, and change any
   other through `harness/project-harness.toml`; then render again ([`harness/README.md`](harness/README.md), section Scripts).

<!-- harness:project begin; kept as written by every harness update -->
## Project

This repository builds a sourced knowledge base of the strawberry along its whole value chain: seedlings, traits, cultivars,
cultivation, harvest, distribution and sales. What it builds and for whom is in [`INTENT.md`](INTENT.md).

- The plan is [`docs/plan/plan.md`](docs/plan/plan.md), the coverage by domain [`docs/plan/coverage.md`](docs/plan/coverage.md) and
  the present state [`docs/plan/current-state.md`](docs/plan/current-state.md).
- The knowledge base is `ontology/`; its types, relations, facets and its scheme of uncertainty are
  [`ontology/ONTOLOGY.md`](ontology/ONTOLOGY.md). A document or a unit is written by
  [`docs/rules/authoring.md`](docs/rules/authoring.md).
- The rules of this project are the rows from R-51 of the register, and its gates are the steps of
  `harness/scripts/project-steps.sh`. `python3 tools/kb.py validate <path>` judges one unit before the whole check runs.
- The sources stand under `reference/`, in Korean: the PDF files, their text and the ground records. The knowledge base itself
  holds no Hangul outside `ontology/ko/`.
- The tool `farmdata/` stores and shows the data of a farm; its manual is [`farmdata/README.md`](farmdata/README.md).
<!-- harness:project end -->
