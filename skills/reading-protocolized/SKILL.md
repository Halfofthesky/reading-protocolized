---
name: reading-protocolized
description: Text analysis by protocol, EN/RU - critical discourse analysis, narrative analysis, conceptual metaphor. Gives the overall picture as a basis for manual work. Use to analyse, code or compare texts.
---

# Textual-analysis toolbox — router

Use this skill whenever the user asks for a text or corpus to be analysed with the toolbox, including when they name the method ("apply CDA to this"). It runs the **intake** (Section 0) for every text and then writes a **design note**, before any coding. The coding itself is done by the method skills, under the protocol in `protocol/core.md`.
This installation is the full edition of *Reading, protocolized*: it contains critical discourse analysis (CDA), narrative analysis and conceptual metaphor analysis. If another edition of *Reading, protocolized* is also installed, use only one of them, the one that contains the methods the question needs, and run the intake once.

**Purpose.** This skill does not work instead of the researcher. A run gives the overall picture of a text, quickly and with reasonable quality, as a basis for more detailed manual work. Report it that way: lead with the profile (which codes lead, attached to whom or what, where in the text); present rare values, single rows and fine-grained cross-tables as candidates, not as measurements; end every summary block with its `CHECK BY HAND` line.

## File map

Read the files the design note's modules need, and no others. Every file of this installation is listed here; scripts are listed under Commands.

| File | When to read it |
|---|---|
| `SKILL.md` | always: intake, method choice, design note (this file) |
| `protocol/core.md` | always, once the design note is approved |
| `protocol/reliability.md` | in research mode, and for any reliability check |
| `protocol/no-code.md` | only when code cannot be run |
| `cda/index.md` | when any CDA module is chosen (family rules, cross-module synthesis) |
| `cda/SA.md` | module SA |
| `cda/SACT.md` | module SACT |
| `cda/TR.md` | module TR |
| `cda/AP.md` | module AP (AP-ATT and AP-ENG) |
| `cda/LG.md` | module LG |
| `cda/DHA.md` | module DHA |
| `cda/bibliography.md` | only when writing the report |
| `narrative/index.md` | when any narrative module is chosen (family rules) |
| `narrative/voice-profile.md` | with SPR or FOC (rule 0.5) |
| `narrative/SPR.md` | module SPR |
| `narrative/FOC.md` | module FOC |
| `narrative/GEN.md` | module GEN |
| `narrative/LW.md` | module LW |
| `narrative/bibliography.md` | only when writing the report |
| `metaphor/index.md` | when module CM is chosen (family rules and the module) |
| `metaphor/domains-md1.md` | track A; in track B, for the crosswalk to MD-1 |
| `metaphor/track-b.md` | track B |
| `metaphor/lookup-ai-discourse.md` | only for texts about AI or LLMs, when named on the Domains line |
| `metaphor/bibliography.md` | only when writing the report |

Write the design note in the language of the conversation. Method and category names stay in their canonical (English) form, with a Russian gloss when the conversation is in Russian.

---

## Translation as object

If the text is a translation and the original is not available, the translation itself is the object of analysis. State this in the design note; claims about grammatical choices and dialogic markers then concern the translated text, not the author.

- **Translation:** grammatical methods (transitivity, agent deletion, Engagement markers, nominalisation) code the translator's choices as much as the author's. In order of preference:
  1. code the original;
  2. code original and translation, and treat the differences as a finding;
  3. if only the translation is available, run in **translation-as-object mode**: the design note says so, every grammatical or dialogic finding is stated as a finding about the translation, and the open questions list what a comparison with the original would test.

  Mention the choice at intake when the text is a translation.
- **Intake and report.** The intake message says in one line that the text is a translation and asks whether the original is available. The report opens with one sentence naming the text as a translation, with translator and source language where known.

---

## 0. Intake: mandatory for every text

Standing rule: the intake questions are asked **for each text**, every time, even when the method is named, even when a similar text was just analysed in the same conversation, and even when the answers seem obvious. Earlier answers are not carried over. They may be offered as the first (recommended) option.

