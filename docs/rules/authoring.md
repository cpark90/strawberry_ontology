# Document authoring rules

This document states how a document of this project is written. It selects, from the knowledge base `docs-base` at commit
`cdba6d9` and its skill `document-authoring`, the guidelines that hold for a project whose agent tool is Claude Code and whose
entry documents load at session start, and it adds the forms of the units of the knowledge base. A rule binds through its row in
the register [`README.md`](README.md): R-03, R-10, R-14 and R-15 of the harness, and R-51 to R-57 of this project. The skill
is no part of this repository (question D11 of `questionnaires/Q-0003.md`); an agent that has it and writes a document of one of its
eleven kinds reads the short page of that kind there.

## Kinds of document in this project

| document | place | kind of `docs-base` | profile (R-15) | written by |
|---|---|---|---|---|
| entry documents | `CLAUDE.md`, `AGENTS.md` | entry-document | prose: 300 lines, 6000 tokens | the render of the harness; the project section by the orchestrator |
| intent, readme, plan, coverage, current state, these rules | `INTENT.md`, `README.md`, `docs/plan/`, `docs/rules/authoring.md` | explanation or reference | prose: 300 lines, 6000 tokens | the orchestrator |
| rule register | `docs/rules/README.md` | reference | register: 300 lines, 6000 tokens, 1000 tokens per row | the orchestrator, on an approval of the user |
| research record | `docs/research/` | explanation | research: no limit | the orchestrator or a dispatched author |
| unit of knowledge, diagnosis, source unit | `ontology/knowledge/`, `ontology/diagnoses/`, `ontology/sources/` | reference | research: no limit; the target of a unit body is 150 lines | a dispatched author; confirmed by a reviewer |
| rule and registry of the knowledge base | `ontology/rules/`, `ontology/entities/` | reference | research: no limit | the orchestrator |
| term | `ontology/terminology/` | glossary-entry | research: no limit | a dispatched author |
| index of a directory | `README.md` under `ontology/` | reference | research: no limit | the author of the directory; its tables by `tools/kb.py index` |
| manual of a tool | `farmdata/README.md` | how-to-guide with reference sections | prose: 300 lines, 6000 tokens | the orchestrator |
| skill | `.claude/skills/*/SKILL.md` | skill | under 500 lines, body under 5000 tokens | copied from its origin; not edited here |
| questionnaire, channel message, role memory | `questionnaires/`, `harness/channel/`, `.claude/agent-memory/` | none | the profiles of the harness | the roles, by the protocol of the harness |

## Rules for every document

| rule | statement | check | origin |
|---|---|---|---|
| language | Stored text is English. Hangul stands only in `reference/`, in `ontology/ko/` and on a `> ko:` line of a questionnaire | gate `doc-language` | R-03, D2-c |
| register | Sentences are declarative: no exclamation mark, no question outside a section of questions, no polite word (`please`, `kindly`, `sorry`, `thank you`), no hedge (`maybe`, `perhaps`, `probably`, `might`, `I think`, `it seems`), no contraction, no future `will`, no first person | reviewer | R-03; the word lists of `docs-base`, `schema/options.proto:27-91` |
| one title | A document has exactly one heading of level 1, on its first line after the head | gate `kb-graph` under `ontology/`; reviewer elsewhere | guideline `top-level-heading-present` |
| heading levels | A heading rises by at most one level | gate `kb-graph` under `ontology/`; reviewer elsewhere | guideline `heading-level-steps-by-one` |
| one topic | A file holds one topic: one fact cluster, one diagnosis, one term, one rule, one source | reviewer | guideline `one-topic-per-file` |
| file name | A file name is lower case with hyphens; a nutrient unit keeps its element symbol, and a directory index is `README.md` | reviewer | guideline `file-name-lowercase-hyphenated` |
| one term per concept | A concept has one English term, the title of its term document or of its unit; the Korean name stands in `ontology/ko/labels.tsv` | reviewer | guideline `one-term-per-concept` |
| tables | Three or more fields per item go into a table. A table has no merged cell and no empty cell: `none` means looked for and absent, `n/a` does not apply, `undetermined` not yet known | gate `kb-graph` under `ontology/`; reviewer elsewhere | guidelines `table-for-three-or-more-fields`, `table-without-merged-cells`, `no-empty-table-cell`; R-10 |
| dates | A date with a day is `YYYY-MM-DD` | reviewer | R-51 of `docs-base` |
| links | A relative link resolves to a file or a directory | gate `doc-links` | R-14 |
| no stored run-time number | A document stores no count that a command prints; it names the command | reviewer | R-11 |
| size | A prose document stays within its profile; a long topic is split by topic, never by length alone | gate `doc-profile` | R-15 |

An entry document adds three points. `CLAUDE.md` imports `AGENTS.md` with `@AGENTS.md`, since Claude Code reads only `CLAUDE.md`
where one exists; an import counts towards the size of the importing file, and the recursion ends after four hops. The text that
changes seldom stands first, so the start of the context stays stable. The target of Claude Code is 200 lines per file.

## The unit of knowledge

