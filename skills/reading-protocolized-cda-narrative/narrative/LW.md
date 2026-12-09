## Module LW — Personal-experience narrative

### LW.1 Positioning

Implements Labov & Waletzky's clause typology and overall structure (1967) and Labov's evaluation typology (1972). Fit: oral or written personal-experience narratives: testimonies, interviews, oral histories, memoir episodes, first-person reportage. On fiction or third-person news it gives odd results; the router warns.

**Deviation:** displacement sets (DS) are coded in research mode only. In quick mode the clause type is decided by the permutation test without writing out the sets.

### LW.2 Unit and identification

The unit is the **independent clause**, with its subordinate clauses attached. Subordinate clauses are outside temporal sequence (Labov & Waletzky 1967: 21). Save the clause list as `clauses.txt` (analyst-built object) with letters a, b, c… as in Labov.

### LW.3 Columns and codes

`row|loc|span|clause|ctype|ds|section|eval|device|irony|uncertain|alt|notes`

| Column | Codes | Definition |
|---|---|---|
| `clause` | a, b, c… | Clause letter |
| `ctype` | `NARRATIVE` · `FREE` · `COORD` · `RESTRICTED` | NARRATIVE: moving it changes the inferred order of events. FREE: can stand anywhere. COORD: freely permutable with its neighbours only. RESTRICTED: movable over a part of the narrative (1967: 21–3) |
| `ds` | `[x–y]` | Displacement set as a range of clause letters (research mode) |
| `section` | `ABSTRACT` · `ORIENTATION` · `COMPLICATION` · `RESOLUTION` · `CODA` | Abstract: what is this about. Orientation: who, when, where, what situation (formally, free clauses before the first narrative clause). Complication: then what happened. Resolution: what finally happened. Coda: returns to the present of telling (1972: 363–70) |
| `eval` | `EXT` · `EMBED` · `ACTION` · `SUSPENSION` / empty | Evaluation type (1972: 371–5): EXT, the narrator stops and addresses the listener; EMBED, evaluation quoted as felt or said at the time, or by a third party; ACTION, evaluative action ("I crossed myself"); SUSPENSION, action held up by evaluative clauses |
| `device` | `INT-GESTURE` · `INT-PHON` · `INT-QUANT` · `INT-REPET` · `INT-RITUAL` · `CMP-NEG` · `CMP-FUT` · `CMP-MODAL` · `CMP-QUEST` · `CMP-IMPER` · `CMP-OR` · `CMP-COMPAR` · `CMP-SUPERL` · `COR-PROG` · `COR-PART` · `COR-APPOS` · `COR-ATTRIB` · `EXPL` / empty; several separated by `+` | Evaluative devices inside clauses: intensifiers, comparators, correlatives, explicatives (1972: 378ff.). `+` combines device codes in one cell: this is the one place where a multi-value cell is allowed (core principle 1 is relaxed here for a list of devices, not for categories) |

### LW.4 Decision rules

1. **Narrative clause test.** Move the clause before and after its neighbours. If the inferred sequence of events changes, it is NARRATIVE (1967: 21).
2. **Temporal juncture** holds between two clauses whose displacement sets do not include each other (1967: 25). A **minimal narrative** is two narrative clauses with a juncture between them (1972: 360).
3. **Not narrative clauses:** clauses with *used to*, *would* (habitual), the general present, and their Russian equivalents (бывало, imperfective habitual) (1972: 360–2). Code them FREE or RESTRICTED.
4. **Evaluation is a layer, not only a section.** Evaluation can be a separate stretch, a modification inside a narrative clause, a narrative clause itself, or coincide with the last narrative clause. Its definition is semantic (1967: 37). So `section` gives the structural slot and `eval`/`device` mark evaluation wherever it occurs.
5. **Orientation inside narrative clauses** (a place name, a time phrase) does not change `section`. Note `orientation in clause` (1967: 32). Displaced orientation material often does evaluative work; code `eval` if it does.
6. **Only the complicating action is required.** Missing sections are reported, not supplied.
7. **Several episodes.** A story may contain more than one complication–resolution cycle. Code RESOLUTION for each stretch that settles the tension of the current episode, and COMPLICATION again where a new tension opens; note `episode n`. The last RESOLUTION is the one after which no complicating action follows. Report the episodes in STRUCTURE.
8. **Displaced orientation.** `ORIENTATION` is the section before the first narrative clause. Free or restricted clauses that give who, when, where or what situation later in the story keep the section of the stretch they stand in and take the note `displaced orientation` (code `eval` if they do evaluative work, rule 5).

### LW.5 Language notes (Russian)

- Chains of perfective past verbs carry temporal juncture. The imperfective past typically marks orientation or iteration.
- «как вдруг», «тут», «и вот» open the complication.
- Intensifiers: particles («ну», «прямо», «аж»), diminutives, repetition.
- Comparators: negation, «бы» forms, questions, imperatives, «или».
- Explicatives: «потому что», «хотя», «пока», «так как».
- In translated testimony, check whether the translator has normalised these devices away (rule 0.9).

### LW.6 Summary block

```
STRUCTURE: [sections present, in order; clause counts per section, computed; the episodes (rule 7): how many, with the rows of each `episode n` note]
POINT: [where evaluation concentrates (rows), by type and device; what it marks as reportable]
NARRATIVE VS FREE: [shares, computed; free clauses outside orientation]
MISSING SECTIONS: […]
CHECK BY HAND: [`eval` (above all EMBED in quoted speech), `device` and `ctype`. Tested with v.3.5 (two runs of one model and one run of another, on one text): between models `section` agreed least (κ 0.21 and 0.36: episodes and displaced orientation, now rules 7 and 8), `eval`, `device` and `ctype` κ 0.31–0.52; within the model `section` and `device` agreed least (κ 0.45 and 0.50). Name the rows behind each leading value so that the researcher can read them before building on the result]
DESIGN CHANGES: …
OPEN QUESTIONS: …
```

### LW.7 Known reliability

None reported in the sources used. `ctype` is middle-inference: the permutation test is explicit but interpretive. `section` boundaries and `eval` are high-inference.

### LW.8 References — moved to `narrative/bibliography.md`.
