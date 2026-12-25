#!/usr/bin/env python3
"""kb — the checker of the knowledge base under `ontology/`.

Subcommands:
  validate [paths...]   the heads, the ids, the relations, the links, the ground ids and the form of the bodies; with paths,
                        only the problems of those files are printed (exit code 1 on any problem printed)
  ground                each ground record of a source with a stored text is found in that text on its page, and each ground
                        record is cited by a unit
  index [--check]       write, or with --check compare, the generated blocks of the index documents
  stats                 the counts of documents by type, state, domain and facet
  impact <id>           the documents that depend on a document, transitively
  confirm <path>        mark a unit as confirmed by a reviewer: writes `status: confirmed` and `reviewed: <fingerprint>`
  confidence [--write]  derive the confidence grade of each unit by the steps of ONTOLOGY.md; with --write, store it in the head
  due [--days N]        the source units whose `read` date is older than their cycle (default 365 days)

The vocabulary and the constraints are stated in ontology/ONTOLOGY.md. The head of a document is a restricted YAML subset: scalars
`key: value`, flow lists `key: [a, b]`, and the blocks `applies_to:` and `relations:` whose entries are flow lists.
"""
import datetime
import hashlib
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "ontology")
GROUND = os.path.join(ROOT, "reference", "ground")
TEXT = os.path.join(ROOT, "reference", "text")
SKIP_DIRS = {"ko"}

REQUIRED = {
    "knowledge": ["id", "type", "title", "status", "domain", "sources", "confidence", "applies_to"],
    "diagnosis": ["id", "type", "title", "status", "sources", "confidence", "applies_to"],
    "source": ["id", "type", "title", "status", "tier", "read"],
    "term": ["type", "title", "category", "summary"],
    "rule": ["type", "title", "status"],
    "registry": ["type", "title", "status"],
    "issue": ["type", "title", "status"],
    "index": ["type", "title"],
    "meta": ["type", "title"],
}
STATUS = {
    "knowledge": {"draft", "confirmed", "retired"},
    "diagnosis": {"draft", "confirmed", "retired"},
    "rule": {"draft", "confirmed", "retired"},
    "registry": {"draft", "confirmed", "retired"},
    "source": {"current", "due", "retired"},
    "issue": {"open", "resolved"},
}
# relation: (types of the source document, types of the target document, counts for `impact`)
RELATIONS = {
    "grounded_in": ({"diagnosis", "rule"}, {"knowledge"}, True),
    "triggers": ({"rule"}, {"diagnosis"}, True),
    "consumes": ({"rule", "diagnosis"}, {"registry"}, True),
    "antagonizes": ({"knowledge"}, {"knowledge"}, False),
    "conflicts_with": ({"knowledge", "diagnosis"}, {"knowledge", "diagnosis"}, False),
    "broader": ({"knowledge", "term"}, {"knowledge", "term"}, True),
    "supersedes": ({"knowledge", "diagnosis", "rule", "source"}, {"knowledge", "diagnosis", "rule", "source"}, False),
    "resolved_by": ({"issue"}, set(REQUIRED), True),
    "related_to": (set(REQUIRED), set(REQUIRED), False),
}
FACETS = {
    "system": {"open-field", "soil-greenhouse", "elevated-hydroponic", "nursery"},
    "practice": {"conventional", "gap", "pesticide-free", "organic"},
    "cropping_type": {"forcing", "semi-forcing", "open-field-season", "summer-autumn"},
    "stage": {"mother-plant", "runner-propagation", "flower-induction", "transplanting", "establishment", "vegetative",
              "flowering", "fruiting", "harvest", "postharvest"},
    "cultivar": None,   # an id CV_* of a cultivar unit
    "region": None,     # a lower-case ISO 3166-1 alpha-2 code
}
GRADES = ["very-low", "low", "moderate", "high"]
CONFIDENCE = set(GRADES) | {"undetermined"}
INDIRECT = {"none", "crop", "system", "climate", "cultivar", "method", "undetermined"}
TIERS = {"T1", "T2", "T3", "T4", "undetermined"}
TERM_CATEGORIES = ["diagnosis", "feature", "root zone", "environment", "disorder", "crop", "trade", "system"]

