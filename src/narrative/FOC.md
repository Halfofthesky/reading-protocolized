## Module FOC — Point of view

### FOC.1 Positioning

Genette's focalisation types are the vocabulary readers expect:
- zero;
- internal: fixed, variable, multiple;
- external.

But they are the hardest to code reliably:
- focalisation applies to sections that "can be very short" (Genette 1980: 191);
- external focalisation on one character "could just as well be" internal focalisation through another (pp. 191–2);
- zero and variable focalisation are often indistinguishable (p. 192);
- Genette himself calls the choice "purely operational" (1988: 74).

This module therefore codes **Uspensky's planes** of point of view per row (Успенский 1970), using his formal markers where they exist. It then **computes** a Genette type per section in the summary.

Focalisation is understood, with Genette, as a restriction of narrative information: what the narrative lets through from whose position (1988: 72–4). Bal's focalizer-as-agent model (2009: 145–53) is used only for embedded perception (`emb`).

**Deviation and its cost:** Genette's types become derived, not coded. A reader may disagree with a derived type in borderline sections; the plane codes on which it rests remain inspectable.

### FOC.2 Unit and identification

The unit is the **sentence**, split where the point of view changes inside it. Uspensky's aim is to show viewpoint shifts within one sentence (1970: 14), so do split («Вошла Наташа» vs «Наташа вошла», pp. 29–30). Rows with no access to anyone and no viewpoint marker are still coded (`psy=NONE`), because their distribution matters for the derived type.

Consecutive sentences inside one SPR stretch that take identical codes on every plane may be grouped into one row with a long span (`first words … last words`). A change on any plane starts a new row.

Sections for the derived Genette type are fixed in the design note: chapters, scenes or paragraph groups.

### FOC.3 Scope

Narrated story world only. Narrator's commentary outside the story (exegesis) is coded `psy=NONE`, `spt=NARR`, with note `excursus`. Direct speech of characters is not coded for point of view: the SPR table covers it, and a DS row's plane values would trivially be the speaker's.

A bare reporting clause ("said Laura", «сказал он») is not coded. A reporting clause that carries description or evaluation ("said Laurie's warm, boyish voice", "she said in an oily voice") is coded: such clauses often carry the focal character's judgements.

### FOC.4 Columns and codes

`row|loc|span|psy|spt|time|phr|ideo|alter|emb|irony|uncertain|alt|notes`

| Column | Codes | Definition and coding rule |
|---|---|---|
| `psy` | `INT:<ID>` · `EXT-OBS:<ID>` · `EXT-FACT` · `NONE` | Psychological plane (Успенский 1970: 109–16). See FOC.5.1 |
| `spt` | `WITH:<ID>` · `NARR` · `SURVEY` · `OVERVIEW` | Spatial position. `WITH`: the narrator is attached to a character's place (the room is described when the character enters it), with or without taking over his other planes (pp. 78–9). `SURVEY`: sequential survey, the "lens" passes from one character to the next. `OVERVIEW`: bird's-eye description of a whole scene (pp. 80–94). `NARR`: no attachment |
| `time` | `SYNC` · `RETRO` | Temporal position. `SYNC`: the narrator in the same time as the character and knowing no more than the moment allows («что-то блеснуло»). `RETRO`: retrospective knowledge («нож»; pp. 110–11). The present tense inside past narration marks a synchronic position (pp. 95–6) |
| `phr` | `N` · `C:<ID>` · `MIX:<ID>` | Phraseological plane: whose language. Taken from the SPR profile positions 5, 7 and 8 where an SPR table exists: `C:<ID>` only if at least one of them is `C`; `MIX` when they include both `C` and `N`. A row whose SPR stretch has no profile is `N` |
| `ideo` | `N` · `C:<ID>` · `MIX:<ID>` | Evaluative/ideological plane: whose evaluative position. From profile positions 1–2. Without a profile: `C:<ID>` if the SPR row is a thought category of ID (NI, NRTA, IT, FIT, DT, FDT), otherwise `N`. High-inference: Uspensky says this plane needs intuition (1970: 16). Optional in quick mode. In whole-text first-person retrospective narration the column is derived by script: FOC.5 rule 5 and FOC.5b |
| `alter` | `PARALIPSIS` · `PARALEPSIS` / empty | An infraction of the established restriction: less information than the restriction allows (paralipsis), or more, e.g. another character's mind inside an internally restricted section (paralepsis) (Genette 1980: 195–7; 1988: 74). Coded in a second look after the section's derived type is computed (FOC.5.6), not during the first pass |
| `emb` | `<ID1>><ID2>` / empty | Embedded perception: ID1 perceives ID2's perception or state (Bal 2009: 153ff.). ID1 = ID2 when a character perceives himself as another (a mirror: `LAURA>LAURA`) |

