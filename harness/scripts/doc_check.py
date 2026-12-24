#!/usr/bin/env python3
"""Process document checker of the harness (standard library only).

  message [--message FILE]   gate doc-message: every channel message and the pairs, or one message (the pre-send check of send.sh)
  questionnaire              gate doc-questionnaire: the questionnaires under questionnaires/ and questionnaires/archive/
  register                   gate doc-register: the rule register docs/rules/README.md and the rule ids the documents cite
  links                      gate doc-links: the relative links of the markdown documents
  language                   gate doc-language: no Hangul in a document, except `> ko:` lines of a questionnaire and the paths
                             of OTHER_LANGUAGE_PATHS; a text of the harness is judged under each pattern
  commit --file FILE         gate doc-commit: one commit message has a subject line and no Hangul on the lines git keeps

The documents of a gate are the files git lists (tracked, and untracked but not ignored); before the first `git init` they are
found by a walk of the directory. The read-only roots of the project (GUARD_ROOTS) and the directories of SKIP_DIRS are never judged.
The project values come from project_values.py in the directory of HARNESS_VALUES_DIR, or beside this file when it is not set.
Each gate prints `FAIL [<gate>] <file>:<place>: <reason>` per violation and `OK|FAIL <gate>: <n> files, <m> violations`.
Exit codes: 0 the gate passed, 1 the gate failed, 2 usage error.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("HARNESS_VALUES_DIR") or str(Path(__file__).resolve().parent))
from project_values import ALIASES, DECISION_PREFIX, FOREIGN_RULE_PATHS, GUARD_ROOTS, OTHER_LANGUAGE_PATHS  # noqa: E402

HANGUL = re.compile("[\u1100-\u11ff\u3130-\u318f\ua960-\ua97f\uac00-\ud7af\ud7b0-\ud7ff]")
KO_LINE = re.compile(r"^\s*> ko:")

ROLES = ("interpreter", "orchestrator")
TYPES = ("task", "question", "answer", "result", "status")
STATUSES = ("new", "in_progress", "done", "blocked")
HEAD_ORDER = ("id", "from", "to", "type", "status", "re", "source", "subject", "created")
HEAD_REQUIRED = ("id", "from", "to", "type", "status", "subject", "created")
# The direction of each type: (from, to) pairs.
DIRECTION = {
    "task": {("interpreter", "orchestrator")},
    "result": {("orchestrator", "interpreter")},
    "status": {("orchestrator", "interpreter")},
    "question": {("interpreter", "orchestrator"), ("orchestrator", "interpreter")},
    "answer": {("interpreter", "orchestrator"), ("orchestrator", "interpreter")},
}
SECTIONS = {
    "task": ("Background", "Goal", "Done when", "Constraints", "Impact", "Unverified"),
    "result": ("Summary", "Verification", "Changed files", "Remaining issues"),
    "question": ("Question", "Context"),
}
# The types that `agent-mail receive` files for the interpreter of another project. Such a message names its sender as
# `<project>/<role>@<host>` and the approving questionnaire of that project in `source`; its `re` names an id of that project.
PEER_TYPES = ("request", "response")
PEER_FROM = re.compile(r"^[A-Za-z0-9._][A-Za-z0-9._-]*/[a-z][a-z0-9_-]*@[A-Za-z0-9._:][A-Za-z0-9._:-]*$")
MSG_ID = re.compile(r"^\d{4}$")
Q_ID = re.compile(r"^Q-\d{4}$")
Q_STATUSES = ("open", "answered", "closed")
OPTION_LINE = re.compile(r"^- \(([a-z])\) \S")
ANSWER_LINE = re.compile(r"^Answer:(.*)$")
# The end of an option line, and a heading that has the form of a question; both are judged where a question is still asked.
AUTHORITY = re.compile(r" Authority/direction: (changes|unchanged)$")
QUESTION_HEADING = re.compile(r"^##+ [A-Za-z]+\d+\.")
RECORD_SUBJECT = "(record of the user's conversational directive)"
RECORD_OPTION = re.compile(r"^- \(a\) As directed: ")
# The option letters at the start of an answer: `a`, `a+b`, `a, c`.
ANSWER_OPTIONS = re.compile(r"[a-z](?:\s*(?:\+|,|&|and)\s*[a-z](?![a-z]))*(?![a-z])")
# The prefix of a question section `## D<n>. <title>`; a decision is cited as `D<n>-<letter>`.
QUESTION_PREFIX = DECISION_PREFIX
# The directories of tools; no gate judges a file under them, nor under a read-only root (R-06).
SKIP_DIRS = (".git", "node_modules", "__pycache__", ".scratch")
RULE_ID = re.compile(r"\bR-(\d{2})\b")
REGISTER = "docs/rules/README.md"
# The texts of the harness beside the files of its manifest: they are English under each pattern of OTHER_LANGUAGE_PATHS (R-03).
ENGLISH_FILES = (REGISTER, "harness/core.md", "harness/agents/interpreter.md", "harness/agents/orchestrator.md", "harness/project-harness.toml")
ENGLISH_DIRS = ("harness/channel/", "questionnaires/", ".claude/agent-memory/")
# The numbers up to this one belong to the harness; the rows of the project stand after the marker of its section.
COMMON_RULES = 50
PROJECT_BEGIN = "<!-- harness:project begin"
REGISTER_HEADER = ("id", "rule", "rejects", "judge", "source")
LINK = re.compile(r"(?<!\!)\[[^\]\n]*\]\(([^)\s]+)\)")
SCISSORS = "# ------------------------ >8 ------------------------"


class Report:
    def __init__(self, gate: str):
        self.gate, self.files, self.violations = gate, 0, 0

    def fail(self, path: str, place: str, reason: str) -> None:
        self.violations += 1
        print(f"FAIL [{self.gate}] {path}:{place}: {reason}")

    def finish(self) -> int:
        word = "OK" if self.violations == 0 else "FAIL"
        print(f"{word} {self.gate}: {self.files} files, {self.violations} violations")
        return 0 if self.violations == 0 else 1


def rel(root: Path, p: Path) -> str:
    try:
        return str(p.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(p)


def split_head(text: str) -> tuple[list[tuple[int, str, str]] | None, list[str]]:
    """The head key lines (line number, key, value) between the first two `---` lines, and the body lines; None when no head."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return None, lines
    head: list[tuple[int, str, str]] = []
    for i, line in enumerate(lines[1:], start=2):
        if line == "---":
            return head, lines[i:]
        m = re.match(r"^([a-z_]+):\s*(.*?)\s*(?:\s#.*)?$", line)
        head.append((i, m.group(1), m.group(2)) if m else (i, "", line))
    return None, lines