SCALAR = re.compile(r"^([a-z_]+): (.*)$")
BLOCK_ENTRY = re.compile(r"^  ([a-z_]+): \[(.*)\]$")
FLOW = re.compile(r"^\[(.*)\]$")
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)\s]*)?\)")
GROUND_ID = re.compile(r"\[((PDF\d+|W\d{3})(?:\.p\d{3})?\.q\d{2,3})\]")
HANGUL = re.compile(r"[\u1100-\u11ff\u3130-\u318f\uac00-\ud7a3]")
BEGIN, END = "<!-- generated:%s -->", "<!-- /generated -->"
BLOCK = re.compile(r"<!-- generated:([a-z-]+) -->\n(.*?)<!-- /generated -->", re.S)


def rel(path):
    return os.path.relpath(path, ROOT)


def split_list(text):
    return [x.strip() for x in text.split(",") if x.strip()]


def parse(path, errors):
    """The head of a document as a dict; lists are lists, the two blocks are dicts of lists."""
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    lines = text.split("\n")
    doc = {"path": path, "text": text, "head": {}, "body_start": 0}
    if not lines or lines[0] != "---":
        errors.append((path, "the document has no head on line 1"))
        return doc
    try:
        end = lines.index("---", 1)
    except ValueError:
        errors.append((path, "the head does not close"))
        return doc
    doc["body_start"] = end + 1
    block = None
    for n, line in enumerate(lines[1:end], 2):
        entry = BLOCK_ENTRY.match(line)
        if entry and block:
            doc["head"][block][entry.group(1)] = split_list(entry.group(2))
            continue
        if line in ("applies_to:", "relations:"):
            block = line[:-1]
            doc["head"][block] = {}
            continue
        scalar = SCALAR.match(line)
        if not scalar:
            errors.append((path, f"line {n}: the head line is outside the subset: `{line}`"))
            continue
        block = None
        key, value = scalar.group(1), scalar.group(2).strip()
        flow = FLOW.match(value)
        if flow:
            doc["head"][key] = split_list(flow.group(1))
        elif value.startswith('"') and value.endswith('"') and len(value) >= 2:
            doc["head"][key] = value[1:-1]
        else:
            doc["head"][key] = value
    return doc


def load(errors):
    docs = []
    for base, dirs, files in os.walk(DOCS):
        dirs[:] = sorted(d for d in dirs if not (base == DOCS and d in SKIP_DIRS))
        for name in sorted(files):
            if name.endswith(".md"):
                docs.append(parse(os.path.join(base, name), errors))
    by_key = {}
    for doc in docs:
        head = doc["head"]
        keys = [head["id"]] if isinstance(head.get("id"), str) else []
        keys += head.get("aliases", []) if isinstance(head.get("aliases"), list) else []
        for key in keys:
            if key in by_key and by_key[key] is not doc:
                errors.append((doc["path"], f"the id `{key}` stands also in {rel(by_key[key]['path'])}"))
            by_key[key] = doc
    by_stem = defaultdict(list)
    for doc in docs:
        by_stem[os.path.splitext(os.path.basename(doc["path"]))[0]].append(doc)
        by_stem[os.path.splitext(os.path.relpath(doc["path"], DOCS))[0]].append(doc)
    return docs, by_key, by_stem


def resolve(target, by_key, by_stem):
    if target in by_key:
        return by_key[target]
    found = by_stem.get(target, [])
    return found[0] if len(found) == 1 else None


def ground_records():
    """{source id: {ground id: (locator, quote)}} of reference/ground/*.tsv."""
    records = {}
    if not os.path.isdir(GROUND):
        return records
    for name in sorted(os.listdir(GROUND)):
        if not name.endswith(".tsv"):
            continue
        entries = {}
        with open(os.path.join(GROUND, name), encoding="utf-8") as handle:
            for n, line in enumerate(handle.read().split("\n")):
                if n == 0 or not line.strip():
                    continue
                parts = line.split("\t")
                if len(parts) >= 3:
                    entries[parts[0]] = (parts[1], "\t".join(parts[2:]))
        records[name[:-4]] = entries
    return records


