#!/usr/bin/env python3
"""Metaphor table summary: domains, types, resonance, macro groups, density, chains (metaphor family, CM).

Usage:
  python3 cm_summary.py INDEX TABLE [--units-file SCOPE.json] [--min-chain 3]
                        [--crosswalk CW.json] [--cluster-window 5] [--cluster-top 10] [--min-lemma 3]
                        [--domains FILE]

INDEX       index.json from ta_locate.py (loc -> text)
TABLE       CM table (header row starting "row|"), after ta_locate.py fill
--units-file JSON list of unit keys in scope; default: all units in INDEX
Rows with a non-empty `primary` are reported separately and left out of the main counts.
Rows whose notes begin with "brand name" (names of models and products, AI lookup pack) are listed apart and left
out of every count (v.3.6.4).
Resonance = rows x types per domain (Charteris-Black 2004: 86).
A chain = rows with the same target and domain in consecutive sentences (extended metaphor candidate).
--crosswalk  track B: JSON {group ID: MD-1 domain, or a list of domains with the nearest first}; macro
             groups are computed through the first; groups with several domains or none are listed.
--cluster-window  window of N in-scope sentences; a window whose rows per 1,000 words reach
             twice the text mean is reported as a cluster (Maslen 2010: 191). 0 = off.
--domains   the closed domain list: track A the MD-1 codes, track B the frozen groups file
             (data/groups.md with 'ID:' lines, a plain list, or JSON); rows whose domain is not
             on it are listed as a warning.
--min-lemma  lemmas with at least N rows are listed for the researcher's dictionary check (default 3), and
             the words shared by the lemmas of at least N rows (first six letters; v.3.6).
--cluster-top  per cent of the run's windows, densest first, listed as the densest stretches (default 10;
             0 = off): every run shows where its rows concentrate, whatever its own mean (v.3.6).
Lists printed for the summary block (§9): for CHECK BY HAND, the sentences without rows inside each
cluster and inside each densest stretch, the lemmas with several rows and the shared words; for
RELIABILITY, the last line: whether one domain dominates (leader / second >= 1.5, §11).
Page mode works as paragraph mode, with the page as the unit.
"""
import argparse
import json
import re
from collections import defaultdict

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import count_words, expand_loose, load_index, load_rows

MACRO = {
    "HUMAN": "BODY MEDICINE PSYCHOLOGY PSYCHIATRY FAMILY",
    "NATURE": "BIOLOGY ANIMALS HUSBANDRY ECOLOGY AGRICULTURE WEATHER HYDRAULICS GEOLOGY CHEMISTRY",
    "SOCIETY": "SOCIAL LEGAL CRIME POLITICS ECONOMICS PEDAGOGY MILITARY RELIGION THEATER SPORTS "
               "ART MUSIC LINGUISTICS LIBRARY CARTOGRAPHY HUNTING",
    "ARTEFACT": "ARCHITECTURE ENGINEERING MANUFACTURING ELECTRONICS CONTROL TRANSPORTATION "
                "PHOTOGRAPHY TEXTILES CULINARY",
    "PHYSICAL": "SPATIAL CONTAINER PHYS_FORCE MATERIAL THERMODYNAMICS OPTICS NAVIGATION MATHEMATICS",
}
MACRO_OF = {d: m for m, ds in MACRO.items() for d in ds.split()}
# Words left out of the shared-word list (v.3.6): function words that a phrase lemma may carry.
SHARED_STOP = ("против через после перед между когда который которая которое которые этот этого этой свой своей "
               "свои также более менее может очень всего весь всех себя чтобы будто "
               "with from into that this than their have been about over under")
BRAND = re.compile(r"\s*brand names?\b", re.I)  # notes of a row naming a model or product (v.3.6.4)
DOMINANCE = 1.5  # leader / second domain, in rows: below it no domain dominates (§11; fitted on seven runs)


def read_domains(path):
    """Domain IDs from a groups file ('ID: X' lines), a JSON list or map, or one ID per line."""
    text = open(path, encoding="utf-8").read()
    if path.endswith(".json"):
        data = json.loads(text)
        return set(data) if isinstance(data, (list, dict)) else set()
    ids = [ln.split(":", 1)[1].strip() for ln in text.splitlines() if ln.strip().startswith("ID:")]
    if ids:
        return set(ids)
    return {ln.strip().strip("`") for ln in text.splitlines() if ln.strip() and not ln.startswith("#")}


