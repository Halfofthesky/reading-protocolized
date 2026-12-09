# Textual-analysis toolbox — narrative family

Four coding modules for narrative analysis. Each is run as its own pass with its own table, under the shared protocol in `protocol/core.md` (load it first). If the method is not yet chosen, `SKILL.md` runs the intake and writes the design note.

| Module | Code | Answers | Main sources |
|---|---|---|---|
| Speech, thought and writing presentation | SPR | whose words and thoughts are on the page, and how directly they are rendered | Semino & Short 2004; Leech & Short 2007, ch. 10; Шмид 2008, гл. V.2; Падучева 1996, ч. II |
| Point of view | FOC | through whose perception, language and evaluation a passage is given, plane by plane | Успенский 1970; Genette 1980, 1988; Bal 2009 |
| Narrative time | GEN | what is told when, how fast, how often, and from which narrating position | Genette 1980; Bal 2009 |
| Personal-experience narrative | LW | how a personal account is built and where its point is made | Labov & Waletzky 1967; Labov 1972 |

Write instructions to yourself in English. Write notes and summaries in the language of the analysed text unless the user asks otherwise. Codes are always in canonical English, except the Russian form labels in SPR's `ru_form` column (rule 0.3).

Policy narratives in the sense of the Narrative Policy Framework (heroes, villains, victims, policy morals) are **not** in this family; they belong with framing.

---

## 0. Family-level rules

**0.1 What the family covers.** The modules code the narrative text: how a story world and the voices in it are mediated. They do not interpret the story's meaning; that belongs in the summary block, citing rows.

**0.2 Inventories, fixed in Pass 0.** In the design note, list:
- **Character inventory:** every speaker, thinker, perceiver or writer the text gives voice or consciousness to, with short IDs (`NARR` for the narrator, `IVAN`, `LAURA`, `CROWD`). The IDs are shared with any other family run on the same text (core §3, Pass 0).
  - **Group IDs** (`SHERIDANS`, `CHILDREN`, `LAURA_JOSE`) are allowed for a collective speaker, thinker or perceiver: a family's communal voice, two sisters thinking together. List each group's members in the design note. Use a group ID only when the text gives the stretch to the group, never as a shortcut for an uncertain individual (that is `alt=who=`). FOC counts a group's INT rows for each member when it derives types (FOC.5.6).
- **Narrator description:** homodiegetic or heterodiegetic; overt or covert; known stylistic baseline of the narrator's text (the background against which character features stand out, Шмид 2008: 199). This baseline decides what counts as `N` in the SPR profile.
  - The inventory covers every figure who speaks, writes, thinks, perceives or acts, including figures of embedded stories (a high priest in a retold Gospel scene). Distinct unnamed figures get distinct IDs (`SOMEONE_G1`, `SOMEONE_G2`), or the design note states that one ID covers them.
- **Analyst-built objects** (core §2, item 7): GEN's event chronology; LW's clause list. Each is saved as its own file in the run folder. The chronology either includes the characters' backstory events that the text mentions (a past service, a marriage), or the design note states that backstory is outside GEN's scope.

**0.3 Terminology.** Semino & Short's codes are the canonical categories for SPR in every language. For Russian texts, Schmid's form labels add the distinctions Semino & Short lack (`ru_form`). The equivalences that cause confusion:

| This skill | Semino & Short | Шмид 2008 | Падучева 1996 | Genette 1980 |
|---|---|---|---|---|
| FIS / FIT | free indirect speech / thought | несобственно-прямая речь (НПР) | несобственная прямая речь; as a narrative form, свободный косвенный дискурс (СКД) | transposed speech, free indirect style |
| IS with norm-breaking features | IS (+ `q`) | свободная косвенная речь (СКР) | — | — |
| N + `quote` | Nq | прямая номинация | цитирование (partly) | — |
| N + `ru_form=НАП` | N ("coloured narration") | несобственно-авторское повествование | цитирование | — |
| NRSA, NV | narrator's representation of speech acts / of voice | — | — | narratized speech |

Never use Падучева's «свободный косвенный дискурс» for Schmid's «свободная косвенная речь»: they are different things.

**0.4 Module order.** SPR first: FOC and LW use its voice attribution. Then FOC, then GEN. LW is run on its own, on personal-experience narratives only.

**0.5 The voice profile (shared evidence layer).** Moved to `narrative/voice-profile.md`.

**0.6 Tables and flags.** Table frame, universal columns and empty cells: core §4; long spans: core §2a.

**0.7 Irony.** Use core §5a (signal required and named; intended polarity coded; share reported; findings checked without ironic rows). Free indirect forms are "often used as a vehicle for irony", but FIS "does not automatically produce irony" (Leech & Short 2007: 262, 270). Never code irony from the category alone. Russian «мол», «дескать», «-де» mark reported speech in SPR (rule SPR.5.6) and can at the same time be irony signals under core §5a. Code both when both apply.

There is no narrative-specific irony signal. A narratorial aside or a character's epiphany that a reading tradition calls ironic, with no signal in the co-text, keeps `irony` empty and goes to OPEN QUESTIONS as an interpretive question the protocol does not decide (Chekhov, «Студент», «ему было только 22 года»; Mansfield, "The Garden-Party", the bedside scene). This marks where irony rests on the text and where only on a reading tradition.

**0.8 Non-fiction.** All SPR categories occur in news reports and (auto)biography, and thought presentation in news is mostly inferred (`inf`) (Semino & Short 2004: 55–6). FOC and GEN apply to any text with a narrated story world, including reportage and testimony. Do not treat the family as fiction-only.

**0.9 Translations.** Every module here is sensitive to grammar (tense, deixis, word order, particles). For a translation, see `SKILL.md`, "Translation as object". In particular, Russian has no tense backshift in reported speech (SPR.8), so a translation from English may move tense cues, and a translation from Russian may add or remove them.

**0.10 Coverage and counting (core, Section 2c).** Coverage in this family is exhaustive by construction: SPR segments the whole text, FOC codes every sentence in its scope, GEN segments the whole first narrative and every embedded narrative, LW codes every independent clause of the clause list. Counting units:
- word shares are the primary measure for SPR categories and GEN movements (they do not depend on how stretches are cut);
- sentences for FOC (all shares, including the derived type) and for any count of SPR or GEN categories;
- clauses for LW (the clause list is the fixed unit list).

Grouping sentences into one FOC row (FOC.2) remains allowed, because sentence counting makes it neutral. Use `counts.py` (core, Section 2c) for the counts of a summary block (`--words` for word shares), `presence.py` for any other unit count and `foc_types.py` (FOC.5a) for derived types. In first-person retrospective telling `foc_ideo.py` (FOC.5b) fills `ideo`.

**Design-note lines for this family** (each is required by the rule cited, which stays where it is):
- character inventory, group members and narrator description (0.2);
- global neutralisation, where it applies (0.5, `narrative/voice-profile.md`);
- FOC sections (FOC.2);
- in whole-text first-person narration, the form of telling: simultaneous (diary, letters) or retrospective (memoir, testimony), by section where it changes (FOC.5 rule 5);
- the first narrative, when GEN is run (GEN.5 rule 1).

---
