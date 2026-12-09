#!/usr/bin/env python3
"""Inter-run agreement for two coding tables of the same module (Reading, protocolized; reliability).

Usage:
    python3 agreement.py run_a.txt run_b.txt --cols col1,col2 [--overlap 0.5]
                         [--index INDEX.json] [--level row|sentence|both] [--emb0]
                         [--collapse COLUMN=VALUE ...]

Each file holds a pipe-delimited table whose header row starts with "row|".
Lines outside the table (summaries, notes) are ignored.

Row level: two rows are comparable when the sentences their `loc` values cover intersect (with
--index; without it, or when a loc cannot be expanded, when the `loc` strings are equal), and they
match when their `span` token sets overlap by at least --overlap of the shorter span. Matching is
greedy (best overlap first; ties go to an exact twin with the same word set, then to the larger
Jaccard of the two word sets, then to the earlier rows), one-to-one. Reports:
  - identification agreement, strict: Jaccard = matched / (n_a + n_b - matched);
  - beside it, identification agreement, tolerant: rows are linked when they are matched, or when
    one of them is unmatched and the two share a word in the same sentence(s) (boundary, split and
    merge differences); each connected group of linked rows is one unit, identified when it holds
    rows of both runs; tolerant = identified units / all units;
  - per coded column, on matched rows: percent agreement, Cohen's kappa, Krippendorff's alpha
    (nominal, two coders, no missing values), on the primary codes;
  - beside it, where matched rows carry `alt` for that column (`alt` holds `column=CODE`), the
    alt-tolerant agreement: a pair agrees when one row's code equals the other's code or the other's
    `alt` value for that column; with the share of matched pairs in which a row carries `alt` there;
  - beside it, with --collapse COLUMN=VALUE (repeatable; the column must be in --cols), the agreement on
    a two-way version of that column: VALUE against every other value, empty included (v.3.6.2; SACT
    `agency` is reported first as AGENTIALISED against the rest, protocol/reliability.md);
  - the unmatched rows of each run (the review lists).
The strict figures are the reported ones; the tolerant figures are printed beside them, never alone
(protocol/reliability.md).

Sentence level (needs --index, the shared location index): every row is projected onto the
units its loc covers (sentences; pages in page mode); each unit gets, per column, the value of the
row that covers most of its words (single-unit rows: the span's word count; multi-unit rows: the
whole unit). Units coded by only one run are counted separately. --emb0 keeps level-0 rows only
(tables with an `emb` column). Reports percent agreement, alpha and kappa, and the most frequent
disagreements; with --collapse, the two-way figures beside them. This is the primary figure where
coders legitimately cut stretches differently.

Default level: both when --index is given, otherwise row.
"""
import argparse
from collections import Counter, defaultdict
import re

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import cohen_kappa, count_words, expand, kripp_alpha_nominal, load_index, read_table

ALT_RX = re.compile(r"([a-z][a-z0-9_]*)=([^\s;,]+)")


def tokens(span):
    """Lowercased word tokens of a span, quotes stripped (works for Cyrillic too)."""
    return set(re.findall(r"\w+", span.lower()))


def alt_values(row):
    """{column: code} from the row's `alt` cell (`column=CODE`, several separated by ';' or ',')."""
    return {c: v for c, v in ALT_RX.findall(row.get("alt", ""))}


def two_way(values, keep):
    """The two-way version of a column (--collapse): `keep` stays, every other value becomes 'other'."""
    return [v if v == keep else "other" for v in values]


def covers(rows, keys):
    """Per row: the set of index keys its loc covers; with no index, or no expansion, {loc}."""
    pos = {k: i for i, k in enumerate(keys)} if keys else None
    out = []
    for r in rows:
        units = expand(r.get("loc", "") or "", keys, pos) if keys else []
        out.append(set(units) if units else {"loc:" + (r.get("loc") or "")})
    return out


def match_rows(a_rows, b_rows, min_overlap, keys=None):
    """Greedy one-to-one matching on loc + token overlap of span (tie-break and loc rule of v.3.6)."""
    pos = {k: i for i, k in enumerate(keys)} if keys else None

    def cover(loc):
        if not keys:
            return None
        units = expand(loc or "", keys, pos)
        return set(units) if units else None

    cov_b = [cover(rb.get("loc")) for rb in b_rows]
    candidates = []
    for i, ra in enumerate(a_rows):
        ta = tokens(ra.get("span", ""))
        ca = cover(ra.get("loc"))
        for j, rb in enumerate(b_rows):
            cb = cov_b[j]
            if ca is not None and cb is not None:
                if not (ca & cb):
                    continue
            elif ra.get("loc") != rb.get("loc"):
                continue
            tb = tokens(rb.get("span", ""))
            if not ta or not tb:
                continue
            inter = len(ta & tb)
            ov = inter / min(len(ta), len(tb))
            if ov >= min_overlap:
                exact = 1 if ta == tb else 0
                jac = inter / len(ta | tb)
                candidates.append((ov, exact, jac, -i, -j))
    candidates.sort(reverse=True)
    used_a, used_b, pairs = set(), set(), []
    for ov, exact, jac, ni, nj in candidates:
        i, j = -ni, -nj
        if i in used_a or j in used_b:
            continue
        used_a.add(i)
        used_b.add(j)
        pairs.append((i, j))
    return pairs, used_a, used_b


