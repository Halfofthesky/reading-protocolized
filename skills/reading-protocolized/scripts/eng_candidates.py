#!/usr/bin/env python3
"""Candidate list for AP-ENG (Engagement markers): one row per lexical marker, question mark and pair
of quotation marks in scope, for the run to dispose of (AP.md, AP-ENG "Candidates"; rules 10-17).

Usage:
  python3 eng_candidates.py list INDEX CANDIDATES [--voice-map VOICE_MAP.json] [--units-file SCOPE.json]
                                [--lang ru|en] [--author AUTHOR]
  python3 eng_candidates.py apply INDEX CANDIDATES TABLE [--not FILE]

list   reads the marker lexicon schemas/markers-<lang>.json (the markers of the table in cda/AP.md) and
       writes CANDIDATES: the module's table with two more columns after `span`: `marker` (the words or
       signs found) and `cand` (the code the table gives them; several separated by '/'). `span` is the
       marker with a few words of co-text, exact text of its sentence. Sentences in scope: --units-file
       (a JSON list of keys, or a voice map whose AUTHOR keys count), else all; --voice-map leaves out
       sentences whose voice is not --author (default AUTHOR), as monogloss.py does. --lang: the
       language of the lexicon; default: from the text. CANDIDATES must not exist yet.
       Overlapping markers: the longer one is listed ("тем не менее", not "не").
The run then disposes of every row: a code in `eng`, or NOT_MARKER with its reason in notes ("rule 13", or
"unit" when the definition of the unit excludes it),
and adds what no script finds as rows with marker `manual` (attribution frames, rule 15; DISTANCE
without a lexical marker, rule 17). `validate.py CANDIDATES --schema AP-ENG` checks the file.
apply  checks CANDIDATES (validate.py), writes TABLE in the module's columns, rows in text order and
       renumbered, without the NOT_MARKER rows; those go to --not (default: TABLE with "_not" before
       its extension), with their candidate row numbers. TABLE then goes to monogloss.py (rule 9).

dha_candidates.py runs the same machinery for DHA.
"""
import argparse
import json
import os
import re
import sys

import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # sibling modules load under `python3 -I` too
from ta_common import expand, load_index, load_schema, load_units, read_table, schema_dir

TOKEN = re.compile(r"\w+(?:[-'’]\w+)*")
QUOTES = [("«", "»"), ("„", "“"), ("“", "”"), ('"', '"')]
CONTEXT_BEFORE, CONTEXT_AFTER, QUESTION_WORDS, QUOTE_WORDS = 2, 3, 6, 12


def fold(s):
    """Lowercase, ё folded to е (same length as s)."""
    return s.lower().replace("ё", "е")


def load_lexicon(lang):
    path = os.path.join(schema_dir(), f"markers-{lang}.json")
    if not os.path.exists(path):
        sys.exit(f"marker lexicon {path} is not in this installation")
    return json.load(open(path, encoding="utf-8"))


def entries_for(lexicon, module):
    """[(entry, [codes])] for the entries the module uses."""
    out = []
    for e in lexicon["entries"]:
        codes = [u["code"] for u in e["uses"] if u["module"] == module]
        if codes:
            out.append((e, list(dict.fromkeys(codes))))
    return out


def tokenize(text):
    return [(m.start(), m.end(), fold(m.group())) for m in TOKEN.finditer(text)]


def word_matches(entry, toks, text):
    """(first token, last token) of every match of a word, phrase, stem or regex entry in one sentence."""
    kind, form = entry["match"], entry["form"]
    found = []
    if kind == "regex":
        low = fold(text)
        for m in re.finditer(form, low):
            idx = [i for i, (s, e, _) in enumerate(toks) if s < m.end() and e > m.start()]
            if idx:
                found.append((idx[0], idx[-1]))
        return found
    parts = fold(form).split()
    n = len(parts)
    for i in range(len(toks) - n + 1):
        words = [t[2] for t in toks[i:i + n]]
        if kind in ("word", "phrase"):
            ok = words == parts
        elif kind == "stem":
            ok = words[:-1] == parts[:-1] and words[-1].startswith(parts[-1])
        else:
            ok = False
        if ok:
            found.append((i, i + n - 1))
    return found


