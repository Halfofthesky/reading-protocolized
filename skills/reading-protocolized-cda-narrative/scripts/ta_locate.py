#!/usr/bin/env python3
"""Location index, loc filling and span verification for textual-analysis toolbox tables.

Two location systems:
  - page mode: the text has page markers (<!-- PAGE N START --> ... <!-- PAGE N END -->);
    loc is p.N or p.N-M.
  - paragraph mode: no page markers; paragraphs and sentences are numbered; loc is ¶N.sM or ¶N.sM-K.

Commands:
  index TEXT.md OUT_DIR [--start STR] [--stop STR] [--strip-line STR ...]
      Build OUT_DIR/index.json (loc -> text). In paragraph mode also write OUT_DIR/numbered_text.md.
      --start / --stop: first and last-excluded paragraph (exact line text) in paragraph mode.
      --strip-line: a line to drop in page mode (running headers); repeatable.
      Also prints the text's word count (the intake needs it).
  fill INDEX.json TABLE [TABLE ...]
      For rows whose loc is '?', find the span and write its loc; verify every other row's span
      against its loc. Tables are rewritten in place. Prints MISS / AMBIGUOUS / BADLOC lines.
  scope INDEX.json --pars A-B[,C-D ...] [--out FILE]
      List the unit keys of the given paragraph ranges (page ranges in page mode), in reading
      order, as the JSON list that uncovered.py and --units-file expect. Without --out the list
      is printed.

Long spans (core §2a): a span of the form 'first words … last words' (an ellipsis with a space on
each side; '...' also accepted) is matched as head and tail. The head must occur, the tail must occur
at or after it, and the loc covers both. Paragraph-mode locs may then cross paragraphs:
¶N.sM-¶P.sQ. Quote both ends exactly; keep each end short but unique (5-10 words).

`index` warns about web markup left in the source (template JSON, CSS, <span>); clean it in a working
copy and index the copy.

Matching uses a lowercase alphanumeric stream (Latin and Cyrillic, ё folded to е), so line breaks,
dropped hyphens, punctuation and quote styles do not cause false misses. OCR errors must be quoted
as they are in the source.
"""
import argparse
import json
import os
import re
import sys

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import LONG_SEP, count_words, loc_ends, norm, parse_ranges, table_lines, unit_number

PAGE_RE = re.compile(r"<!-- PAGE (\d+) START -->(.*?)<!-- PAGE \1 END -->", re.S)
ABBREV = [
    # Russian
    r"(?<=\d)\s?г\.", r"\bгг\.", r"\bт\. ?е\.", r"\bт\. ?д\.", r"\bт\. ?п\.", r"\bсм\.", r"\bср\.",
    r"\bим\.", r"\bвв?\.", r"\bстр\.", r"\bс\.(?=\s?\d)", r"\bд-р\.", r"\bг-н\.", r"\bгр\.",
    # English
    r"\bMr\.", r"\bMrs\.", r"\bMs\.", r"\bDr\.", r"\bSt\.", r"\be\.g\.", r"\bi\.e\.", r"\bcf\.",
    r"\bpp?\.(?=\s?\d)", r"\bvol\.", r"\bno\.(?=\s?\d)", r"\bch\.(?=\s?\d)", r"\bed\.", r"\bet al\.",
    # French (titles before names; money units after numbers)
    r"\bMM?\.(?=\s?[A-Z])", r"\bMme\.", r"\bMlle\.", r"(?<=\d)\s?sh\.", r"(?<=\d)\s?fr\.", r"\bp\.(?=\s?\d)",
]
MARKUP_RE = re.compile(r"<span|<div|\{\"template\"|mw-parser-output|\{\{|\}\}")
SPLIT_RE = re.compile(r"(?:(?<=[.!?…])|(?<=[.!?…][»\"”’)]))\s+(?=[«\"“(—*A-ZА-ЯЁ0-9])")