def sections(body: list[str]) -> list[str]:
    return [line[3:].strip() for line in body if line.startswith("## ")]


def hangul_lines(lines: list[str], allow_ko: bool) -> list[int]:
    return [n for n, line in enumerate(lines, start=1) if HANGUL.search(line) and not (allow_ko and KO_LINE.match(line))]


# ---------------------------------------------------------------- channel messages (doc-message)


def message_errors(text: str, aliases: dict[str, str] | None = None,
                   delivered: bool = False) -> tuple[dict[str, str], list[tuple[str, str]]]:
    """The head values and the violations of one channel message, judged alone. `aliases` maps old role names to roles; only an
    archived message may carry them. `delivered` admits a peer message, which stands in the channel and is never sent by send.sh."""
    errs: list[tuple[str, str]] = []
    head, body = split_head(text)
    if head is None:
        return {}, [("1", "no head between two `---` lines")]
    values: dict[str, str] = {}
    order: list[str] = []
    for n, key, value in head:
        if key not in HEAD_ORDER:
            errs.append((str(n), f"head key `{key}` is outside {', '.join(HEAD_ORDER)}"))
        elif key in values:
            errs.append((str(n), f"head key `{key}` is duplicated"))
        else:
            values[key] = value
            order.append(key)
    if order != [k for k in HEAD_ORDER if k in values]:
        errs.append(("head", f"head keys stand out of the order {', '.join(HEAD_ORDER)}"))
    for key in HEAD_REQUIRED:
        if not values.get(key):
            errs.append(("head", f"head key `{key}` is missing or empty"))
    if values.get("id") and not MSG_ID.match(values["id"]):
        errs.append(("id", f"id `{values['id']}` is not four digits"))
    kind = values.get("type", "")
    peer = delivered and kind in PEER_TYPES
    if peer:
        if values.get("from") and not PEER_FROM.match(values["from"]):
            errs.append(("from", f"`{values['from']}` is not of the form <project>/<role>@<host>"))
        if values.get("to") in (aliases or {}):
            values["to"] = aliases[values["to"]]
        if values.get("to") and values["to"] != "interpreter":
            errs.append(("to", f"a {kind} goes to interpreter, not to `{values['to']}`"))
        if not values.get("source"):
            errs.append(("source", f"a {kind} names the approving questionnaire of its sender with `source`"))
        if kind == "response" and not values.get("re"):
            errs.append(("re", "a response names the request it answers with `re`"))
    for key in ("from", "to") if not peer else ():
        if values.get(key) in (aliases or {}):
            values[key] = aliases[values[key]]
        if values.get(key) and values[key] not in ROLES:
            errs.append((key, f"`{values[key]}` is outside the roles {', '.join(ROLES)}"))
    if kind in PEER_TYPES and not delivered:
        errs.append(("type", f"a {kind} enters only by `agent-mail receive`, never by send.sh"))
    elif kind and kind not in TYPES and not peer:
        errs.append(("type", f"type `{kind}` is outside {', '.join(TYPES)}"))
    if values.get("status") and values["status"] not in STATUSES:
        errs.append(("status", f"status `{values['status']}` is outside {', '.join(STATUSES)}"))
    if kind in DIRECTION and values.get("from") in ROLES and values.get("to") in ROLES:
        if (values["from"], values["to"]) not in DIRECTION[kind]:
            errs.append(("type", f"a {kind} does not go from {values['from']} to {values['to']}"))
    if kind in ("answer", "result") and not values.get("re"):
        errs.append(("re", f"a {kind} names the message it answers with `re`"))
    if values.get("re") and not MSG_ID.match(values["re"]):
        errs.append(("re", f"re `{values['re']}` is not four digits"))
    if values.get("source") and not Q_ID.match(values["source"]):
        errs.append(("source", f"source `{values['source']}` is not a questionnaire id Q-<four digits>"))
    have = sections(body)
    for name in SECTIONS.get(kind, ()):
        if name not in have:
            errs.append(("body", f"a {kind} holds the section `## {name}`"))
    if not any(line.strip() for line in body):
        errs.append(("body", "the body is empty"))
    for n in hangul_lines(text.splitlines(), allow_ko=False):
        errs.append((str(n), "Hangul outside a questionnaire `> ko:` line (stored text is English)"))
    return values, errs


