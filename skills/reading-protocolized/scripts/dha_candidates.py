#!/usr/bin/env python3
"""Candidate list for DHA: one row per particle, modal word, degree word, verb or noun of saying, and
pair of quotation marks in scope, for the run to dispose of (DHA.md, DHA.2 "Candidates"; DHA.3 word
lists; rules 5-12).

Usage:
  python3 dha_candidates.py list INDEX CANDIDATES [--units-file SCOPE.json] [--lang ru|en]
  python3 dha_candidates.py apply INDEX CANDIDATES TABLE [--not FILE]

Same machinery as eng_candidates.py (see its usage): the lexicon schemas/markers-<lang>.json, the
columns `marker` and `cand` (here the device) after `span`. The run disposes of every row in
`strategy` (a strategy, with its device and the other columns), or NOT_UNIT with its reason in notes ("rule N" or "unit"),
and adds the units no script finds as rows with marker `manual` (arguments, rules 5-6; staged speech,
rule 7; nomination and predication). apply writes the DHA table without the NOT_UNIT rows, which go
to a side file.
"""
import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from eng_candidates import main

if __name__ == "__main__":
    main("DHA", __doc__)