def split_sentences(par):
    protected = par
    for pat in ABBREV:
        protected = re.sub(pat, lambda m: m.group(0).replace(".", "§"), protected)
    parts = SPLIT_RE.split(protected)
    return [p.replace("§", ".").strip() for p in parts if p.strip()]


def build_index(path, out_dir, start=None, stop=None, strip_lines=()):
    text = open(path, encoding="utf-8").read()
    # Web exports (wikisource, HTML) can leave template or CSS markup inside paragraphs.
    for n, ln in enumerate(text.split("\n"), 1):
        if MARKUP_RE.search(ln):
            print(f"WARNING: possible markup in source line {n}: {ln.strip()[:80]}")
    os.makedirs(out_dir, exist_ok=True)
    pages = PAGE_RE.findall(text)
    index = {}
    if pages:
        for num, body in pages:
            body = re.sub(r"\[Illustration placeholder:[^\]]*\]", "", body)
            lines = []
            for ln in body.split("\n"):
                s = ln.strip()
                if re.fullmatch(r"## Page \d+", s) or re.fullmatch(r"\d+", s) or s in strip_lines:
                    continue
                lines.append(ln)
            index[f"p.{num}"] = "\n".join(lines).strip()
        mode = "page"
    else:
        pars, started = [], start is None
        for ln in text.split("\n"):
            s = ln.strip()
            if not started and s == start:
                started = True
            if not started or not s or s.startswith("#"):
                continue
            if stop is not None and s == stop:
                break
            pars.append(s)
        out = []
        for i, par in enumerate(pars, 1):
            out.append(f"¶{i}")
            for j, sent in enumerate(split_sentences(par), 1):
                index[f"¶{i}.s{j}"] = sent
                out.append(f"  s{j}: {sent}")
            out.append("")
        with open(os.path.join(out_dir, "numbered_text.md"), "w", encoding="utf-8") as fh:
            fh.write(f"# Numbered text: {os.path.basename(path)}\n\n¶ = paragraph, s = sentence.\n\n" + "\n".join(out))
        mode = "paragraph"
    with open(os.path.join(out_dir, "index.json"), "w", encoding="utf-8") as fh:
        json.dump(index, fh, ensure_ascii=False, indent=0)
    print(f"{mode} mode: {len(index)} units -> {out_dir}/index.json")
    print(f"words: {sum(count_words(v) for v in index.values())}")


class Locator:
    def __init__(self, index_path):
        self.index = json.load(open(index_path, encoding="utf-8"))
        self.keys = list(self.index)
        self.pos = {k: i for i, k in enumerate(self.keys)}
        self.norm = {k: norm(v) for k, v in self.index.items()}
        self.page_mode = self.keys and self.keys[0].startswith("p.")

    def _group(self, key):
        # Units that may be joined into a range: any pages; sentences of one paragraph.
        return "pages" if self.page_mode else key.split(".")[0]

    def _find_simple(self, span):
        n = norm(span)
        hits = [k for k in self.keys if n in self.norm[k]]
        if hits:
            return hits
        # Spans across unit boundaries: for each start, the shortest window that contains the span;
        # then keep only windows that contain no other window (the tightest loc).
        wins = []
        for i, k in enumerate(self.keys):
            joined = self.norm[k]
            for j in range(i + 1, min(i + 6, len(self.keys))):
                if self._group(self.keys[j]) != self._group(k):
                    break
                joined += self.norm[self.keys[j]]
                if n in joined:
                    wins.append((i, j))
                    break
        tight = [w for w in wins if not any(o != w and w[0] <= o[0] and o[1] <= w[1] for o in wins)]
        return [self._loc_from(i, j) for i, j in tight]

    # --- long spans and cross-paragraph locs (core §2a) ---
    def _bounds(self, loc):
        """Return (first_index, last_index) in self.keys for a loc, or None."""
        ends = loc_ends(loc)
        if ends is None:
            return None
        a, b = ends
        if a not in self.pos or b not in self.pos or self.pos[b] < self.pos[a]:
            return None
        return self.pos[a], self.pos[b]

    def _loc_from(self, i, j):
        a, b = self.keys[i], self.keys[j]
        if i == j:
            return a
        if self.page_mode:
            return f"{a}-{b.split('.')[1]}"
        pa, sa = a.split(".")
        pb, sb = b.split(".")
        return f"{a}-{sb[1:]}" if pa == pb else f"{a}-{b}"

    def find(self, span):
        parts = LONG_SEP.split(span)
        if len(parts) != 2:
            return self._find_simple(span)
        head, tail = parts
        heads = [self._bounds(h) for h in self._find_simple(head)]
        tails = [self._bounds(t) for t in self._find_simple(tail)]
        pairs = [(h[0], t[1]) for h in heads if h for t in tails if t and t[1] >= h[0]]
        pairs.sort(key=lambda p: (p[1] - p[0], p[0]))
        return [self._loc_from(i, j) for i, j in pairs]

    def check(self, loc, span):
        parts = LONG_SEP.split(span)
        b = self._bounds(loc)
        if b is None:
            return False
        joined = "".join(self.norm[k] for k in self.keys[b[0]:b[1] + 1])
        if len(parts) != 2:
            return norm(span) in joined
        h = joined.find(norm(parts[0]))
        return h >= 0 and joined.find(norm(parts[1]), h) >= 0


