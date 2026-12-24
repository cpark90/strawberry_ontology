#!/usr/bin/env python3
"""What the bash scripts of the harness ask of the operating system, with one answer on Linux, WSL2 and macOS (D63-b, D64-a). Linux means
the distributions with glibc (D66-a); this file and the scripts need nothing of glibc itself.

The scripts need no more than bash 3.2 and python3 from 3.8: this file stands in for `flock`, `timeout`, the GNU forms of `stat`, `date`
and `realpath`, and for `/proc`, which macOS lacks. lib.sh starts it as `platform_tools`. Its name is not `platform.py`, since that would
hide the module `platform` of the standard library from the checkers beside it.

  lock <fd> [wait]              an exclusive flock(2) on a descriptor that the caller opened. The lock belongs to the open file, so it lasts
                                as long as the caller holds the descriptor, after this program has ended. 0 taken / 75 held by another, a
                                code that python3 never ends with when it fails itself
  ring <pipe>...                one byte into each named pipe, never blocking; with no reader the byte is dropped
  argument-after <pid> <name>   the argument that follows the program or script <name> on the command line of a process; 1 when none
  session <root> <role>         the client session of a role at a project root: `alive (pid N)`, `none`, or `unknown` when nothing tells
  seconds <time> <file>         an ISO 8601 time as seconds since 1970, or the change time of the file when it does not parse
  mtime <path>...               the newest change time of the paths that exist; 1 when there is none
  realpath <path>               the path without links; it need not exist
  load <proc>                   `cores`, `load`, `available` (KiB) and `pressure` lines, each only when it can be read
  processes <proc>              for cleanup.sh: `H <path>` for each open file and `I <id>` for each session that a process names. Nothing
                                without <proc>: what macOS shows of a process does not prove that a session has ended
  transcripts <projects> <root> <base>
                                for cleanup.sh: `S <session>` for a session of this project, `D <number> <session>` for each session of a
                                scratch directory that only sessions of this project record

A process is read from HARNESS_PROC [/proc] and, where that directory does not exist, from `ps` and `lsof`, which macOS brings.
Exit codes: 0 / 1 and 75 as named above / 2 usage / 3 the system refused.
"""
from __future__ import annotations

import errno
import fcntl
import json
import os
import re
import stat
import subprocess
import sys
from datetime import datetime

PROC = os.environ.get("HARNESS_PROC") or "/proc"
HELD = 75


def say(text: str) -> None:
    """Prints a line with the bytes that the system gave: a path need not be text of the present locale."""
    sys.stdout.buffer.write(os.fsencode(text) + b"\n")


def same(a: str, b: str) -> bool:
    """True when two paths lead to one place, whatever their links and, where the file system ignores it, their case."""
    try:
        return os.path.samefile(a, b)
    except OSError:
        return os.path.realpath(a) == os.path.realpath(b)


def output(*command: str) -> str | None:
    """The output of a system command, or None when it is missing or fails."""
    try:
        r = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=8,
                           env=dict(os.environ, LC_ALL="C"))
    except (OSError, subprocess.TimeoutExpired):
        return None
    return os.fsdecode(r.stdout) if r.returncode == 0 else None


def read(*parts: str) -> str:
    """The text of a file, empty when it cannot be read: a process may end at any time, and those of other users are closed."""
    try:
        with open(os.path.join(*parts), "rb") as f:
            return f.read().decode(errors="replace")
    except OSError:
        return ""


def lock(fd: str, wait: str = "") -> int:
    try:
        fcntl.flock(int(fd), fcntl.LOCK_EX | (0 if wait else fcntl.LOCK_NB))
    except OSError as e:
        if e.errno in (errno.EAGAIN, errno.EACCES):
            return HELD
        print(f"error: this file system gives no lock: {e.strerror}", file=sys.stderr)
        return 3
    return 0