def check_body(doc, errors, records):
    path, head = doc["path"], doc["head"]
    lines = doc["text"].split("\n")
    body = lines[doc["body_start"]:]
    first = next((line for line in body if line.strip()), "")
    if not first.startswith("# "):
        errors.append((path, "the body does not start with a heading of level 1"))
    level, fence, titles = 1, False, 0
    sources = set(head.get("sources", [])) if isinstance(head.get("sources"), list) else set()
    for n, line in enumerate(body, doc["body_start"] + 1):
        if line.startswith("```"):
            fence = not fence
        if HANGUL.search(line):
            errors.append((path, f"line {n}: Hangul; the Korean wording belongs to a ground record or to ontology/ko/"))
        if fence:
            continue
        heading = re.match(r"^(#+) ", line)
        if heading:
            depth = len(heading.group(1))
            titles += depth == 1
            if depth > level + 1:
                errors.append((path, f"line {n}: the heading rises by two levels"))
            level = depth
        if line.startswith("|") and not re.match(r"^\|[\s:|-]+\|$", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if any(c in ("", "-", "TBD", "N/A") for c in cells):
                errors.append((path, f"line {n}: an empty table cell; write none, n/a or undetermined"))
        for link in LINK.finditer(line):
            target = link.group(1)
            if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), target))):
                errors.append((path, f"line {n}: the link target `{target}` does not exist"))
        for cite in GROUND_ID.finditer(line):
            gid, source = cite.group(1), cite.group(2)
            if gid not in records.get(source, {}):
                errors.append((path, f"line {n}: the ground id `{gid}` stands in no ground record"))
            elif head.get("type") in ("knowledge", "diagnosis") and source not in sources:
                errors.append((path, f"line {n}: the ground id `{gid}` cites `{source}`, which the head field `sources` lacks"))
    if titles != 1:
        errors.append((path, f"the body holds {titles} headings of level 1, not one"))
    if head.get("type") in ("knowledge", "diagnosis"):
        names = [line[3:].strip() for line in body if line.startswith("## ")]
        for section in ("Summary", "Limits"):
            if section not in names:
                errors.append((path, f"the section `## {section}` is missing"))


def fingerprint(text):
    kept = [line for line in text.split("\n") if not re.match(r"^(status|reviewed|confidence): ", line)]
    return hashlib.sha256("\n".join(kept).encode("utf-8")).hexdigest()[:12]


def derive_confidence(doc, by_key, today=None):
    """The grade that the steps of ONTOLOGY.md, section Confidence, give a unit; None when it names no source unit."""
    today = today or datetime.date.today()
    head = doc["head"]
    sources = [by_key[s] for s in head.get("sources", []) if s in by_key and by_key[s]["head"].get("type") == "source"]
    if not sources:
        return None
    rank = {"T1": 1, "T2": 2, "T3": 3, "T4": 4}
    best = min(rank.get(s["head"].get("tier"), 4) for s in sources)
    grade = {1: 2, 2: 2, 3: 1, 4: 0}[best]
    agreed = [by_key[s] for s in head.get("agreement", []) if s in by_key] if isinstance(head.get("agreement"), list) else []
    if len({s["head"].get("family", s["head"].get("id")) for s in agreed}) >= 2:
        grade += 1
    grade = min(grade, {1: 3, 2: 3, 3: 2, 4: 1}[best])
    relations = head.get("relations", {})
    if isinstance(relations, dict) and relations.get("conflicts_with"):
        grade -= 1
    if head.get("indirect", "none") not in ("none", "undetermined"):
        grade -= 1
    for source in sources:
        try:
            read = datetime.date.fromisoformat(str(source["head"].get("read")))
        except ValueError:
            continue
        if (today - read).days > int(source["head"].get("cycle_days", 365) or 365):
            grade -= 1
            break
    if head.get("status") != "confirmed":
        grade = min(grade, 2)
    return GRADES[max(grade, 0)]