### FOC.5 Decision rules

1. **The psychological plane by markers** (Успенский 1970: 113–6):
   - `INT:<ID>`: a verb of internal state is applied to ID without an estrangement operator. Verba sentiendi: RU подумал, почувствовал, показалось (ему), знал, вспомнил, понял, хотел, боялся, решил; EN thought, felt, knew, remembered, realised, wondered, wanted, feared, decided. NI, NRTA, IT and FI thought rows in SPR are `INT` of the thinker.
   - `EXT-OBS:<ID>`: an inner state of ID is given through an **estrangement word** that turns inner description into outer description: RU видимо, очевидно, как будто, казалось (без дательного), по-видимому, должно быть; EN apparently, evidently, seemed, as if, as though, must have. Comparisons that construe an inner state from outside count too: RU словно, точно, как бы, как у (человека, который…); EN like someone who, as if to. Tolstoy uses them not from doubt but to mark the observer's position (p. 116).
   - `EXT-FACT`: behaviour only, protocol style: did, said, went. No inner states of anyone (p. 113).
   - `NONE`: no person-related content (description of setting with no perceiver marked, commentary).

   "Князю показалось, что…" is `INT:PRINCE`: the dative experiencer anchors the inner view. Impersonal «казалось» without a dative is an estrangement word.

   Estrangement words inside a character's own IT or FIT row are that character's epistemic stance, not an observer's position: the row stays `INT:<thinker>`.
2. **Code the perceiver, not the perceived.** If A is described through B's perception, A is seen from outside and B from inside (Успенский 1970: 114). Code `psy=INT:B`. "External focalisation on A" is a summary statement, never a row code (Genette 1980: 191–2).
3. **Perception verbs** (saw, heard, noticed; увидел, услышал, заметил) with a character subject → `INT:<ID>`. Verbs of looking (looked at, gazed; глядел, смотрел, посмотрел) count only when what is seen is then described; otherwise the row is `EXT-FACT`. The sentence that follows, describing what is seen, keeps `INT:<ID>` while it is plausibly within that perception (note `perception continues`).
4. **Planes are coded independently.** The narrator can follow a character spatially without entering his mind (`spt=WITH:ID`, `psy=EXT-FACT`), or render his language without his evaluation. Non-coincidence of planes is the finding Uspensky cares about (1970: 135–7). Never fill one plane from another, except `phr` and `ideo` from the SPR profile.
5. **Whole-text first-person narration.** `psy=INT:NARR` for the experiencing self's states. `time=RETRO` when the narrating self knows more than the experiencing self did («тогда я еще не знал…»). In simultaneous telling (diary, letters) a comment made at the moment of the entry is `SYNC`, not `RETRO`, and `phr` and `ideo` are left empty; the summary block says so. In retrospective telling (memoir, testimony) `time` and `ideo` oppose the narrating self and the experiencing self. The design note names the form.
   - (a) `time=RETRO` when the sentence carries a mark of the time of writing: present-tense reasoning, later knowledge («впоследствии», «как оказалось позже», «тогда ещё не»; "later", "as it turned out", "I did not yet know"), generalisation, organising the telling for the reader («надо сказать», «к слову»; "I should say", "by the way"). A sentence that continues the reasoning of a marked sentence takes its mark. Modal words («конечно», «видимо», «вероятно»; "of course", "apparently", "probably") are a mark only when they introduce a guess about what the "I" could not know then. Without a mark the row is `SYNC`.
   - (b) `ideo` is not coded by hand. Write `N` while coding, then run `scripts/foc_ideo.py` (FOC.5b) on the filled SPR and FOC tables. It gives `C:<ID>` to a row that holds the reported words, thoughts or writing of a person (SPR categories IS, FIS, IT, FIT, IW, FIW, DT, FDT, NI, unless marked `inf`), the narrator's own included: `C:NARR` is the experiencing self. A state of the "I" (`psy=INT:NARR`) also gives `C:NARR`. With `time=RETRO` the code is `MIX:<ID>`. Every other row is `N`: a speech act named without reported content (NRSA) too. The derivation needs the SPR table; without one, `ideo` is not reported.
   - (c) Correct a derived cell by hand only for what the derivation cannot see: an evaluation on the surface of a row with neither a mark of the time of writing nor reported content. Leave `N`, set `uncertain=code` and `alt=ideo=C:NARR`; the script does not touch such rows and the summary block counts them separately. Do not infer an evaluation from content, ellipsis, quantity words or another person's reported state.
   - (d) `phr` in first person separates the language of other persons from the narrator's. It does not separate the two selves; the summary block says so.