**Step 1: count words.** Before asking anything, count the words of the text (or of each document in a corpus) with code: `python3 scripts/ta_locate.py index TEXT.md OUT_DIR` builds the location index (core §2a) and prints the word count.

**Step 2: a first reading.** Read enough of the text to propose research questions that fit *this* text: the whole text if it is under the threshold; otherwise the structure (headings, chapters) plus the opening and closing.

**Step 3: ask these questions in one message; if the environment has a structured-question tool, use it.** Each question must stand on its own, naming the text.

1. **Research question.** Offer 2–3 variants written for this text, each one sentence that a coding table could answer, plus a combined option where that makes sense. Put the one you recommend first, marked "(Recommended)". The user can always type their own. Under each option, say in a few words which modules it implies.
2. **Depth of the run.** `quick` (single run, one session, unvalidated; everything counted is still coded in full, core 2c) or `research` (each module run twice in fresh sessions, agreement computed, pilot gate for corpora). Recommend by purpose: quick for exploration and teaching, research for anything to be published or used as evidence.
3. **Segmentation.** Ask only if the text is **longer than 10,000 words**. Offer:
   - a choice of parts, named by the text's own structure (chapters, sections, speeches);
   - a systematic sample (e.g. opening and closing of every chapter);
   - the whole text in batches of at most 10,000 words, each batch a separate run.

   Recommend the parts that carry the chosen research question. At or under 10,000 words, the whole text is coded in one run and the question is not asked.

**Why 10,000 words.** A run reads the whole unit and codes it with three or four modules in one session. Both test runs stayed within that size: a speech of 4,821 words was coded whole; of a book of 52,232 words, the coded part ran to about 15,000. Above roughly 10,000 words, coverage checks and consistency across the unit become unreliable in a single session. The threshold is a working default: change it in the design note if a pilot shows otherwise. Exhaustive coverage roughly doubles the rows of a CDA run compared with selective coding: a speech of 5,663 words gave 409 rows in SA, ATT and LG plus 216 Engagement rows. If a run at this size loses consistency, lower the threshold rather than the coverage.

**Metaphor projects.** When the metaphor module is chosen, also ask the domain-track question (closed list or project-built groupings; `metaphor/index.md`, rule 0.0) **once per project**, not per text; later texts of the project reuse the answer.

**If nobody is there to answer** (a scheduled or unattended run), take the recommended option for each question; when the purpose is unknown, the recommended depth is quick for a single text and research for a corpus. State the choices at the top of the design note, and continue.

---

## 1. Settle, or infer, five things

The intake fixes the question, the depth and the scope. The remaining points are inferred from the text and stated in the design note.

1. **Question.** What does the user want to know? Rewrite it as one sentence that a coding table could answer. A question no table could answer ("what does this text really mean?") is an interpretive question: say so, and offer the closest answerable question.
2. **Material.** One text or a corpus; genre; language(s); length; translated or original; how it was obtained (PDF conversion, transcript, scrape).
3. **Purpose.** Research (publication, evidence), teaching, editorial work, advocacy. This sets the mode: research → research mode; everything else → quick mode (see core, Section 8).
4. **Comparison.** Is there a contrast built in (two outlets, two periods, original vs translation, before vs after an event)? Most strong findings are comparative; a single text shows what it does, not what is typical. Comparisons between texts, parts of a text or runs use unit counts, not row counts (core 2c). For an original and its translation, two independent runs cannot separate the translation from the coder (Marx FR/RU: twofold row difference). Until a compare procedure exists, compare them passage by passage, not by counts.
5. **Context material.** Does the user have background documents (earlier texts, the events reported, the policy discussed)? Some methods need it (DHA, framing against events).

Points 2, 4 and 5 are usually inferred from the text and the conversation; state the inferences at the top of the design note. Point 3 (purpose) is settled by the intake question on depth.

---

## 2. Question → method map

Match the question to the method that can actually answer it. Several rows may apply; pick the smallest set that covers the question.