def run_confidence(docs, by_key, write, errors):
    counts = defaultdict(int)
    for doc in docs:
        if doc["head"].get("type") not in ("knowledge", "diagnosis"):
            continue
        grade = derive_confidence(doc, by_key)
        if grade is None:
            errors.append((doc["path"], "no source unit of the head field `sources` exists, so no grade is derived"))
            continue
        counts[grade] += 1
        if write and doc["head"].get("confidence") != grade:
            text = re.sub(r"^confidence: .*$", f"confidence: {grade}", doc["text"], count=1, flags=re.M)
            with open(doc["path"], "w", encoding="utf-8") as handle:
                handle.write(text)
    print("confidence: " + ", ".join(f"{g} {counts[g]}" for g in GRADES if counts[g]))


def validate(docs, by_key, by_stem, errors):
    records = ground_records()
    for doc in docs:
        path, head = doc["path"], doc["head"]
        kind = head.get("type")
        if kind not in REQUIRED:
            errors.append((path, f"the type `{kind}` is not one of {sorted(REQUIRED)}"))
            continue
        for key in REQUIRED[kind]:
            if key not in head:
                errors.append((path, f"the head lacks `{key}`"))
        if not isinstance(head.get("title"), str) or not head.get("title"):
            errors.append((path, "the title is not one double-quoted string"))
        status = head.get("status")
        if kind in STATUS and status is not None and status not in STATUS[kind]:
            errors.append((path, f"the status `{status}` is not one of {sorted(STATUS[kind])}"))
        if status == "confirmed" and head.get("reviewed") != fingerprint(doc["text"]):
            errors.append((path, "the unit is confirmed and its `reviewed` value differs from its fingerprint; "
                                 "a changed unit returns to `draft`, and a reviewer runs `kb.py confirm`"))
        if kind in ("knowledge", "diagnosis"):
            sources = head.get("sources")
            if not isinstance(sources, list) or not sources:
                errors.append((path, "the head field `sources` names no source"))
            else:
                for source in sources:
                    target = by_key.get(source)
                    if target is None or target["head"].get("type") != "source":
                        errors.append((path, f"the source `{source}` has no source unit under ontology/sources/"))
            if head.get("confidence") not in CONFIDENCE:
                errors.append((path, f"the confidence `{head.get('confidence')}` is not one of {sorted(CONFIDENCE)}"))
            elif head.get("confidence") != "undetermined" and head.get("confidence") != derive_confidence(doc, by_key):
                errors.append((path, f"the confidence `{head.get('confidence')}` differs from the derived grade "
                                     f"`{derive_confidence(doc, by_key)}`; run `python3 tools/kb.py confidence --write`"))
            if head.get("indirect", "none") not in INDIRECT:
                errors.append((path, f"the value `{head.get('indirect')}` of `indirect` is not one of {sorted(INDIRECT)}"))
            facets = head.get("applies_to")
            if isinstance(facets, dict):
                for facet, allowed in FACETS.items():
                    values = facets.get(facet)
                    if not values:
                        errors.append((path, f"the facet `{facet}` of `applies_to` is missing"))
                        continue
                    for value in values:
                        if value in ("all", "undetermined"):
                            continue
                        if facet == "cultivar":
                            target = by_key.get(value)
                            ok = target is not None and value.startswith("CV_")
                        elif facet == "region":
                            ok = bool(re.match(r"^[a-z]{2}$", value))
                        else:
                            ok = value in allowed
                        if not ok:
                            errors.append((path, f"the value `{value}` of the facet `{facet}` is outside its vocabulary"))
                for facet in facets:
                    if facet not in FACETS:
                        errors.append((path, f"the facet `{facet}` is unknown"))
        if kind == "knowledge":
            parts = os.path.relpath(path, os.path.join(DOCS, "knowledge")).split(os.sep)
            if head.get("domain") != parts[0]:
                errors.append((path, f"the domain `{head.get('domain')}` differs from the directory `{parts[0]}`"))
        if kind == "source":
            if head.get("tier") not in TIERS:
                errors.append((path, f"the tier `{head.get('tier')}` is not one of {sorted(TIERS)}"))
            if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(head.get("read", ""))):
                errors.append((path, "the head field `read` is not a date YYYY-MM-DD"))
        if kind == "term" and head.get("category") not in TERM_CATEGORIES:
            errors.append((path, f"the category `{head.get('category')}` is not one of {TERM_CATEGORIES}"))
        relations = head.get("relations", {})
        if isinstance(relations, dict):
            for name, targets in relations.items():
                if name not in RELATIONS:
                    errors.append((path, f"the relation `{name}` is unknown"))
                    continue
                from_types, to_types, _ = RELATIONS[name]
                if kind not in from_types:
                    errors.append((path, f"a document of type `{kind}` holds no relation `{name}`"))
                for target in targets:
                    found = resolve(target, by_key, by_stem)
                    if found is None:
                        errors.append((path, f"the target `{target}` of `{name}` resolves to no document"))
                    elif found["head"].get("type") not in to_types:
                        errors.append((path, f"the target `{target}` of `{name}` has the type "
                                             f"`{found['head'].get('type')}`, not one of {sorted(to_types)}"))
        check_body(doc, errors, records)
    by_url = defaultdict(list)
    for doc in docs:
        if doc["head"].get("type") == "source" and doc["head"].get("url"):
            by_url[str(doc["head"]["url"]).rstrip("/")].append(doc)
    for same in by_url.values():
        if len(same) > 1 and (len({d["head"].get("family") for d in same}) > 1 or not same[0]["head"].get("family")):
            errors.append((same[-1]["path"], f"the URL stands also in {rel(same[0]['path'])}; source units of one document "
                                             "name one `family`"))
    for doc in docs:
        if doc["head"].get("type") != "index":
            continue
        folder = os.path.dirname(doc["path"])
        if not folder.startswith(os.path.join(DOCS, "knowledge")):
            continue
        own = [p for p in sorted(os.listdir(folder)) if p.endswith(".md") and p != "README.md"]
        if own and "<!-- generated:units -->" not in doc["text"]:
            errors.append((doc["path"], f"the index holds no block `<!-- generated:units -->`, so the {len(own)} documents "
                                        "beside it stand in no index"))
    labels = os.path.join(DOCS, "ko", "labels.tsv")
    if os.path.exists(labels):
        with open(labels, encoding="utf-8") as handle:
            for n, line in enumerate(handle.read().split("\n")[1:], 2):
                parts = line.split("\t")
                if line.strip() and (len(parts) != 5 or not os.path.exists(os.path.join(DOCS, parts[1]))):
                    errors.append((labels, f"line {n}: the row has not five columns or names a path that does not exist"))


