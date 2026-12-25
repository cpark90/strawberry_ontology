#!/usr/bin/env python3
"""graded — the computation of `ontology/rules/graded-evidence.md`.

It reads the quantities and the terms of `ontology/entities/terms.md` (and each table of terms of a diagnosis), the tables
`Conditions` and `Priors` of the diagnoses under `ontology/diagnoses/`, and the tables `verbal-table-1` and `defaults-1` of the rule,
and ranks the diagnoses for one case.

Usage:
  python3 tools/graded.py rank --case <file.json> [--json]
  python3 tools/graded.py rank --farm <farm id of reference/online2/data> [key=value ...] [--json]
  python3 tools/graded.py check       the form of every term, condition row and prior row (exit code 1 on a problem)
  python3 tools/graded.py benchmark   the rank of the labelled diagnosis for each example farm, from sensor data alone
  python3 tools/graded.py selftest    the two worked examples of docs/research/uncertainty-frameworks.md, section 5

A case is a JSON object: `features` {feature id: number}, `observations` {"OBS_ID=finding": true or false} and `context`
{"stage": [...], "season": [...], "system": [...], "practice": [...], "cultivar": [...]}. A pair `key=value` on the command line
sets a feature (a number), an observation (`OBS_ROOT=fine-roots-brown=true`) or a context facet (`stage=fruiting`).
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kb  # noqa: E402

ROOT = kb.ROOT
RULE = os.path.join(ROOT, "ontology", "rules", "graded-evidence.md")
LEVELS = ["decisive", "strong", "moderate", "weak", "slight"]
PRIOR_LEVELS = ["much-higher", "higher", "baseline", "lower", "much-lower", "excluded"]
ORIGINS = {"source", "elicited", "calibrated", "assumed", "n/a"}
SHAPES = {"trapezoid", "triangle", "left", "right", "word"}
PHASES = {"day", "night", "all", "any"}
PRIOR_FACETS = {"stage", "season", "system", "practice", "cultivar"}
TERM_HEAD = ["term", "quantity", "shape", "a", "b", "c", "d", "origin", "basis", "note"]
COND_HEAD = ["cond", "polarity", "terms", "stat", "strength", "origin", "basis", "wording", "group"]
PRIOR_HEAD = ["facet", "value", "level", "origin", "basis", "wording"]
QUANTITY_HEAD = ["quantity", "unit", "day", "night", "all", "min", "max", "margin"]


def tables(text):
    """Every table of a document as (header, rows); a cell loses its backticks."""
    found, block = [], []
    for line in text.split("\n") + [""]:
        if line.startswith("|"):
            block.append([c.strip().strip("`") for c in line.strip().strip("|").split("|")])
        elif block:
            if len(block) >= 2:
                found.append((block[0], [dict(zip(block[0], row)) for row in block[2:]]))
            block = []
    return found


def number(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def load_scheme():
    with open(RULE, encoding="utf-8") as handle:
        text = handle.read()
    scheme = {"levels": {}, "prior": {}, "discount": {}, "strength": "moderate", "base": 0.10}
    for header, rows in tables(text):
        if header[:2] == ["level", "point"]:
            for row in rows:
                scheme["levels"][row["level"]] = (float(row["low"]), float(row["point"]), float(row["high"]))
        if header[:2] == ["id", "default"]:
            for row in rows:
                pairs = {k.strip().strip("`"): float(v) for k, v in re.findall(r"`?([a-z-]+)`? ([0-9.]+)", row["value"])}
                if row["id"] == "D-PRIOR":
                    scheme["prior"] = pairs
                elif row["id"] == "D-DISCOUNT":
                    scheme["discount"] = pairs
                elif row["id"] == "D-STRENGTH":
                    scheme["strength"] = row["value"].strip("`")
                elif row["id"] == "D-BASE":
                    scheme["base"] = float(row["value"])
    return scheme


def load_base():
    """The quantities, the terms and the diagnoses of the knowledge base."""
    errors = []
    docs, _, _ = kb.load(errors)
    quantities, terms, diagnoses = {}, {}, []
    for doc in docs:
        found = tables("\n".join(doc["text"].split("\n")[doc["body_start"]:]))
        for header, rows in found:
            if header == QUANTITY_HEAD:
                for row in rows:
                    quantities[row["quantity"]] = row
            if header == TERM_HEAD:
                for row in rows:
                    row["_path"] = doc["path"]
                    terms.setdefault(row["term"], []).append(row)
        if doc["head"].get("type") == "diagnosis":
            conditions = [r for h, rows in found if h == COND_HEAD for r in rows]
            priors = [r for h, rows in found if h == PRIOR_HEAD for r in rows]
            diagnoses.append({"id": doc["head"].get("id"), "title": doc["head"].get("title"), "path": doc["path"],
                              "confidence": doc["head"].get("confidence", "undetermined"),
                              "base_rate": doc["head"].get("base_rate", "undetermined"),
                              "base_rate_origin": doc["head"].get("base_rate_origin", "n/a"),
                              "conditions": conditions, "priors": priors})
    return quantities, terms, diagnoses


def breakpoints(term, quantity):
    """The four breakpoints of a term with the defaults filled in, and whether a default entered; None when not evaluable."""
    margin = number(quantity.get("margin"))
    a, b, c, d = (number(term[k]) for k in "abcd")
    shape, filled = term["shape"], False

    def fill(value, neighbour, sign):
        nonlocal filled
        if value is not None:
            return value
        if neighbour is None or margin is None:
            return None
        filled = True
        return neighbour + sign * margin

    if shape == "word":
        return None, False
    if shape in ("trapezoid", "triangle"):
        if shape == "triangle" and c is None:
            c = b
        a, d = fill(a, b, -1), fill(d, c, +1)
        points = (a, b, c, d)
    elif shape == "right":
        a2, b2 = fill(a, b, -1), fill(b, a, +1)
        points = (a2, b2, None, None)
    else:
        c2, d2 = fill(c, d, -1), fill(d, c, +1)
        points = (None, None, c2, d2)
    needed = points[:2] if shape == "right" else points[2:] if shape == "left" else points
    return (points, filled) if all(p is not None for p in needed) else (None, False)


def membership(shape, points, value):
    a, b, c, d = points
    rise = 1.0 if shape == "left" else (1.0 if value >= b else 0.0 if value <= a else (value - a) / (b - a))
    fall = 1.0 if shape == "right" else (1.0 if value <= c else 0.0 if value >= d else (d - value) / (d - c))
    return min(rise, fall)


def clause_degree(clause, phase, case, quantities, terms, notes, origins):
    """The degree of one clause in one phase, or None when the case does not reach it."""
    kind, _, name = clause.partition(":")
    if kind == "obs":
        seen = case.get("observations", {}).get(name)
        return None if seen is None else (1.0 if seen else 0.0)
    rows = terms.get(name)
    if not rows:
        return None
    term = rows[0]
    quantity = quantities.get(term["quantity"])
    if quantity is None:
        return None
    feature = quantity.get(kind if kind != "any" else phase, "n/a")
    value = number(case.get("features", {}).get(feature))
    points, filled = breakpoints(term, quantity)
    if value is None or points is None:
        return None
    degree = membership(term["shape"], points, value)
    origins.add(term["origin"])
    if filled:
        origins.add("assumed")
    if 0.0 < degree < 1.0:
        notes.add(f"{feature} = {value:g} {quantity['unit']} lies in a transition of `{name}` (degree {degree:.2f})")
    return degree


def row_degree(row, case, quantities, terms, notes, origins):
    clauses = [c.strip() for c in row["terms"].split("&")]
    if row.get("stat", "mean") != "mean":
        return None
    results = []
    for phase in (("day", "night") if any(c.startswith("any:") for c in clauses) else ("all",)):
        local_notes, local_origins = set(), set()
        degrees = [clause_degree(c, phase, case, quantities, terms, local_notes, local_origins) for c in clauses]
        if all(d is not None for d in degrees):
            results.append((min(degrees), local_notes, local_origins))
    if not results:
        return None
    degree, local_notes, local_origins = max(results, key=lambda r: r[0])
    notes |= local_notes
    origins |= local_origins
    return degree


def evaluate(diagnosis, case, quantities, terms, scheme, end):
    """One diagnosis at one end of the bands (0 low, 1 point, 2 high)."""
    notes, origins = set(), {"assumed"}  # the discount by confidence is a default
    discount = scheme["discount"].get(diagnosis["confidence"], scheme["discount"]["very-low"])
    groups = {"supports": {}, "opposes": {}}
    evaluated, pending = 0, []
    for row in diagnosis["conditions"]:
        degree = row_degree(row, case, quantities, terms, notes, origins)
        if degree is None:
            pending.append(row["cond"])
            continue
        evaluated += 1
        strength = number(row["strength"])
        if strength is None:
            level = row["strength"] if row["strength"] in scheme["levels"] else scheme["strength"]
            strength = scheme["levels"][level][end]
            origins.add(row["origin"] if row["strength"] in scheme["levels"] and row["origin"] != "n/a" else "assumed")
        else:
            origins.add(row["origin"])
        mass = strength * degree * discount
        side = groups[row["polarity"]]
        side[row["group"]] = max(side.get(row["group"], 0.0), mass)
    support = opposition = 1.0
    for mass in groups["supports"].values():
        support *= 1.0 - mass
    for mass in groups["opposes"].values():
        opposition *= 1.0 - mass
    s, t = 1.0 - support, 1.0 - opposition
    b, d = s * (1.0 - t), t * (1.0 - s)
    u = 1.0 - b - d
    base = number(diagnosis["base_rate"])
    if base is None:
        base = scheme["base"]
    else:
        origins.add(diagnosis["base_rate_origin"])
    odds = base / (1.0 - base)
    for prior in diagnosis["priors"]:
        if prior["value"] in case.get("context", {}).get(prior["facet"], []):
            level = prior["level"] if prior["level"] in scheme["prior"] else "baseline"
            odds *= scheme["prior"][level]
            origins.add(prior["origin"] if prior["origin"] != "n/a" else "assumed")
    a = odds / (1.0 + odds)
    return {"id": diagnosis["id"], "title": diagnosis["title"], "P": b + a * u, "b": b, "d": d, "u": u, "a": a,
            "evaluated": evaluated, "defined": len(diagnosis["conditions"]), "pending": pending,
            "origins": sorted(origins - {"n/a"}), "notes": sorted(notes)}


def rank(case, quantities, terms, diagnoses, scheme):
    runs = [[evaluate(d, case, quantities, terms, scheme, end) for d in diagnoses if d["conditions"]] for end in (0, 1, 2)]
    orders = [[r["id"] for r in sorted(run, key=lambda r: -r["P"]) if r["b"] > 0 or r["d"] > 0] for run in runs]
    results = []
    for low, point, high in zip(*runs):
        values = (low["P"], point["P"], high["P"])
        point["interval"] = (min(values), max(values))
        results.append(point)
    results.sort(key=lambda r: (-r["P"], r["id"]))
    return {"ranking": results, "unknown": 1.0 - max([r["b"] for r in results] or [0.0]),
            "rank_unstable": not (orders[0] == orders[1] == orders[2]),
            "notes": sorted({n for r in results for n in r["notes"]}), "calibration": "uncalibrated"}


def show(result, limit):
    print("rank  P     interval      b     d     u     rows   diagnosis")
    listed = [r for r in result["ranking"] if r["evaluated"]][:limit]
    for n, r in enumerate(listed, 1):
        print(f"{n:<5} {r['P']:.2f}  {r['interval'][0]:.2f} to {r['interval'][1]:.2f}  {r['b']:.2f}  {r['d']:.2f}  {r['u']:.2f}  "
              f"{r['evaluated']} of {r['defined']} {r['id']} ({r['title']}); origins: {', '.join(r['origins'])}")
        if r["pending"]:
            print(f"      requires observation or data: {', '.join(r['pending'])}")
    print(f"unknown mass: {result['unknown']:.2f}")
    print(f"the scores are {result['calibration']}" + ("; the ranking is rank-unstable" if result["rank_unstable"] else ""))
    for note in result["notes"]:
        print(f"notice: {note}")
    silent = len([r for r in result["ranking"] if not r["evaluated"]])
    print(f"{silent} diagnoses have no row that the data of the case reaches")


def check(quantities, terms, diagnoses, scheme):
    problems, records = [], kb.ground_records()
    known = {gid for entries in records.values() for gid in entries}

    def basis_ok(path, label, origin, basis):
        ids = [x.strip() for x in basis.split(",") if x.strip()]
        if origin not in ORIGINS:
            problems.append((path, f"{label}: the origin `{origin}` is outside the vocabulary"))
        elif origin in ("source", "elicited"):
            grounds = [i for i in ids if i != "verbal-table-1"]
            if not grounds or any(i not in known for i in grounds):
                problems.append((path, f"{label}: the origin `{origin}` needs a basis of ground ids that exist, not `{basis}`"))
        elif origin == "assumed" and not re.match(r"^(D-[A-Z]+|D\d+-[a-z])$", basis):
            problems.append((path, f"{label}: the origin `assumed` needs a default or a decision as basis, not `{basis}`"))
        elif origin == "n/a" and basis != "n/a":
            problems.append((path, f"{label}: the origin `n/a` has the basis `n/a`"))
        return ids

    for name, rows in sorted(terms.items()):
        path = rows[0]["_path"]
        if len(rows) > 1:
            problems.append((path, f"the term `{name}` stands {len(rows)} times"))
        term = rows[0]
        quantity = quantities.get(term["quantity"])
        if quantity is None:
            problems.append((path, f"the term `{name}` names the unknown quantity `{term['quantity']}`"))
            continue
        if not name.startswith(term["quantity"] + ".") or term["shape"] not in SHAPES:
            problems.append((path, f"the term `{name}` has no id `<quantity>.<name>` or no shape of the vocabulary"))
            continue
        numbers = [number(term[k]) for k in "abcd"]
        stated = [n for n in numbers if n is not None]
        if stated != sorted(stated) or any(not number(quantity["min"]) <= n <= number(quantity["max"]) for n in stated):
            problems.append((path, f"the breakpoints of `{name}` do not ascend or leave the range of the quantity"))
        if any(term[k] not in ("undetermined", "n/a") and number(term[k]) is None for k in "abcd"):
            problems.append((path, f"a breakpoint of `{name}` is no number, `undetermined` or `n/a`"))
        if not stated:
            if term["shape"] != "word" or term["origin"] != "n/a":
                problems.append((path, f"the term `{name}` has no number: its shape is `word` and its origin `n/a`"))
            continue
        ids = basis_ok(path, f"the term `{name}`", term["origin"], term["basis"])
        if term["origin"] == "source":
            quotes = " ".join(records.get(i.split(".")[0], {}).get(i, ("", ""))[1] for i in ids)
            tokens = {float(t) for t in re.findall(r"\d+(?:\.\d+)?", quotes)}
            for n in stated:
                if n not in tokens:
                    problems.append((path, f"the breakpoint {n:g} of `{name}` stands in no record of its basis"))
    observations = set()
    for doc_tables in (tables(open(os.path.join(kb.DOCS, "entities", f), encoding="utf-8").read())
                       for f in sorted(os.listdir(os.path.join(kb.DOCS, "entities"))) if f.endswith(".md")):
        for header, rows in doc_tables:
            observations |= {row[header[0]].rstrip("\u203b") for row in rows if row[header[0]].startswith("OBS_")}
    for diagnosis in diagnoses:
        path, seen = diagnosis["path"], set()
        for row in diagnosis["conditions"]:
            label = f"row `{row['cond']}`"
            if row["cond"] in seen:
                problems.append((path, f"{label} stands twice"))
            seen.add(row["cond"])
            if row["polarity"] not in ("supports", "opposes") or row["stat"] not in ("mean", "min", "max") or not row["group"]:
                problems.append((path, f"{label}: the polarity, the stat or the group is outside its form"))
            for clause in (c.strip() for c in row["terms"].split("&")):
                kind, _, name = clause.partition(":")
                if kind == "obs":
                    if not re.match(r"^OBS_[A-Z_]+=[a-z0-9-]+$", name) or name.split("=")[0] not in observations:
                        problems.append((path, f"{label}: `{clause}` is no `obs:<observation id>=<finding>` of the registry"))
                elif kind not in PHASES or name not in terms:
                    problems.append((path, f"{label}: `{clause}` names no phase of the vocabulary or no term that exists"))
                elif quantities.get(terms[name][0]["quantity"], {}).get(kind, "x") == "n/a":
                    problems.append((path, f"{label}: the quantity of `{name}` has no feature for the phase `{kind}`"))
            strength = row["strength"]
            if strength == "undetermined":
                if row["origin"] != "n/a" or row["basis"] != "n/a":
                    problems.append((path, f"{label}: an undetermined strength has the origin `n/a` and the basis `n/a`"))
                continue
            value = number(strength)
            if value is None and strength not in LEVELS or value is not None and not 0.0 < value < 1.0:
                problems.append((path, f"{label}: the strength `{strength}` is no level and no number in (0, 1)"))
            if value is None and row["origin"] not in ("elicited", "assumed") or value is not None and row["origin"] == "elicited":
                problems.append((path, f"{label}: a level is `elicited` or `assumed`, a number `source`, `calibrated` or `assumed`"))
            basis_ok(path, label, row["origin"], row["basis"])
            if row["origin"] == "elicited" and row["wording"] in ("none", ""):
                problems.append((path, f"{label}: an elicited level stores the wording of the source"))
        for row in diagnosis["priors"]:
            label = f"prior `{row['facet']}={row['value']}`"
            if row["facet"] not in PRIOR_FACETS or row["level"] not in PRIOR_LEVELS + ["undetermined"]:
                problems.append((path, f"{label}: the facet or the level is outside the vocabulary"))
            elif row["level"] == "undetermined":
                if row["origin"] != "n/a":
                    problems.append((path, f"{label}: an undetermined level has the origin `n/a`"))
            else:
                basis_ok(path, label, row["origin"], row["basis"])
    return problems


def selftest():
    scheme = load_scheme()
    quantities = {"air-temp": {"unit": "C", "day": "FT_DAYTEMP", "night": "FT_NIGHTTEMP", "all": "n/a", "margin": "2"},
                  "rh": {"unit": "%", "day": "FT_DAY_RH", "night": "FT_NIGHT_RH", "all": "FT_RH", "margin": "5"},
                  "substrate-ec": {"unit": "dS/m", "day": "n/a", "night": "n/a", "all": "FT_REC", "margin": "0.2"}}
    term = lambda q, shape, a, b, c, d: [{"quantity": q, "shape": shape, "a": a, "b": b, "c": c, "d": d, "origin": "source"}]
    terms = {"air-temp.gray-mold-range": term("air-temp", "trapezoid", "undetermined", "15", "20", "undetermined"),
             "rh.excess": term("rh", "right", "85", "undetermined", "n/a", "n/a"),
             "substrate-ec.high": term("substrate-ec", "right", "1.2", "1.5", "n/a", "n/a")}
    cond = lambda i, t, s, g: {"cond": i, "polarity": "supports", "terms": t, "stat": "mean", "strength": s,
                               "origin": "elicited" if s != "undetermined" else "n/a", "group": g}
    mold = {"id": "DX_GRAY_MOLD", "title": "Gray mold", "confidence": "low", "base_rate": "undetermined", "base_rate_origin": "n/a",
            "conditions": [cond("GM-1", "any:air-temp.gray-mold-range & any:rh.excess", "strong", "humid-period"),
                           cond("GM-2", "night:rh.excess", "strong", "humid-period"),
                           cond("GM-3", "obs:OBS_FERTILIZATION=nitrogen-biased", "strong", "GM-3"),
                           cond("GM-4", "obs:OBS_NONNUTRIENT=sudden-temperature-fall-unheated", "undetermined", "GM-4")],
            "priors": [{"facet": "stage", "value": "fruiting", "level": "much-higher", "origin": "elicited"}]}
    salt = {"id": "DX_SALT", "title": "Salt injury", "confidence": "low", "base_rate": "undetermined", "base_rate_origin": "n/a",
            "conditions": [cond("SI-1", "all:substrate-ec.high", "undetermined", "substrate-ec"),
                           cond("SI-2", "obs:OBS_ROOT=fine-roots-brown-or-absent", "strong", "root-observation")], "priors": []}
    cases = [
        ("gray mold by phase", [mold], {"features": {"FT_DAYTEMP": 19.0, "FT_DAY_RH": 71, "FT_NIGHTTEMP": 14.0, "FT_NIGHT_RH": 92},
                                        "context": {"stage": ["fruiting"]}}, (0.64, 0.48, 0.52, 0.58, 0.68)),
        ("substrate EC, sensors only", [salt], {"features": {"FT_REC": 1.38}}, (0.26, 0.18, 0.82, None, None)),
        ("substrate EC with the root observation", [salt],
         {"features": {"FT_REC": 1.38}, "observations": {"OBS_ROOT=fine-roots-brown-or-absent": True}}, (0.62, 0.574, 0.426, 0.52, 0.68)),
    ]
    failed = 0
    for name, diagnoses, case, (p, b, u, low, high) in cases:
        r = rank(case, quantities, terms, diagnoses, scheme)["ranking"][0]
        got = (r["P"], r["b"], r["u"], r["interval"][0], r["interval"][1])
        ok = all(want is None or abs(have - want) < 0.006 for have, want in zip(got, (p, b, u, low, high)))
        failed += not ok
        print(f"{'OK' if ok else 'FAIL'} {name}: P {got[0]:.3f}, b {got[1]:.3f}, u {got[2]:.3f}, interval {got[3]:.3f} to {got[4]:.3f}")
    return 1 if failed else 0


def farm_case(farm):
    import classifier_check as cc
    data = os.path.join(ROOT, "reference", "online2", "data")
    features = cc.environment_features(data, farm)
    features.update(cc.rootzone_features(cc.load_grouped(os.path.join(data, "R_rootzone", "root_data.csv")).get(farm, [])))
    features.update(cc.growth_features(cc.load_grouped(os.path.join(data, "G_growth", "growth_data.csv")).get(farm, [])))
    features["FT_DIF"] = features["FT_DAYTEMP"] - features["FT_NIGHTTEMP"]
    return {"features": {k: v for k, v in features.items() if v == v}, "observations": {}, "context": {}}


def benchmark(quantities, terms, diagnoses, scheme):
    """Information, no gate: the labels belong to synthetic data and the cases hold no observation."""
    import csv
    first = believed = total = 0
    with open(os.path.join(ROOT, "reference", "online2", "example_set", "diagnosis_labels.csv"), encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            result = rank(farm_case(row["farm_id"].strip()), quantities, terms, diagnoses, scheme)
            ids = [r["id"] for r in result["ranking"] if r["b"] > 0]
            want = row["diagnosis_id"].strip()
            place = ids.index(want) + 1 if want in ids else None
            total, first, believed = total + 1, first + (place == 1), believed + (place is not None)
            print(f"{row['farm_id'].strip()}  label {want}  rank {place or 'none'}  first {ids[0] if ids else 'none'}")
    print(f"graded benchmark, sensors only: the label is first for {first} of {total} farms and has belief for {believed}")
    return 0


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[1] == "selftest":
        return selftest()
    quantities, terms, diagnoses = load_base()
    scheme = load_scheme()
    if argv[1] == "check":
        problems = check(quantities, terms, diagnoses, scheme)
        for path, message in problems:
            print(f"FAIL {kb.rel(path)}: {message}")
        rows = sum(len(d["conditions"]) for d in diagnoses)
        print(f"{'kb graded: ' + str(len(problems)) + ' problems' if problems else 'OK graded'}: {len(terms)} terms, {rows} condition rows "
              f"of {sum(1 for d in diagnoses if d['conditions'])} diagnoses")
        return 1 if problems else 0
    if argv[1] == "benchmark":
        return benchmark(quantities, terms, diagnoses, scheme)
    if argv[1] != "rank":
        print(f"graded: the command `{argv[1]}` is unknown")
        return 2
    case = {"features": {}, "observations": {}, "context": {}}
    args = argv[2:]
    if "--case" in args:
        with open(args[args.index("--case") + 1], encoding="utf-8") as handle:
            case.update(json.load(handle))
    if "--farm" in args:
        case = farm_case(args[args.index("--farm") + 1])
    for pair in (a for a in args if "=" in a and not a.startswith("--")):
        key, _, value = pair.rpartition("=") if pair.startswith("OBS_") else pair.partition("=")
        if key.startswith("OBS_"):
            case["observations"][key] = value.lower() in ("true", "yes", "1")
        elif key.startswith("FT_"):
            case["features"][key] = float(value)
        else:
            case["context"].setdefault(key, []).append(value)
    result = rank(case, quantities, terms, diagnoses, scheme)
    if "--json" in args:
        print(json.dumps(result, indent=1))
    else:
        show(result, 15)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
