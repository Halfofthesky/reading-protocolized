#!/usr/bin/env python3
"""Derived Genette type per section from a FOC table (narrative FOC.5.6), counted by rows or by sentences.

Usage:
  python3 foc_types.py INDEX FOC_TABLE --section NAME=FIRST-LAST [...] [--group ID=A,B,C ...]
                       [--unit row|sentence|both]

Sections are paragraph ranges (page ranges in page mode, where the unit is the page).
By rows: INT share = INT rows / all rows of the section (earlier row-based runs).
By sentences: a row covering several sentences counts for each of them; a sentence split into
several rows counts once for each distinct psy value it carries. INT share = sentences with an
INT row / sentences with any row; top share = sentences with INT on the leading ID / sentences with
any INT row. Group IDs count for each member (narrative 0.2).
Rule 3 (ZERO: three or more IDs within single paragraphs with frequent RETRO/OVERVIEW) is not
automated: the script names the candidates (3+ INT IDs in one paragraph) for the coder to check.
"""
import argparse
from collections import Counter, defaultdict

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import expand, load_index, load_rows, unit_number


def derive(n_all, n_int, ints, thresholds=(0.30, 0.80, 0.20)):
    """Rules 1, 2, 4, 5 of FOC.5.6 (rule 3 is left to the coder)."""
    if n_all == 0:
        return "no rows"
    share = n_int / n_all
    if share < thresholds[0] or not ints:
        return f"EXTERNAL (INT share {share:.0%})"
    lead, n = ints.most_common(1)[0]
    top = n / n_int
    if top >= thresholds[1]:
        return f"INTERNAL-FIXED {lead} (INT {share:.0%}, top {top:.0%})"
    big = [i for i, k in ints.items() if k / n_int >= thresholds[2]]
    if len(big) >= 2:
        return f"INTERNAL-VARIABLE {'+'.join(sorted(big))} (INT {share:.0%}, top {lead} {top:.0%})"
    return f"INTERNAL-FIXED {lead}, borderline (INT {share:.0%}, top {top:.0%})"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("index")
    ap.add_argument("table")
    ap.add_argument("--section", action="append", required=True)
    ap.add_argument("--group", action="append", default=[])
    ap.add_argument("--unit", choices=["row", "sentence", "both"], default="both")
    a = ap.parse_args()

    keys = list(load_index(a.index))
    pos = {k: i for i, k in enumerate(keys)}
    pref = "p." if keys and keys[0].startswith("p.") else "¶"
    groups = {g.split("=")[0]: g.split("=")[1].split(",") for g in a.group}
    members = lambda i: groups.get(i, [i])
    rows = load_rows(a.table)
    cover = {id(r): expand(r.get("loc", ""), keys, pos) for r in rows}

    for spec in a.section:
        name, rng = spec.split("=")
        lo, hi = map(int, rng.split("-"))
        srows = [r for r in rows if cover[id(r)] and lo <= unit_number(cover[id(r)][0]) <= hi]
        out = [f"{name} ({pref}{lo}-{hi})"]
        if a.unit in ("row", "both"):
            ints = Counter()
            n_int = 0
            for r in srows:
                if r["psy"].startswith("INT:"):
                    n_int += 1
                    for m in members(r["psy"][4:]):
                        ints[m] += 1
            short = " short section" if len(srows) < 15 else ""
            out.append(f"  by rows      n={len(srows):3}{short}: {derive(len(srows), n_int, ints)}")
        if a.unit in ("sentence", "both"):
            psy_by_sent = defaultdict(set)
            for r in srows:
                for k in cover[id(r)]:
                    if lo <= unit_number(k) <= hi:
                        psy_by_sent[k].add(r["psy"])
            ints = Counter()
            n_int = 0
            for k, ps in psy_by_sent.items():
                ids = {m for p in ps if p.startswith("INT:") for m in members(p[4:])}
                if ids:
                    n_int += 1
                    ints.update(ids)
            n = len(psy_by_sent)
            short = " short section" if n < 15 else ""
            out.append(f"  by sentences n={n:3}{short}: {derive(n, n_int, ints)}")
        per_par = defaultdict(set)
        for r in srows:
            if r["psy"].startswith("INT:"):
                for k in cover[id(r)]:
                    per_par[unit_number(k)].update(members(r["psy"][4:]))
        zero = [p for p, ids in per_par.items() if len(ids) >= 3]
        if zero:
            out.append(f"  rule 3 candidates (3+ INT IDs in one paragraph): {pref}{(', ' + pref).join(map(str, sorted(zero)))}")
        print("\n".join(out))


if __name__ == "__main__":
    main()