def channel_gate(root: Path, channel: Path) -> int:
    rep = Report("doc-message")
    seen: dict[str, str] = {}
    heads: dict[str, dict[str, str]] = {}
    places = {"to_orchestrator": "orchestrator", "to_interpreter": "interpreter", "archive": None}
    for place, role in places.items():
        for p in sorted((channel / place).glob("*.md")):
            rep.files += 1
            r = rel(root, p)
            values, errs = message_errors(p.read_text(encoding="utf-8", errors="replace"), ALIASES if role is None else None,
                                          delivered=True)
            for loc, why in errs:
                rep.fail(r, loc, why)
            mid = values.get("id", "")
            if mid != p.stem:
                rep.fail(r, "id", f"id `{mid}` differs from the file name {p.name}")
            if mid in seen:
                rep.fail(r, "id", f"id {mid} also stands at {seen[mid]}")
            seen[mid] = r
            heads[mid] = values
            if role is not None and values.get("to") != role:
                rep.fail(r, "to", f"a message in {place}/ is addressed to {role}")
            if role is not None and values.get("status") == "done":
                rep.fail(r, "status", "a done message stands in archive/, not in an inbox")
            if role is None and values.get("status") != "done":
                rep.fail(r, "status", "a message in archive/ is done")
    for mid, values in heads.items():
        re_id = values.get("re")
        if re_id and re_id not in heads and values.get("type") not in PEER_TYPES:
            rep.fail(seen[mid], "re", f"re {re_id} is not in the channel")
        if values.get("status") == "done" and values.get("type") in ("task", "question"):
            want = "result" if values["type"] == "task" else "answer"
            if not any(v.get("re") == mid and v.get("type") == want for v in heads.values()):
                rep.fail(seen[mid], "status", f"the {values['type']} is done without a {want} that names it")
    return rep.finish()