def clean_span(text, start, end, keep_start, keep_end):
    """Exact text[start:end], cut at straight double quotes or pipes, keeping text[keep_start:keep_end]."""
    s = text[start:end]
    for bad in ('"', "|"):
        while bad in s:
            k = s.index(bad) + start
            if k < keep_start:
                start = k + 1
            elif k >= keep_end:
                end = k
            else:
                return None
            s = text[start:end]
    return s.strip()


def sentence_candidates(text, entries):
    """[(start char, marker, codes, span)] for one sentence."""
    toks = tokenize(text)
    out = []
    hits = []
    for e, codes in entries:
        if e["match"] == "punct":
            continue
        for a, b in word_matches(e, toks, text):
            hits.append((a, b, codes))
    hits.sort(key=lambda h: (-(h[1] - h[0]), h[0]))
    taken = set()
    for a, b, codes in hits:
        if any(i in taken for i in range(a, b + 1)):
            continue
        taken.update(range(a, b + 1))
        s0 = toks[max(0, a - CONTEXT_BEFORE)][0]
        s1 = toks[min(len(toks) - 1, b + CONTEXT_AFTER)][1]
        span = clean_span(text, s0, s1, toks[a][0], toks[b][1])
        if span:
            out.append((toks[a][0], text[toks[a][0]:toks[b][1]], codes, span))
    for e, codes in entries:
        if e["match"] != "punct":
            continue
        if e["form"] == "?":
            for m in re.finditer(r"\?", text):
                before = [t for t in toks if t[1] <= m.start()][-QUESTION_WORDS:]
                s0 = before[0][0] if before else max(0, m.start() - 40)
                span = clean_span(text, s0, m.end(), m.start(), m.end())
                if span:
                    out.append((m.start(), "?", codes, span))
        elif e["form"] == "quotes":
            for op, cl in QUOTES:
                i = 0
                while True:
                    a = text.find(op, i)
                    if a < 0:
                        break
                    b = text.find(cl, a + 1)
                    inner_toks = [t for t in toks if t[0] > a and (b < 0 or t[1] <= b)]
                    if b < 0:
                        end = (inner_toks[:QUOTE_WORDS] or [(a, a + 1)])[-1][1]
                        marker, close = op, a + 1
                    elif len(inner_toks) > QUOTE_WORDS:
                        end = inner_toks[QUOTE_WORDS - 1][1]
                        marker, close = op + "…" + cl, a + 1
                    else:
                        end = b + 1
                        marker, close = op + cl, b + 1
                    if op == '"':  # a straight quote cannot stand inside a span
                        span = clean_span(text, a + 1, b if b > 0 else end, a + 1, a + 1)
                    else:
                        span = clean_span(text, a, end, a, min(close, end))
                    if span:
                        out.append((a, marker, codes, span))
                    if b < 0:
                        break
                    i = b + 1
    out.sort(key=lambda c: c[0])
    return out


def detect_lang(texts):
    cyr = sum(len(re.findall(r"[а-яё]", t.lower())) for t in texts)
    lat = sum(len(re.findall(r"[a-z]", t.lower())) for t in texts)
    return "ru" if cyr >= lat else "en"


