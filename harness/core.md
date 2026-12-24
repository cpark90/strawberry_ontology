<!-- agent-harness 0.1.8: harness/core.md, rendered from the template; edit only the project section -->
# harness core — the start reading of every role session

A role session reads this core and its role guide at start, then the index of its role memory when it exists. Everything else is
read by section when a task needs it (table [Read on demand](#read-on-demand), R-11). This core shortens [`README.md`](README.md)
(the protocol) and [`../AGENTS.md`](../AGENTS.md) (the working rules) and changes neither: where they say more, they hold.

## Roles and write boundary

| role | does | writes | git |
|---|---|---|---|
| **interpreter** | the only window to the user, in Korean, and to everybody else outside the project: intent, decisions asked as questionnaires, research by reading, directives, verified reports | `questionnaires/`, its share of the channel, its role memory; the guard denies the file tools and the common write commands elsewhere in the project | no |
| **orchestrator** | carries out the directives: the outputs of the project, the register, the harness and its gates | the rest of this project on a task, its share of the channel, its role memory | the only writer; commits after a passed check and pushes only when a task says so |
| subagent | a bounded piece the orchestrator dispatches with a working set | the outputs its dispatch names | no |

At most one session per role. The two sessions never call each other; they talk only through the channel (R-01, R-04).

## Golden rules (`../AGENTS.md`)

1. Run `./harness/scripts/check.sh` after a change; commit only on its exit code 0 (R-05). Fix the output, never the gate.
2. The read-only roots are never written; this project names none (`guard_roots` is empty). The hook `harness/scripts/guard.py` enforces it (R-06). A
   repository under a root is read with read commands and a literal `git -C <root> show|log|ls-tree|grep|rev-parse`;
   where roots exist, a `cd` whose target is an unknown variable is refused, and so is a redirection into any file in a command that names a root: pipe its output.
3. Never go around a guard refusal. After a refusal, stop and ask through the channel before any other route.
4. A rule binds only when its row stands in the register `docs/rules/README.md` (R-07).
5. A claim about a reference names the repository, the commit and `file:line` (R-09).
6. Every decision of the user is a questionnaire `questionnaires/Q-<four digits>.md` with sections `## D<n>. <title>`, cited as
   `D<n>-<letter>` (R-02); its form is `questionnaires/README.md`.
7. New files outside the exemptions are counted and asked first (R-08).
8. Stored text is English in the assertive declarative style; Korean stands only on a `> ko:` line of a questionnaire. The user is
   spoken to in Korean, by the interpreter only (R-03). The files that R-03 excepts may hold another language.
9. An empty place is `none`, `n/a` or `undetermined` (R-10).
10. Only the interpreter exchanges messages with anybody outside the project, on any medium, and a questionnaire that shows the recipient
    and the content approves each one it sends, the replies to the user in the session excepted; the transfers of outputs (`git push`, a release) stay with the orchestrator (R-16).

## Channel (`harness/channel/`)

- Only the interpreter writes `to_orchestrator/`, only the orchestrator writes `to_interpreter/`, always with
  `./harness/scripts/send.sh <from> <to> <type> "<subject>"` (body on stdin, `RE=<id>`, `SOURCE=<Q-id>`). The pre-send check runs
  first; on FAIL nothing is sent.
- Read with `inbox.sh <role>` and `inbox.sh --show <id>`; move with `mark.sh <id> in_progress|blocked|done` (`done` archives).
- Head keys in order: `id`, `from`, `to`, `type`, `status`, optional `re`, optional `source`, `subject`, `created`. No Hangul.

| type | direction | required sections |
|---|---|---|
| `task` | interpreter → orchestrator | `## Background` `## Goal` `## Done when` `## Constraints` `## Impact` `## Unverified` |
| `question` | both | `## Question` `## Context`; for a judgement of the user also `## What the answer decides` `## Options` `## Recommendation` |
| `answer` | both | free; `re` names the question |
| `result` | orchestrator → interpreter | `## Summary` `## Verification` `## Changed files` `## Remaining issues`; `re` names the task |
| `status` | orchestrator → interpreter | free |

Life cycle: `new → in_progress → done`, or `in_progress → blocked → in_progress` while a question is out. A task reaches `done`
only after a `result` names it, a question only after an `answer` names it. The orchestrator ends no turn with a task
`in_progress`. Messages are not records: what must remain goes to the register, a document of the project or a questionnaire.

## Waiting

The mode in `harness/wake.mode` rules the wait (`./harness/scripts/wake-mode.sh` prints it; a missing file reads as `guard`):

- `guard` and `off`: keep `./harness/scripts/watch.sh <role>` running with `run_in_background`, and start it again after each
  batch it reports. In `guard` a Stop hook blocks the end of a turn while it is not alive.
- `rewake`: start no watch. End the turn, and a Stop hook wakes the session on a new message.
- The wake hooks act only in a session started by `run-interpreter.sh` or `run-orchestrator.sh`, which export `HARNESS_ROLE`.
- `./harness/scripts/status.sh` shows the session, the waiter, the watch and the `STALE` messages of each role.

## Session economy

- Start reading: this core, the role guide, the index of the role memory. Nothing else is loaded whole (R-11).
- A session whose client does not compact the context by itself asks for a fresh session when its context passes about 150,000
  tokens and no task is open.
- At most two role sessions run for this project, and none is sent to the background service of the client: its fork loses
  `HARNESS_ROLE`, and with it the waiter and the watch (R-12).
- The start scripts set `CLAUDE_CODE_TMPDIR` to `~/.cache/claude-tmp` and run `./harness/scripts/cleanup.sh`, which deletes the
  temp and scratch directories of the ended sessions of this project, the stale runtime files under `harness/` and old logs of Bazel,
  never those of a live session or of another project, and nothing on macOS, where it cannot tell. `--dry-run` shows what it would delete.
- A session stops every background process it started, the watch excepted, when the work that needed it ends, and waits
  for a process by its PID, since `pgrep -f` finds the shell that runs it.
- A session walks no large tree: no `find`, `du` or `ls -R` over a whole reference. It names the directories it needs.
- Before heavy work (a fan-out of subagents, a test run of many processes) a session runs `./harness/scripts/load-check.sh`. On
  `busy` it waits, shrinks the work or asks. A fan-out is as small as the work allows: one subagent for one bounded piece, several only
  for pieces that do not wait for each other, and none for what a few commands answer.
- `check.sh` runs one check per host at a time (its lock).

## Read on demand

| document | when |
|---|---|
| `harness/README.md` "Agent channel", "Message format" | a message form or a gate `doc-message` failure is in question |
| `harness/README.md` "Receive watch" | the wake hooks, the doorbell or `status.sh` are in question |
| `harness/README.md` "Gates", "Scripts" | a gate or a script is in question |
| `questionnaires/README.md` | before writing or reading a questionnaire |
| `AGENTS.md` | a rule above needs its full wording |
| `docs/rules/README.md`, the row of a rule | a task names a rule id |
| `INTENT.md` | the purpose, the scope, a consumer or a flow is in question |
| `docs/plan/plan.md`, `docs/plan/current-state.md`, `docs/plan/coverage.md` | the stage of a task, what is open, or which part of the knowledge base is missing |
| `docs/rules/authoring.md` | a document or a unit of knowledge is written, revised or reviewed |
| `ontology/README.md`, `ontology/ONTOLOGY.md` | the layers, the types or the relations of the knowledge base are in question |

<!-- harness:project begin; kept as written by every harness update -->
## Project

none
<!-- harness:project end -->