def norm(text):
    return re.sub(r"\s+", "", text)


LABEL_CHARS = re.compile("[\uc99d\uc0c1\ud310\ub2e8\ubc1c\ubcd1\uc6d0\uc778\ubc29\uc81c\ub300\ucc45\uad6c\ubd84\ud574]")


def stored_pages():
    """{source id: {page: text}} of the texts under reference/text/; the cleaned and the raw text of a source are joined."""
    marker = re.compile(r"=+\s*PDF(\d+)\s+PAGE\s+(\d+)\s*=+")
    pages = defaultdict(lambda: defaultdict(str))
    if not os.path.isdir(TEXT):
        return pages
    for name in sorted(os.listdir(TEXT)):
        if not name.endswith(".txt"):
            continue
        with open(os.path.join(TEXT, name), encoding="utf-8", errors="replace") as handle:
            parts = marker.split(handle.read())
        for i in range(1, len(parts), 3):
            pages[f"PDF{parts[i]}"][int(parts[i + 1])] += "\n" + parts[i + 2]
    return pages


def run_ground(docs, errors):
    records, pages = ground_records(), stored_pages()
    cited = set()
    for doc in docs:
        cited |= {m.group(1) for m in GROUND_ID.finditer(doc["text"])}
    for source, entries in sorted(records.items()):
        path = os.path.join(GROUND, source + ".tsv")
        for gid, (locator, quote) in sorted(entries.items()):
            if not gid.startswith(source + "."):
                errors.append((path, f"the ground id `{gid}` does not start with the id of its source"))
            if gid not in cited:
                errors.append((path, f"the ground record `{gid}` is cited by no unit"))
            if source not in pages:
                continue
            page = int(locator)
            near = "".join(pages[source].get(p, "") for p in (page - 1, page, page + 1))
            plain, loose = norm(near), LABEL_CHARS.sub("", norm(near))
            for fragment in re.split(r"\s*(?:\u00b7|/|\u2026|\.\.\.|\||,\s)\s*", quote):
                piece = norm(fragment)
                if len(piece) >= 4 and piece not in plain and LABEL_CHARS.sub("", piece) not in loose:
                    errors.append((path, f"the ground record `{gid}` is not found in the text of {source} near page {page}: "
                                         f"`{fragment[:40]}`"))
                    break


