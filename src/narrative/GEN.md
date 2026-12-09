## Module GEN — Narrative time

### GEN.1 Positioning

Implements Genette's categories of order, duration and frequency, and of the narrating instance (voice) (1980: 33–160, 212–62). Deviations:
- Duration is coded with a closed list of movements per segment, not as continuous speed. Speed is computed from word counts and an estimated story time, and reported as an estimate.
- Genette's own "narrative of words" (narratized, transposed, reported speech; 1980: 171–3) is replaced by SPR.

### GEN.2 Analyst-built object: the chronology

Before coding, build `chronology.txt` (core §2, item 7):

`event|story_rank|story_time|anchor|basis|notes`

| Column | Content |
|---|---|
| `event` | E1, E2, … in story order |
| `story_rank` | The event's position in story order; ties share a rank |
| `story_time` | Approximate date or duration if the text gives one ("Good Friday evening", "three years earlier"), else `?` |
| `anchor` | The span(s) that narrate or imply it, with loc |
| `basis` | `explicit` (a temporal marker in the text) / `inferred` (sequence or world knowledge; reason in notes) |

### GEN.3 Unit and identification

The unit is the **narrative segment**: a stretch that narrates events at one temporal position, with one movement and one frequency. Cut a new segment at every change of:
- the event or events narrated (the E-numbers of the chronology): consecutive events are separate segments even when level, movement and frequency stay the same;
- `level`;
- `anachrony`;
- `move`;
- `freq`;
- section of the design note: no segment crosses a section boundary.

Long segments use the long-span form. Two independent runs that merged and split differently agreed on codes but not on segments (in one reliability check: segment Jaccard 0.29, sentence-level α 0.81–0.96), so GEN agreement is computed per sentence (core §6).

A META retelling inside a scene (a character reports an event, or retells one already narrated) is its own segment, however short, so that META anachronies and `REP` are counted.

### GEN.4 Columns and codes

`row|loc|span|events|level|anachrony|scope|line|func|reach|extent|move|freq|irony|uncertain|alt|notes`

| Column | Codes | Definition |
|---|---|---|
| `events` | E-numbers from the chronology | Events narrated in the segment |
| `level` | `FIRST` · `META` · `META2` | The narrative level whose events the segment tells: the first narrative; a story a character tells inside it; a story inside that (Genette 1980: 228–9). `move` is coded for the level whose events are told. A character imagining or comparing ("as I do now") stays at FIRST |
| `anachrony` | `NONE` · `ANALEPSIS` · `PROLEPSIS` | Relative to the first narrative, the temporal level against which anachronies are measured (Genette 1980: 48). A META segment as a whole is coded against the first narrative (a retelling of earlier events is ANALEPSIS). An anachrony inside a META story (a recollection within the retold events) is measured against that META story's own line and noted `within META` |
| `scope` | `EXT` · `INT` · `MIXED` | Whether the anachrony's extent falls outside the first narrative's span, inside it, or straddles its start (p. 49) |
| `line` | `HOMO` · `HETERO` | Same line of action as the first narrative, or another (p. 50). Internal anachronies only |
| `func` | `COMPLETING` · `REPEATING` | Fills an earlier gap, or retells what was already told (pp. 51, 54). Internal homodiegetic only |
| `reach`, `extent` | story-time expression or `?` | Distance from the "now" of the first narrative; duration covered (pp. 47–8) |
| `move` | `SCENE` · `SUMMARY` · `ELLIPSIS` · `PAUSE` · `EXCURSUS` | SCENE: narrative time ≈ story time, typically dialogue. SUMMARY: narrative time < story time. ELLIPSIS: story time passes with no text; code the row on the span that signals it ("three years passed", «Прошло три года») or the gap boundary. PAUSE: description of the story world (places, objects, people's appearance) with story time stopped. EXCURSUS: the narrator's commentary or aside, which has no story time and is not narrative, including asides about a character («ему было только 22 года») (pp. 93–5, fn. 12) |
| `freq` | `SING` · `REP` · `ITER` · `PSEUDO-ITER` | Told once what happened once; n times what happened once; once what happened n times; given as iterative but too detailed to be plausibly repeated (pp. 113–6, 121–2) |

Computed by script: words per movement, per level and per section, with `counts.py --words` (core §2c; sections as `--part`). Story-time estimates come from the chronology. Speed = words per estimated story minute, reported only where story time is explicit.

### GEN.5 Decision rules

1. The **first narrative** is fixed in the design note: the temporal level at which the text's main action runs. Every anachrony is measured against it.
2. **Prolepsis vs announcement:** a statement of what will happen, by the narrator, → `PROLEPSIS`. A character's prediction is SPR (`hyp=h`), not GEN.
3. **Pause vs description:** a description counts as PAUSE only if story time is stopped. Description given as what a character sees while acting stays in SCENE or SUMMARY (Genette 1980: 94, fn. 12).
4. **Iterative markers:** RU бывало, обычно, каждый раз, imperfective past of repeated action, -ыва-/-ива- forms; EN would, used to, every …, always. Labov's narrative clauses exclude these forms (LW.5), and the modules agree.
5. **Frequency in summaries:** a summary of a repeated activity ("every morning he walked…") is `SUMMARY` + `ITER`. Generalisations inside a character's thought or speech ("were, are and will be"; "the silly boys she danced with") are not `ITER`: frequency is a property of the narration of events, and such generalisations are content of SPR rows. A retelling of an event already narrated is `REP`.
6. **Narrating instance:** one small table per text and per embedded story:

   `narrative|level|person|time_of_narrating|metalepsis|notes`

   | Column | Codes | Source |
   |---|---|---|
   | `level` | `EXTRA` · `INTRA` · `META` | Genette 1980: 228–9; the terms designate relative positions, not persons |
   | `person` | `HETERO` · `HOMO` · `AUTO` | pp. 244–5 |
   | `time_of_narrating` | `SUBSEQ` · `PRIOR` · `SIMUL` · `INTERP` | p. 217 |
   | `metalepsis` | `yes` / empty | pp. 234–5 |

### GEN.6 Hard cases

- **Reach and extent are often vague.** Write `?` and give the textual basis; never invent dates.
- **Ellipsis has no span.** Code the boundary sentence, and note whether the ellipsis is explicit (stated) or implicit (inferred from the chronology).
- **Iterative vs singulative in Russian:** the imperfective past is ambiguous between process and repetition. Decide from co-text (frequency adverbs, plural objects). If co-text doesn't decide, use `uncertain=code`.

### GEN.7 Summary block

```
TIMELINE: [chronology length; inferred entries; first narrative]
ORDER: [anachronies by type, scope and function, in sentences with segments beside (0.10); where in the text; cite rows]
TEMPO: [words and share per movement, computed, per level and per section; speed where story time is explicit]
FREQUENCY: [ITER and PSEUDO-ITER rows and what they generalise]
NARRATING INSTANCE: [the table]
CHECK BY HAND: [runs cut the segments differently: take the shares (anachronies, levels, tempo), not the list of episodes; read the ITER and PSEUDO-ITER rows]
DESIGN CHANGES: …
OPEN QUESTIONS: …
```

### GEN.8 Known reliability

None reported in the sources used. `move` and `freq` are middle-inference. `reach`, `extent` and story-time estimates are high-inference.

### GEN.9 References — moved to `narrative/bibliography.md`.

---