def ring(*pipes: str) -> int:
    for path in pipes:
        try:
            fd = os.open(path, os.O_RDWR | os.O_NONBLOCK)  # read and write: the open needs no reader
        except OSError:
            continue
        try:
            if stat.S_ISFIFO(os.fstat(fd).st_mode):
                os.write(fd, b".")
        except OSError:  # a full pipe holds rings enough
            pass
        finally:
            os.close(fd)
    return 0


def argument_after(pid: str, name: str) -> int:
    if os.path.isdir(PROC):
        words = read(PROC, pid, "cmdline").split("\0")
    else:  # the words of `ps` are apart by spaces, and so are the parts of a path that holds one; its last part is a word all the same
        words = (output("ps", "-ww", "-o", "command=", "-p", pid) or "").split()
    for word, following in zip(words, words[1:]):
        if os.path.basename(word) == name:
            say(following)
            return 0
    return 1


def session(root: str, role: str) -> int:
    variable, guide = f"HARNESS_ROLE={role}", f"harness/agents/{role}.md"
    known = True
    if os.path.isdir(PROC):
        found = [p for p in os.listdir(PROC) if p.isdigit() and read(PROC, p, "comm").strip() == "claude"]
    else:
        listing = output("ps", "-axww", "-o", "pid=", "-o", "comm=")
        known = listing is not None
        rows = [line.split(None, 1) for line in (listing or "").splitlines()]
        found = [row[0] for row in rows if len(row) == 2 and os.path.basename(row[1].strip()) == "claude"]
    for pid in sorted(found, key=int):
        if os.path.isdir(PROC):
            try:
                cwd = os.readlink(os.path.join(PROC, pid, "cwd"))
            except OSError:
                continue
            variables, command = read(PROC, pid, "environ").split("\0"), read(PROC, pid, "cmdline")
        else:
            files = output("lsof", "-a", "-d", "cwd", "-p", pid, "-Fn")
            if files is None:
                known = False
                continue
            cwd = next((line[1:] for line in files.splitlines() if line.startswith("n")), "")
            # lsof writes a byte that the locale does not print as \\xNN.
            cwd = os.fsdecode(re.sub(rb"\\x([0-9a-f]{2})", lambda m: bytes.fromhex(m.group(1).decode()), os.fsencode(cwd)))
            command = output("ps", "-E", "-ww", "-o", "command=", "-p", pid) or ""  # the environment follows the command
            variables = command.split()
        if not same(cwd, root):
            continue
        if variable in variables:
            print(f"alive (pid {pid})")
            return 0
        if guide in command:
            print(f"alive (pid {pid}, no HARNESS_ROLE)")
            return 0
        # On macOS a program that sets its own title overwrites its arguments and its environment: its role cannot be told.
        if not os.path.isdir(PROC) and not any(re.match(r"[A-Za-z_]\w*=", v) for v in variables):
            known = False
    print("none" if known else "unknown")
    return 0


def seconds(text: str, path: str) -> int:
    form = re.sub(r"([+-]\d\d)(\d\d)$", r"\1:\2", re.sub(r"[Zz]$", "+00:00", text.strip()))
    try:
        print(int(datetime.fromisoformat(form).timestamp()))
    except (ValueError, OverflowError):
        return mtime(path)
    return 0


def mtime(*paths: str) -> int:
    times = []
    for path in paths:
        try:
            times.append(int(os.lstat(path).st_mtime))
        except OSError:
            pass
    if not times:
        return 1
    print(max(times))
    return 0


def realpath(path: str) -> int:
    say(os.path.realpath(path))
    return 0


def load(proc: str) -> int:
    facts = {}
    if os.path.isdir(proc):
        cores = len(re.findall(r"^processor[ \t]*:", read(proc, "cpuinfo"), re.M))
        facts["cores"] = cores or None
        facts["load"] = next(iter(read(proc, "loadavg").split()), None)
        for key, pattern, name in (("available", r"^MemAvailable:\s+(\d+)", "meminfo"),
                                   ("pressure", r"^some .*?\bavg10=([\d.]+)", os.path.join("pressure", "memory"))):
            m = re.search(pattern, read(proc, name), re.M)
            facts[key] = m.group(1) if m else None
    else:
        facts["cores"] = os.cpu_count()
        try:
            facts["load"] = "%.2f" % os.getloadavg()[0]
        except OSError:
            pass
        pages = output("vm_stat") or ""
        size = re.search(r"page size of (\d+) bytes", pages)
        # What macOS gives to a program without swapping: the free pages and those it can drop.
        counts = re.findall(r"^Pages (?:free|inactive|speculative|purgeable):\s+(\d+)", pages, re.M)
        if size and counts:
            facts["available"] = sum(map(int, counts)) * int(size.group(1)) // 1024
    for key, value in facts.items():
        if value is not None:
            print(key, value)
    return 0


