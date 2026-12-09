#!/usr/bin/env python3
"""Track B: fill the `domain` column of a CM table from the frozen groups file, by lemma (metaphor family, §4B, B3a).

Usage: python3 fill_groups.py GROUPS.md TABLE [OVERRIDES.txt]

GROUPS.md   the groups file of track B (metaphor/track-b.md, B3): for each group a line
            `ID: NAME` and a line `Members (lemmas): a, b, c`.
TABLE       the CM table (rewritten in place): each row gets the group whose members hold its lemma.
OVERRIDES   optional: lines `ROW = GROUP` for rows whose lemma sits in two groups or whose
            occurrence belongs elsewhere than its lemma's group.
Prints the lemmas found in no group and those found in more than one (without an override
the first group is used). Exit status 1 if any row is left without a group.
"""
import sys


def main():
    if len(sys.argv) < 3 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    groups_path, table = sys.argv[1], sys.argv[2]
    member, gid, ids = {}, None, []
    for line in open(groups_path, encoding="utf-8"):
        s = line.strip().lstrip("-* ").strip()
        if s.startswith("ID:"):
            gid = s.split(":", 1)[1].strip().strip("`")
            ids.append(gid)
        elif s.lower().startswith("members") and ":" in s and gid:
            for m in s.split(":", 1)[1].split(","):
                m = m.strip().strip("`«»\"'.").lower()
                if m:
                    member.setdefault(m, []).append(gid)
    over = {}
    if len(sys.argv) > 3:
        for line in open(sys.argv[3], encoding="utf-8"):
            if "=" in line and not line.startswith("#"):
                r, g = line.split("=", 1)
                over[r.strip()] = g.strip()
    out, header, none, multi, empty = [], None, set(), set(), 0
    for line in open(table, encoding="utf-8"):
        line = line.rstrip("\n")
        cells = line.split("|")
        if header is None:
            if line.startswith("row|"):
                header = [c.strip() for c in cells]
            out.append(line)
            continue
        if len(cells) != len(header):
            out.append(line)
            continue
        row, lemma = cells[0].strip(), cells[header.index("lemma")].strip().lower()
        found = member.get(lemma, [])
        if row in over:
            g = over[row]
            if g not in ids:
                print(f"override for row {row}: group {g} is not in the groups file")
        elif found:
            g = found[0]
            if len(set(found)) > 1:
                multi.add(lemma)
        else:
            g = ""
            none.add(lemma)
            empty += 1
        cells[header.index("domain")] = g
        out.append("|".join(cells))
    with open(table, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(out) + "\n")
    print(f"{len(ids)} groups, {len(member)} member lemmas; rows without a group: {empty}")
    if none:
        print("lemmas in no group: " + ", ".join(sorted(none)))
    if multi:
        print("lemmas in more than one group (first used; add an override or move the lemma): " + ", ".join(sorted(multi)))
    sys.exit(1 if empty else 0)


if __name__ == "__main__":
    main()
