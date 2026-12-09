#!/usr/bin/env python3
"""Compare two independent groupings of metaphor vehicles (metaphor family, track B).

Usage: python3 group_agreement.py TABLE_A TABLE_B
Each table is a CM table whose `domain` column holds that run's group IDs.
Each lemma is assigned its most frequent group in each run; lemmas present in both runs are compared.
Reports the adjusted Rand index (ARI; 1 = identical partitions, ~0 = chance) and, for each group of A,
the group of B that shares most of its lemmas.
"""
import sys
from collections import Counter, defaultdict

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import adjusted_rand, load_rows


def lemma_groups(path):
    by = defaultdict(Counter)
    for r in load_rows(path):
        lem, g = r.get("lemma", "").strip().lower(), r.get("domain", "").strip()
        if lem and g:
            by[lem][g] += 1
    return {lem: c.most_common(1)[0][0] for lem, c in by.items()}


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    a, b = lemma_groups(sys.argv[1]), lemma_groups(sys.argv[2])
    shared = sorted(set(a) & set(b))
    print(f"lemmas: A={len(a)} B={len(b)} shared={len(shared)}")
    print(f"groups: A={len(set(a.values()))} B={len(set(b.values()))}")
    print(f"adjusted Rand index on shared lemmas: {adjusted_rand([a[l] for l in shared], [b[l] for l in shared]):.3f}")
    pairs = defaultdict(Counter)
    for l in shared:
        pairs[a[l]][b[l]] += 1
    print("\nbest match per A group (shared lemmas):")
    for ga in sorted(pairs, key=lambda g: -sum(pairs[g].values())):
        gb, k = pairs[ga].most_common(1)[0]
        print(f"  {ga:24} -> {gb:24} {k}/{sum(pairs[ga].values())}")


if __name__ == "__main__":
    main()
