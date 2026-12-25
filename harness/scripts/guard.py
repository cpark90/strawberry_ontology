#!/usr/bin/env python3
"""PreToolUse hook of the sessions of this project: the read-only roots stay unchanged (R-06), and the interpreter stays inside its
write boundary (R-04).

Protected roots: the paths of GUARD_ROOTS in project_values.py, inside the project or beside it. An Edit, Write or NotebookEdit under
a root is denied. A Bash command is split into segments at its operators; a segment that names a path of a root is allowed only when
it is a read and redirects into no file: `git -C <root> <read subcommand>`, a read command (READERS), `sed -n` without `-i`, `find`
without an action that writes or executes, or a `cp` whose destination lies outside the root. A read subcommand of git counts as one
unless it writes a file (`--output`) or runs a helper (GIT_WRITES, GIT_ENV, `-c` or `--config-env` of git, `-O` of `git grep`). A `cd`
into a root is denied, and every segment that runs with its working directory inside a root is judged as one that names it.
A root may be a pattern (`~/opt/tool*`): every entry with such a name is a root, whether it exists yet or not. GUARD_PROGRAMS names
programs inside a root that may run (`~/opt/tool*/bin/*`); an assignment of their directory to a variable names no root.
How a command is read: the working directory follows a literal `cd`, and `( )` restores it. A relative word counts from the working
directory and from the project; after a `cd` to a written path outside the project that `&&` joins, from that directory alone (D70-a).
`$NAME` reads as the value that the command
assigned before (as several words when it stands without quotes, as in the shell), or that the environment of the session gives; `$(pwd)`,
`$(mktemp ...)` and `$(git rev-parse --show-toplevel)` are known too. The command inside `$( )` and backticks is judged on its own.
Comments, here-document bodies, the patterns of an exclusion (`--exclude`, `find -not -path`) and quoted text with spaces (a commit message) name no path. When a project has roots and the target of
`git -C`, `cd` or `pushd` still holds an expansion, the segment is judged as if it named a root.
With HARNESS_ROLE `interpreter` a file tool, a redirection and the common commands that write files reach inside the project only
INTERPRETER_WRITES, and no git subcommand changes a repository. A program that writes by its own code
(`python3 -c`) or by names it reads (`xargs`) is not seen.
The hook reads the tool call as JSON on stdin and prints a deny decision as JSON; it allows by printing nothing. It is a guard
against mistakes, not a sandbox. When project_values.py does not load, the roots are unknown and every judged call is denied.
"""
from __future__ import annotations

import fnmatch
import functools
import itertools
import json
import os
import re
import signal
import sys
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from project_values import GUARD_PROGRAMS, GUARD_ROOTS, TARGET_READ_VERBS  # noqa: E402
    VALUES_ERROR = ""
except Exception as exc:  # a hook that crashes lets the call pass, so the failure is kept and denied in main
    GUARD_PROGRAMS, GUARD_ROOTS, TARGET_READ_VERBS = (), (), ()
    VALUES_ERROR = f"{type(exc).__name__}: {exc}"

GIT_READ = set(TARGET_READ_VERBS)
# The words that make a read subcommand of git write a file or run a helper (the manual of git 2.43); the env prefixes that set one.
GIT_WRITES = {"--output", "--ext-diff", "--textconv", "--filters"}
GIT_ENV = ("GIT_EXTERNAL_DIFF=", "GIT_PAGER=", "GIT_CONFIG")
READERS = {"cat", "head", "tail", "grep", "rg", "ls", "wc", "stat", "file", "tree", "sha256sum", "md5sum", "diff", "realpath",
           "readlink", "test", "[", "[[", "du", "which"}
FIND_PATHS = ("-path", "-ipath", "-wholename")
FIND_WRITES = {"-delete", "-exec", "-execdir", "-ok", "-okdir", "-fprint", "-fprint0", "-fprintf", "-fls"}
# Commands that only start another one, each with its options and the words that an option takes.
PREFIXES = {"nohup": {}, "exec": {}, "command": {"-p": 1}, "sudo": {}, "env": {"-i": 1, "-u": 2}, "nice": {"-n": 2}, "time": {"-p": 1},
            "timeout": {"-k": 2, "-s": 2, "--foreground": 1, "--preserve-status": 1}}
# Variables that load code into a program that may run in a root.
LOADERS = ("LD_", "DYLD_", "PYTHONPATH=", "PYTHONHOME=", "PYTHONSTARTUP=", "BASH_ENV=", "ENV=", "NODE_OPTIONS=", "PERL5", "RUBYOPT=", "RUBYLIB=", "JAVA_TOOL_OPTIONS=")
ASSIGN = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)=(.*)$", re.S)
VAR = re.compile(r"\$(?:\{([A-Za-z_][A-Za-z0-9_]*)(?::-([^${}]*))?\}|([A-Za-z_][A-Za-z0-9_]*))")
SECONDS = 5  # the limit of a verdict, below the one of the hook in .claude/settings.json
LONGEST = 200_000  # characters of a command or a value; a longer one is denied, because the hook has a time limit
DECLARERS = {"export", "declare", "local", "readonly", "typeset"}
HEREDOC = re.compile(r"(?<!<)<<(?!<)-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1")
OPERATORS = ("&>>", "<<<", "&&", "||", ";;", "|&", "&>", ">>", ">|", ">&", "<<", "<&", "<>", "|", ";", "&", ">", "<", "(", ")", "\n")
SEPARATORS = {"&&", "||", ";;", "|&", "|", ";", "&", "(", ")", "\n"}
REDIRECTS = {">", ">>", "&>", ">|", "&>>", ">&", "<>"}
KEYWORDS = {"do", "then", "else", "elif", "if", "while", "until", "!", "{", "}", "time"}
UNWRITTEN = re.compile(r"[$`*?\[\]{}]")  # in the target of a `cd`: the shell makes the path, so the words do not say it
EXPANSION = re.compile(r"\$[\w{(@*#?!-]|`")
KNOWN_ENV = ("CLAUDE_PROJECT_DIR", "TMPDIR", "CLAUDE_CODE_TMPDIR")