def tolerant_identification(a_rows, b_rows, pairs, used_a, used_b, keys=None):
    """(share, units, identified): connected groups of rows linked by matching or by a shared word in the
    same sentence(s), where at least one row of the link is unmatched (as in mismatch_types.py)."""
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        parent[find(x)] = find(y)

    ta = [tokens(r.get("span", "")) for r in a_rows]
    tb = [tokens(r.get("span", "")) for r in b_rows]
    ca, cb = covers(a_rows, keys), covers(b_rows, keys)
    for i in range(len(a_rows)):
        find(("a", i))
    for j in range(len(b_rows)):
        find(("b", j))
    for i, j in pairs:
        union(("a", i), ("b", j))
    for i in range(len(a_rows)):
        for j in range(len(b_rows)):
            if (i in used_a and j in used_b) or not (ca[i] & cb[j]):
                continue
            if ta[i] & tb[j]:
                union(("a", i), ("b", j))
    groups = defaultdict(set)
    for node in list(parent):
        groups[find(node)].add(node[0])
    both = sum(1 for s in groups.values() if len(s) == 2)
    return (both / len(groups) if groups else float("nan")), len(groups), both


def row_level(a_rows, b_rows, cols, overlap, keys=None, collapse=None):
    pairs, used_a, used_b = match_rows(a_rows, b_rows, overlap, keys)
    m = len(pairs)
    jacc = m / (len(a_rows) + len(b_rows) - m) if (a_rows or b_rows) else float("nan")
    print(f"rows: A={len(a_rows)}  B={len(b_rows)}  matched={m}")
    print(f"identification Jaccard: {jacc:.3f}")
    tol, units, both = tolerant_identification(a_rows, b_rows, pairs, used_a, used_b, keys)
    print(f"  beside it, tolerant (boundary, split and merge count as identified): {tol:.3f}  "
          f"(units {units}, identified {both})")
    alt_a = [alt_values(r) for r in a_rows]
    alt_b = [alt_values(r) for r in b_rows]
    carrying = sum(1 for i, j in pairs if alt_a[i] or alt_b[j])
    for col in cols:
        x = [a_rows[i].get(col, "") for i, _ in pairs]
        y = [b_rows[j].get(col, "") for _, j in pairs]
        if not x:
            print(f"{col}: no matched rows")
            continue
        pct = sum(1 for p, q in zip(x, y) if p == q) / len(x)
        print(f"{col}: agreement={pct:.1%}  kappa={cohen_kappa(x, y):.3f}  "
              f"alpha={kripp_alpha_nominal(x, y):.3f}  (n={len(x)})")
        with_alt = [(i, j) for i, j in pairs if col in alt_a[i] or col in alt_b[j]]
        if with_alt:
            tol_agree = sum(1 for i, j in pairs
                            if a_rows[i].get(col, "") == b_rows[j].get(col, "")
                            or alt_a[i].get(col) == b_rows[j].get(col, "")
                            or alt_b[j].get(col) == a_rows[i].get(col, ""))
            print(f"  beside it, alt-tolerant: agreement={tol_agree / len(x):.1%}  "
                  f"(pairs with `alt` for {col}: {len(with_alt)} of {len(x)}, {len(with_alt) / len(x):.1%})")
        if collapse and col in collapse:
            cx, cy = two_way(x, collapse[col]), two_way(y, collapse[col])
            cpct = sum(1 for p, q in zip(cx, cy) if p == q) / len(cx)
            print(f"  beside it, collapsed ({collapse[col]} against the rest): agreement={cpct:.1%}  "
                  f"kappa={cohen_kappa(cx, cy):.3f}  alpha={kripp_alpha_nominal(cx, cy):.3f}  (n={len(cx)})")
    if pairs:
        print(f"alt: {carrying} of {m} matched pairs have a row that carries `alt` "
              f"({carrying / m:.1%}; rows with `alt`: A {sum(1 for d in alt_a if d)}, B {sum(1 for d in alt_b if d)})")
    print("\nonly in A (review for false positives in A / misses in B):")
    for i, r in enumerate(a_rows):
        if i not in used_a:
            print(f"  A row {r.get('row')}: {r.get('loc')} {r.get('span')}")
    print("only in B:")
    for j, r in enumerate(b_rows):
        if j not in used_b:
            print(f"  B row {r.get('row')}: {r.get('loc')} {r.get('span')}")


