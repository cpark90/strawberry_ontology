#!/usr/bin/env python3
"""Gate doc-profile: every document maps to exactly one profile and stays within the limits of that profile (R-15).

  doc_profile.py [--root ROOT]

The profiles and their limits are taken from docs-base at commit 2759d3e (agent-harness D7-b): the profile messages of
`schema/doc.proto`, their profile map (`schema/doc.proto:12-37`) and the gate doc-profile of `tools/doc_check.py`. Here they are
one Python table instead of protobuf options; the map names the documents of the harness, and PROFILE_ENTRIES of project_values.py
adds those of the project. The counting is the one of docs-base
(agent-harness D10-a): lines of the whole file, tokens of the whole file with tiktoken 0.12.0 and the encoding `o200k_base`, whose vocabulary
Bazel pins by sha256 (MODULE.bazel), and the tokens of each table row outside code fences.

The documents are the ones the other gates judge (doc_check.listed_files: tracked, and untracked but not ignored, `.md` files),
the channel messages and the role memory. A document that maps to no profile or to more than one fails, as in docs-base
(`tools/doc_check.py:1366-1374`). Each violation prints `FAIL [doc-profile] <file>:<place>: <reason>`, then
`OK|FAIL doc-profile: <n> files, <m> violations`. Exit codes: 0 the gate passed, 1 the gate failed, 2 usage error.

The gate needs the pip package tiktoken and the vocabulary file: Bazel builds it as //harness:doc_profile. doc_check.py, send.sh
and the hooks do not import it, and keep the standard library only.
"""
from __future__ import annotations

import argparse
import glob as globlib
import hashlib
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from doc_check import Report, glob_regex, listed_files, rel  # noqa: E402  (it puts the directory of project_values.py on the path)
from project_values import PROFILE_ENTRIES  # noqa: E402

GATE = "doc-profile"
TOKENIZER = "o200k_base"  # docs-base 2759d3e schema/doc.proto:286, 306, 368
VOCAB_FILE = "o200k_base.tiktoken"

# The profiles: label and limits. A zero limit means no limit (docs-base 2759d3e schema/options.proto:118-121).
PROFILES: dict[str, dict] = {
    # schema/doc.proto:218-219: no limit.
    "ChannelMessage": {"label": "channel message", "max_lines": 0, "body_max_tokens": 0, "row_max_tokens": 0},
    # schema/doc.proto:245-246: no limit.
    "Questionnaire": {"label": "questionnaire", "max_lines": 0, "body_max_tokens": 0, "row_max_tokens": 0},
    # schema/doc.proto:277-288: max_lines 300 (:284), body_max_tokens 6000 (:285). The register here also holds the rule rows,
    # which docs-base keeps in RuleDocument files with a row limit of 1000 tokens (schema/doc.proto:307); the limit follows them.
    "RuleRegister": {"label": "rule register", "max_lines": 300, "body_max_tokens": 6000, "row_max_tokens": 1000},
    # schema/doc.proto:376-378: no limit; research records are exempt by design.
    "ResearchDocument": {"label": "research document", "max_lines": 0, "body_max_tokens": 0, "row_max_tokens": 0},
    # schema/doc.proto:389-391: no limit.
    "RoleMemory": {"label": "role memory", "max_lines": 0, "body_max_tokens": 0, "row_max_tokens": 0},
    # schema/doc.proto:359-369: max_lines 300 (:366), body_max_tokens 6000 (:367).
    "ProseDocument": {"label": "prose document", "max_lines": 300, "body_max_tokens": 6000, "row_max_tokens": 0},
}

# The profile map: the documents every project has, then the entries of the project. An entry matches a path when one of its globs matches and none of its `except` globs does
# (docs-base 2759d3e schema/doc.proto:12-37, tools/doc_check.py:209-215).
PROFILE_MAP: list[dict] = [
    {"profile": "ChannelMessage", "globs": ["harness/channel/to_*/*.md", "harness/channel/archive/*.md"]},
    {"profile": "Questionnaire", "globs": ["questionnaires/Q-*.md", "questionnaires/archive/Q-*.md"]},
    {"profile": "RuleRegister", "globs": ["docs/rules/README.md"]},
    {"profile": "RoleMemory", "globs": [".claude/agent-memory/*/*.md"], "except": [".claude/agent-memory/*/MEMORY.md"]},
    {"profile": "ProseDocument", "globs": ["*.md", "harness/*.md", "harness/agents/*.md", "questionnaires/README.md",
                                           ".claude/agent-memory/*/MEMORY.md"]},
] + PROFILE_ENTRIES


def profiles_for(path: str, profile_map: list[dict] | None = None) -> list[str]:
    """The profiles whose entry matches the path (docs-base 2759d3e tools/doc_check.py:209-215)."""
    out = []
    for entry in PROFILE_MAP if profile_map is None else profile_map:
        if any(glob_regex(g).match(path) for g in entry["globs"]) and \
                not any(glob_regex(g).match(path) for g in entry.get("except", [])):
            out.append(entry["profile"])
    return out


# ---------------------------------------------------------------- tokenizer


_ENCODINGS: dict = {}


def vocab_path() -> str:
    """The vocabulary file: `HARNESS_TOKENIZER_VOCAB`, else the copy in the runfiles of the running binary or test
    (docs-base 2759d3e tools/profiles.py:737-748)."""
    if os.environ.get("HARNESS_TOKENIZER_VOCAB"):
        return os.environ["HARNESS_TOKENIZER_VOCAB"]
    bases = [os.environ.get("RUNFILES_DIR", ""), os.environ.get("TEST_SRCDIR", ""), sys.argv[0] + ".runfiles"]
    bases += [str(q) for q in Path(os.path.abspath(__file__)).parents if q.name.endswith(".runfiles")]
    for base in bases:
        if base:
            hits = sorted(globlib.glob(os.path.join(base, "*tiktoken_o200k_base*", "file", VOCAB_FILE)))
            if hits:
                return hits[0]
    return ""


