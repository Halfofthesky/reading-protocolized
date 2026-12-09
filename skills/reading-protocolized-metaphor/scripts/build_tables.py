#!/usr/bin/env python3
"""Build a toolbox pipe table from a compact source file (core, Section 2b).

Usage: python3 build_tables.py SOURCE [SOURCE ...]

Source file: header lines, then one row per line.
  #table: data/spr.txt                      output path (relative to the working directory)
  #columns: row|loc|span|cat|who|emb|...|notes
  #fixed: cat who                           columns given positionally after loc and span
  #defaults: emb=0                          optional default values
  loc @ span @ <fixed 1> @ <fixed 2> [@ col=value ; col=value ...]
`#module: SPR` may replace `#columns:`: the columns then come from the module's schema
(schemas/SPR.json), and without `#fixed:` the fixed columns are the schema's ID and positional
columns.
Lines starting with '#' (other than the headers) and empty lines are skipped. `row` is numbered
automatically; the span is wrapped in double quotes. A pipe in any value, an unknown column or a
missing field stops the build.

Short form (opt-in; not yet validated for reliability checks). With `#module: NAME` and the
header line `#aliases: on`, a row is written
  loc @ span @ <ID columns> @ <codes of the positional columns> [@ col=value ; ...]
ID values and codes are separated by spaces, "-" for an empty cell; the ID field is left out for
a module without ID columns. Codes may be given as the short forms listed under "aliases" in the
schema; the table always receives the canonical codes. An unknown code or alias stops the build
with its line number. `#defaults:` is not allowed in the short form.
"""
import re
import sys

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import load_schema


def resolve(schema, col, value, src, n):
    """Canonical code for a value of a closed column (alias or code); checks patterns."""
    d = schema["codes"].get(col)
    if d is None or value == "":
        return value
    if d["kind"] == "closed":
        out = []
        for v in (value.split(d["multi"]) if d.get("multi") else [value]):
            if v in d["values"]:
                out.append(v)
                continue
            canon = schema.get("aliases", {}).get(col, {}).get(v.lower())
            if canon is None:
                raise SystemExit(f"{src}:{n}: unknown code or alias '{v}' for column {col}")
            out.append(canon)
        return (d.get("multi") or "").join(out)
    if d["kind"] == "pattern" and not re.fullmatch(d["pattern"], value):
        raise SystemExit(f"{src}:{n}: '{value}' does not fit column {col} ({d['what']})")
    return value


def build(src):
    meta, rows, schema = {}, [], None
    for n, line in enumerate(open(src, encoding="utf-8"), 1):
        line = line.rstrip("\n")
        if line.startswith("#"):
            for key in ("table", "columns", "fixed", "defaults", "module", "aliases"):
                if line.startswith(f"#{key}:"):
                    meta[key] = line.split(":", 1)[1].strip()
            continue
        if not line.strip():
            continue
        if "module" in meta and schema is None:
            schema = load_schema(meta["module"])
            meta.setdefault("columns", "|".join(schema["columns"]))
            meta.setdefault("fixed", " ".join(schema["id_columns"] + schema["positional"]))
        short = meta.get("aliases", "").lower() == "on"
        if short and schema is None:
            raise SystemExit(f"{src}: '#aliases: on' needs '#module: NAME'")
        if short and meta.get("defaults"):
            raise SystemExit(f"{src}: '#defaults' is not allowed with '#aliases: on'")
        cols = meta["columns"].split("|")
        parts = [p.strip() for p in line.split(" @ ")]
        if short:
            rec = {}
            ids, pos = schema["id_columns"], schema["positional"]
            need = 2 + (1 if ids else 0) + 1
            if len(parts) < need:
                raise SystemExit(f"{src}:{n}: too few fields")
            rec["loc"], rec["span"] = parts[0], '"' + parts[1] + '"'
            fields = parts[2:need]
            if ids:
                vals = fields.pop(0).split()
                if len(vals) != len(ids):
                    raise SystemExit(f"{src}:{n}: {len(vals)} ID values for {len(ids)} ID columns ({' '.join(ids)})")
                for c, v in zip(ids, vals):
                    rec[c] = resolve(schema, c, "" if v == "-" else v, src, n)
            codes = fields[0].split()
            if len(codes) != len(pos):
                raise SystemExit(f"{src}:{n}: {len(codes)} codes for {len(pos)} positional columns ({' '.join(pos)})")
            for c, v in zip(pos, codes):
                rec[c] = resolve(schema, c, "" if v == "-" else v, src, n)
            extra = parts[need] if len(parts) > need else ""
        else:
            fixed = meta.get("fixed", "").split()
            rec = dict(kv.split("=", 1) for kv in meta.get("defaults", "").split() if "=" in kv)
            if len(parts) < 2 + len(fixed):
                raise SystemExit(f"{src}:{n}: too few fields")
            rec["loc"], rec["span"] = parts[0], '"' + parts[1] + '"'
            for c, v in zip(fixed, parts[2:2 + len(fixed)]):
                rec[c] = v
            extra = parts[2 + len(fixed)] if len(parts) > 2 + len(fixed) else ""
        if extra:
            for kv in extra.split(" ; "):
                k, v = kv.split("=", 1)
                if k.strip() not in cols:
                    raise SystemExit(f"{src}:{n}: unknown column {k.strip()}")
                rec[k.strip()] = resolve(schema, k.strip(), v.strip(), src, n) if short else v.strip()
        bad = [k for k, v in rec.items() if "|" in v]
        if bad:
            raise SystemExit(f"{src}:{n}: pipe in {bad}")
        rec["row"] = str(len(rows) + 1)
        rows.append("|".join(rec.get(c, "") for c in cols))
    with open(meta["table"], "w", encoding="utf-8") as f:
        f.write(meta["columns"] + "\n" + "\n".join(rows) + "\n")
    print(f"{src}: {len(rows)} rows -> {meta['table']}")


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    for s in sys.argv[1:]:
        build(s)


if __name__ == "__main__":
    main()