# ---------------------------------------------------------------- questionnaires (doc-questionnaire)


def questionnaire_errors(text: str, stem: str, archived: bool, prefix: str = QUESTION_PREFIX) -> tuple[list[int], list[tuple[str, str]]]:
    """The question numbers and the violations of one questionnaire."""
    errs: list[tuple[str, str]] = []
    head, body = split_head(text)
    if head is None:
        return [], [("1", "no head between two `---` lines")]
    values = {k: v for _, k, v in head}
    for key in ("id", "status", "subject", "created"):
        if not values.get(key):
            errs.append(("head", f"head key `{key}` is missing or empty"))
    if values.get("id") and values["id"] != stem:
        errs.append(("id", f"id `{values['id']}` differs from the file name {stem}.md"))
    if not Q_ID.match(stem):
        errs.append(("name", "the file name is Q-<four digits>.md"))
    status = values.get("status", "")
    if status and status not in Q_STATUSES:
        errs.append(("status", f"status `{status}` is outside {', '.join(Q_STATUSES)}"))
    if archived and status != "closed":
        errs.append(("status", "a questionnaire in archive/ is closed"))
    if not archived and status == "closed":
        errs.append(("status", "a closed questionnaire moves to archive/"))
    heading = re.compile(rf"^## {re.escape(prefix)}(\d+)\. \S")
    numbers: list[int] = []
    current: dict | None = None
    blocks: list[dict] = []
    offset = len(text.splitlines()) - len(body)
    fence = False
    for n, line in enumerate(body, start=offset + 1):
        if line.lstrip().startswith(("```", "~~~")):  # an example in a fence is no question
            fence = not fence
            continue
        if fence:
            continue
        if line.startswith("##"):
            m = heading.match(line)
            if m is None:
                if not archived and QUESTION_HEADING.match(line):
                    errs.append((str(n), f"a question heading is `## {prefix}<n>. <title>`"))
                current = None
                continue
            current = {"n": int(m.group(1)), "line": n, "options": [], "answers": []}
            blocks.append(current)
        elif current is not None:
            opt = OPTION_LINE.match(line)
            if opt:
                current["options"].append(opt.group(1))
                current.setdefault("lines", []).append((n, line))
            ans = ANSWER_LINE.match(line)
            if ans:
                current["answers"].append(ans.group(1).strip())
    if not blocks:
        errs.append(("body", f"no question section `## {prefix}<n>. <title>`"))
    for b in blocks:
        where = f"{b['line']}"
        numbers.append(b["n"])
        # the single option of a record of a directive (the form, "Record of a conversational directive") has no such end
        lines = b.get("lines", [])
        record = RECORD_SUBJECT in values.get("subject", "") and len(lines) == 1 and RECORD_OPTION.match(lines[0][1])
        if not archived and not record:
            errs += [(str(n), "an option line ends with `Authority/direction: changes` or `Authority/direction: unchanged`")
                     for n, line in lines if not AUTHORITY.search(line.rstrip())]
        if not b["options"]:
            errs.append((where, f"{prefix}{b['n']} has no option line `- (<letter>) <text>`"))
        if len(b["options"]) != len(set(b["options"])):
            errs.append((where, f"{prefix}{b['n']} repeats an option letter"))
        if len(b["answers"]) != 1:
            errs.append((where, f"{prefix}{b['n']} holds {len(b['answers'])} `Answer:` lines; it holds exactly one"))
            continue
        answer = b["answers"][0]
        if status in ("answered", "closed"):
            if not answer:
                errs.append((where, f"{prefix}{b['n']} has an empty answer in an {status} questionnaire"))
                continue
            m = ANSWER_OPTIONS.match(answer)
            if m is None:
                if not answer.startswith("defer"):
                    errs.append((where, f"{prefix}{b['n']}: the answer starts with an option letter or `defer` "
                                        "(`recommended` names no option)"))
                continue
            held = set(re.findall(r"(?<![a-z])[a-z](?![a-z])", m.group(0)))
            if not held <= set(b["options"]):
                errs.append((where, f"{prefix}{b['n']}: the answer names {', '.join(sorted(held - set(b['options'])))}, outside the options"))
    for n in hangul_lines(text.splitlines(), allow_ko=True):
        errs.append((str(n), "Hangul outside a `> ko:` line"))
    return numbers, errs