def load_encoding(vocab: str, name: str):
    """The Encoding of the registered tiktoken vocabulary `name`, built without network access: the pre-split pattern and the
    special tokens come from the registry of the tiktoken package, and only the vocabulary file is replaced with the path `vocab`,
    compared with the sha256 the registry holds (docs-base 2759d3e tools/profiles.py:751-774)."""
    os.environ["TIKTOKEN_CACHE_DIR"] = ""
    import tiktoken
    from tiktoken_ext import openai_public

    ctor = getattr(openai_public, name)
    original = openai_public.load_tiktoken_bpe

    def local(_url, expected_hash=None):
        data = Path(vocab).read_bytes()
        if expected_hash and hashlib.sha256(data).hexdigest() != expected_hash:
            raise ValueError(f"the sha256 of vocabulary file {vocab} differs from the registered {expected_hash}")
        return original(vocab)

    openai_public.load_tiktoken_bpe = local
    try:
        spec = ctor()
    finally:
        openai_public.load_tiktoken_bpe = original
    return tiktoken.Encoding(name=spec["name"], pat_str=spec["pat_str"], mergeable_ranks=spec["mergeable_ranks"],
                             special_tokens=spec["special_tokens"])


def count_tokens(text: str, name: str = TOKENIZER) -> int:
    """The tokens of the text (docs-base 2759d3e tools/profiles.py:777-783)."""
    if name not in _ENCODINGS:
        path = vocab_path()
        if not path:
            raise ValueError(f"the vocabulary file of {name} is not in the runfiles and HARNESS_TOKENIZER_VOCAB is not set")
        _ENCODINGS[name] = load_encoding(path, name)
    return len(_ENCODINGS[name].encode(text, disallowed_special=()))


# ---------------------------------------------------------------- limits


def md_lines(lines: list[str]):
    """(line number, line), without the lines inside code fences (docs-base 2759d3e tools/profiles.py:284-292)."""
    fence = False
    for i, ln in enumerate(lines, 1):
        if ln.lstrip().startswith("```"):
            fence = not fence
            continue
        if not fence:
            yield i, ln


def limit_errors(prof: dict, text: str) -> list[tuple[str, str]]:
    """The limits of a profile over one document: its lines against `max_lines`, its tokens against `body_max_tokens` and each
    table row against `row_max_tokens`, counted over the whole file (docs-base 2759d3e tools/doc_check.py:1394-1421)."""
    out = []
    lines = text.split("\n")
    count = len(lines) - (1 if text.endswith("\n") else 0)
    if prof["max_lines"] and count > prof["max_lines"]:
        out.append(("lines", f"{count} lines: a {prof['label']} holds at most {prof['max_lines']} lines (R-15)"))
    if not (prof["body_max_tokens"] or prof["row_max_tokens"]):
        return out
    try:
        n = count_tokens(text)
        if prof["body_max_tokens"] and n > prof["body_max_tokens"]:
            out.append(("tokens", f"{n} tokens: a {prof['label']} holds at most {prof['body_max_tokens']} tokens (R-15)"))
        if prof["row_max_tokens"]:
            for i, ln in md_lines(lines):
                if not ln.startswith("|") or set(ln.replace("|", "").strip()) <= set("-:"):
                    continue
                k = count_tokens(ln)
                if k > prof["row_max_tokens"]:
                    out.append((str(i), f"the row has {k} tokens: a row of a {prof['label']} holds at most "
                                        f"{prof['row_max_tokens']} tokens (R-15)"))
    except (OSError, ValueError, AttributeError, ImportError) as exc:
        out.append(("tokens", f"the vocabulary {TOKENIZER} does not read, so the token limits are not judged: {exc}"))
    return out


# ---------------------------------------------------------------- the gate


def documents(root: Path, channel: Path) -> list[Path]:
    """The `.md` files the other gates judge, the channel messages and the role memory, each once."""
    found = [p for p in listed_files(root) if p.suffix == ".md"]
    for pattern in ("to_*/*.md", "archive/*.md"):
        found += sorted(channel.glob(pattern))
    found += sorted((root / ".claude" / "agent-memory").glob("*/*.md"))
    seen, out = set(), []
    for p in found:
        key = os.path.abspath(p)
        if key not in seen and p.is_file():
            seen.add(key)
            out.append(Path(key))
    return out


def profile_gate(root: Path, channel: Path) -> int:
    rep = Report(GATE)
    docs = documents(root, channel)
    rep.files = len(docs)
    for p in docs:
        path = rel(root, p)
        if os.path.isabs(path):  # a channel moved outside the root by its environment variable
            continue
        got = profiles_for(path)
        if not got:
            rep.fail(path, "1", "the document maps to no profile of the profile map of harness/scripts/doc_profile.py: a kind of "
                                "document gets its profile before a file of that kind is written (R-15)")
            continue
        if len(got) > 1:
            rep.fail(path, "1", f"the document maps to {len(got)} profiles ({', '.join(got)}): exactly one (R-15)")
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            rep.fail(path, "1", f"the document does not read as UTF-8: {exc}")
            continue
        for place, why in limit_errors(PROFILES[got[0]], text):
            rep.fail(path, place, why)
    return rep.finish()


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="doc_profile.py")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    a = ap.parse_args(argv)
    root = Path(a.root)
    channel = Path(os.environ.get("HARNESS_CHANNEL_DIR") or root / "harness" / "channel")
    return profile_gate(root, channel)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
