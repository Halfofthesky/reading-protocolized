#!/usr/bin/env python3
"""Validate a coding table, then print every count its module's summary block reports.

Usage:
  python3 counts.py INDEX TABLE --schema NAME [--units-file F] [--part NAME=A-B ...] [--words]
                    [--unit sentence|paragraph] [--domains FILE]

  INDEX       index.json from ta_locate.py
  TABLE       the module's table, after ta_locate.py fill
  --schema    SA, SACT, TR, AP-ATT, AP-ENG, LG, DHA, SPR, FOC, GEN, LW, CM
  --units-file, --part, --unit   as in presence.py
  --words     also print word shares for the counts the schema marks as word-based (SPR, GEN):
              long spans are expanded to their full text (core §2a); for tables with `emb`, only
              level-0 rows count. Warns if level-0 rows do not add up to the text's word count.
  --domains   CM: closed domain list for validation (see validate.py)

Each count is printed as presence.py prints it (units, share, rows). One call per table gives the
figures a summary block needs. A count whose schema entry merges values (SACT: AGENTIALISED against
NO_HUMAN_DOER, the other three codes of `agency`) is printed under a line that names the merge.
"""
import argparse
from collections import defaultdict

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from presence import parse_parts, report
from ta_common import (LONG_SEP, count_words, expand, load_index, load_schema, load_units, read_table,
                       squash, unit_number)
from validate import read_domains, validate


def span_words(row, index, keys, pos):
    """Words of the text a row covers: the span, or head … tail expanded from the source."""
    span = row.get("span", "").strip('"')
    parts = LONG_SEP.split(span)
    if len(parts) != 2:
        return count_words(span)
    cover = expand(row.get("loc", ""), keys, pos)
    text = squash(" ".join(index[k] for k in cover))
    h, t = squash(parts[0]), squash(parts[1])
    i = text.find(h)
    j = text.find(t, max(i, 0))
    if i < 0 or j < 0:
        return count_words(text)  # punctuation variant: whole loc range
    return count_words(text[i:j + len(t)])


def word_shares(index, rows, spec, scope, parts):
    keys = list(index)
    pos = {k: i for i, k in enumerate(keys)}
    cols = spec["columns"]
    merge = {v: k for k, vs in spec.get("merge", {}).items() for v in vs}
    top = [r for r in rows if r.get("emb", "0") in ("0", "")]
    pref = "p." if keys and keys[0].startswith("p.") else "¶"
    for name, lo, hi in [("all", 0, 10 ** 9)] + list(parts):
        in_part = [r for r in top if (lambda c: c and lo <= unit_number(c[0]) <= hi)(expand(r.get("loc", ""), keys, pos))]
        w, n = defaultdict(int), defaultdict(int)
        for r in in_part:
            cat = ":".join(merge.get(r.get(c, ""), r.get(c, "")) for c in cols) or "(empty)"
            w[cat] += span_words(r, index, keys, pos)
            n[cat] += 1
        total = sum(w.values())
        text_words = sum(count_words(index[k]) for k in scope if lo <= unit_number(k) <= hi)
        label = "" if name == "all" else f" — part {name} ({pref}{lo}-{hi})"
        print(f"\n{'/'.join(cols)} by words, level-0 rows{label}; words coded: {total} of {text_words}")
        print("| category | words | share | rows |")
        print("|---|---|---|---|")
        for cat in sorted(w, key=lambda c: (-w[c], c)):
            share = f"{w[cat] / total:.1%}" if total else "-"
            print(f"| {cat} | {w[cat]} | {share} | {n[cat]} |")
        if total != text_words:
            kind = "surplus: overlapping rows or a failed expansion" if total > text_words else \
                "deficit: words without a level-0 row"
            print(f"WARNING: level-0 rows cover {total} words, the text in scope has {text_words} ({kind})")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("index")
    ap.add_argument("table")
    ap.add_argument("--schema", required=True)
    ap.add_argument("--units-file")
    ap.add_argument("--part", action="append", default=[])
    ap.add_argument("--unit", choices=["sentence", "paragraph"], default="sentence")
    ap.add_argument("--words", action="store_true")
    ap.add_argument("--domains")
    a = ap.parse_args()

    schema = load_schema(a.schema)
    n = validate(a.table, schema, read_domains(a.domains) if a.domains else None)
    print(f"validation: {'OK' if not n else str(n) + ' violations; fix them before reporting these counts'}")
    index = load_index(a.index)
    header, rows = read_table(a.table)
    parts = parse_parts(a.part)
    scope = load_units(a.units_file) if a.units_file else list(index)
    for spec in schema["summary_counts"]:
        cols = spec["columns"]
        if any(c not in header for c in cols):
            print(f"\n{'/'.join(cols)}: skipped, column missing from the table")
            continue
        if spec.get("words"):
            if a.words:
                word_shares(index, rows, spec, scope, parts)
            continue
        merge = {v: k for k, vs in spec.get("merge", {}).items() for v in vs}
        use = [dict(r, **{c: merge.get(r.get(c, ""), r.get(c, "")) for c in cols}) for r in rows] if merge else rows
        if merge:  # a merged count (v.3.6.2: SACT agency, a human doer against none) is labelled above its table
            print(f"\n{'/'.join(cols)}, merged: " + "; ".join(f"{k} = {' + '.join(vs)}"
                                                              for k, vs in spec["merge"].items()))
        report(index, use, cols, a.unit, a.units_file, parts)


if __name__ == "__main__":
    main()
