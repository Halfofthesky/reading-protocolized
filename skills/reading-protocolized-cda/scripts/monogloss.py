#!/usr/bin/env python3
"""Build the full Engagement table of AP-ENG rule 9: hand-coded marker rows plus one MONOGLOSS row
per authorial sentence that carries no marker.

Usage: python3 monogloss.py INDEX MARKERS_TABLE VOICE_MAP.json OUT [--author AUTHOR]

  INDEX          index.json from ta_locate.py
  MARKERS_TABLE  the AP-ENG table of hand-coded marker rows, after ta_locate.py fill
  VOICE_MAP      JSON {unit key: voice ID}; units not in the map count as AUTHOR. Give units that
                 are no one's assertion (a title, a heading, a bare form of address) a label of
                 their own, e.g. "TITLE".
  OUT            the table to write (marker rows and MONOGLOSS rows in text order, renumbered)
  --author       the voice ID of the author (default AUTHOR)

A MONOGLOSS row quotes the start of its sentence (at most 90 characters, cut at a word boundary;
pipes become '/', double quotes single), with source=AUTHOR and the note "auto: unmarked
authorial sentence". Prints a line with the totals.

Checks of the marker rows (v.3.6.2; cda/AP.md, "Candidates"). The voice of a row is the voice of the
first sentence its loc covers.
  ERROR    a row with eng=MONOGLOSS: MONOGLOSS rows come only from this script;
  ERROR    a row with the author as `source` in a sentence the voice map gives to another voice;
  WARNING  a row in such a sentence whose `source` is neither the author nor that voice (for instance
           a voice quoted inside the quotation): check it;
  WARNING  a row whose loc does not resolve (run ta_locate.py fill).
A row whose `source` is the voice the map gives its sentence (a marker inside a quotation, coded with
its source, rule 0.4 of cda/index.md) gets no message. On any error the script prints one line per
row, writes no table and exits with status 1.
"""
import argparse
import json

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import expand, load_index, read_table


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("index")
    ap.add_argument("markers")
    ap.add_argument("voice_map")
    ap.add_argument("out")
    ap.add_argument("--author", default="AUTHOR")
    a = ap.parse_args()

    index = load_index(a.index)
    keys = list(index)
    pos = {k: i for i, k in enumerate(keys)}
    vmap = json.load(open(a.voice_map, encoding="utf-8"))
    voice = lambda k: vmap.get(k, a.author)
    header, rows = read_table(a.markers)

    marked, errors = set(), 0
    for r in rows:
        if r.get("eng") == "MONOGLOSS":
            print("ERROR: MONOGLOSS row written by hand, row", r.get("row"), r.get("loc"), r.get("span", "")[:50],
                  "- delete it: MONOGLOSS rows come only from this script")
            errors += 1
            continue
        cover = expand(r.get("loc", ""), keys, pos)
        if not cover:
            print("WARNING: unresolved loc in marker row", r.get("row"), r.get("loc"), "- run ta_locate.py fill")
            continue
        marked.update(cover)
        v, src = voice(cover[0]), r.get("source", "")
        if v == a.author or src == v:
            continue
        if src == a.author:
            print(f"ERROR: source {a.author} in a sentence the voice map gives to {v}, row", r.get("row"), r["loc"],
                  r.get("span", "")[:50], "- correct the source or the voice map")
            errors += 1
        else:
            print(f"WARNING: source {src or '(empty)'} in a sentence the voice map gives to {v}, row", r.get("row"),
                  r["loc"], r.get("span", "")[:50], "- check it")
    if errors:
        print(f"{errors} error(s): no table written; correct the rows and run monogloss.py again")
        _sys.exit(1)

    for key, sent in index.items():
        if voice(key) == a.author and key not in marked:
            span = sent if len(sent) <= 90 else sent[:90].rsplit(" ", 1)[0]
            span = span.replace("|", "/").replace('"', "'")
            row = {h: "" for h in header}
            row.update({"loc": key, "span": f'"{span}"', "eng": "MONOGLOSS", "source": a.author,
                        "notes": "auto: unmarked authorial sentence"})
            rows.append(row)

    def order(r):
        cover = expand(r.get("loc", ""), keys, pos)
        return pos[cover[0]] if cover else len(keys)

    rows.sort(key=order)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("|".join(header) + "\n")
        for i, r in enumerate(rows, 1):
            r["row"] = str(i)
            f.write("|".join(r.get(h, "") for h in header) + "\n")
    auth = [k for k in keys if voice(k) == a.author]
    print(len(rows), "rows;", sum(r.get("eng") == "MONOGLOSS" for r in rows), "MONOGLOSS;",
          len(auth), "authorial sentences;", len(marked & set(auth)), "marked")


if __name__ == "__main__":
    main()