def fill(index_path, tables):
    loc = Locator(index_path)
    total_bad = 0
    for path in tables:
        out, header, bad = [], None, 0
        for kind, _n, line, cells in table_lines(path):
            if kind == "header":
                header = cells
            if kind != "row" and kind != "bad":
                out.append(line)
                continue
            if kind == "bad":
                print(f"{path} COLUMNS row {cells[0]}: {len(cells)} vs {len(header)}")
                bad += 1
                out.append(line)
                continue
            row = dict(zip(header, cells))
            if row["loc"] == "?":
                hits = loc.find(row["span"])
                if not hits:
                    print(f"{path} MISS row {row['row']}: {row['span'][:80]}")
                    bad += 1
                else:
                    if len(hits) > 1:
                        print(f"{path} AMBIGUOUS row {row['row']}: {hits} (first used; check)")
                    cells[header.index("loc")] = hits[0]
            elif not loc.check(row["loc"], row["span"]):
                print(f"{path} BADLOC row {row['row']} {row['loc']}: {row['span'][:60]}  found: {loc.find(row['span'])}")
                bad += 1
            out.append("|".join(cells))
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(out) + "\n")
        print(f"{path}: {'OK' if not bad else str(bad) + ' problems'}")
        total_bad += bad
    return total_bad


def scope(index_path, pars, out=None):
    """Write or print the in-scope unit keys of the given paragraph (page) ranges."""
    index = json.load(open(index_path, encoding="utf-8"))
    ranges = parse_ranges(pars)
    keys = [k for k in index if any(lo <= unit_number(k) <= hi for lo, hi in ranges)]
    words = sum(count_words(index[k]) for k in keys)
    if out:
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(keys, fh, ensure_ascii=False, indent=0)
        print(f"{len(keys)} units, {words} words -> {out}")
    else:
        print(json.dumps(keys, ensure_ascii=False, indent=0))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("index")
    a.add_argument("text")
    a.add_argument("out_dir")
    a.add_argument("--start")
    a.add_argument("--stop")
    a.add_argument("--strip-line", action="append", default=[])
    b = sub.add_parser("fill")
    b.add_argument("index")
    b.add_argument("tables", nargs="+")
    c = sub.add_parser("scope")
    c.add_argument("index")
    c.add_argument("--pars", required=True, help="paragraph (page) ranges, e.g. 57-101 or 1-5,9-12")
    c.add_argument("--out")
    args = ap.parse_args()
    if args.cmd == "index":
        build_index(args.text, args.out_dir, args.start, args.stop, tuple(args.strip_line))
    elif args.cmd == "scope":
        scope(args.index, args.pars, args.out)
    else:
        sys.exit(1 if fill(args.index, args.tables) else 0)


if __name__ == "__main__":
    main()
