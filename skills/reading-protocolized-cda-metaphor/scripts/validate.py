#!/usr/bin/env python3
"""Check a coding table against its module's schema: columns, closed code lists, patterns.

Usage: python3 validate.py TABLE --schema NAME [--domains FILE]

  NAME       the table's schema: SA, SACT, TR, AP-ATT, AP-ENG, LG, DHA, SPR, FOC, GEN, LW, CM
             (only the schemas of the families in this installation are present)
  --domains  CM only: the closed domain list to check `domain` against instead of MD-1 (track B:
             the frozen groups file data/groups.md; a design note's project domains: a plain list)

Prints each violation with its row and line, then a total. Exit status 1 if there is any.
Empty cells are allowed in every method column (core §4); row, loc and span must be filled.
A candidate file (eng_candidates.py, dha_candidates.py: columns `marker` and `cand` after `span`) is
recognised by its header: every candidate needs a disposition (a code, or the schema's NOT_ value with
"rule N" or "unit" in notes), and rows added by hand carry marker `manual` and a code. NOT_MARKER (AP-ENG) and
NOT_UNIT (DHA) are accepted only in a candidate file.
"""
import argparse
import re
import sys

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import load_schema, read_table

REQUIRED = ("row", "loc", "span")


def read_domains(path):
    """Domain IDs from a groups file ('ID: X' lines), a JSON list or map, or one ID per line."""
    import json
    text = open(path, encoding="utf-8").read()
    if path.endswith(".json"):
        data = json.loads(text)
        return list(data)
    ids = [ln.split(":", 1)[1].strip() for ln in text.splitlines() if ln.strip().startswith("ID:")]
    return ids or [ln.strip().strip("`") for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]


def check_value(col, d, v, row):
    """Return a reason string if v is not allowed in column col, else None."""
    if v == "":
        return "empty" if col in REQUIRED else None
    kind = d["kind"]
    if kind == "open":
        return None
    if kind == "pattern":
        return None if re.fullmatch(d["pattern"], v) else f"does not match {d['what']}"
    values = d["values"]
    parts = v.split(d["multi"]) if d.get("multi") else [v]
    bad = [p for p in parts if p not in values]
    if bad:
        return f"not in the list of `{col}`" + (f" ({', '.join(bad)})" if len(parts) > 1 else "")
    if d.get("depends_on"):
        key = row.get(d["depends_on"], "")
        allowed = d["by"].get(key)
        if allowed is None and d.get("otherwise") == "empty":
            return f"must be empty when {d['depends_on']}={key or '(empty)'}"
        if allowed is not None and v not in allowed:
            return f"not a code of {d['depends_on']}={key}"
    return None


def check_candidates(path, rows, cand, out):
    """Every candidate has a disposition; NOT_ rows name their rule; manual rows carry a code."""
    n = 0
    disp, not_value = cand["disposition"], cand["not_value"]
    for r in rows:
        v, marker = r.get(disp, ""), r.get("marker", "")
        where = f"{path}: row {r.get('row', '?')}"
        if not marker:
            out(f"{where}: `marker` is empty (the marker of a candidate, or `manual` for a row added by hand)")
            n += 1
        if not v:
            out(f"{where}: no disposition in `{disp}` (a code, or {not_value} with its reason in notes)")
            n += 1
        elif v == not_value:
            if marker == "manual":
                out(f"{where}: a row added by hand cannot be {not_value}; delete it instead")
                n += 1
            if not re.search(r"\brule \d+|\bunit\b", r.get("notes", "")):
                out(f"{where}: {not_value} needs its reason in notes: 'rule N' (a rule of the module that "
                    f"excludes it) or 'unit' (the definition of the unit excludes it)")
                n += 1
    return n


def validate(path, schema, domains=None, out=print):
    """Return the number of violations; print each through `out`."""
    header, rows, bad = read_table(path, on_bad="collect")
    n = 0
    cand = schema.get("candidates")
    is_cand = bool(cand) and all(c in header for c in cand["columns"])
    columns = schema["columns"][:3] + cand["columns"] + schema["columns"][3:] if is_cand else schema["columns"]
    if header != columns:
        missing = [c for c in columns if c not in header]
        extra = [c for c in header if c not in columns]
        msg = "header differs from schema " + schema["table"]
        if missing:
            msg += f"; missing: {', '.join(missing)}"
        if extra:
            msg += f"; not in schema: {', '.join(extra)}"
        if not missing and not extra:
            msg += "; same columns in another order"
        out(f"{path}: {msg}")
        n += 1
    for line_no, cells in bad:
        out(f"{path}:{line_no}: {len(cells)} cells, header has {len(header)}")
        n += 1
    codes = dict(schema["codes"])
    if is_cand:
        d = dict(codes[cand["disposition"]])
        d["values"] = list(d["values"]) + [cand["not_value"]]
        codes[cand["disposition"]] = d
        n += check_candidates(path, rows, cand, out)
    if domains is not None and "domain" in codes:
        codes["domain"] = {"kind": "closed", "values": domains}
    for r in rows:
        for col, v in r.items():
            d = codes.get(col)
            if d is None:
                continue
            reason = check_value(col, d, v, r)
            if reason and cand and not is_cand and col == cand["disposition"] and v == cand["not_value"]:
                reason += " (accepted only in a candidate file)"
            if reason:
                out(f"{path}: row {r.get('row', '?')}: {col}={v!r}: {reason}")
                n += 1
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("table")
    ap.add_argument("--schema", required=True)
    ap.add_argument("--domains")
    a = ap.parse_args()
    schema = load_schema(a.schema)
    n = validate(a.table, schema, read_domains(a.domains) if a.domains else None)
    print(f"{a.table}: {'OK' if not n else str(n) + ' violations'} (schema {schema['table']})")
    sys.exit(1 if n else 0)


if __name__ == "__main__":
    main()
