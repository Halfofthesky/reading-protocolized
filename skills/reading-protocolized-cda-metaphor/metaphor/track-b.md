### 4B. Source groupings, track B (project-built)

Implements the vehicle-grouping procedure of Cameron, Low & Maslen (2010: 118–129) and Maslen (2010: 185–187), with one addition: a freeze step that turns the final groupings into a closed project list.

**B1. Identification and targets** as in track A (§2, §3, 0.2), with `domain` left empty. Targets come from the design-note inventory ("key discourse topics", Cameron et al. 2010: 128).

**B2. Grouping pass** (separate pass, after all vehicles of the text are coded):
1. Sort the vehicles by the **semantics of their basic meaning** (not by target).
2. **First pass in vivo:** a vehicle may give its own label (`WAY`, `THING`, `SYSTEM`); a vehicle may provisionally sit in two groups (`domain` + `alt`).
3. **Revise as groups grow:** split groups that mix different images (movement → movement-source / movement-path / movement-goal; physical action → neutral / violent action); merge one-member groups into a group whose semantics cover them; move vehicles when a better-fitting group appears (Cameron et al. 2010: 122–124). Apply every change throughout the table.
4. **Label rule:** the label covers all the vehicles in the group and, as far as possible, only those; as specific as the evidence allows; taken from the text's words where possible. If the "war" group holds only *target*, it is `TARGET`, not `WAR` (ibid.: 124–125). Labels are English codes in upper case; the text's own word goes in the group's definition.
5. **Seeding is allowed but optional:** the user may start from MD-1 or from groupings of earlier studies, renaming and splitting them; drop any seeded group that does not fit the data (ibid.: 125). Record the seed in the groups file.
6. **Final check** after all vehicles are grouped; a late group may recode early rows (ibid.: 126).

**B3. Groups file** `data/groups.md`, headed by its version (`Version: G-1`), then one entry per group:
```
ID: VIOLENT_ACTION
Label (text words): «бить», «давить», «топтать»
Definition: basic meanings of forceful bodily contact that damages
Members (lemmas): бить, давить, растоптать, ...
Boundary notes: neutral handling (держать, брать) → PHYSICAL_ACTION
MD-1 crosswalk: PHYS_FORCE        (if the crosswalk is on; several codes, the nearest first, when the group spans domains; - when none is near)
```

**B3a. Filling `domain` from the groups file.** Run `scripts/fill_groups.py` from this skill's folder. Do not retype it. `python3 scripts/fill_groups.py GROUPS.md TABLE [OVERRIDES.txt]` writes into each row the group whose `Members` line holds the row's lemma, and lists the lemmas found in no group or in more than one. For a lemma that belongs to different groups at different places, give the rows in `OVERRIDES.txt` as `ROW = GROUP`.

**B4. Freeze.** When the final check is done, give the list a version (`G-1`). From then on the list is closed: every row has exactly one group in `domain` (a runner-up may stay in `alt` but is not counted); counts, summaries and reliability checks run as in track A. A later text of the same project uses the frozen list; new groups are added only by the rules of 0.3 (candidate in notes → new version `G-2`, and earlier tables rechecked for the new group) (Maslen 2010: 186). **Every change of the groups file after the freeze makes a new version,** a lemma added to or moved between `Members` lines included: write the new number in the `Version:` line with one line on what changed, fill the tables again, and name the version in the summary block.

**B5. Crosswalk to MD-1** (on by default; the user may switch it off). Each group gets the nearest MD-1 domain; a group whose members span domains gets several, the nearest first; a group with no near domain gets none. Several groups may share one. In the crosswalk file (JSON) the value of a group is one code or a list of codes: `{"G_PRESSURE": ["PHYS_FORCE", "HYDRAULICS"]}`. Macro groups (§9) are computed through the first code; `cm_summary.py` lists the groups with several codes or none, and for those the macro figure is approximate. The crosswalk lets the report place the project's groupings next to the literature (macro groups, §9); it never replaces the project labels.

**B6. Systematic metaphors** (track B's main result): within each group, the set of rows about one target is a candidate systematic metaphor, written TARGET IS GROUP-IN-TEXT-WORDS (e.g. BEING AFFECTED BY TERRORISM IS PARTICIPATING IN A GAME OF CHANCE). It is a construct of the researcher, not a claim about the speakers' cognition (Cameron et al. 2010: 128–129). **Size is not importance:** judge it by discourse function and answer, with rows: who uses these metaphors, in the same way or resisting them; what evaluation they carry; where in the text they occur (clustered or scattered); how they change across uses (ibid.: 129). The evidence rule of §9 applies.
