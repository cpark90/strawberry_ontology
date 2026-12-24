<!-- agent-harness 0.1.8: questionnaires/README.md, rendered from the template; edit only the project section -->
# Questionnaires — the user channel

Every request for a decision, a confirmation or feedback from the user goes through a questionnaire file of this directory (R-02).
The interpreter writes the questionnaires; the user writes the answers. The protocol is
[`../harness/README.md`](../harness/README.md), and gate `doc-questionnaire` judges the form.

## Structure

```
questionnaires/
├── README.md        this document (no gate reads it as a questionnaire)
├── Q-0001.md        open or answered questionnaires
└── archive/         closed questionnaires
```

Questionnaire ids (`Q-0001`) and question numbers (`D1`, `D2`, …) are counted apart. Question numbers increase across all
questionnaires and are never reused; a decision is cited as `D<n>-<letter>`.

## How to answer (user)

1. Open `Q-<number>.md`.
2. Write the letter of the chosen option on the `Answer:` line of each question, for example `Answer: a`. Several options join
   with `+` (`Answer: a+c`). Free explanation may follow the letter on the same line or below it, in Korean on a `> ko:` line or
   in English. To leave a question open, write `Answer: defer`. A word such as `recommended` names no option, and the gate
   rejects it in an answered questionnaire.
3. Say once in the interpreter session that the answers are written, or set `status: answered` yourself.

## Status

`open` (waiting for answers) → `answered` (every answer is written; the user sets it, or the interpreter when the user says so) →
`closed` (the orchestrator applied the answers; the interpreter moves the file to `archive/`).

## Form

```markdown
---
id: Q-0003
status: open
subject: Which store holds the messages
created: 2026-12-20
re: 0012                 # (optional) the orchestrator question that gave rise to it
---

# Which store holds the messages

> **Context** — the rules and decisions already in force and the present state, measured with `file:line`. What is already
> answered is not asked again.
> ko: (optional Korean gloss for the user)

## D3. Which store holds the messages?

What is not decided and why it is hard.

- (a) A directory of files. — what changes if chosen, and its cost. Authority/direction: unchanged
- (b) A database. — what changes if chosen, and its cost. Authority/direction: changes

**Recommendation:** (a) — one line of ground.

Answer:
```

- Every question has four parts: the question and why it is hard, the context, what the answer decides per option, and the options.
  Two to four options, each with its cost, each ending with `Authority/direction: changes` or `Authority/direction: unchanged`.
- Each question section holds exactly one `Answer:` line and option lines of the form `- (<letter>) <text>`, each option on one
  line. Gate `doc-questionnaire` judges the end of each option line and the prefix of each question heading in an open or answered
  questionnaire, outside code fences; the archive stays as written (D52-a of `agent-harness`).
- A term that decides the answer is quoted from its source, not paraphrased.
- Prose is English in the assertive declarative style; the only Korean stands on lines that start with `> ko:` (R-03).

### Record of a conversational directive

A directive the user gives in conversation without a questionnaire is still recorded here, so that a rule or a plan stage can
cite it:

- `subject` ends with `(record of the user's conversational directive)`.
- The head block quote starts with `> The user gave the following directive in conversation (YYYY-MM-DD, translated).` and holds
  the directive translated into English; a `> ko:` line may keep the words of the user.
- The question has the single option `- (a) As directed: <the directive in one line>.` and the answer
  `Answer: a (user's conversational directive, translated, YYYY-MM-DD)`, followed by a line `Interpreter reading:` that keeps the
  reading of the interpreter apart from the words of the user.

<!-- harness:project begin; kept as written by every harness update -->
## Project

none
<!-- harness:project end -->