def is_brand(row):
    """A row whose notes begin with 'brand name': a name of a model or product, left out of the counts."""
    return bool(BRAND.match(row.get("notes", "")))


def crosswalk_codes(value):
    """MD-1 codes of one crosswalk entry: a code, a list of codes or a comma-separated string; '-' or empty = none."""
    if isinstance(value, str):
        value = value.split(",")
    return [c.strip() for c in (value or []) if c and c.strip() and c.strip() != "-"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("index")
    ap.add_argument("table")
    ap.add_argument("--units-file")
    ap.add_argument("--min-chain", type=int, default=3)
    ap.add_argument("--crosswalk")
    ap.add_argument("--cluster-window", type=int, default=5)
    ap.add_argument("--cluster-top", type=float, default=10)
    ap.add_argument("--domains")
    ap.add_argument("--min-lemma", type=int, default=3)
    args = ap.parse_args()
    cw = ({g: crosswalk_codes(v) for g, v in json.load(open(args.crosswalk, encoding="utf-8")).items()}
          if args.crosswalk else {})

    index = load_index(args.index)
    order = list(index.keys())
    scope = json.load(open(args.units_file, encoding="utf-8")) if args.units_file else order
    scope_set = set(scope)
    words = sum(count_words(index[u]) for u in scope if u in index)

    rows = load_rows(args.table)
    if args.domains:
        allowed = read_domains(args.domains)
        off = [r.get("row", "?") for r in rows if r.get("domain", "") not in allowed]
        if off:
            print(f"warning: {len(off)} row(s) with a domain not in {args.domains}: {', '.join(off)}")
    # Count only rows that touch the scope; report the rest as a warning.
    outside = [r for r in rows if not any(u in scope_set for u in expand_loose(r.get("loc", ""), order))]
    if outside:
        print(f"warning: {len(outside)} row(s) outside scope, not counted: "
              f"{', '.join(r.get('row', '?') for r in outside)}")
    rows = [r for r in rows if r not in outside]
    main_rows = [r for r in rows if not r.get("primary")]
    prim_rows = [r for r in rows if r.get("primary")]
    brand_rows = [r for r in rows if is_brand(r)]  # listed apart, in no count (v.3.6.4)
    main_rows = [r for r in main_rows if not is_brand(r)]
    prim_rows = [r for r in prim_rows if not is_brand(r)]

    def profile(rs, key):
        sents, nrows, types = defaultdict(set), defaultdict(int), defaultdict(set)
        for r in rs:
            k = key(r)
            nrows[k] += 1
            types[k].add(r.get("lemma", "").strip().lower())
            for u in expand_loose(r.get("loc", ""), order):
                if u in scope_set:
                    sents[k].add(u)
        return sents, nrows, types

    unit = "pages" if order and order[0].startswith("p.") else "sentences"
    print(f"scope: {len(scope)} {unit}, {words} words; rows: {len(main_rows)} (+{len(prim_rows)} primary"
          f"{f', +{len(brand_rows)} brand names' if brand_rows else ''})")
    if words:
        print(f"density: {1000 * len(main_rows) / words:.1f} rows per 1,000 words")
    for title, key in (("domain", lambda r: r.get("domain", "")),
                       ("macro", lambda r: MACRO_OF.get((cw.get(r.get("domain", ""), [r.get("domain", "")]) or [""])[0],
                                                        "PROJECT/UNKNOWN"))):
        sents, nrows, types = profile(main_rows, key)
        print(f"\n{title}: sentences | share | rows | types | resonance")
        for k in sorted(nrows, key=lambda x: (-len(sents[x]), -nrows[x])):
            share = 100 * len(sents[k]) / len(scope) if scope else 0
            print(f"  {k:16} {len(sents[k]):4} | {share:5.1f}% | {nrows[k]:4} | {len(types[k]):4} | {nrows[k] * len(types[k])}")
    several = {g: c for g, c in cw.items() if len(c) > 1}
    if several:
        print("crosswalk: groups with more than one MD-1 code, counted under the first: "
              + "; ".join(f"{g}: {', '.join(c)}" for g, c in sorted(several.items())))
    if any(not c for c in cw.values()):
        print("crosswalk: groups with no MD-1 code: " + ", ".join(sorted(g for g, c in cw.items() if not c)))
    if prim_rows:
        sents, nrows, types = profile(prim_rows, lambda r: r.get("primary", ""))
        print("\nprimary (reported separately): sentences | rows")
        for k in sorted(nrows, key=lambda x: -nrows[x]):
            print(f"  {k:26} {len(sents[k]):4} | {nrows[k]:4}")
    if brand_rows:
        print("\nbrand names (notes 'brand name'; left out of the counts): lemma | domain | loc")
        for r in brand_rows:
            print(f"  {r.get('lemma', '').strip().lower():26} {r.get('domain', ''):16} {r.get('loc', '')}")

    # Chains: consecutive in-scope sentences carrying rows with the same target and domain.
    pos = {u: i for i, u in enumerate(scope)}
    by_pair = defaultdict(list)
    for r in main_rows:
        us = [pos[u] for u in expand_loose(r.get("loc", ""), order) if u in pos]
        if us:
            by_pair[(r.get("target", ""), r.get("domain", ""))].append((min(us), max(us), r.get("row", "")))
    print(f"\nchains (same target and domain, consecutive sentences, >= {args.min_chain} rows):")
    found = False
    for pair, items in sorted(by_pair.items()):
        items.sort()
        chain = [items[0]]
        for it in items[1:]:
            if it[0] <= chain[-1][1] + 1:
                chain.append(it)
            else:
                if len(chain) >= args.min_chain:
                    found = True
                    print(f"  {pair[0]} / {pair[1]}: rows {', '.join(c[2] for c in chain)}")
                chain = [it]
        if len(chain) >= args.min_chain:
            found = True
            print(f"  {pair[0]} / {pair[1]}: rows {', '.join(c[2] for c in chain)}")
    if not found:
        print("  none")

    # Clusters: sliding windows of in-scope sentences with high row density.
    allw, per_unit, mean = [], defaultdict(int), 0.0  # every window, for the densest stretches (v.3.6)
    if args.cluster_window and words and main_rows:
        mean = 1000 * len(main_rows) / words
        per_unit = defaultdict(int)
        for r in main_rows:
            for u in expand_loose(r.get("loc", ""), order):
                if u in pos:
                    per_unit[pos[u]] += 1
        n = args.cluster_window
        hits = []
        for i in range(0, max(1, len(scope) - n + 1)):
            win = scope[i:i + n]
            w = sum(count_words(index[u]) for u in win if u in index)
            c = sum(per_unit[j] for j in range(i, i + len(win)))
            allw.append((i, i + len(win) - 1, 1000 * c / w if w else 0.0))
            if w and 1000 * c / w >= 2 * mean:
                hits.append((i, i + len(win) - 1, 1000 * c / w))
        merged = []
        for a, b, d in hits:
            if merged and a <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], b, max(merged[-1][2], d))
            else:
                merged.append((a, b, d))
        print(f"\nclusters (window {n} sentences, density >= 2 x mean {mean:.1f}):")
        for a, b, d in merged:
            print(f"  {scope[a]} - {scope[b]}: peak {d:.1f} per 1,000 words")
        if not merged:
            print("  none")
        else:
            # Check by hand (§9): missed vehicles lie next to found ones.
            print(f"\ncheck by hand: {unit} without rows inside the clusters:")
            for a, b, d in merged:
                empty = [scope[j] for j in range(a, b + 1) if not per_unit.get(j)]
                print(f"  {scope[a]} - {scope[b]}: {', '.join(empty) if empty else 'none'}")

    # Check by hand (§9): lemmas that carry several rows; a domain may rest on one or two of them.
    by_lemma = defaultdict(list)
    for r in main_rows:
        by_lemma[r.get("lemma", "").strip().lower()].append(r)
    frequent = sorted(((lem, rs) for lem, rs in by_lemma.items() if lem and len(rs) >= args.min_lemma),
                      key=lambda x: (-len(x[1]), x[0]))
    print(f"\ncheck by hand: lemmas with >= {args.min_lemma} rows (rows | domains | row numbers):")
    for lem, rs in frequent:
        print(f"  {lem}: {len(rs)} | {', '.join(sorted({r.get('domain', '') for r in rs}))} | "
              f"{', '.join(r.get('row', '?') for r in rs)}")
    if not frequent:
        print("  none")

    # Check by hand (§9): words shared by the lemmas of several rows, however a run writes `lemma` (v.3.6).
    stop = set(SHARED_STOP.split())
    by_word = defaultdict(set)
    for r in main_rows:
        for w in set(re.findall(r"\w+", r.get("lemma", "").lower().replace("ё", "е"))):
            if len(w) >= 4 and w not in stop:
                by_word[w[:6]].add(r.get("row", "?"))
    shown = {frozenset(r.get("row", "?") for r in rs) for _, rs in frequent}
    groups = defaultdict(list)
    for w, rs in by_word.items():
        if len(rs) >= args.min_lemma and frozenset(rs) not in shown:
            groups[frozenset(rs)].append(w)
    row_of = {r.get("row", "?"): r for r in main_rows}
    print(f"\ncheck by hand: words shared by the lemmas of >= {args.min_lemma} rows, beyond the lemmas above "
          f"(word | rows | lemmas | domains | row numbers):")
    for rs, ws in sorted(groups.items(), key=lambda g: (-len(g[0]), sorted(g[1]))):
        lemmas = sorted({row_of[x].get("lemma", "").strip().lower() for x in rs})
        doms = sorted({row_of[x].get("domain", "") for x in rs})
        nums = sorted(rs, key=lambda x: (int(x) if x.isdigit() else 10 ** 9, x))
        print(f"  {'/'.join(sorted(ws))}-: {len(rs)} | {'; '.join(lemmas)} | {', '.join(doms)} | {', '.join(nums)}")
    if not groups:
        print("  none")

    # Densest stretches (§9, CLUSTERS): the top share of the run's own windows, not a multiple of its mean (v.3.6).
    if args.cluster_top and allw:
        k = max(1, round(len(allw) * args.cluster_top / 100))
        thr = sorted((d for _, _, d in allw), reverse=True)[k - 1]
        dense = []
        for a, b, d in allw:
            if d >= thr and d > 0:
                if dense and a <= dense[-1][1] + 1:
                    dense[-1] = (dense[-1][0], b, max(dense[-1][2], d))
                else:
                    dense.append((a, b, d))
        print(f"\ndensest stretches (top {args.cluster_top:g}% of {args.cluster_window}-{unit[:-1]} windows, "
              f"density >= {thr:.1f}; for CLUSTERS, §9):")
        for a, b, d in dense:
            print(f"  {scope[a]} - {scope[b]}: peak {d:.1f} per 1,000 words ({d / mean:.1f} x mean)")
        if not dense:
            print("  none")
        print(f"\ncheck by hand: {unit} without rows inside the densest stretches:")
        for a, b, d in dense:
            empty = [scope[j] for j in range(a, b + 1) if not per_unit.get(j)]
            print(f"  {scope[a]} - {scope[b]}: {', '.join(empty) if empty else 'none'}")

    # Domain ranking (§11, for RELIABILITY): does one domain dominate the run? (v.3.6)
    by_domain = defaultdict(int)
    for r in main_rows:
        by_domain[r.get("domain", "")] += 1
    if by_domain:
        ranked = sorted(by_domain.items(), key=lambda x: (-x[1], x[0]))
        top = ranked[0][1]
        leaders = [d for d, c in ranked if c == top]
        second = next((c for d, c in ranked if c < top), 0)
        if len(leaders) > 1:
            ratio, rtext = 1.0, "1.00 x the second"
        elif second:
            ratio = top / second
            rtext = f"{ratio:.2f} x the second"
        else:
            ratio, rtext = float("inf"), "no second domain"
        verdict = ("no domain dominates: report the leading group, not the order (§11)" if ratio < DOMINANCE
                   else "the leader dominates")
        print(f"\ndomain ranking: {'leaders' if len(leaders) > 1 else 'leader'} {', '.join(leaders)} {top} rows"
              f"{' each' if len(leaders) > 1 else ''} ({100 * top / len(main_rows):.0f}% of rows), {rtext}: {verdict}")


if __name__ == "__main__":
    main()