# The write boundary of the interpreter inside the project (R-04).
INTERPRETER_WRITES = ("questionnaires", "harness/channel/to_orchestrator", ".claude/agent-memory/interpreter")
INTERPRETER_FORM = ("inside the project the interpreter writes only questionnaires/, its outbox harness/channel/to_orchestrator/ by "
                    "send.sh and its role memory .claude/agent-memory/interpreter/; send the change to the orchestrator as a `task`")
# Commands that write the files they name: every operand, or only the last one. OPTION_VALUES are their options with a value that is
# no written file, and MODE_FIRST the commands whose first operand is a mode or an owner.
WRITERS = {"tee", "touch", "mkdir", "rm", "rmdir", "mv", "truncate", "chmod", "chown", "shred", "unlink"}
WRITERS_LAST = {"cp", "ln", "install", "rsync"}
OPTION_VALUES = {"touch": {"-d", "-r", "-t", "--date", "--reference"}, "truncate": {"-s", "-r", "--size", "--reference"},
                 "mkdir": {"-m", "--mode"}, "shred": {"-n", "-s"},
                 "sed": {"-e", "-f", "--expression", "--file", "-l"}, "perl": {"-e", "-E"}, "rsync": {"-e", "--exclude", "--include"}}
MODE_FIRST = {"chmod", "chown"}
# The commands with `-t DIR`, each with its short and its long options whose value is no written file and may stand behind the operands.
TARGET_OPTION = {"cp": ("S", ("--suffix", "--sparse", "--no-preserve")), "ln": ("S", ("--suffix",)), "mv": ("S", ("--suffix",)),
                 "install": ("Smog", ("--suffix", "--strip-program", "--mode", "--owner", "--group"))}
GIT_CHANGES = {"add", "am", "apply", "checkout", "cherry-pick", "clean", "clone", "commit", "fetch", "gc", "init", "merge", "mv", "pull",
               "push", "rebase", "reset", "restore", "revert", "rm", "switch", "update-index", "update-ref"}
# Subcommands of git that read or change by their next word: the words that read. An absent word reads.
GIT_BY_WORD = {"stash": {"list", "show"}, "worktree": {"list"}, "submodule": {"status", "summary"}, "notes": {"list", "show"},
               "remote": {"-v", "--verbose", "show", "get-url"}, "reflog": {"show", "exists"}}
GIT_LISTS = ("-l", "--list", "--contains", "--no-contains", "--merged", "--no-merged", "--points-at", "--get", "-n")
GIT_LIST_CHANGES = re.compile(r"-[dDmMcCfuae]|--(delete|move|copy|force|set-upstream.*|unset.*|edit.*|add|replace-all|remove-.*|rename-.*)")


class Late(Exception):
    """The verdict took too long. No OSError, which the reading of a path catches."""


class Op(str):
    """An operator of the shell, apart from a quoted word with the same text."""


class Bare(str):
    """A word that is one variable without quotes: the shell splits its value at the spaces."""


class Sub(str):
    """The command inside `$( )` or backticks of the word before it."""


# ---------------------------------------------------------------- reading a command


def backtick(text: str, i: int) -> int:
    """The index of the backtick that closes the one before index i, or the end of the text."""
    while i < len(text) and text[i] != "`":
        i += 2 if text[i] == "\\" else 1
    return min(i, len(text))


def closing(text: str, i: int) -> int:
    """The index of the parenthesis that closes the one before index i, or the end of the text."""
    depth, quote, ends = 1, "", []
    while i < len(text):
        c = text[i]
        if quote in ("'", "$'"):
            if c == "\\" and quote == "$'":
                i += 1
            elif c == "'":
                quote = ""
        elif c == "\\":
            i += 1
        elif text.startswith("$(", i):
            i = closing(text, i + 2)
        elif c == "`":
            i = backtick(text, i + 1)
        elif quote:
            quote = "" if c == '"' else quote
        elif text.startswith("$'", i):
            quote, i = "$'", i + 1
        elif c in "'\"":
            quote = c
        elif c == "#" and (i == 0 or text[i - 1] in " \t\n;("):
            end = text.find("\n", i)
            i = len(text) if end < 0 else end
            continue
        elif text.startswith("<<", i):
            m = HEREDOC.match(text, i)
            ends += [m] if m else []
            i = m.end() if m else i + (3 if text.startswith("<<<", i) else 2)
            continue
        elif c == "\n" and ends:
            i = skip_bodies(text, i + 1, ends)[0]
            ends = []
            continue
        elif c in "()":
            depth += 1 if c == "(" else -1
            if depth == 0:
                return i
        i += 1
    return len(text)


def skip_bodies(text: str, i: int, ends: list[re.Match]) -> tuple[int, list[str]]:
    """The index after the here-document bodies that start at index i, and the bodies that the shell expands. A body without its end
    line is not skipped, so its lines are judged as commands."""
    expanded = []
    for m in ends:
        start = i
        while True:
            if i >= len(text):
                return start, expanded
            stop = text.find("\n", i)
            stop = len(text) if stop < 0 else stop
            line = text[i:stop]
            if (line.lstrip("\t") if m.group(0).startswith("<<-") else line) == m.group(2):
                break
            i = stop + 1
        if not m.group(1):
            expanded.append(text[start:i])
        i = min(stop + 1, len(text))
    return i, expanded


