#!/usr/bin/env python3
"""Count categories in counting units (core, Section 2c).

For each value (or combination of values) of the given columns, report the number of rows
and the number of counting units (sentences, paragraphs or pages) that contain at least one row.

Usage:
  python3 presence.py INDEX TABLE COLUMN [COLUMN ...] [--unit sentence|paragraph]
                      [--where col=VAL ...] [--units-file FILE] [--part NAME=FIRST-LAST ...]

  INDEX       index.json from ta_locate.py
  TABLE       a pipe table with a header row starting "row|"
  COLUMN      one or more columns; several columns are combined as A:B
  --unit      sentence (default) or paragraph; in page mode the unit is always the page
  --where     keep only rows with col=VAL (repeatable; VAL may be a comma list)
  --units-file  JSON list (or {key: label} map, keys whose value is AUTHOR) of the units in scope,
              used as the denominator (e.g. authorial sentences from a voice map)
  --part      report separately for paragraph ranges (page ranges in page mode),
              e.g. --part I=1-58 --part II=59-90
"""
import argparse
from collections import defaultdict

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import expand, load_index, load_rows, load_units, unit_number


def unit_of(key, unit):
    return key.split(".")[0] if unit == "paragraph" and key.startswith("¶") else key


def report(index, rows, columns, unit="sentence", units_file=None, parts=()):
    """Print the presence tables; also used by counts.py."""
    keys = list(index)
    pos = {k: i for i, k in enumerate(keys)}
    scope = load_units(units_file) if units_file else keys
    all_parts = [("all", 0, 10 ** 9)] + list(parts)
    pref = "p." if keys and keys[0].startswith("p.") else "¶"
    bad = [r.get("row") for r in rows if not expand(r.get("loc", ""), keys, pos)]
    if bad:
        print(f"WARNING: unresolved loc in rows {bad[:20]}; run ta_locate.py fill first")

    for name, lo, hi in all_parts:
        in_part = lambda k: lo <= unit_number(k) <= hi
        denom = {unit_of(k, unit) for k in scope if in_part(k)}
        n_rows, units = defaultdict(int), defaultdict(set)
        for r in rows:
            cov = [k for k in expand(r.get("loc", ""), keys, pos) if in_part(k)]
            if not cov:
                continue
            cat = ":".join(r.get(c, "") for c in columns) or "(empty)"
            n_rows[cat] += 1
            units[cat].update(unit_of(k, unit) for k in cov)
        label = "" if name == "all" else f" — part {name} ({pref}{lo}-{hi})"
        print(f"\n{'/'.join(columns)} by {unit}{label}; units in scope: {len(denom)}")
        print(f"| category | {unit}s | share | rows |")
        print("|---|---|---|---|")
        for cat in sorted(units, key=lambda c: (-len(units[c]), c)):
            u = len(units[cat] & denom) if units_file else len(units[cat])
            share = f"{u / len(denom):.0%}" if denom else "-"
            print(f"| {cat} | {u} | {share} | {n_rows[cat]} |")
        allu = set().union(*units.values()) if units else set()
        if units_file:
            allu &= denom
        print(f"| ANY | {len(allu)} | {len(allu) / len(denom):.0%} | {sum(n_rows.values())} |" if denom else "")


def parse_parts(specs):
    out = []
    for p in specs:
        name, rng = p.split("=")
        lo, hi = rng.split("-")
        out.append((name, int(lo), int(hi)))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("index")
    ap.add_argument("table")
    ap.add_argument("columns", nargs="+")
    ap.add_argument("--unit", choices=["sentence", "paragraph"], default="sentence")
    ap.add_argument("--where", action="append", default=[])
    ap.add_argument("--units-file")
    ap.add_argument("--part", action="append", default=[])
    a = ap.parse_args()

    where = [(c, set(v.split(","))) for c, v in (w.split("=", 1) for w in a.where)]
    rows = [r for r in load_rows(a.table) if all(r.get(c, "") in vals for c, vals in where)]
    report(load_index(a.index), rows, a.columns, a.unit, a.units_file, parse_parts(a.part))


if __name__ == "__main__":
    main()