| The question is about… | Method (module) | Skill |
|---|---|---|
| who acts, who is acted upon, who disappears; responsibility and blame | Social actor representation + transitivity (+ social action, for de-agentialised events) | `cda/index.md` |
| how the text evaluates people, things, events; whose voice it aligns with; how it opens or closes debate | Appraisal (Attitude, Engagement, Graduation) | `cda/index.md` |
| how a practice, policy or decision is justified or attacked | Legitimation | `cda/index.md` |
| how in-groups and out-groups are named and characterised; which argument patterns (topoi) recur; nationalism, migration, minorities, "enemies" | Discourse-historical approach (nomination, predication, topoi, perspectivisation, intensification/mitigation) | `cda/index.md` |
| which conceptual frames structure a topic; source domains; novel metaphors and allusions; personification and reification; how metaphors evaluate | Conceptual metaphor (CM): source domains (closed list) or project-built groupings, personification, evaluation | `metaphor/index.md`. For texts about AI, add the lookup pack `metaphor/lookup-ai-discourse.md` |
| whose words and thoughts are on the page and how directly they are rendered; free indirect discourse; coloured narration | Speech, thought and writing presentation (SPR) | `narrative/index.md` |
| through whose eyes, language and evaluation a passage is told; who knows what; point of view | Point of view (FOC; run after SPR) | `narrative/index.md` |
| how time is handled: what is told when, how fast, how often, by which narrating instance | Narrative time (GEN) | `narrative/index.md` |
| how a personal account, testimony, interview or memoir episode is built and where its point is made | Personal-experience narrative (LW) | `narrative/index.md` |
| how news frames an issue (problem, cause, moral judgement, remedy); policy narratives: heroes, villains, victims, policy morals, blame | Framing (Entman; Semetko & Valkenburg; Narrative Policy Framework) | planned, not yet built |
| argument quality and fallacies; evidence for causal claims; concept formation; what sources do in a text; prose style | — | not in this toolbox; say so, and use a dedicated skill if the environment has one |

**When the needed family is not built yet:** say so plainly. Offer a quick-mode analysis from general knowledge, labelled "unprotocolled, not reproducible".

---

## 3. Fit checks (contraindications)

Before recommending a method, check that the material can carry it:

- **Transitivity** needs running clauses. Bullet lists, tables, headlines-only and heavily nominal policy text give little to code; social actor analysis (which does not depend on clause grammar) carries more there.
- **Social actors** need the actors to be in the text. For a text about abstractions with no human participants, legitimation or metaphor will say more.
- **Appraisal**: inscribed attitude is reliable; invoked attitude depends on cultural knowledge and has the lowest agreement. For research use, code invoked attitude as a separate column and report its reliability separately.
- **Legitimation** needs a practice being justified. Identify the practice first; if there is none (a descriptive report, a poem), the method does not apply.
- **DHA** is built for texts with historical and political context. The text-level strategies can be coded alone; the historical layer needs context documents the user supplies. Without them, say the analysis is text-internal only.
- **Translation:** see "Translation as object", before Section 0.
- **Narrative modules:** SPR applies to any text that reports speech, thought or writing, news included. FOC and GEN need a narrated story world (fiction, reportage, memoir, testimony). LW needs a personal-experience narrative: on fiction or third-person news it gives odd results. GEN needs a chronology the analyst builds first; on texts with almost no temporal markers it says little.
- **Conceptual metaphor** is made for argumentative prose (speeches, essays, journalism, political and scholarly writing), where metaphor carries the argument. On fiction and poetry it gives a sketch only: say so before running it.
- **Short texts** (under ~150 words): expect few rows; report patterns as observations, not distributions.
- **Long texts** (over 10,000 words): handled by the intake segmentation question (Section 0). Never code a long text whole in a single run.

---

## 4. Sequencing