def arithmetic(text: str, i: int) -> int:
    """The index after the `))` of the arithmetic whose `((` ends before index i, or 0 when the text there is a subshell."""
    end = closing(text, i - 1)
    return end + 1 if end < len(text) and closing(text, i) == end - 1 else 0


def substitutions(text: str) -> list[Sub]:
    """The commands inside `$( )` and backticks of an arithmetic or a here-document body, where quotes have no meaning."""
    out, i = [], 0
    while i < len(text):
        if text[i] == "\\":
            i += 2
        elif text.startswith("$((", i) and (end := arithmetic(text, i + 3)):
            out += substitutions(text[i + 3:end - 2])
            i = end
        elif text.startswith("$(", i) or text[i] == "`":
            start = i + (1 if text[i] == "`" else 2)
            end = backtick(text, start) if text[i] == "`" else closing(text, start)
            out.append(Sub(text[start:end].replace("\\`", "`") if text[i] == "`" else text[start:end]))
            i = end + 1
        else:
            i += 1
    return out


def tokens(command: str) -> list[str]:
    """The words, operators and inner commands of a command. An unbalanced quote runs to the end of the text."""
    text = command
    out: list[str] = []
    word: list[str] | None = None
    subs: list[Sub] = []
    ends: list[re.Match] = []
    quote, i, test, quoted, lead = "", 0, False, False, 0
    # For each open parenthesis, whether it belongs to an argument: `<( )`, an array or a pattern. The `)` of a case pattern without
    # its `(` closes the parenthesis around the case here, so a `[[` right behind it is read as a word.
    argument: list[bool] = []
    closed = False  # whether the last operator closed such a one, so that no command starts behind it

    def put(piece: str) -> None:
        nonlocal word
        if word is None:
            word = []
        word.append(piece)

    def flush() -> None:
        nonlocal word, test, quoted, lead
        if word is not None:
            # a command starts here: at the start, after an operator that is no redirection, or after a keyword that starts one itself
            first = len(out) == lead or (isinstance(out[-1], Op) and not (closed and out[-1] == ")") and (
                out[-1].endswith("(") or not set("<>") & set(out[-1])))
            text_ = "".join(word)
            out.append(Bare(text_) if not quoted and VAR.fullmatch(text_) else text_)
            if first and not quoted and out[-1] in KEYWORDS:
                lead = len(out)
            test = (out[-1] == "[[" and first and not quoted) or (test and out[-1] != "]]")
        quoted = False
        out.extend(subs)
        subs.clear()
        word = None

    while i < len(text):
        c = text[i]
        if quote in ("'", "$'"):
            if c == "'":
                quote = ""
            elif c == "\\" and quote == "$'" and i + 1 < len(text):
                i += 1
                put(text[i])
            else:
                put(c)
            i += 1
            continue
        if text.startswith("\\\n", i):  # a line that goes on; a comment and a here-document body do not
            i += 2
            continue
        if c == "\\" and i + 1 < len(text):
            put(text[i + 1])
            quoted = True
            i += 2
            continue
        head = 3 if text.startswith("$((", i) else 2 if word is None and not quote and text.startswith("((", i) else 0
        end = arithmetic(text, i + head) if head else 0
        if end:
            put(text[i:end])
            subs += substitutions(text[i + head:end - 2])
            i = end
            continue
        if text.startswith("$(", i) or c == "`":
            start = i + (1 if c == "`" else 2)
            end = backtick(text, start) if c == "`" else closing(text, start)
            subs.append(Sub(text[start:end].replace("\\`", "`") if c == "`" else text[start:end]))
            put(text[i:end + 1])
            i = end + 1
            continue
        if quote:
            if c == quote:
                quote = ""
            else:
                put(c)
            i += 1
            continue
        if c in "'\"" or text.startswith("$'", i):
            quote = "$'" if c == "$" else c
            put("")
            quoted = True
            i += len(quote)
            continue
        if c in " \t\r":
            flush()
            i += 1
            continue
        if c == "#" and word is None:
            end = text.find("\n", i)
            i = len(text) if end < 0 else end
            continue
        op = next((o for o in OPERATORS if text.startswith(o, i)), None) if c in "&|;<>()\n" else None
        if op and test and c in "<>();\n":
            flush()
            test = test and c not in ";\n"
        if op and test and c in "<>()" and not text.startswith(("<(", ">("), i):
            flush()
            out.append(c)  # a comparison or a group inside [[ ]]
            i += 1
            continue
        if op:
            if op[0] in "<>" and word is not None and "".join(word).isdigit():
                word = None  # the file descriptor of a redirection
            flush()
            if op == "(":
                negation = text[i - 1:i] == "!" and lead == len(out)  # `!(cmd)` where a command starts
                argument.append(i > 0 and text[i - 1] in "<>=?*+@!" and not negation)
            closed = op == ")" and bool(argument) and argument.pop()
            out.append(Op(op))
            m = HEREDOC.match(text, i) if op == "<<" else None
            i += len(op)
            if m:
                ends.append(m)
            elif op == "\n" and ends:
                i, bodies = skip_bodies(text, i, ends)
                ends = []
                for body in bodies:
                    out.extend(substitutions(body))
            continue
        put(c)
        i += 1
    flush()
    return out


@functools.lru_cache(maxsize=None)
def resolved(path: str, cwd: Path) -> Path | None:
    try:
        return (cwd / os.path.expanduser(path)).resolve()
    except (OSError, ValueError, RuntimeError):
        return None