def cmd_list(module, a):
    schema = load_schema(module)
    cand = schema.get("candidates")
    if not cand:
        sys.exit(f"module {module} has no candidate list")
    if os.path.exists(a.candidates):
        sys.exit(f"{a.candidates} exists; give a new name (its dispositions would be lost)")
    index = load_index(a.index)
    keys = list(index)
    scope = load_units(a.units_file) if a.units_file else keys
    scope = [k for k in scope if k in index]
    if a.voice_map:
        vm = json.load(open(a.voice_map, encoding="utf-8"))
        scope = [k for k in scope if vm.get(k, a.author) == a.author]
    lang = a.lang or detect_lang([index[k] for k in scope])
    lexicon = load_lexicon(lang)
    entries = entries_for(lexicon, module)
    cols = schema["columns"]
    header = cols[:3] + cand["columns"] + cols[3:]
    lines, n, per_code, sents = ["|".join(header)], 0, {}, set()
    for k in scope:
        for _, marker, codes, span in sentence_candidates(index[k], entries):
            n += 1
            sents.add(k)
            code = "/".join(codes)
            per_code[code] = per_code.get(code, 0) + 1
            row = {"row": str(n), "loc": k, "span": f'"{span}"', "marker": marker.replace("|", "/"), "cand": code}
            lines.append("|".join(row.get(c, "") for c in header))
    with open(a.candidates, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(lines) + "\n")
    print(f"{a.candidates}: {n} candidates in {len(sents)} of {len(scope)} sentences in scope "
          f"(lexicon markers-{lang}.json, module {module})")
    for code, c in sorted(per_code.items(), key=lambda x: (-x[1], x[0])):
        print(f"  {code}: {c}")
    print(f"next: dispose of every row in `{cand['disposition']}` (a code, or {cand['not_value']} with its reason "
          f"in notes: rule N or unit); add rows with marker `manual`; then validate.py {a.candidates} --schema {module}")


def cmd_apply(module, a):
    from validate import validate
    schema = load_schema(module)
    cand = schema.get("candidates")
    msgs = []
    n_bad = validate(a.candidates, schema, out=msgs.append)
    if n_bad:
        print("\n".join(msgs))
        sys.exit(f"{a.candidates}: {n_bad} violations; nothing written")
    header, rows = read_table(a.candidates)
    keys = list(load_index(a.index))
    pos = {k: i for i, k in enumerate(keys)}
    disp, not_value = cand["disposition"], cand["not_value"]
    keep = [r for r in rows if r.get(disp) != not_value]
    dropped = [r for r in rows if r.get(disp) == not_value]
    order = {id(r): n for n, r in enumerate(keep)}

    def first(r):
        cover = expand(r.get("loc", ""), keys, pos)
        return pos[cover[0]] if cover else len(keys)

    keep.sort(key=lambda r: (first(r), order[id(r)]))
    cols = schema["columns"]
    out = ["|".join(cols)]
    for n, r in enumerate(keep, 1):
        r = dict(r, row=str(n))
        out.append("|".join(r.get(c, "") for c in cols))
    side = a.not_file or "_not".join(os.path.splitext(a.table))
    for path in (a.table, side):
        if os.path.exists(path):
            sys.exit(f"{path} exists; give a new name")
    with open(a.table, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(out) + "\n")
    with open(side, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(["|".join(header)] + ["|".join(r.get(c, "") for c in header) for r in dropped]) + "\n")
    manual = sum(1 for r in keep if r.get("marker") == "manual")
    print(f"{a.table}: {len(keep)} rows ({len(keep) - manual} from candidates, {manual} manual); "
          f"{side}: {len(dropped)} {not_value} rows")


def main(module="AP-ENG", doc=None):
    ap = argparse.ArgumentParser(description=doc or __doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("list")
    p.add_argument("index")
    p.add_argument("candidates")
    p.add_argument("--units-file")
    p.add_argument("--voice-map")
    p.add_argument("--author", default="AUTHOR")
    p.add_argument("--lang", choices=["ru", "en"])
    p = sub.add_parser("apply")
    p.add_argument("index")
    p.add_argument("candidates")
    p.add_argument("table")
    p.add_argument("--not", dest="not_file")
    a = ap.parse_args()
    (cmd_list if a.cmd == "list" else cmd_apply)(module, a)


if __name__ == "__main__":
    main()
