#!/usr/bin/env python3
"""Render coding tables as a Markdown appendix.

Usage: python3 render_appendix.py TABLE[=TITLE] [TABLE[=TITLE] ...] --out FILE
                                  [--heading TEXT] [--intro LINE ...]

  TABLE=TITLE  a pipe table and the heading of its section (default: the file name)
  --heading    the document heading (default "Appendix: coding tables")
  --intro      a line of text under the heading (repeatable), e.g. how the tables were built

Each table becomes a section with a Markdown table; a pipe inside a cell is written as '/'.
"""
import argparse
import os

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import read_table


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tables", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--heading", default="Appendix: coding tables")
    ap.add_argument("--intro", action="append", default=[])
    a = ap.parse_args()

    out = [f"# {a.heading}", ""]
    if a.intro:
        out += a.intro + [""]
    n_rows = 0
    for spec in a.tables:
        path, _, title = spec.partition("=")
        header, rows = read_table(path)
        out += [f"## {title or os.path.basename(path)}", "", "| " + " | ".join(header) + " |",
                "|" + "---|" * len(header)]
        out += ["| " + " | ".join(r.get(h, "").replace("|", "/") for h in header) + " |" for r in rows]
        out.append("")
        n_rows += len(rows)
    open(a.out, "w", encoding="utf-8").write("\n".join(out))
    print(f"{a.out} written: {n_rows} rows")


if __name__ == "__main__":
    main()