@functools.lru_cache(maxsize=None)
def ignores_case() -> bool:
    """True when the file system of the harness takes `EXAMPLES` for `examples`, as the one of macOS does by default."""
    try:
        return os.path.samefile(__file__, os.path.join(os.path.dirname(os.path.abspath(__file__)), "GUARD.PY"))
    except OSError:
        return False


def folded(path: Path) -> Path:
    """The path in the one form that such a file system compares; that of macOS takes composed and decomposed letters as one too."""
    return Path(unicodedata.normalize("NFC", str(path)).casefold()) if ignores_case() else path


def within(path: Path, place: Path) -> bool:
    """True when the path is the place or lies below it."""
    path, place = folded(path), folded(place)
    return path == place or place in path.parents


def under(path: str, root: Path, cwd: Path) -> bool:
    full = resolved(path, cwd)
    if full is None:
        return False
    if "*" not in root.name:
        return within(full, resolved(str(root), root))
    # A pattern: the path as written or as resolved goes through an entry with such a name, or leads into one that is a link.
    places = {root.parent, resolved(str(root.parent), root.parent)}
    for p in (full, Path(os.path.normpath(cwd / os.path.expanduser(path)))):
        for place in places:
            low, base = folded(p), folded(place)
            if low != base and within(p, place) and fnmatch.fnmatchcase(low.relative_to(base).parts[0], folded(Path(root.name)).name):
                return True
    return any(within(full, entry) for entry in entries(root))


@functools.lru_cache(maxsize=None)
def entries(root: Path) -> tuple[Path, ...]:
    """Where the entries of a root pattern lead."""
    try:
        return tuple(e.resolve() for e in root.parent.iterdir() if fnmatch.fnmatchcase(folded(Path(e.name)).name, folded(Path(root.name)).name))
    except (OSError, RuntimeError):
        return ()


def temp_path(m: re.Match) -> str:
    """The path that `$(mktemp ...)` makes when it surely lies where its words say, else the text as it stands."""
    args = m.group(1).replace('"', "").replace("'", "").split()
    places = [w for w in args if not w.startswith("-")]
    if any(w.startswith(("-p", "--tmpdir=", "--suffix")) or "$" in w for w in args) or len(places) > 1:
        return m.group(0)
    if places and not places[0].startswith("/"):
        return "/tmp/mktemp" if "/" not in places[0] and any(re.fullmatch(r"-[dqu]*t", w) for w in args) else m.group(0)
    return places[0] if places else "/tmp/mktemp"


def segments(command: str, project_dir: Path, cwd: Path, env: dict[str, str],
             away: bool = False, sure: bool = True) -> list[tuple[list[str], Path, dict, bool]]:
    """The segments of a command, each with its working directory, the values of the loop variables around it and whether it surely
    runs `away`: after a `cd` to a written path outside the project that `&&` joins, so that it does not run when the `cd` failed.
    Its variables are written out and its leading keywords removed. `away` tells the same of the directory the command starts in,
    and `sure` whether that directory is known for certain."""
    out: list[tuple[list[str], Path, dict, bool]] = []
    moved = False  # the list that `&&` joins holds a command that may change the directory
    last = ""  # the separator before the segment
    loops: dict[str, list[str]] = {}
    pushed: list[Path] = []
    before = cwd
    stack: list[Path] = []
    seg: list[str] = []
    inner: list[str] = []
    here = cwd

    def known(m: re.Match) -> str:
        name = m.group(1) or m.group(3)
        # Only a name read from the environment is known to be unset, so only there the default counts.
        default = m.group(2) if m.group(2) is not None and name in KNOWN_ENV else m.group(0)
        return str(here) if name == "PWD" else env.get(name) or default

    def value(word: str) -> str:
        word = VAR.sub(known, word)
        word = re.sub(r"\$\(\s*pwd\s*\)", lambda _: str(here), word)
        word = re.sub(r"\$\(\s*git rev-parse --show-toplevel(?:\s+2>\s*/dev/null)?\s*\)", lambda _: str(project_dir), word)
        word = re.sub(r"\$\(\s*mktemp\b([^()`;&|<>\n]*)\)", temp_path, word)
        if len(word) > LONGEST:
            raise ValueError("a value is too long")
        return word

    def close(after: str) -> None:
        nonlocal seg, inner, here, before, away, sure, moved, last
        raw = list(seg)
        while seg and not isinstance(seg[0], Op) and seg[0] in KEYWORDS:
            seg = seg[1:]
        # The output of a substitution is unknown, so a value that holds one stays one word. The list of a
        # `for` stays whole too, so that a loop over a list of several words that reads passes; a write by its variable is then not seen
        # as one into a root, a contrived form that a guard against slips accepts. Each split word is read once more, so a value that names another variable counts as
        # that one's value too: a refusal there is too careful, never too lax.
        whole, seg = seg, []
        for w in whole:
            known_ = value(w) if isinstance(w, Bare) and whole[0] != "for" else ""
            seg += [w] if not known_ or "$(" in known_ or "`" in known_ else known_.split()
        leading = True
        for i, w in enumerate(seg):
            if isinstance(w, Op):
                leading = False
                continue
            seg[i] = w = value(w)
            m = ASSIGN.match(w)
            leading = leading and bool(m or w in DECLARERS or (w.startswith("-") and seg[0] in DECLARERS))
            if m and leading:
                env[m.group(1)] = m.group(2)
                loops.pop(m.group(1), None)
        if seg[:1] == ["for"] and seg[2:3] == ["in"]:
            env.pop(seg[1], None)
            loops[seg[1]] = seg[3:]
        if seg:
            out.append((seg, here, dict(loops), away))
        # What a substitution prints is used by the command around it, so where that one leads back, the words inside do too.
        inside = away and bool(inner) and not leads_back([w for w in seg if "$(" not in w and "`" not in w], project_dir, here)
        for command_ in inner:
            out.extend(segments(command_, project_dir, here, dict(env), inside, sure))
        plain = command_of(unwrap(seg))
        taken = plain[1:] if plain[:1] and plain[0] in ("read", "unset", "mapfile", "readarray") else (
            plain[2:3] if plain[:2] == ["printf", "-v"] else [])
        for name in taken:  # the command gives these names a value that the guard does not know
            env.pop(name, None)
            loops.pop(name, None)
        if plain[:1] == ["popd"]:
            before, here = here, pushed.pop() if pushed else here
        elif plain and plain[0] in ("cd", "pushd"):
            target = next((w for w in plain[1:] if w == "-" or not w.startswith("-")), str(Path.home()))
            if plain[0] == "pushd":
                pushed.append(here)
            if target == "-":
                before, here = here, before
            elif "$" not in target and "`" not in target:
                before, here = here, Path(os.path.normpath(here / os.path.expanduser(target)))
        if any(w in ("cd", "pushd", "popd") for w in seg) or plain[:1] and plain[0] in ("eval", "source", "."):
            moved = True
            sure = after == "&&" and last in ("", "&&", ";", "&", "(", "\n") and written_cd(raw, sure, env)
            away = sure and not under(str(here), project_dir, here) and not within(here, project_dir)
        if after != "&&":
            sure = sure and not moved  # the `cd` may have failed, and this separator goes on all the same
            away, moved = away and sure, False
        seg, inner, last = [], [], after

    for w in tokens(command):
        if isinstance(w, Sub):
            inner.append(w)
        elif isinstance(w, Op) and w in SEPARATORS:
            if w == "\n" and last in ("&&", "||", "|", "|&") and not seg and not inner:
                continue  # the list goes on in the next line
            close(w)
            if w == "(":
                stack.append(here)
            elif w == ")" and stack:
                here = stack.pop()
                sure = away = False
        else:
            seg.append(w)
    close("")
    return out


