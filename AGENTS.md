<!-- agent-harness 0.1.8: AGENTS.md, rendered from the template; edit only the project section -->
# AGENTS.md — the working rules of this project

This document sets the rules by which agents work in this project. The id, the judge and the source of each rule are in the
register [`docs/rules/README.md`](docs/rules/README.md); this document spells out the rules that bind the behavior of agents. The
protocol of the role sessions is [`harness/README.md`](harness/README.md), and its short form for a session start is
[`harness/core.md`](harness/core.md).

## Golden rules

1. **After a change, run `./harness/scripts/check.sh`; commit only on its PASS** (R-05). On a failure fix the output, not the gate.
   Weakening a check or passing over a hook needs the approval of the user.
2. **The read-only roots are never written; this project names none (`guard_roots` is empty).** A root is read with read commands and
   `git -C <root> <read subcommand>`; the hook `harness/scripts/guard.py` denies the rest (R-06), and step `reference` of `check.sh` fails on
   a changed working tree of a root inside the project and on an entry beside its repositories other than a file
   `.DS_Store`. A change this project wants in one of them is kept as a file of this project, and the user delivers it.
3. **Rules live only in the register and are finite** (R-07). A new rule binds only after its row stands in the register with its
   id, what it rejects, its judge and its source. No document cites a rule id that the register does not hold. The numbers 1 to 50 belong
   to the harness, and a rule of the project is numbered 51 to 99.
4. **A claim about a reference names its source** (R-09): the repository, the commit and `file:line`. A premise is measured against
   the real thing, not against a summary.
5. **Completion is judged by a state check** (R-01): a task is done when its `result` exists and `check.sh` passed, never by time.
6. **Every decision of the user is a questionnaire** under `questionnaires/`, whose questions are `## D<n>. <title>` and whose
   answers are cited as `D<n>-<letter>` (R-02).
7. **Only the interpreter talks with the user and with anybody else outside the project** (R-01, R-04, R-16). The orchestrator asks
   through a `question` on the channel. A questionnaire that shows the recipient and the content approves each message to the outside,
   the replies to the user in the session excepted.
8. **Count new files and ask before creating them** (R-08). Channel messages, questionnaires, role memory, scratch and the files a
   task names in its `## Impact` are exempt.
9. **An empty place is written `none` (looked for and absent), `n/a` (does not apply) or `undetermined` (not yet known)** (R-10).
10. **Do not load the whole repository or a reference into a context** (R-11). A dispatch receives a working set.

## Roles

The write boundary of each role is R-04; the table restates it. The guard enforces the one of the interpreter.

| role | responsibility | writes | runs as | git |
|---|---|---|---|---|
| **interpreter** | The only window to the user and to everybody else outside the project (R-16): intent, decisions asked as questionnaires, research by reading, directives, verified reports in Korean | `questionnaires/`, its share of the channel, its role memory | session `run-interpreter.sh` | no |
| **orchestrator** | Plans and carries out the directives: the outputs of the project, the register, the gates | everything of this project outside `questionnaires/`, on a task; its share of the channel; its role memory | session `run-orchestrator.sh` | the only writer |
| subagent | A bounded piece that the orchestrator dispatches: a survey of a reference, a draft, a measurement, a review of an output it did not write | the outputs its dispatch names | dispatch | no |

- At most one session runs per role (R-12). The two sessions never call each other; they talk only through the channel.
- A dispatch uses the stronger model for design judgement, new structure and exhaustive measurement, and the faster model for
  mechanical work under a fixed form.
- An output is reviewed by a subagent that did not write it before the `result` of its task names it reviewed.
- The orchestrator commits after `check.sh` passed and pushes only when a task says so.
- At most 4 subagents run at once, and `./harness/scripts/load-check.sh` runs before a fan-out.

## Work

- The user asks in the interpreter session → the interpreter researches by reading and asks about what needs a decision with a
  questionnaire → the user writes the answers → the interpreter sends a `task` or an `answer` → the orchestrator carries it out,
  confirms `check passed` and sends a `result` → the interpreter verifies the result, reports to the user and closes the
  questionnaire.
- **A gate failure.** The `FAIL` line names the place and the reason, which is the direction of the fix. When the gate itself is
  judged wrong, the orchestrator sends a `question`; it does not change the gate on its own (R-05).
- **Rule or knowledge.** A rule goes to the register; what was measured and what stands now go to the documents that the project
  section names.
- **Messages flow; the register and the documents remain.** The ground of a decision is its ref (`D<n>-<letter>`), never a
  channel path.

## Communication

- The interpreter asks the user only about authority and direction, costly choices, new files and the weakening of checks. The
  orchestrator makes the implementation choices and states them in its `result`.
- A questionnaire question holds what is undecided, the context, what each option decides, and two to four options with a
  recommendation (R-02).

## Language

- Stored text is English in the assertive declarative style (R-03): documents, questionnaires, channel messages, role memory and
  commit messages (R-13). The only Korean stored is a `> ko:` gloss line of a questionnaire. The files that R-03 excepts may hold another language.
- The interpreter speaks Korean to the user; the terminal output of the orchestrator is English. Every terminal output is the
  outcome in a few lines and the path of the file that holds the detail.
- Identifiers are lower-case kebab case. Invented terms and private abbreviations are not used.
- A document stores no number that a tool reads at run time (R-11). A number measured by hand states the command or the method
  that produces it.
- A relative link of a document resolves (R-14).

## Self-check

```bash
./harness/scripts/check.sh    # tests (bazel test //...) · doc-message · doc-questionnaire · doc-register · doc-links · doc-language · doc-profile · render · peer-mail (when installed) · reference
```

<!-- harness:project begin; kept as written by every harness update -->
## Project

- **The outputs** of the orchestrator are the register, the plan under `docs/plan/`, the research records under `docs/research/`,
  the rules and registries of the knowledge base (`ontology/rules/`, `ontology/entities/`, `ontology/ONTOLOGY.md`), the tools
  under `tools/` and the tool `farmdata/`. The units of knowledge, the diagnoses, the terms, the source units and the ground
  records are written by subagents on a dispatch that names them.
- **The subagents** work as author or reviewer. An author writes a unit by [`docs/rules/authoring.md`](docs/rules/authoring.md)
  and reads the source itself. A reviewer that did not write a unit compares it with its sources and confirms it with
  `python3 tools/kb.py confirm <path>` (R-54).
- **Knowledge names its source** (R-51). A statement ends with its ground id or its page reference; a statement without a source
  is not stored, and a number that no source states is never presented as grounded (R-53).
- **Where a fact goes.** Knowledge about the strawberry goes to a unit under `ontology/` with its source. What was measured
  about a source, a theory or the former work goes to `docs/research/`. A fact about the state of this repository goes to the
  plan, the coverage or the current state. A rule goes to the register.
- **The sources are read only.** The files under `reference/` are changed only by a task that adds a source, its text or ground
  records. The data under `reference/online2/data/` is synthetic and is never evidence about a real farm.
- **Conflicts and dated facts** (R-55). Sources that disagree stand side by side. A registered product, a standard, a
  certification rule or a price states its country, its authority and the date it was read; a list of trade names is not copied.
- **Language** (R-56). The knowledge base is English; the Korean wording of a source stands in its ground record and the Korean
  name of a concept in `ontology/ko/labels.tsv`. A report to the user in Korean keeps the ids and the English terms.
- **The gates of this project** are the steps of `harness/scripts/project-steps.sh`: `kb-graph`, `kb-ground`, `kb-index`,
  `graded`, `classifier`, `assets` and `farmdata`.
<!-- harness:project end -->
