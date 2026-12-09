#!/usr/bin/env python3
"""Derive the `ideo` column of a FOC table in whole-text first-person retrospective narration
(narrative FOC.5 rule 5) from the SPR table and the FOC columns `psy` and `time`.

Usage:
  python3 foc_ideo.py INDEX SPR_TABLE FOC_TABLE [--narr NARR] [--write]

Both tables must have passed `ta_locate.py fill`. For each FOC row:
  source = the speaker or thinker (`who`) of the SPR row that shares most text with the FOC row,
           among rows whose category carries reported content (IS, FIS, IT, FIT, IW, FIW, DT, FDT, NI)
           and that are not marked `inf=i`; failing that, the narrator if `psy` is INT:<narrator>;
  ideo   = N without a source; C:<source> with one; MIX:<source> if the row is also `time=RETRO`.
Without --write the script lists the rows whose present `ideo` differs from the derived one.
With --write it rewrites the `ideo` cells in place. A row whose `alt` names `ideo=` is a hand
correction (rule 5(c)) and is never changed.
"""
import argparse
import re
from collections import Counter

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import expand, load_index, norm, read_table, table_lines

CONTENT = {"IS", "FIS", "IT", "FIT", "IW", "FIW", "DT", "FDT", "NI"}
LONG_SEP = re.compile(r"\s(?:…|\.\.\.)\s")


class Stream:
    """Character intervals of spans in the normalised text of the index."""

    def __init__(self, index):
        self.keys = list(index)
        self.pos = {k: i for i, k in enumerate(self.keys)}
        self.norm = [norm(index[k]) for k in self.keys]
        self.start, n = [], 0
        for s in self.norm:
            self.start.append(n)
            n += len(s)

    def interval(self, loc, span):
        cover = expand(loc, self.keys, self.pos)
        if not cover:
            return None
        i, j = self.pos[cover[0]], self.pos[cover[-1]]
        base, joined = self.start[i], "".join(self.norm[i:j + 1])
        parts = [norm(p) for p in LONG_SEP.split(span.strip().strip('"'))]
        h = joined.find(parts[0])
        if h < 0:
            return base, base + len(joined)
        if len(parts) == 2:
            t = joined.find(parts[1], h)
            end = t + len(parts[1]) if t >= 0 else len(joined)
        else:
            end = h + len(parts[0])
        return base + h, base + end


def derive(foc_rows, spr_rows, stream, narr):
    """Return {row number: derived ideo} for the FOC rows."""
    sources = []
    for r in spr_rows:
        if r["cat"] in CONTENT and r.get("inf", "") != "i":
            iv = stream.interval(r["loc"], r["span"])
            if iv:
                sources.append((iv, r["who"]))
    out = {}
    for r in foc_rows:
        iv = stream.interval(r["loc"], r["span"])
        best, who = 0, None
        if iv:
            for (a, b), w in sources:
                shared = min(b, iv[1]) - max(a, iv[0])
                if shared > best:
                    best, who = shared, w
        if who is None and r["psy"] == f"INT:{narr}":
            who = narr
        if who is None:
            out[r["row"]] = "N"
        else:
            out[r["row"]] = ("MIX:" if r["time"] == "RETRO" else "C:") + who
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("index")
    ap.add_argument("spr")
    ap.add_argument("foc")
    ap.add_argument("--narr", default="NARR", help="the narrator's ID (default NARR)")
    ap.add_argument("--write", action="store_true", help="rewrite the ideo cells of FOC_TABLE in place")
    a = ap.parse_args()

    stream = Stream(load_index(a.index))
    header, foc_rows = read_table(a.foc)
    derived = derive(foc_rows, read_table(a.spr)[1], stream, a.narr)
    kept = {r["row"] for r in foc_rows if "ideo=" in r.get("alt", "")}
    diff = [r for r in foc_rows if r["row"] not in kept and r["ideo"] != derived[r["row"]]]
    print(f"{a.foc}: {len(foc_rows)} rows; derived ideo: "
          + ", ".join(f"{k} {v}" for k, v in sorted(Counter(derived.values()).items()))
          + f"; hand corrections left as they are: {len(kept)}")
    for r in diff:
        print(f"  row {r['row']} {r['loc']}: {r['ideo'] or '(empty)'} -> {derived[r['row']]}")
    if not a.write:
        print(f"{len(diff)} rows differ (not written; use --write)")
        return
    col, out = None, []
    for kind, _n, line, cells in table_lines(a.foc):
        if kind == "header":
            col = [c.strip() for c in cells].index("ideo")
        elif kind == "row":
            num = cells[0].strip()
            if num not in kept:
                cells[col] = derived[num]
            line = "|".join(cells)
        out.append(line)
    with open(a.foc, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print(f"{len(diff)} cells rewritten")


if __name__ == "__main__":
    main()