def written_cd(seg: list[str], sure: bool, env: dict[str, str]) -> bool:
    """True when the segment as written is `cd <path>` and no more, and the path alone says where it leads. `sure` tells whether the
    directory before it is known, which a relative path needs."""
    if len(seg) != 2 or seg[0] != "cd" or isinstance(seg[1], Op) or UNWRITTEN.search(seg[1]) or seg[1][:1] in ("", "-"):
        return False
    if seg[1].startswith("~"):
        return (seg[1] == "~" or seg[1].startswith("~/")) and env.get("HOME") == str(Path.home())
    return seg[1].startswith("/") or (sure and not env.get("CDPATH"))


def command_of(seg: list[str]) -> list[str]:
    """The segment from its command word on, without the leading assignments."""
    while seg and ASSIGN.match(seg[0]):
        seg = seg[1:]
    return seg


def redirect_targets(seg: list[str]) -> list[str]:
    """The files a segment redirects into; a file descriptor and /dev/null are none."""
    out = []
    for i, w in enumerate(seg):
        if isinstance(w, Op) and w in REDIRECTS and i + 1 < len(seg):
            t = seg[i + 1]
            if t != "/dev/null" and not (w == ">&" and re.fullmatch(r"\d+-?|-", t)):
                out.append(t)
    return out


def without_redirects(seg: list[str]) -> list[str]:
    return [w for i, w in enumerate(seg) if not isinstance(w, Op) and not (i and isinstance(seg[i - 1], Op))]


# ---------------------------------------------------------------- the read-only roots


def roots(project_dir: Path) -> list[Path]:
    """The protected roots."""
    return [Path(os.path.normpath(project_dir / os.path.expanduser(name))) for name in GUARD_ROOTS]


def program(word: str, project_dir: Path, here: Path) -> bool:
    """True when the word is the path of a program that may run inside a root. The path is not resolved: an entry may be a link."""
    if "/" not in word or "$" in word or "`" in word:
        return False
    parts = Path(os.path.normpath(here / os.path.expanduser(word))).parts
    for pattern in GUARD_PROGRAMS:
        want = Path(os.path.normpath(project_dir / os.path.expanduser(pattern))).parts
        if len(parts) == len(want) and all(fnmatch.fnmatchcase(a, b) for a, b in zip(parts, want)):
            return True
    return False


def without_program_dirs(seg: list[str], project_dir: Path, here: Path) -> list[str]:
    """The segment without the leading assignments `NAME=<directory of programs that may run>`: they name a root and touch nothing."""
    lead = len(seg) - len(command_of(seg))
    return [w for i, w in enumerate(seg)
            if i >= lead or ":" in w or not program(ASSIGN.match(w).group(2).rstrip("/") + "/x", project_dir, here)]


def leads_back(seg: list[str], project_dir: Path, here: Path) -> bool:
    """True when a word of a segment that runs outside the project may lead into it, as the target of `git -C` or `tar -C` does, or
    names a directory above it, as that of `find` does. The other words then count from the project too. An expansion or a pattern may
    lead anywhere it can reach, and a path may stand glued to an option or behind `=`, `:` or `,`."""
    for word in seg:
        if isinstance(word, Op):
            continue
        glued = {word[2:], word[word.find("/"):] if "/" in word else ""} if word.startswith("-") else set()
        for part in {word, *re.split("[=:,]", word)} | glued:
            if EXPANSION.search(part) or (part.startswith("~") and part != "~" and not part.startswith("~/")):
                return True
            written = re.split(r"[*?\[{]", part)[0]
            above = here / os.path.expanduser(part)
            if part and written == part and (under(part, project_dir, here) or under(str(project_dir), above, here)):
                return True
            if written != part and under(str(project_dir), here / os.path.expanduser(written[:written.rfind("/") + 1] or "."), here):
                return True
    return False