6. **Derived Genette type, per section** (computed in the summary from sentence shares; Genette 1980: 189–90). INT rows with a group ID count for each member of the group. *INT share* = sentences of the section with an INT row / sentences of the section with any FOC row; *top share* = sentences with INT on the leading ID / sentences with any INT row. A row covering several sentences counts for each of them; a sentence split into several rows counts once for each distinct `psy` value. Compute with `foc_types.py` (FOC.5a); rule 3 is left to the coder, and the script lists candidate paragraphs. Apply in order:
   1. INT share < 30% → EXTERNAL. Name the spatial anchor (the commonest `spt`).
   2. Top share ≥ 80% → INTERNAL-FIXED on that ID; the other INT rows are reported as paralepses.
   3. INT on three or more IDs within single paragraphs, with frequent `RETRO` or `OVERVIEW` → ZERO (report as "zero or variable", Genette 1988: 74).
   4. Two or more IDs with ≥ 20% of INT rows each → INTERNAL-VARIABLE; if the same events are given through different IDs → INTERNAL-MULTIPLE.
   5. Otherwise → INTERNAL-FIXED on the leading ID, marked `borderline`.

   A section with fewer than 15 sentences is reported with its counts and marked `short section`: the thresholds are unstable there. The thresholds are a working rule set on row counts in two test runs, not Genette's. Under sentence counting they are untested: in one test run two sections change type. Check them in research mode before reporting a derived type as a finding. Report paralipses and paralepses against the derived type.

### FOC.5a Derived-type script

Run `scripts/foc_types.py` from this skill's folder. Do not retype it. Run it on a FOC table that has passed `ta_locate.py fill`:
`python3 scripts/foc_types.py INDEX FOC_TABLE --section S1=1-22 --section S2=23-80 [--group SHERIDANS=LAURA,MEG,JOSE] [--unit sentence]`. Sections are paragraph ranges from the design note; `--group` gives each group ID's members. `--unit both` prints the row-based figures as well, for comparison with earlier row-based runs.

### FOC.5b Derived `ideo` in first-person retrospective telling

Run `scripts/foc_ideo.py` from this skill's folder. Do not retype it. Run it after `ta_locate.py fill` has passed on both tables:
`python3 scripts/foc_ideo.py INDEX SPR_TABLE FOC_TABLE [--narr NARR] [--write]`. Without `--write` it lists the rows whose `ideo` differs from the derived value; with `--write` it rewrites the cells. Rows whose `alt` names `ideo=` (rule 5(c)) are left as they are. Run `validate.py` on the FOC table afterwards.

### FOC.6 Hard cases