def table(rows, header):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(out) + "\n"


def generated(name, index_doc, docs):
    """The table of a generated block: the documents below the directory of the index, by its block name."""
    base = os.path.dirname(index_doc["path"])
    below = [d for d in docs if d["path"].startswith(base + os.sep) and d is not index_doc
             and d["head"].get("type") not in ("index", None)]
    link = lambda d: f"[{os.path.relpath(d['path'], base)}]({os.path.relpath(d['path'], base)})"
    if name == "terms":
        rows = sorted(((TERM_CATEGORIES.index(d["head"].get("category")) if d["head"].get("category") in TERM_CATEGORIES else 99,
                        int(d["head"].get("order", 0) or 0), d["head"].get("title", ""), d) for d in below
                       if d["head"].get("type") == "term"), key=lambda r: r[:3])
        return table([[r[3]["head"].get("category", "undetermined"), f"[{r[2]}]({os.path.relpath(r[3]['path'], base)})",
                       r[3]["head"].get("summary", "undetermined")] for r in rows], ["category", "term", "summary"])
    if name == "sources":
        rows = sorted((d["head"].get("id", ""), d) for d in below if d["head"].get("type") == "source")
        return table([[f"`{i}`", link(d), d["head"].get("title", ""), d["head"].get("tier", "undetermined"),
                       d["head"].get("read", "undetermined"), d["head"].get("status", "undetermined")] for i, d in rows],
                     ["id", "document", "title", "tier", "read", "status"])
    rows = sorted((os.path.relpath(d["path"], base), d) for d in below)
    return table([[f"`{d['head']['id']}`" if isinstance(d["head"].get("id"), str) else "none", link(d),
                   d["head"].get("title", ""), d["head"].get("status", "n/a")] for _, d in rows],
                 ["id", "document", "title", "status"])


def run_index(docs, check_only, errors):
    for doc in docs:
        if doc["head"].get("type") != "index":
            continue
        text = doc["text"]
        new = BLOCK.sub(lambda m: BEGIN % m.group(1) + "\n" + generated(m.group(1), doc, docs) + END, text)
        if new != text:
            if check_only:
                errors.append((doc["path"], "a generated block is stale; run `python3 tools/kb.py index`"))
            else:
                with open(doc["path"], "w", encoding="utf-8") as handle:
                    handle.write(new)
                print(f"index: wrote {rel(doc['path'])}")


def run_stats(docs):
    by_type, by_domain, facets = defaultdict(lambda: defaultdict(int)), defaultdict(int), defaultdict(lambda: defaultdict(int))
    for doc in docs:
        head = doc["head"]
        by_type[head.get("type", "none")][head.get("status", "n/a")] += 1
        if head.get("type") == "knowledge":
            by_domain[head.get("domain", "undetermined")] += 1
        if isinstance(head.get("applies_to"), dict):
            for facet, values in head["applies_to"].items():
                for value in values:
                    facets[facet][value] += 1
    print("documents by type and state")
    for kind in sorted(by_type):
        print(f"  {kind}: " + ", ".join(f"{s} {n}" for s, n in sorted(by_type[kind].items())))
    print("units of knowledge by domain")
    for domain in sorted(by_domain):
        print(f"  {domain}: {by_domain[domain]}")
    print("facet values of the units")
    for facet in sorted(facets):
        print(f"  {facet}: " + ", ".join(f"{v} {n}" for v, n in sorted(facets[facet].items())))
    records = ground_records()
    print("ground records: " + ", ".join(f"{s} {len(e)}" for s, e in sorted(records.items())))