def questionnaire_gate(root: Path, base: Path) -> int:
    rep = Report("doc-questionnaire")
    owner: dict[int, str] = {}
    for archived, d in ((False, base), (True, base / "archive")):
        for p in sorted(d.glob("*.md")):
            if p.name == "README.md":
                continue
            rep.files += 1
            r = rel(root, p)
            numbers, errs = questionnaire_errors(p.read_text(encoding="utf-8", errors="replace"), p.stem, archived)
            for loc, why in errs:
                rep.fail(r, loc, why)
            for n in numbers:
                if n in owner:
                    rep.fail(r, f"{QUESTION_PREFIX}{n}", f"question {QUESTION_PREFIX}{n} also stands in {owner[n]}; question numbers are unique")
                owner[n] = r
    return rep.finish()


# ---------------------------------------------------------------- documents: the files a gate judges


def in_guard_root(name: str) -> bool:
    """True when the path, relative to the project root, is a read-only root or lies under one."""
    return any(name == g or name.startswith(g + "/") for g in (os.path.normpath(r) for r in GUARD_ROOTS))


def listed_files(root: Path) -> list[Path]:
    """The files git lists, or before the first `git init` every file of a walk; never a file under SKIP_DIRS or a read-only root."""
    r = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "-co", "--exclude-standard"], capture_output=True)
    top = subprocess.run(["git", "-C", str(root), "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if r.returncode == 0 and top.returncode == 0 and Path(top.stdout.strip()).resolve() == root.resolve():
        names = {x for x in r.stdout.decode("utf-8").split("\0") if x}
    else:
        names = set()
        for base, dirs, files in os.walk(root):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not (Path(base) / d / ".git").exists()
                       and not in_guard_root(os.path.relpath(os.path.join(base, d), root))]
            if Path(base).resolve() == (root / "harness").resolve():
                dirs[:] = [d for d in dirs if d != "channel"]
            names |= {os.path.relpath(os.path.join(base, f), root) for f in files if not f.startswith((".watch-", ".wake-", ".check"))}
    return [root / x for x in sorted(names) if x.split("/")[0] not in SKIP_DIRS and not in_guard_root(x) and (root / x).is_file()]


def manifest_files(root: Path) -> set[str]:
    """The files of the harness that its manifest lists; empty without a manifest."""
    manifest = root / "harness" / ".harness-manifest"
    return set(re.findall(r"^[0-9a-f]{64}  (\S+)$", manifest.read_text(encoding="utf-8"), re.M)) if manifest.is_file() else set()


def markdown_files(root: Path) -> list[Path]:
    return [p for p in listed_files(root) if p.suffix == ".md"]


def glob_regex(glob: str) -> re.Pattern:
    """`**/` matches zero or more directories, `*` and `?` stay inside one path part, and `[...]` is a character class
    (docs-base 2759d3e tools/doc_check.py:183-206)."""
    out, i = [], 0
    while i < len(glob):
        if glob.startswith("**/", i):
            out.append("(?:[^/]+/)*")
            i += 3
        elif glob.startswith("**", i):
            out.append(".*")
            i += 2
        elif glob[i] == "*":
            out.append("[^/]*")
            i += 1
        elif glob[i] == "?":
            out.append("[^/]")
            i += 1
        elif glob[i] == "[" and "]" in glob[i:]:
            j = glob.index("]", i)
            out.append(re.sub(r"^\[!", "[^", glob[i:j + 1]))
            i = j + 1
        else:
            out.append(re.escape(glob[i]))
            i += 1
    return re.compile("^" + "".join(out) + "$")


def prose_lines(text: str) -> list[tuple[int, str]]:
    """The lines outside fenced code blocks, with inline code spans emptied."""
    out: list[tuple[int, str]] = []
    fenced = False
    for n, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            out.append((n, re.sub(r"`[^`]*`", "``", line)))
    return out


# ---------------------------------------------------------------- the rule register (doc-register)


def register_rows(text: str) -> tuple[list[tuple[int, list[str]]], list[tuple[str, str]]]:
    """The rows (line, cells) of the register table and the violations of its form."""
    errs: list[tuple[str, str]] = []
    rows: list[tuple[int, list[str]]] = []
    header_seen = False
    for n, line in enumerate(text.splitlines(), start=1):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not header_seen:
            header_seen = True
            if tuple(c.lower() for c in cells) != REGISTER_HEADER:
                errs.append((str(n), f"the header of the register is {' | '.join(REGISTER_HEADER)}"))
            continue
        # The rows of the project stand in a second table with the same header.
        if tuple(c.lower() for c in cells) == REGISTER_HEADER or all(set(c) <= set("-: ") for c in cells):
            continue
        rows.append((n, cells))
    if not header_seen:
        errs.append(("table", "the register holds no table"))
    return rows, errs


def register_gate(root: Path, steps: set[str] | None = None) -> int:
    rep = Report("doc-register")
    path = root / REGISTER
    if not path.is_file():
        rep.fail(REGISTER, "file", "the rule register does not exist")
        return rep.finish()
    rep.files += 1
    if steps is None:
        steps = {"doc-commit", "guard"}
        for name in ("check.sh", "project-steps.sh"):  # the head of a script: its comment lines before the first line of code
            script = root / "harness" / "scripts" / name
            for line in script.read_text(encoding="utf-8").splitlines() if script.is_file() else ():
                if line and not line.startswith("#"):
                    break
                steps |= set(re.findall(r"^#   ([a-z][a-z0-9-]*)\s\s", line))
    text = path.read_text(encoding="utf-8")
    begin = next((n for n, line in enumerate(text.splitlines(), start=1) if line.startswith(PROJECT_BEGIN)), None)
    rows, errs = register_rows(text)
    for loc, why in errs:
        rep.fail(REGISTER, loc, why)
    ids: list[str] = []
    for n, cells in rows:
        if len(cells) != len(REGISTER_HEADER) or not all(cells):
            rep.fail(REGISTER, str(n), f"a row holds {len(REGISTER_HEADER)} cells and none is empty")
            continue
        rid, judge = cells[0], cells[3]
        if not re.fullmatch(r"R-\d{2}", rid):
            rep.fail(REGISTER, str(n), f"id `{rid}` is not R-<two digits>")
            continue
        if rid in ids:
            rep.fail(REGISTER, str(n), f"id {rid} stands twice")
        elif ids and rid < ids[-1]:
            rep.fail(REGISTER, str(n), f"id {rid} stands out of order")
        ids.append(rid)
        own = begin is not None and n > begin
        if own != (int(rid[2:]) > COMMON_RULES):
            rep.fail(REGISTER, str(n), f"id {rid} stands in the wrong part: the harness holds the numbers up to {COMMON_RULES}, and the project "
                                       "section the numbers above")
        gates = re.findall(r"`([^`]+)`", judge)
        if not gates and judge not in ("user", "reviewer"):
            rep.fail(REGISTER, str(n), f"the judge of {rid} is a gate in backticks, `user` or `reviewer`")
        for g in gates:
            if g not in steps:
                rep.fail(REGISTER, str(n), f"the judge `{g}` of {rid} is no step of harness/scripts/check.sh, `doc-commit` or `guard`")
    known = set(ids)
    foreign = [glob_regex(g) for g in FOREIGN_RULE_PATHS]
    owned = manifest_files(root)
    if foreign and not owned:
        rep.fail("harness/.harness-manifest", "file", "`foreign_rule_paths` is set and no manifest names the files of the harness")
    for name in sorted(owned | {REGISTER}):
        if any(f.fullmatch(name) for f in foreign):
            rep.fail(name, "file", "`foreign_rule_paths` names a file of the harness, whose rule ids are those of this register")
    for p in markdown_files(root) + sorted((root / "harness" / "scripts").glob("*")):
        if not p.is_file() or p.suffix not in (".md", ".sh", ".py") or any(f.fullmatch(rel(root, p)) for f in foreign):
            continue
        rep.files += 1
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
            for m in RULE_ID.finditer(line):
                if m.group(0) not in known:
                    rep.fail(rel(root, p), str(n), f"{m.group(0)} is no rule of the register {REGISTER}")
    return rep.finish()


# ---------------------------------------------------------------- relative links (doc-links)


def links_gate(root: Path) -> int:
    rep = Report("doc-links")
    for p in markdown_files(root):
        rep.files += 1
        for n, line in prose_lines(p.read_text(encoding="utf-8", errors="replace")):
            for m in LINK.finditer(line):
                target = m.group(1).split("#")[0]
                if not target or re.match(r"^[a-z][a-z0-9+.-]*:", target):
                    continue
                if not (p.parent / target).exists():
                    rep.fail(rel(root, p), str(n), f"the link target `{m.group(1)}` does not exist")
    return rep.finish()


# ---------------------------------------------------------------- language and commit


def language_gate(root: Path) -> int:
    rep = Report("doc-language")
    qdir = (root / "questionnaires").resolve()
    other = [glob_regex(g) for g in OTHER_LANGUAGE_PATHS]
    owned = manifest_files(root) if other else set()
    held = [(root / d).resolve() for d in ENGLISH_DIRS]  # a directory of the harness may be a link into the project
    if other and not owned:
        rep.fail("harness/.harness-manifest", "file", "`other_language_paths` is set and no manifest names the files of the harness")
    for p in listed_files(root):
        name = p.relative_to(root).as_posix()
        if (any(g.fullmatch(name) for g in other) and name not in owned and name not in ENGLISH_FILES
                and not name.startswith(ENGLISH_DIRS) and not any(d in p.resolve().parents for d in held)):
            continue
        data = p.read_bytes()
        if b"\0" in data:
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            continue
        rep.files += 1
        allow_ko = qdir in (p.parent.resolve(), p.parent.parent.resolve())
        for n in hangul_lines(text.splitlines(), allow_ko=allow_ko):
            rep.fail(rel(root, p), str(n), "Hangul outside a questionnaire `> ko:` line (stored text is English)")
    return rep.finish()


def commit_gate(path: Path) -> int:
    rep = Report("doc-commit")
    rep.files = 1
    kept: list[str] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line == SCISSORS:
            break
        if not line.startswith("#"):
            kept.append(line)
    while kept and not kept[-1].strip():
        kept.pop()
    if not kept or not kept[0].strip():
        rep.fail(str(path), "1", "the commit message has no subject line")
    for n in hangul_lines(kept, allow_ko=False):
        rep.fail(str(path), str(n), "Hangul in the commit message (the history is English)")
    return rep.finish()


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="doc_check.py")
    ap.add_argument("command", choices=("message", "questionnaire", "register", "links", "language", "commit"))
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--message")
    ap.add_argument("--file")
    a = ap.parse_args(argv)
    root = Path(a.root)
    channel = Path(os.environ.get("HARNESS_CHANNEL_DIR") or root / "harness" / "channel")
    qdir = Path(os.environ.get("HARNESS_QUESTIONNAIRE_DIR") or root / "questionnaires")
    if a.command == "message" and a.message:
        rep = Report("doc-message")
        rep.files = 1
        _, errs = message_errors(Path(a.message).read_text(encoding="utf-8", errors="replace"))
        for loc, why in errs:
            rep.fail(a.message, loc, why)
        return rep.finish()
    if a.command == "commit":
        if not a.file:
            ap.error("commit needs --file FILE")
        return commit_gate(Path(a.file))
    return {"message": lambda: channel_gate(root, channel), "questionnaire": lambda: questionnaire_gate(root, qdir),
            "register": lambda: register_gate(root), "links": lambda: links_gate(root),
            "language": lambda: language_gate(root)}[a.command]()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