def project(rows, keys, pos, cols, emb0):
    """Unit -> column -> value of the row covering most of the unit's words."""
    best = defaultdict(dict)
    for r in rows:
        if emb0 and r.get("emb", "0") not in ("0", ""):
            continue
        cover = expand(r.get("loc", ""), keys, pos)
        if not cover:
            continue
        multi = len(cover) > 1
        w = None if multi else count_words(r.get("span", ""))
        for k in cover:
            wt = 10 ** 6 if multi else w
            for c in cols:
                v = r.get(c, "")
                if c not in best[k] or wt > best[k][c][0]:
                    best[k][c] = (wt, v)
    return {k: {c: v for c, (wt, v) in d.items()} for k, d in best.items()}


def sentence_level(a_rows, b_rows, cols, index_path, emb0, collapse=None):
    keys = list(load_index(index_path))
    pos = {k: i for i, k in enumerate(keys)}
    A = project(a_rows, keys, pos, cols, emb0)
    B = project(b_rows, keys, pos, cols, emb0)
    both = [k for k in keys if k in A and k in B]
    unit = "pages" if keys and keys[0].startswith("p.") else "sentences"
    print(f"{unit}: index {len(keys)}; coded A {len(A)}, B {len(B)}, both {len(both)}; "
          f"only A {len(set(A) - set(B))}, only B {len(set(B) - set(A))}")
    for c in cols:
        x = [A[k][c] for k in both]
        y = [B[k][c] for k in both]
        pct = sum(p == q for p, q in zip(x, y)) / len(x) if x else float("nan")
        print(f"  {c:10} agreement {pct:6.1%}  alpha {kripp_alpha_nominal(x, y):6.3f}  (n={len(x)})")
        print(f"  {'':10} kappa     {cohen_kappa(x, y):6.3f}")
        dis = Counter((p, q) for p, q in zip(x, y) if p != q)
        if dis:
            print("             top disagreements A→B:",
                  ", ".join(f"{p or '∅'}→{q or '∅'} ×{n}" for (p, q), n in dis.most_common(6)))
        if collapse and c in collapse and x:
            cx, cy = two_way(x, collapse[c]), two_way(y, collapse[c])
            cpct = sum(p == q for p, q in zip(cx, cy)) / len(cx)
            print(f"  {'':10} collapsed ({collapse[c]} against the rest): agreement {cpct:6.1%}  "
                  f"alpha {kripp_alpha_nominal(cx, cy):6.3f}  kappa {cohen_kappa(cx, cy):6.3f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_a")
    ap.add_argument("run_b")
    ap.add_argument("--cols", required=True, help="comma-separated coded columns to compare")
    ap.add_argument("--overlap", type=float, default=0.5)
    ap.add_argument("--index", help="location index (index.json); needed for the sentence level")
    ap.add_argument("--level", choices=["row", "sentence", "both"])
    ap.add_argument("--emb0", action="store_true", help="sentence level: level-0 rows only")
    ap.add_argument("--collapse", action="append", default=[], metavar="COLUMN=VALUE",
                    help="also report COLUMN as VALUE against all other values (repeatable)")
    args = ap.parse_args()
    level = args.level or ("both" if args.index else "row")
    if level in ("sentence", "both") and not args.index:
        ap.error("--level sentence/both needs --index")

    cols = [c.strip() for c in args.cols.split(",") if c.strip()]
    collapse = {}
    for spec in args.collapse:
        col, sep, val = spec.partition("=")
        col, val = col.strip(), val.strip()
        if not sep or not col or not val:
            ap.error(f"--collapse needs COLUMN=VALUE, got '{spec}'")
        if col not in cols:
            ap.error(f"--collapse {spec}: column '{col}' is not in --cols")
        if col in collapse:
            ap.error(f"--collapse: column '{col}' is given twice")
        collapse[col] = val
    _, a_rows = read_table(args.run_a)
    _, b_rows = read_table(args.run_b)
    if level in ("row", "both"):
        keys = list(load_index(args.index)) if args.index else None
        row_level(a_rows, b_rows, cols, args.overlap, keys, collapse)
    if level == "both":
        print("\nsentence level:")
    if level in ("sentence", "both"):
        sentence_level(a_rows, b_rows, cols, args.index, args.emb0, collapse)
    if level == "row" and not args.index:
        print("\nsentence level skipped: no --index given")


if __name__ == "__main__":
    main()