def names(word: str, root: Path, bases: tuple[Path, ...]) -> bool:
    """True when the word, or a part of it after `=`, is a path of the root from one of the bases."""
    if any(c.isspace() for c in word):
        return False
    return any(part and under(part, root, base) for part in {word, *word.split("=")} for base in bases)


def pruned(seg: list[str], i: int) -> bool:
    """True when the `find` test before index i leads to a `-prune`: directly, or as one of the alternatives of a group in brackets.
    Without the brackets a `-prune` after `-o` belongs to the last alternative alone."""
    if seg[i:i + 1] == ["-prune"]:
        return True
    while seg[i:i + 1] and seg[i] in ("-o", "-or") and seg[i + 1:i + 2] and seg[i + 1] in FIND_PATHS + ("-name", "-iname"):
        i += 3
    return seg[i:i + 2] == [")", "-prune"]


def without_exclusions(seg: list[str]) -> list[str]:
    """The segment without the patterns that keep paths out of a command: they name a root in order to leave it alone."""
    base = os.path.basename(next(iter(command_of(unwrap(seg))), ""))
    out = []
    for i, w in enumerate(seg):
        last, two = seg[i - 1] if i else "", seg[i - 2] if i > 1 else ""
        if base == "find" and last in FIND_PATHS and (two in ("!", "-not") or pruned(seg, i + 1)):
            continue
        if base in ("tar", "rsync", "grep", "rg", "du", "diff", "tree") and "--delete-excluded" not in seg and (
                last in ("--exclude", "--exclude-dir") or w.startswith(("--exclude=", "--exclude-dir="))):
            continue
        out.append(w)
    return out


def unresolved_target(seg: list[str]) -> bool:
    """True when the target of `git -C`, `cd` or `pushd` holds an expansion the guard cannot resolve."""
    seg = command_of(unwrap(seg))
    if not seg:
        return False
    base, rest = os.path.basename(seg[0]), seg[1:]
    if base == "git" and "-C" in rest and rest.index("-C") + 1 < len(rest):
        target = rest[rest.index("-C") + 1]
    elif base in ("cd", "pushd"):
        target = next((w for w in rest if not w.startswith("-")), "")
    else:
        return False
    return "$" in target or "`" in target


def git_write(env: list[str], rest: list[str], sub: int) -> str | None:
    """The reason why a read subcommand of git writes a file or runs a helper, else None. `-c` and `--config-env` count only as
    options of git before the subcommand at index `sub` of `rest`; after it, `-c` is the combined format of `git diff`, a read."""
    bad = [w for w in rest[sub + 1:] if w in GIT_WRITES or w.startswith("--output=")]
    if rest[sub] == "grep":
        bad += [w for w in rest[sub + 1:] if w.startswith(("-O", "--open-files-in-pager"))]
    bad += [w for w in rest[:sub] if w in ("-c", "--config-env") or w.startswith("--config-env=")]
    bad += [w.split("=")[0] + "=" for w in env if w.startswith(GIT_ENV)]
    return f"`git {rest[sub]}` with {', '.join(bad)} writes a file or runs a helper" if bad else None


def unwrap(seg: list[str]) -> list[str]:
    """The segment without the commands that only start another one: `timeout 60 x` reads as `x`. Assignments of `env` stay in front."""
    lead: list[str] = []
    while True:
        rest = command_of(seg)
        lead += seg[:len(seg) - len(rest)]
        base = os.path.basename(rest[0]) if rest else ""
        if base not in PREFIXES or not rest[1:]:
            return lead + rest
        if base == "command" and rest[1] in ("-v", "-V"):
            return lead + ["which"] + rest[2:]
        seg = rest[1:]
        while seg and seg[0].startswith("-"):
            if base == "timeout" and seg[0].startswith(("--signal=", "--kill-after=")):
                seg = seg[1:]
                continue
            if seg[0] not in PREFIXES[base]:
                return lead + rest  # an option that is not known: the command stays as it is
            seg = seg[PREFIXES[base][seg[0]]:]
        if base == "timeout":
            seg = seg[1:]


def segment_ok(seg: list[str], in_root, may_run=lambda word: False) -> str | None:
    """None when the segment is a read of the protected root or runs a program that may run there, else the reason. `in_root` tells
    whether a word names the root, and `may_run` whether the command word is such a program."""
    into = redirect_targets(seg)
    seg = unwrap(without_redirects(seg))
    runs = bool(command_of(seg)) and may_run(command_of(seg)[0])
    if any(in_root(t) for t in into) if runs else into:
        return "a redirection writes a file in a segment that names a protected root"
    env = seg[:len(seg) - len(command_of(seg))]
    seg = command_of(seg)
    if not seg or (seg[0] in DECLARERS and all(ASSIGN.match(w) or w.startswith("-") for w in seg[1:])):
        return None
    if runs:
        bad = [w.split("=")[0] + "=" for w in env if w.startswith(("PATH=",) + LOADERS)]
        return f"{', '.join(bad)} changes what the program runs" if bad else None
    base = os.path.basename(seg[0])
    if base in ("cd", "pushd"):
        return "a cd into a protected root hides it from this guard; use `git -C <root>` or absolute paths"
    if base == "git":
        rest = seg[1:]
        if "-C" not in rest or rest.index("-C") + 1 >= len(rest):
            return "git runs on a protected root only as `git -C <root> <read subcommand>`"
        after = rest[rest.index("-C") + 2:]
        if after[:2] == ["--no-optional-locks", "status"]:
            return None
        while after and after[0].startswith("-"):
            after = after[1:]
        if after and after[0] in GIT_READ:
            return git_write(env, rest, len(rest) - len(after))
        return f"`git {after[0] if after else ''}` is not a read subcommand ({', '.join(sorted(GIT_READ))})"
    if base == "sed":
        if "-n" in seg and not any(re.match(r"-[nErsuz]*i", w) or w.startswith("--in-place") for w in seg):
            return None
        return "sed reads a protected root only as `sed -n` without -i"
    if base == "find":
        bad = FIND_WRITES.intersection(seg)
        return f"find with {', '.join(sorted(bad))} acts on a protected root" if bad else None
    if base == "tree" and any(re.match(r"-[a-zA-Z]*o", w) for w in seg):
        return "tree with -o writes a file"
    if base in READERS:
        return None
    if base == "cp":
        into = written_files("cp", seg[1:])
        return "the destination of cp is under a protected root" if any(in_root(t) for t in into) else None
    return f"`{base}` is not a read command for a protected root"


