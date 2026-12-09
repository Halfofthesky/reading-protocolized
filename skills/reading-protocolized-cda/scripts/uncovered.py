#!/usr/bin/env python3
"""List in-scope counting units (sentences, or pages in page mode) that have no row in a coding table.

Usage: python3 uncovered.py SCOPE_UNITS.json TABLE
  SCOPE_UNITS.json  JSON list of unit keys in scope, e.g. ["¶57.s1", "¶57.s2", ...]
                    (ta_locate.py scope writes it)
  TABLE             pipe table with a header row starting "row|" and a `loc` column
A row with a range loc (¶3.s2-4, ¶4.s2-¶6.s1, p.3-5) covers every unit in the range.
Used for the coverage check in Pass 3 (core, Section 2c).
"""
import json
import sys

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import expand_loose, load_rows


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    order = json.load(open(sys.argv[1], encoding="utf-8"))
    seen = set()
    for row in load_rows(sys.argv[2]):
        seen |= set(expand_loose(row.get("loc", ""), order))
    missing = [k for k in order if k not in seen]
    print(f"units in scope: {len(order)}  with rows: {len(order) - len(missing)}  without rows: {len(missing)}")
    for k in missing:
        print("  " + k)


if __name__ == "__main__":
    main()