def run_impact(docs, by_key, by_stem, key):
    start = resolve(key, by_key, by_stem)
    if start is None:
        print(f"impact: `{key}` resolves to no document")
        return 1
    reverse = defaultdict(set)
    for doc in docs:
        relations = doc["head"].get("relations", {})
        for name, targets in (relations.items() if isinstance(relations, dict) else []):
            if name in RELATIONS and RELATIONS[name][2]:
                for target in targets:
                    found = resolve(target, by_key, by_stem)
                    if found is not None:
                        reverse[found["path"]].add(doc["path"])
    seen, queue = set(), [start["path"]]
    while queue:
        for dependant in sorted(reverse[queue.pop()]):
            if dependant not in seen:
                seen.add(dependant)
                queue.append(dependant)
    for path in sorted(seen):
        print(rel(path))
    print(f"impact: {len(seen)} documents depend on {rel(start['path'])}")
    return 0


def run_confirm(path):
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    if not re.search(r"^status: (draft|confirmed)$", text, re.M):
        print(f"confirm: {path} has no status line `draft` or `confirmed`")
        return 1
    text = re.sub(r"^reviewed: .*\n", "", text, flags=re.M)
    text = re.sub(r"^status: .*$", "status: confirmed", text, count=1, flags=re.M)
    mark = fingerprint(text)
    text = re.sub(r"^status: confirmed$", f"status: confirmed\nreviewed: {mark}", text, count=1, flags=re.M)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"confirm: {path} is confirmed with the fingerprint {mark}")
    errors = []
    docs, by_key, _ = load(errors)
    run_confidence([d for d in docs if os.path.abspath(d["path"]) == os.path.abspath(path)], by_key, True, errors)
    return 0


def run_due(docs, days):
    today = datetime.date.today()
    due = 0
    for doc in docs:
        head = doc["head"]
        if head.get("type") != "source" or head.get("status") == "retired":
            continue
        cycle = int(head.get("cycle_days", days) or days)
        try:
            read = datetime.date.fromisoformat(str(head.get("read")))
        except ValueError:
            continue
        if (today - read).days > cycle:
            due += 1
            print(f"due: {rel(doc['path'])} was read on {read}, {(today - read).days} days ago (cycle {cycle} days)")
    print(f"INFO due: {due} source units are due for a new reading")
    return 0


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    command = argv[1]
    if command == "confirm":
        return run_confirm(argv[2])
    errors = []
    docs, by_key, by_stem = load(errors)
    if command == "validate":
        validate(docs, by_key, by_stem, errors)
        only = {os.path.abspath(p) for p in argv[2:]}
        if only:
            errors = [e for e in errors if os.path.abspath(e[0]) in only]
    elif command == "ground":
        run_ground(docs, errors)
    elif command == "index":
        run_index(docs, "--check" in argv, errors)
    elif command == "stats":
        run_stats(docs)
    elif command == "confidence":
        run_confidence(docs, by_key, "--write" in argv, errors)
    elif command == "impact":
        return run_impact(docs, by_key, by_stem, argv[2])
    elif command == "due":
        days = int(argv[argv.index("--days") + 1]) if "--days" in argv else 365
        return run_due(docs, days)
    else:
        print(f"kb: the command `{command}` is unknown")
        return 2
    for path, message in errors:
        print(f"FAIL {rel(path)}: {message}")
    if errors:
        print(f"kb {command}: {len(errors)} problems")
        return 1
    if command in ("validate", "ground", "index"):
        print(f"OK kb {command}: {len(docs)} documents")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