# ---------------------------------------------------------------- the boundary of the interpreter


def takes_value(word: str, letters: str, names_: tuple[str, ...]) -> bool:
    """True when the next word is the value of this option: a cluster that ends with one of the letters, or a long name, shortened or
    not. `--strip` of install is an option of its own."""
    return bool(re.fullmatch(rf"-[^\W\dSgmot]*[{letters}]", word)) or (
        len(word) > 2 and word != "--strip" and any(name.startswith(word) for name in names_))


def written_files(base: str, args: list[str]) -> list[str]:
    """The files that a command writes by its arguments."""
    into: list[str] = []
    operands: list[str] = []
    script = False
    if base == "find":
        starts = list(itertools.takewhile(lambda w: not w.startswith(("-", "!", "(")), args)) or ["."]
        for i, w in enumerate(args):
            if w == "-delete":
                into += starts
            elif w.startswith(("-fprint", "-fls")):
                into += args[i + 1:i + 2]
            elif w in ("-exec", "-execdir", "-ok", "-okdir") and i + 1 < len(args):
                inner = list(itertools.takewhile(lambda x: x not in (";", "+"), args[i + 2:]))
                for start in starts:
                    into += written_files(os.path.basename(args[i + 1]), [x.replace("{}", start) for x in inner])
        return into
    i, options = 0, True
    while i < len(args):
        w = args[i]
        nxt = args[i + 1:i + 2]
        i += 1
        if options and w == "--":
            options = False
        elif not options or not w.startswith("-") or w == "-":
            operands.append(w)
        elif base == "chmod" and re.fullmatch(r"-[rwxXstugo]+", w):
            operands.append(w)  # a mode
        elif base in TARGET_OPTION and re.fullmatch(r"-[^\W\dSgmot]*t", w):
            into, i = into + nxt, i + 1  # the letters S, g, m and o take the rest as their value, so a `t` behind them is none
        elif base in TARGET_OPTION and re.match(r"-[^\W\dSgmot]*t.", w):
            into.append(re.sub(r"^-[^\W\dSgmot]*t", "", w))
        elif base in TARGET_OPTION and len(w) > 2 and "--target-directory".startswith(w.split("=")[0]):  # getopt takes a shortened name
            into, i = (into + [w.split("=", 1)[1]], i) if "=" in w else (into + nxt, i + 1)
        elif base in TARGET_OPTION and takes_value(w, *TARGET_OPTION[base]):
            i += 1
        elif base == "sort" and (w.startswith("-o") or w.startswith("--output")):
            into += [w.split("=", 1)[1]] if "=" in w else [w[2:]] if w[2:] and w[1] != "-" else nxt
        elif w in OPTION_VALUES.get(base, ()) or (base == "perl" and re.fullmatch(r"-[a-zA-Z0-9]*[eE]", w)):
            script, i = True, i + 1
        elif w.startswith(("--expression=", "--file=")):
            script = True
    if base in ("sed", "perl"):
        inplace = any(re.match(r"-[a-zA-Z0-9]*i", w) or w.startswith("--in-place") for w in args if not w.startswith("--expression"))
        return (operands if script else operands[1:]) if inplace else []
    if base == "dd":
        return [w[3:] for w in operands if w.startswith("of=")]
    if base in MODE_FIRST and not any(w.startswith("--reference") for w in args):
        operands = operands[1:]
    if base in WRITERS:
        return into + operands
    if base in WRITERS_LAST:
        return into or operands[-1:]
    return into


def git_change(words: list[str]) -> str | None:
    """The git subcommand of the words after `git` when it changes a repository, else None."""
    while words and words[0].startswith("-"):
        words = words[2:] if words[0] in ("-C", "-c", "--git-dir", "--work-tree") else words[1:]
    if not words:
        return None
    sub, args = words[0], words[1:]
    if sub in GIT_CHANGES:
        return sub
    if sub in GIT_BY_WORD:
        return f"{sub} {args[0]}" if args and args[0] not in GIT_BY_WORD[sub] else None if args or sub != "stash" else sub
    if sub in ("branch", "tag", "replace", "config"):
        plain = [w for w in args if not w.startswith("-")]
        if (args[:1] in (["get"], ["list"]) and sub == "config" or any(w.startswith(GIT_LISTS) for w in args)) and not any(re.fullmatch(r"-[dDmMfu]|--(delete|unset.*)", w) for w in args):
            return None
        if any(GIT_LIST_CHANGES.fullmatch(w) for w in args if not (sub == "branch" and w == "-a")) or len(plain) > (sub == "config"):
            return sub
    return None


def loop_values(path: str, loops: dict[str, list[str]]) -> list[str]:
    """The paths that a path with loop variables stands for; the path itself when they are too many to judge."""
    out = [path]
    for name, items in loops.items():
        form = re.compile(r"\$(?:\{%s\}|%s(?![A-Za-z0-9_]))" % (name, name))
        if any(form.search(p) for p in out):
            out = [form.sub(lambda _: item, p) for p in out for item in items]
            if len(out) > 1000:
                return [path]
    return out