1. Descriptive modules first: transitivity, social actors, Appraisal (Engagement and Graduation before Attitude, because they rest on explicit markers).
2. Interpretive modules second: legitimation, DHA topoi, framing.
3. Metaphor at any point; it is independent of the others. With CDA or narrative on the same text, use the shared actor IDs as metaphor targets.
3a. Narrative family: SPR before FOC (FOC takes the phraseological and evaluative planes from SPR's voice profile); GEN after both; LW on its own. With CDA on the same text, reuse SA actor IDs as character IDs.
4. Argument evaluation, where a dedicated skill outside this toolbox is used for it, comes last: it uses what the descriptive modules found (who speaks, what is presented as fact).
5. Cross-method synthesis only after all tables exist (core, Section 7).

Recommend the **smallest set that answers the question**. Three modules done properly are worth more than six done in quick mode.

---

## 5. Guard against method-shopping

- The design note is written before coding and is not edited afterwards. Changes go into the `DESIGN CHANGES` line of the summary, with the reason.
- If the user asks for a method because it will "show" something specific, record the expected result in the design note as a hypothesis, and say what result would count against it.
- Recommend at least one module that could disconfirm the user's expectation, when one exists.

---

## 6. Output: the design note

```
DESIGN NOTE
Question: [one answerable sentence]
Material: [text/corpus, genre, language, word count, source, conversion status]
Risks: [genre, language, translation, conversion problems]
Intake: [research-question option chosen (or the user's own); depth; segmentation choice or "under 10,000 words: whole text"]
Comparison: [none / what is compared with what]
Mode: [quick / research] — [why]
Modules, in order:
  1. [module] — answers: [part of the question] — cannot show: [limit]
  2. ...
Scope rule: [what is coded, what is excluded, how quoted voices are handled]
Inventories: [IDs, with the one-line test that separates any two IDs that could overlap]
Units and locations: [page markers / ¶N.sM numbering]
Coverage: [exhaustive within scope (core 2c); scope restrictions, if any, e.g. AP-ATT inscribed only]
Counting unit: [sentence (default) / paragraph / page; words for SPR and GEN tempo] — [reason, if not the default]
Hypothesis and what would count against it: [if the user has an expectation]
Validation: [none (quick) / pilot of N documents × 2 runs, thresholds]
Not covered: [parts of the question no module answers; interpretive questions left open]
Family lines: see the family index.
```

After the user approves the design note (or, if they are not there to ask, after stating it), hand over to the method skill(s), each run under `protocol/core.md`.

---

## Core §10. What the toolbox does not do

Methods whose value lies mainly in the analyst's interpretive move are not turned into protocols: Foucauldian discourse analysis, deconstruction, Lotman's semiotics of culture, reflexive thematic analysis (its authors explicitly reject proceduralisation), Rhetorical Structure Theory (annotator agreement too low to support a protocol). If the user asks for one of these, do it as openly interpretive work, outside the toolbox format, and say so.

---

## Commands

Scripts are in `scripts/` next to this file. Run them from there; never retype them. Commands in the protocol and module files are written as run from this skill's folder (`python3 scripts/<name>.py …`); data paths are those of the run folder. If code cannot be run in this environment, read `protocol/no-code.md` first, before the intake word count and in any case before Pass 1.

| Script | What it does | Command |
|---|---|---|
| `scripts/ta_locate.py` | builds the location index and prints the word count; fills and checks `loc`; writes the list of units in scope (core §2a, §2c) | `python3 scripts/ta_locate.py index TEXT.md OUT_DIR` · `python3 scripts/ta_locate.py fill INDEX TABLE [...]` · `python3 scripts/ta_locate.py scope INDEX --pars A-B --out SCOPE_UNITS.json` |
| `scripts/build_tables.py` | builds pipe tables from compact source files (core §2b); `#module: NAME` takes the columns from the module's schema | `python3 scripts/build_tables.py SOURCE [SOURCE ...]` |
| `scripts/validate.py` | checks a table against its module's schema: columns, code lists, patterns; in a candidate file (columns `marker` and `cand`), that every candidate has a disposition | `python3 scripts/validate.py TABLE --schema NAME` |
| `scripts/counts.py` | validates a table, then prints every count its module's summary block reports (core §2c) | `python3 scripts/counts.py INDEX TABLE --schema NAME [--units-file F] [--part NAME=A-B] [--words]` |
| `scripts/presence.py` | counts units per code, for any other count (core §2c) | `python3 scripts/presence.py INDEX TABLE COLUMN [COLUMN ...] [--where col=VAL] [--unit paragraph] [--units-file F] [--part NAME=A-B]` |
| `scripts/uncovered.py` | lists in-scope units without a row (core §2c, Pass 3) | `python3 scripts/uncovered.py SCOPE_UNITS.json TABLE` |
| `scripts/agreement.py` | agreement between two runs, by rows (strict and tolerant identification; primary codes, with `alt` beside) and, with the location index, by sentences (core §6) | `python3 scripts/agreement.py run_a.txt run_b.txt --cols A,B [--index INDEX] [--level row/sentence/both] [--emb0]` |
| `scripts/render_appendix.py` | writes tables as a Markdown appendix for the report | `python3 scripts/render_appendix.py TABLE[=TITLE] [...] --out FILE` |
| `scripts/ta_common.py` | shared code of the other scripts; not run by itself | — |
| `scripts/eng_candidates.py` | the candidate list of AP-ENG: every marker of the Engagement table, every question and pair of quotation marks in scope; after the dispositions, the marker table (AP-ENG, "Candidates") | `python3 scripts/eng_candidates.py list INDEX CANDIDATES [--voice-map VOICE_MAP.json] [--units-file F]` · `python3 scripts/eng_candidates.py apply INDEX CANDIDATES MARKERS_TABLE` |
| `scripts/dha_candidates.py` | the candidate list of DHA: particles, modal and degree words, verbs and nouns of saying, quotation marks; after the dispositions, the DHA table (DHA.2, "Candidates") | `python3 scripts/dha_candidates.py list INDEX CANDIDATES [--units-file F]` · `python3 scripts/dha_candidates.py apply INDEX CANDIDATES TABLE` |
| `scripts/monogloss.py` | the full Engagement table: marker rows plus one MONOGLOSS row per unmarked authorial sentence (AP-ENG rule 9) | `python3 scripts/monogloss.py INDEX MARKERS_TABLE VOICE_MAP.json OUT` |
| `scripts/foc_types.py` | derived FOC types per section (FOC.5a) | `python3 scripts/foc_types.py INDEX FOC_TABLE --section S1=A-B [...] [--group ID=A,B] [--unit sentence]` |
| `scripts/foc_ideo.py` | derived `ideo` in first-person retrospective telling (FOC.5b) | `python3 scripts/foc_ideo.py INDEX SPR_TABLE FOC_TABLE [--narr NARR] [--write]` |
| `scripts/cm_summary.py` | CM types, resonance, macro groups, density, chains, clusters, and the lists for CHECK BY HAND (§9) | `python3 scripts/cm_summary.py INDEX TABLE [--units-file SCOPE.json] [--crosswalk CW.json] [--cluster-window 5] [--min-lemma 3] [--domains FILE]` |
| `scripts/fill_groups.py` | track B: fills `domain` from the groups file by lemma (§4B, B3a) | `python3 scripts/fill_groups.py GROUPS.md TABLE [OVERRIDES.txt]` |
| `scripts/group_agreement.py` | adjusted Rand index between two track-B groupings (§11) | `python3 scripts/group_agreement.py TABLE_A TABLE_B` |

Schemas (`schemas/`) hold each module's columns and code lists. The scripts read them; the coder does not need to:
- CDA: `schemas/SA.json` · `schemas/SACT.json` · `schemas/TR.json` · `schemas/AP-ATT.json` · `schemas/AP-ENG.json` · `schemas/LG.json` · `schemas/DHA.json`; marker lexicons of the candidate scripts: `schemas/markers-ru.json` · `schemas/markers-en.json`
- Narrative: `schemas/SPR.json` · `schemas/FOC.json` · `schemas/GEN.json` · `schemas/LW.json`
- Metaphor: `schemas/CM.json` (track B: pass the frozen groups file with `--domains`)
