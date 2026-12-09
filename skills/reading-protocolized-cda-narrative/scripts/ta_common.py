#!/usr/bin/env python3
"""Shared helpers for the Reading, protocolized scripts. Not run directly.

One table reader, one loc parser for both location systems, one text normaliser, one word
counter, and the agreement statistics (Cohen's kappa, Krippendorff's alpha, adjusted Rand index).

Location systems (core §2a):
  paragraph mode  ¶N.sM, ¶N.sM-K (same paragraph), ¶N.sM-¶P.sQ (across paragraphs)
  page mode       p.N, p.N-M (also written p.N-p.M)
A loc may also be a bare unit key that is in the index or scope list.
"""
import json
import os
import re
import sys
from collections import Counter
from math import comb

LONG_SEP = re.compile(r"\s(?:…|\.\.\.)\s")
PAR_LOC = re.compile(r"(¶\d+)\.s(\d+)(?:-(?:(¶\d+)\.s)?(\d+))?")
PAGE_LOC = re.compile(r"p\.(\d+)(?:-(?:p\.)?(\d+))?")
WORD = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*")


# ---------------------------------------------------------------- text

def norm(s):
    """Lowercase alphanumeric stream (Latin and Cyrillic, ё folded to е) used to match spans."""
    s = s.lower().replace("ё", "е")
    return re.sub(r"[^a-zа-я0-9]", "", s)