def interpreter_segment(seg: list[str], project_dir: Path, here: Path, loops: dict[str, list[str]]) -> str | None:
    """The reason why a segment leaves the write boundary of the interpreter, else None (R-04)."""
    targets = redirect_targets(seg)
    seg = command_of(unwrap(without_redirects(seg)))
    base = os.path.basename(seg[0]) if seg else ""
    if base == "git":
        change = git_change(seg[1:])
        if change:
            return f"`git {change}` changes a repository, and the orchestrator is the only git writer"
    for t in targets + written_files(base, seg[1:]):
        if not all(interpreter_may_write(p, project_dir, here) for p in loop_values(t, loops)):
            return f"`{base or '>'}` writes {t}"
    return None


def interpreter_may_write(path: str, project_dir: Path, cwd: Path) -> bool:
    """True when the path lies outside the project or inside the write boundary of the interpreter."""
    return path == "/dev/null" or not under(path, project_dir, cwd) or any(
        under(path, project_dir / place, cwd) for place in INTERPRETER_WRITES)


# ---------------------------------------------------------------- the decision


def decide(event: dict, project_dir: Path, role: str = "") -> str | None:
    tool = event.get("tool_name", "")
    data = event.get("tool_input") or {}
    cwd = Path(event.get("cwd") or project_dir)
    if tool in ("Edit", "Write", "NotebookEdit", "MultiEdit"):
        path = data.get("file_path") or data.get("notebook_path") or ""
        for root in roots(project_dir):
            if path and under(path, root, cwd):
                return f"{root.name}/ holds read-only references (R-06): no file there is written"
        if role == "interpreter" and path and not interpreter_may_write(path, project_dir, cwd):
            return f"{path} lies outside the write boundary of the interpreter (R-04): {INTERPRETER_FORM}"
        return None
    if tool != "Bash":
        return None
    env = {**{k: v for k, v in os.environ.items() if v}, "HOME": str(Path.home()), "CLAUDE_PROJECT_DIR": str(project_dir)}
    protected = roots(project_dir)
    command = data.get("command", "")
    if len(command) > LONGEST:
        return f"the guard reads no command above {LONGEST} characters (R-06); write the text into a file with the Write tool"
    resolved.cache_clear()
    entries.cache_clear()
    loaded = ""
    for seg, here, loops, away in segments(command, project_dir, cwd, env):
        plain = command_of(unwrap(without_redirects(seg)))
        writes = redirect_targets(seg) + (written_files(os.path.basename(plain[0]), plain[1:]) if plain else [])
        for root in protected:
            # a written file counts with spaces in its name too, and so does a directory above a root that rm takes away
            for t in writes:
                if under(t, root, here):
                    return f"{root.name}/ holds read-only references (R-06): the command writes {t}"
                if plain and os.path.basename(plain[0]) == "rm" and under(str(root.parent), Path(os.path.normpath(here / os.path.expanduser(t))), here):
                    return f"{root.name}/ holds read-only references (R-06): the command removes the directory above it"
        if loaded and plain and program(plain[0], project_dir, here):
            return f"{loaded}= changes what the program in a read-only root runs (R-06)"
        if seg[0] in DECLARERS or not command_of(seg):  # an assignment in front of a command ends with it
            loaded = next((w.split("=")[0] for w in seg if ASSIGN.match(w) and w.startswith(LOADERS)), loaded)
        why = segment_ok(seg, lambda _: True) if protected and unresolved_target(seg) else None
        if why:
            return ("the target of this command holds an expansion that the guard cannot resolve, so it counts as a read-only root "
                    f"(R-06): {why}")
        # A relative word counts from the project too, since the guard may judge the working directory wrongly, but not where it is sure.
        git_elsewhere = env.get("GIT_DIR") or env.get("GIT_WORK_TREE")
        bases = (here,) if away and not git_elsewhere and not leads_back(seg, project_dir, here) else (here, project_dir)
        for root in protected:
            def in_root(word: str) -> bool:
                return names(word, root, bases)
            # every command that runs inside the root acts on it
            judged = without_program_dirs(without_exclusions(seg), project_dir, here)
            if under(str(here), root, here) or any(in_root(w) for w in judged if not isinstance(w, Op)):
                why = segment_ok(seg, in_root, lambda w: program(w, project_dir, here))
                if why:
                    return f"{root.name}/ holds read-only references (R-06): {why}"
        why = interpreter_segment(seg, project_dir, here, loops) if role == "interpreter" else None
        if why:
            return f"{why} (R-04): {INTERPRETER_FORM}"
    return None


def main() -> int:
    try:
        event = json.loads(sys.stdin.buffer.read().decode("utf-8", errors="replace"))
    except json.JSONDecodeError:
        return 0
    project_dir = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
    if VALUES_ERROR:
        why = (f"harness/scripts/project_values.py does not load ({VALUES_ERROR}), so the read-only roots are unknown (R-06); "
               "the user restores the file from a terminal")
    else:
        def late(*_) -> None:
            raise Late(f"no verdict in {SECONDS} s")
        signal.signal(signal.SIGALRM, late)  # the client lets a call pass whose hook runs over its limit
        signal.alarm(SECONDS)
        try:
            why = decide(event, project_dir, os.environ.get("HARNESS_ROLE", ""))
        except Exception as exc:  # a crash would let the call pass
            why = f"the guard cannot read this command ({type(exc).__name__}: {exc}); write it in a simpler form"
        signal.alarm(0)
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": why}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