- **Short sections.** Focalisation can change within a paragraph (Genette 1980: 191). Derive types per section, never per text unless the user asks.
- **Strict internal focalisation is rare.** The focal character is often described from outside, or his thoughts analysed by the narrator (Genette 1980: 192). Code the rows as they are; the derived type tolerates a minority of `EXT` rows on the focal character (note the share).
- **Bal vs Genette.** Genette rejects focalised characters and focalizer-agents: focalisation is a property of the narrative (1988: 72–3). This module follows Genette for the derived type, and records Bal's embedded perception only in `emb`.
- **Estrangement words vs epistemic stance.** In fiction, «видимо», «очевидно» are FOC estrangement operators. In argumentative non-fiction coded with CDA AP-ENG, the same words are Engagement markers, and the CDA family, where installed, flags «очевидно» as a false friend (AP-ENG rule 4). In mixed genres (reportage), state the ruling in the design note.

### FOC.7 Language notes

- **Word order as viewpoint** (Russian, Успенский 1970: 29–30): theme–rheme order signals whose perception is followed. «Вошла Наташа, его жена»: external observer. «Вошла Наташа»: the perceiving hero, inside. «Наташа вошла»: Natasha's own viewpoint. English uses article choice and fronting for some of this ("a man came in" vs "the man came in"). Note such cases in `notes`; they feed `phr`.
- **Naming** (Успенский 1970: 31ff.): which name a character is given (name, patronymic, diminutive, role noun) shows whose phraseology is used. It goes into SPR profile position 7 and into `phr`.
- **Tense:** Russian historical present inside past narration marks `time=SYNC`. The English historical present does the same less often.

### FOC.8 Worked examples

| Span | Code | Why |
|---|---|---|
| «Правая рука его поднялась, и что-то блеснуло в ней; князь не думал ее останавливать» | `psy=INT:PRINCE`, `time=SYNC` | «что-то»: the object as the prince perceives it at that moment (Успенский 1970: 110–11) |
| «…впечатление внезапного ужаса… спасли князя от неизбежного удара ножом» | `psy=EXT-FACT`, `time=RETRO` | The narrator knows it was a knife |
| «…все разместились в гостиной и, видимо, старались удержать в границах приличия оживление» | `psy=EXT-OBS:CHILDREN` | «видимо» turns inner states into an observer's view (p. 116) |
| «Вошла Наташа» | `phr=C:<perceiver>`, `psy=INT:<perceiver>` | Rheme order of a perceiver inside the room (pp. 29–30) |
| "Elizabeth saw him lie there, pale and lost in thought." | `psy=INT:ELIZABETH`, `emb=ELIZABETH>HIM` | Her vision of his state; she does not speak it (Bal 2009: 146) |

### FOC.9 Summary block

```
PLANE PROFILE: [per plane: sentences with each code per ID, rows beside, computed (0.10)]
DERIVED TYPES: [per section: derived Genette type from sentence shares (foc_types.py), with the rows it rests on; borderline and short sections named]
NON-COINCIDENCE: [where planes diverge (e.g. spatial WITH:X but psy EXT-FACT; phr C:X but ideo N); cite rows]
ACCESS ASYMMETRY: [whose minds the narrative enters (INT), whose only from outside (EXT-OBS), whose never]
ALTERATIONS: [paralipses and paralepses]
FIRST PERSON: [whole-text first-person narration only: the form of telling; simultaneous: `phr` and `ideo` not reported; retrospective: `ideo` derived by `foc_ideo.py`, the hand-corrected rows of rule 5(c) counted separately; `phr` does not separate the two selves]
IRONY: …
CHECK BY HAND: [planes whose non-neutral values are rare (`ideo`, `phr`): read the rows, do not report the shares]
DESIGN CHANGES: …
OPEN QUESTIONS: …
```

### FOC.10 Known reliability

No agreement figures in the sources used.

| Inference level | Columns |
|---|---|
| lower | `psy` (marker-based) |
| middle | `spt`, `time` |
| high | `ideo`, `alter` |

Derived types are not tested for agreement directly; agreement on `psy` stands in for them.

### FOC.11 References — moved to `narrative/bibliography.md`.

---