def processes(proc: str) -> int:
    lines = set()
    try:
        pids = [p for p in os.listdir(proc) if p.isdigit()]
    except OSError:
        return 0
    for pid in pids:
        try:
            for fd in os.listdir(os.path.join(proc, pid, "fd")):
                try:
                    lines.add("H " + os.readlink(os.path.join(proc, pid, "fd", fd)))
                except OSError:
                    pass
        except OSError:
            pass
        for text, pattern in ((read(proc, pid, "environ"), r"CLAUDE_CODE_SESSION_ID=([0-9a-f-]+)"),
                              (read(proc, pid, "cmdline"), r"--session-id.([0-9a-f-]+)")):
            lines.update("I " + i for i in re.findall(pattern, text, re.S))
    for line in sorted(lines):
        say(line)
    return 0


def transcripts(projects: str, root: str, base: str) -> int:
    """Nothing is proven when a transcript cannot be read: the program then fails before it prints."""
    temp, own = os.path.split(base)
    ours, scratch = {}, {}
    folders = [f.path for f in os.scandir(projects) if f.is_dir()]
    for path in [f.path for folder in folders for f in os.scandir(folder) if f.name.endswith(".jsonl")]:
        name, first, mine = os.path.basename(path)[:-6], None, os.path.basename(os.path.dirname(path)) == own
        with open(path, "rb") as lines:
            for line in lines:
                if b'"scratchpadDirectory"' not in line and b'"workingDirectory"' not in line:
                    continue
                try:
                    record = json.loads(line)
                    attachment = record["attachment"]
                    place = attachment["snapshot"]["workingDirectory"]
                    if record["type"] != "attachment" or attachment["type"] != "environment":
                        continue
                except (KeyError, TypeError):
                    continue
                except ValueError:  # a line cut short: its session is of nobody, and keeps each scratch directory it names
                    mine = False
                    for number in re.findall(rb"/s/([0-9]+)", line):
                        scratch.setdefault(number.decode(), set()).add(name)
                    continue
                first = first or place
                mine = mine and (place == root or place.startswith(root + "/"))
                pad = attachment["snapshot"].get("scratchpadDirectory")
                if isinstance(pad, str):
                    parent, last = os.path.split(os.path.realpath(pad))
                    above, number = os.path.split(parent)
                    if last == "scratchpad" and above == os.path.join(temp, "s"):
                        scratch.setdefault(number, set()).add(name)
        ours[name] = ours.get(name, True) and mine and first == root
    for name, mine in ours.items():
        if mine:
            print("S", name)
    for number, names in scratch.items():
        if all(ours[n] for n in names):
            for name in names:
                print("D", number, name)
    return 0


# Each command with the least and the most arguments it takes.
COMMANDS = {"lock": (lock, 1, 2), "ring": (ring, 0, 99), "argument-after": (argument_after, 2, 2), "session": (session, 2, 2),
            "seconds": (seconds, 2, 2), "mtime": (mtime, 1, 99), "realpath": (realpath, 1, 1), "load": (load, 1, 1),
            "processes": (processes, 1, 1), "transcripts": (transcripts, 3, 3)}


def main(argv: list[str]) -> int:
    name, args = (argv[0] if argv else ""), argv[1:]
    if name not in COMMANDS or not COMMANDS[name][1] <= len(args) <= COMMANDS[name][2]:
        print(__doc__, file=sys.stderr)
        return 2
    return COMMANDS[name][0](*args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
