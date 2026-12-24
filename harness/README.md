<!-- agent-harness 0.1.8: harness/README.md, rendered from the template; edit only the project section -->
# harness — the two-session protocol of interpreter and orchestrator

This directory is the operating frame of the agents that work in this project, and this document is the original of its
communication protocol. The harness is rendered from the package `agent-harness`: this project sets its values in
[`project-harness.toml`](project-harness.toml) and writes its own text in the project section of each document. The working rules are
[`../AGENTS.md`](../AGENTS.md), and the register of rules is [`../docs/rules/README.md`](../docs/rules/README.md).

The files of the channel are operating records, not outputs. The conclusions that communication produces are promoted to the
register, the documents of the project and the questionnaires (section [Accumulation](#accumulation)).

## Roles

| agent | what it does | contact with the user and the outside |
|---|---|---|
| **interpreter** ([`agents/interpreter.md`](agents/interpreter.md)) | Draws out the intent and the decisions of the user, researches by reading, writes the questionnaires, sends directives to the orchestrator and returns its questions and results | yes — the only window to the user and to everybody else outside the project (R-16) |
| **orchestrator** ([`agents/orchestrator.md`](agents/orchestrator.md)) | Plans and carries out the directives, writes the outputs of the project and the register, dispatches subagents, runs the gates and commits | no — through the channel only; it transfers outputs (`git push`, a release and its notes) and sends no message to the outside (R-16) |
| subagent | Dispatched by the orchestrator with a working set. It keeps no session and has no inbox; its result returns to the orchestrator | no |

The two sessions do not call each other and communicate only through the channel files (R-01).

## Runtime

```
terminal A:  ./harness/scripts/run-interpreter.sh    # the user talks here
terminal B:  ./harness/scripts/run-orchestrator.sh   # carries out the work
```

Each session reads [`core.md`](core.md) and its guide under `agents/` at start. `INTERPRETER_MODEL` and `ORCHESTRATOR_MODEL` set
the model of a session.

## Structure

```
harness/
├── README.md              this document (original of the protocol)
├── project-harness.toml   the parameters of the render, written by the project
├── .harness-manifest      the files the render owns, with their checksums
├── core.md                the start reading of every role session
├── agents/                role guides: interpreter.md, orchestrator.md
├── channel/               agent channel (runtime output, outside git)
│   ├── to_orchestrator/     interpreter → orchestrator
│   ├── to_interpreter/      orchestrator → interpreter
│   └── archive/             messages whose processing is finished
├── hooks/commit-msg       gate doc-commit on each commit message
├── wake.mode              the switch of the wait: rewake | guard | off
└── scripts/               session start, channel operations, wake hooks, load check, cleanup, guard, gates
```

The user channel is [`../questionnaires/`](../questionnaires/README.md), tracked by git. The hooks stand in
`../.claude/settings.json`. The runtime files `harness/.watch-*`, `harness/.wake-*` and `harness/.check.log` are outside git.

## Agent channel

- **Single writer.** Only the interpreter writes to `to_orchestrator/`, and only the orchestrator writes to `to_interpreter/`,
  always with `scripts/send.sh`. The receiver reads, makes the status transitions and archives (R-01).
- **Message ids** are four digits, unique across the channel and increasing; `channel/.seq` counts them.
- **Messages are runtime output**, so git does not track them. What remains is the questionnaires, the promoted conclusions and
  the git history.

### Message format

```markdown
---
id: 0007
from: interpreter      # interpreter | orchestrator
to: orchestrator       # orchestrator | interpreter
type: task             # task | question | answer | result | status
status: new            # new | in_progress | done | blocked
re: 0006               # (optional) the message this one answers; required for answer and result
source: Q-0003         # (optional) the questionnaire that is the ground
subject: one-line summary
created: 2026-12-20T14:03:00+09:00
---

The body is markdown, in English. It points to grounds by identifiers: a rule id, a decision ref, `file:line`.
```

| type | direction | required sections |
|---|---|---|
| `task` | interpreter → orchestrator | `## Background` `## Goal` `## Done when` `## Constraints` `## Impact` `## Unverified` |
| `question` | both ways | `## Question` `## Context`; for a judgement of the user also `## What the answer decides` `## Options` `## Recommendation` |
| `answer` | both ways | free; `re` names the question |
| `result` | orchestrator → interpreter | `## Summary` `## Verification` (the outcome of `check.sh`) `## Changed files` `## Remaining issues`; `re` names the task |
| `status` | orchestrator → interpreter | free |

A `task` is self-contained: the work can be done from it alone. Its `## Impact` lists the files it touches, the new files counted
(R-08) and what it leaves alone; for a deletion also the lines that cite what goes, searched by path and by title. Its `## Unverified` lists what the interpreter could not confirm, or `none`.

### Status life cycle

```
new → in_progress → done        (moves to archive/)
               └→ blocked       (a question is out) → in_progress
```

A `task` reaches `done` only when a `result` names it, and a `question` only when an `answer` names it. A `## Done when` is a state
the orchestrator reaches in the pass that takes the task. The orchestrator ends no turn with a task `in_progress`: it sends the
`result` and marks the task `done`, or marks it `blocked` with a `question` for a word of the interpreter or a `status` that names the
event it waits for.

## User channel

A request for a decision goes through a questionnaire file (R-02). The interpreter writes `questionnaires/Q-<four digits>.md`, and
the user writes the answer on the `Answer:` line of each question. The form and the life cycle are in
[`../questionnaires/README.md`](../questionnaires/README.md).

## Accumulation

| what accumulates | place | writer |
|---|---|---|
| rules: decisions on vocabulary, formats, gates, roles and procedures | the register [`../docs/rules/README.md`](../docs/rules/README.md) | orchestrator |
| the outputs of the project, its plan, its state and its measurements | the documents that the project sections name | orchestrator |
| decisions of the user | `../questionnaires/` | interpreter |
| what a role learned and uses again | `../.claude/agent-memory/<role>/`, one fact per file and one index line in `MEMORY.md` | that role |

A lesson about the harness itself, a defect or a gap of its common part, belongs to the repository `agent-harness`: the interpreter tells
it to the user with the commit and the `file:line` where it was met. Where a medium reaches `agent-harness`, the interpreter carries it there
by a message that the user approved (R-16); else the user carries it.

## Scripts

| script | use |
|---|---|
| `run-interpreter.sh` · `run-orchestrator.sh` | Start a role session. They export `HARNESS_ROLE` and `CLAUDE_CODE_TMPDIR` (default `$HOME/.cache/claude-tmp`), run `cleanup.sh`, and inside a git repository whose root is this project set `core.hooksPath` to `harness/hooks` |
| `send.sh <from> <to> <type> <subject>` | Creates a message with the next id; the body is stdin. `RE=<id>` makes a reply and `SOURCE=<Q-id>` names the source questionnaire. The pre-send check is the Bazel binary `doc_check message --message`; on FAIL nothing is sent and no number is claimed |
| `inbox.sh <role>` · `inbox.sh --show <id>` | Lists the unprocessed messages of a role, or prints one message |
| `mark.sh <id> <status>` | Makes a status transition; `done` moves the message to `archive/` |
| `watch.sh <role>` | Waits until a `new` message appears in the inbox of the role, lists it and exits |
| `wake-mode.sh [mode]` | Prints the switch `wake.mode`, or sets it and rings both roles |
| `wait-inbox.sh` · `stop-check.sh` · `session-start.sh` | The hooks of `.claude/settings.json`: the waiter of `rewake`, the blocking check of `guard`, and the role, the inbox and the wait rule at session start, resume and compaction |
| `status.sh` | One line per role: the session, the waiter, the watch and the oldest `new` message, marked `STALE` past ten minutes |
| `load-check.sh` | One line `ok: …` (exit 0) or `busy: <reasons>; …` (exit 1) from the load, the available memory and the memory pressure |
| `platform_tools.py` | What the scripts ask of the operating system (locks, rings, processes, times), the same on Linux with glibc, WSL2 and macOS. The scripts themselves need bash 3.2 and `python3` 3.8. The supported platforms stand in `package/README.md` of `agent-harness`, section Platforms |
| `cleanup.sh [--dry-run] [--list]` | Deletes the stale runtime files of the harness, the temp and scratch directories of the ended sessions of this project, and the logs of its ended Bazel servers after 7 days, and nothing else. Where it cannot read the processes, as on macOS, it deletes nothing |
| `guard.py` | The PreToolUse hook that keeps the read-only roots unchanged (R-06) and holds the interpreter inside its write boundary (R-04) |
| `doc_check.py` | The document gates, built as `@agent_harness//harness:doc_check` |
| `project_values.py` · `project_values.sh` | The values of this project that the checkers, the guard and the bash scripts read; rendered from the parameters; like the two start scripts; every other script is the same text in each project |
| `project-steps.sh` | Optional and written by the project: check steps of its own. Its head names each step in the form of the head of `check.sh`, and its function `project_steps` calls `run_step` |
| `check.sh` | The one-command check of the project |
| `bazel run @agent_harness//package:render -- --root "$PWD"` | Renders the harness from `project-harness.toml`: after a change of the parameters, and after `MODULE.bazel` took another version. The manual is `package/README.md` of the module |

The tests move the channel, the questionnaire directory and the switch with `HARNESS_CHANNEL_DIR`, `HARNESS_QUESTIONNAIRE_DIR` and
`HARNESS_WAKE_MODE_FILE`.

### Receive watch

The wait of a role session on its inbox follows the switch `wake.mode`.

| mode | the session | the hooks |
|---|---|---|
| `guard` | keeps `watch.sh <role>` alive as one background run and starts it again after each batch it reports | `stop-check.sh` blocks the end of a turn while no watch of the role lives |
| `rewake` | starts no watch and ends its turn | `wait-inbox.sh` waits after each turn and wakes the idle session with exit 2 on a `new` message it has not announced |
| `off` | keeps `watch.sh <role>` alive, as in `guard` | no hook acts |

- **The switch starts on `guard`, and a missing file reads as `guard`.** A change is a decision of the user.
- **The role environment.** The start scripts export `HARNESS_ROLE`, and every wake hook does nothing in a session that no start
  script started. A session sent to the background service of the client loses that environment and with it the wake (R-12).
- **The doorbell.** Each waiting script blocks on its own named pipe, `harness/.watch-<role>.fifo` or `harness/.wake-<role>.fifo`,
  opened before its first scan, so a ring between the scan and the block is not lost. `send.sh` rings the role it sends to, never
  blocking and never failing. A rescan every 600 seconds is the safety net.
- **The status view.** A `STALE` mark of `status.sh` means a missed wake: the session of that role reads its inbox directly.
- When the watch exits with a code other than 0, the session reads its inbox once directly and starts the watch again. A watch counts
  as alive while its process runs `watch.sh <role>`. A second
  watch of the same role exits with 3.

## Typical flow

```
user ↔ intp     the user asks for a survey
intp            writes the points that need a decision in Q-0002 → the user writes the answers
intp → send.sh interpreter orchestrator task "The survey"   SOURCE=Q-0002        (0003, new)
orch            the watch reports 0003 → mark.sh 0003 in_progress → dispatches subagents, writes the output
orch → send.sh orchestrator interpreter question "which scope"  RE=0003  (0004) → mark.sh 0003 blocked
intp            Q-0003 → the answer of the user → send.sh interpreter orchestrator answer …  RE=0004  (0005)
orch            resumes → check.sh passes → commit → send.sh orchestrator interpreter result …  RE=0003 → mark.sh 0003 done
intp            verifies the result, reports to the user, closes Q-0002 and Q-0003 and moves them to archive/
```

## Gates

`scripts/check.sh` enforces this protocol by machine. The harness is the Bazel module `agent_harness`, which the `MODULE.bazel` of the
project takes, and its gates are binaries of that module. They read the working tree, the channel and the questionnaires, which lie
outside the Bazel inputs, so `check.sh` builds each binary once and starts it on the working tree with the values of this project. The
hooks `guard.py` and `hooks/commit-msg` start their sources with `python3` directly, since they run at every tool call and commit.
Gate `doc-profile` alone needs a package outside the standard library, tiktoken with its pinned vocabulary. Each gate prints its
`FAIL [<gate>] <file>:<place>: <reason>` lines and one summary line; the terminal shows one line per step, and the full output goes to
`harness/.check.log`.

| gate | runs | what it checks | register |
|---|---|---|---|
| `tests` | `bazel test` | The tests of the project, and `@agent_harness//harness:scripts_test`: the send, inbox and mark flow and its rejections, the watch, the doorbell, the wake hooks and the switch, the status view, the start scripts, the load check, the cleanup, the questionnaire form, the commit message, the document gates and the guard, in temporary directories | R-01 |
| `doc-message` | `doc_check message` | Channel messages: head keys and their order, vocabulary, direction, required `re` and sections, place, pairs of completion, no Hangul | R-01 |
| `doc-questionnaire` | `doc_check questionnaire` | Questionnaires: head, place by status, question sections, option lines, one `Answer:` line each, answers within the options, question numbers used once, no Hangul outside `> ko:` lines | R-02 |
| `doc-register` | `doc_check register` | The register: the header, five cells that are not empty, the form, the uniqueness and the order of ids, the judge cell and whether its gates exist; every rule id cited in a markdown document or a harness script | R-07 |
| `doc-links` | `doc_check links` | Every relative link of a markdown document outside code resolves | R-14 |
| `doc-language` | `doc_check language` | No Hangul in a file of the project, except a `> ko:` line of a questionnaire and the paths of `other_language_paths`, which reach no text of the harness | R-03 |
| `doc-profile` | `doc_profile` | Every markdown document, channel message and role memory maps to exactly one profile of `scripts/doc_profile.py` and stays within its limits of lines and tokens, taken from `docs-base` | R-15 |
| `render` | `render --check` | The harness of the project equals what the render writes from its parameters and the harness version it takes | R-05 |
| `peer-mail` | `bazel test` | The tests of the peer mail module, in a project that installed it and in the repository that holds it | R-01 |
| `reference` | `check.sh` | Each repository of a read-only root inside the project has a clean working tree, and nothing but a file `.DS_Store` stands beside the repositories | R-06 |
| `doc-commit` | the hook `hooks/commit-msg` | One commit message: a subject line and no Hangul on the lines git keeps. `check.sh` does not run it | R-13 |
| `guard` | the hook `scripts/guard.py` | No tool call writes under a read-only root, and none of the interpreter leaves its write boundary. `check.sh` does not run it | R-04, R-06 |

Inside a git work tree the document gates read the tracked files and the untracked files that git does not ignore. Before the
first `git init` they walk the directory. In both cases they skip the read-only roots.

<!-- harness:project begin; kept as written by every harness update -->
## Project

none
<!-- harness:project end -->