One unit is one file `ontology/knowledge/<domain>/<name>.md`. Its head and its sections follow
[`../../ontology/ONTOLOGY.md`](../../ontology/ONTOLOGY.md), which is the original of every field, value and relation.

1. **Head.** `id`, `type`, `title`, `status`, `domain`, `sources`, `confidence`, `applies_to` with its six facets, and `relations`
   where the unit has any. An id is never changed and never used again; a renamed topic is a new unit that names the old one under
   `supersedes`.
2. **Body.** The title, `## Summary`, the sections of the topic, `## Source images` where the source has images, and `## Limits`.
   The summary reads alone: two to four sentences that state what the unit holds. `## Limits` states where the unit does not
   hold, what is damaged or unverified in its source, and each conflict; it holds `none` when nothing is known.
3. **One claim, one citation.** Each statement ends with the ground id of the source statement it renders, `[PDF1.p086.q12]` or
   `[W101.q03]`, or with a page reference `(PDF1 p110)` where the source has no ground record. A statement without a source is not
   stored. A URL stands only in a source unit.
4. **Rendering, not quoting.** The English sentence renders the source statement and stands without quotation marks. The wording
   of the source, in its own language, stands in the ground record `reference/ground/<source id>.tsv`.
5. **Scope of application.** Each facet of `applies_to` states what the source states: a value of the vocabulary, `all`, or
   `undetermined`. A facet is never filled by a guess.
6. **Degrees.** A threshold, a strength, a frequency or a prior is stored with its origin: `source`, `elicited`, `calibrated` or
   `assumed` ([`../../ontology/ONTOLOGY.md`](../../ontology/ONTOLOGY.md), section on uncertainty). A number that no source states
   is never presented as grounded.
7. **Conflicts.** Two sources that disagree stand side by side, each with its citation, and the units name each other under
   `conflicts_with` where they are two units. No unit averages or picks silently.
8. **Regulated and dated facts.** A registered product, a residue limit, a certification rule, a grading standard or a price states
   the country, the authority and the date it was read. A list of trade names is not copied; the unit says what the source lists
   and where the register of the authority is.
9. **States.** A unit starts as `draft`. A reviewer that did not write it compares it with its sources and runs
   `python3 tools/kb.py confirm <path>`, which writes `status: confirmed` and the fingerprint `reviewed`. An edit of a confirmed
   unit returns it to `draft`.

## The other documents of the knowledge base

| document | head | body |
|---|---|---|
| diagnosis `ontology/diagnoses/<name>.md` | as a unit of knowledge, with `aliases` for a retired id and the relation `grounded_in` to its units of knowledge | Summary; Conditions, one item per condition with its feature or observation id, its values and its citation; Mechanism; Graded formulation; Differential; Measures by practice; Limits |
| source unit `ontology/sources/<id>.md` | `id`, `type: source`, `title`, `status`, `tier`, `read`, and `url` or `file`, `publisher`, `language`, `published`, `cycle_days` | Summary; Reading, how the source was read and what is damaged; Limits |
| term `ontology/terminology/<term>.md` | `type: term`, `title`, `category`, `summary`, `order` | Definition in one to three sentences; Use; Sources |
| rule `ontology/rules/<name>.md` | `type: rule`, `title`, `status`, `relations` | the rule ids, the conditions and the thresholds with their origin; Limits |
| index `README.md` | `type: index`, `title` | what the directory holds and how a new document is added; the tables between the `generated` markers are written by `python3 tools/kb.py index` and never by hand |

## The ground record

A ground record is one row of `reference/ground/<source id>.tsv` with three columns: the ground id, the locator (the page of a
PDF, or the section or the anchor of a page of the web) and the wording of the source in its own language. A row of a source of
the web holds at most 300 characters of the source. An author adds a row for each statement a unit renders, and gate `kb-ground`
fails on a row that no unit cites and on a row of a stored text that the text does not hold near its page.

## Adding knowledge

1. Find the topic in [`../plan/coverage.md`](../plan/coverage.md) and the directory of its domain.
2. Write or reuse the source unit; read the source itself, not a summary of it.
3. Add the ground records of the statements to be rendered.
4. Write the unit from the form above; fill each facet from the source.
5. Run `python3 tools/kb.py validate <path>` and `python3 tools/kb.py index`, then `./harness/scripts/check.sh`.
6. A reviewer that did not write the unit confirms it.
7. Add the Korean label of a new id to `ontology/ko/labels.tsv` with the source of the Korean name.

## Checks

| check | command | judges |
|---|---|---|
| the knowledge base | `python3 tools/kb.py validate` | heads, ids, relations, facets, sources, ground ids, links, headings, table cells, Hangul |
| the ground records | `python3 tools/kb.py ground` | each row found in its stored text and cited by a unit |
| the indexes | `python3 tools/kb.py index --check` | the generated tables equal the heads |
| a document of one of the eleven kinds | `bazel run //tools:lint -- --root <project> --has claude-code --has session-start-load <kind>:<path>` in a clone of `docs-base` | the codes of the linter of `docs-base`; a pass covers only what its codes judge |
| everything | `./harness/scripts/check.sh` | the gates of the harness and of this project |