def squash(s):
    """Normalise spaces and quote/apostrophe styles (core §2a, word counts from long spans)."""
    s = s.replace(" ", " ").translate(str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"'}))
    return re.sub(r"\s+", " ", s)


def count_words(s):
    """Words as a reader counts them: letters and digits, with inner hyphens and apostrophes."""
    return len(WORD.findall(s))


# ---------------------------------------------------------------- tables

def table_lines(path):
    """Yield (kind, line_no, raw_line, cells) for every line of a file holding one pipe table.

    kind is 'pre' (before the header), 'header', 'row', 'blank' (inside the table), 'bad'
    (a row whose cell count differs from the header) or 'post' (after the table).
    The header is the first line starting with 'row|'. The table ends at the first non-blank
    line without a pipe after the header; blank lines inside the table are skipped.
    """
    header, state = None, "pre"
    with open(path, encoding="utf-8") as fh:
        for n, raw in enumerate(fh, 1):
            line = raw.rstrip("\n")
            if state == "pre":
                if line.startswith("row|"):
                    header = line.split("|")
                    state = "table"
                    yield "header", n, line, header
                else:
                    yield "pre", n, line, None
                continue
            if state == "table":
                if not line.strip():
                    yield "blank", n, line, None
                    continue
                if "|" not in line:
                    state = "post"
                    yield "post", n, line, None
                    continue
                cells = line.split("|")
                yield ("row" if len(cells) == len(header) else "bad"), n, line, cells
                continue
            yield "post", n, line, None


def read_table(path, on_bad="warn"):
    """Return (header, rows); rows are dicts keyed by column, cells stripped of outer spaces.

    on_bad: 'warn' skips a row with the wrong number of cells and says so on stderr;
    'raise' stops; 'collect' returns the bad rows as a third value (line_no, cells).
    """
    header, rows, bad, post_pipes = None, [], [], []
    for kind, n, line, cells in table_lines(path):
        if kind == "header":
            header = [h.strip() for h in cells]
        elif kind == "row":
            rows.append(dict(zip(header, [c.strip() for c in cells])))
        elif kind == "bad":
            bad.append((n, cells))
            msg = f"{path}:{n}: {len(cells)} cells, header has {len(header)}; row skipped: {line[:80]}"
            if on_bad == "raise":
                sys.exit(msg)
            if on_bad == "warn":
                sys.stderr.write(f"[warn] {msg}\n")
        elif kind == "post" and "|" in line:
            post_pipes.append(n)
    if header is None:
        sys.exit(f"No table header starting with 'row|' found in {path}")
    if post_pipes:
        sys.stderr.write(f"[warn] {path}: lines with '|' after the end of the table ignored "
                         f"(first at line {post_pipes[0]})\n")
    return (header, rows, bad) if on_bad == "collect" else (header, rows)


def load_rows(path):
    """Rows of a table, as dicts (see read_table)."""
    return read_table(path)[1]


# ---------------------------------------------------------------- locations

def load_index(path):
    """Location index from ta_locate.py: {unit key: text}, in reading order."""
    return json.load(open(path, encoding="utf-8"))


def loc_ends(loc):
    """Return (first key, last key) named by a loc, or None if it is not a loc."""
    loc = loc.strip()
    m = PAR_LOC.fullmatch(loc)
    if m:
        return f"{m.group(1)}.s{m.group(2)}", f"{m.group(3) or m.group(1)}.s{m.group(4) or m.group(2)}"
    m = PAGE_LOC.fullmatch(loc)
    if m:
        return f"p.{m.group(1)}", f"p.{m.group(2) or m.group(1)}"
    return None


def expand(loc, keys, pos=None):
    """Index keys covered by a loc, in reading order; [] if either end is not in keys."""
    if pos is None:
        pos = {k: i for i, k in enumerate(keys)}
    ends = loc_ends(loc)
    if ends is None:
        return [loc.strip()] if loc.strip() in pos else []
    a, b = ends
    if a not in pos or b not in pos or pos[b] < pos[a]:
        return []
    return keys[pos[a]:pos[b] + 1]


def expand_loose(loc, order):
    """Unit keys covered by a loc when only a scope list is known (coverage checks).

    A range inside one paragraph, or a page range, is generated from its numbers; a range across
    paragraphs takes every key of `order` between its ends, or just the two ends if either is
    missing from `order`. A bare key counts if it is in `order`.
    """
    loc = loc.strip()
    m = PAR_LOC.fullmatch(loc)
    if m:
        p1, s1, p2, s2 = m.group(1), int(m.group(2)), m.group(3), m.group(4)
        if s2 is None:
            return [f"{p1}.s{s1}"]
        if p2 is None:
            return [f"{p1}.s{k}" for k in range(s1, int(s2) + 1)]
        a, b = f"{p1}.s{s1}", f"{p2}.s{s2}"
        if a in order and b in order:
            return order[order.index(a):order.index(b) + 1]
        return [a, b]
    m = PAGE_LOC.fullmatch(loc)
    if m:
        lo = int(m.group(1))
        return [f"p.{k}" for k in range(lo, int(m.group(2) or lo) + 1)]
    return [loc] if loc in order else []


def unit_number(key):
    """Paragraph number of a paragraph-mode key, page number of a page key (0 if neither)."""
    m = re.match(r"(?:¶|p\.)(\d+)", key)
    return int(m.group(1)) if m else 0


def parse_ranges(spec):
    """'3-7,10,12-14' -> [(3, 7), (10, 10), (12, 14)]."""
    out = []
    for part in spec.split(","):
        lo, _, hi = part.strip().partition("-")
        out.append((int(lo), int(hi or lo)))
    return out


def load_units(path):
    """A units file: a JSON list of keys, or a {key: voice} map (keys whose value is AUTHOR)."""
    u = json.load(open(path, encoding="utf-8"))
    return [k for k, v in u.items() if v == "AUTHOR"] if isinstance(u, dict) else list(u)


# ---------------------------------------------------------------- statistics

def cohen_kappa(x, y):
    """Cohen's kappa for two coders over the same items."""
    n = len(x)
    if n == 0:
        return float("nan")
    po = sum(1 for a, b in zip(x, y) if a == b) / n
    ca, cb = Counter(x), Counter(y)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def kripp_alpha_nominal(x, y):
    """Krippendorff's alpha, nominal data, two coders, no missing values."""
    coinc = Counter()
    for a, b in zip(x, y):
        coinc[(a, b)] += 1
        coinc[(b, a)] += 1
    n = 2 * len(x)
    if n < 2:
        return float("nan")
    nc = Counter()
    for (a, _b), v in coinc.items():
        nc[a] += v
    observed = sum(v for (a, b), v in coinc.items() if a != b)
    expected = sum(nc[a] * nc[b] for a in nc for b in nc if a != b)
    if expected == 0:
        return 1.0
    return 1 - (n - 1) * observed / expected


def adjusted_rand(xs, ys):
    """Adjusted Rand index of two labelings of the same items."""
    n = len(xs)
    if n < 2:
        return float("nan")
    cont = Counter(zip(xs, ys))
    a, b = Counter(xs), Counter(ys)
    sum_ij = sum(comb(v, 2) for v in cont.values())
    sum_a = sum(comb(v, 2) for v in a.values())
    sum_b = sum(comb(v, 2) for v in b.values())
    expected = sum_a * sum_b / comb(n, 2)
    maximum = (sum_a + sum_b) / 2
    return 1.0 if maximum == expected else (sum_ij - expected) / (maximum - expected)


# ---------------------------------------------------------------- schemas

def schema_dir():
    """The schemas/ folder next to scripts/ in the installed skill."""
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "schemas")


def load_schema(name):
    """Load schemas/<NAME>.json; exit with a plain message if this edition does not have it."""
    path = name if name.endswith(".json") and os.path.exists(name) else \
        os.path.join(schema_dir(), f"{name.upper()}.json")
    if not os.path.exists(path):
        have = sorted(f[:-5] for f in os.listdir(schema_dir()) if not f.startswith("markers-")) if os.path.isdir(schema_dir()) else []
        sys.exit(f"schema '{name}' is not in this installation (schemas here: {', '.join(have) or 'none'}); "
                 f"the module may belong to a family this edition does not contain")
    return json.load(open(path, encoding="utf-8"))
