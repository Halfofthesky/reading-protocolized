# Textual-analysis toolbox — shared core protocol

This skill is the common layer of a toolbox of method skills (CDA, narrative, metaphor). Every method skill in the toolbox assumes this protocol. Load it before running any toolbox method, and use Section 11 when turning a new method into a toolbox skill.

Write instructions to yourself in English. Write the analysis (notes, summaries, interpretation) in the language of the analysed text unless the user asks otherwise. Category codes stay in their canonical English form in every language, so tables stay comparable across languages.

---

## 1. Principles (binding for every method)

1. **Closed vocabulary.** Every code comes from the method's category list. No free-text categories, no composite "X/Y" codes. A doubt goes into the `uncertain` column, never into the code.
2. **Span anchoring.** Every coded row quotes the exact span from the source and gives its location. A claim that cannot point to a row does not belong in the coding; it belongs in the interpretation layer, marked as such.
3. **Identify, then classify.** Pass 1 finds candidate units. Pass 2 assigns codes. Doing both at once lets the categories decide what gets noticed.
4. **Scope before coding.** State what is in and out of scope (which actors, which practices, which parts of the text) before Pass 1. Out-of-scope material is not coded, however interesting.
5. **No forced coding.** If a unit fits no category, mark it `uncertain = inclusion` or leave it out with a note. Never stretch a category to cover it.
6. **Count is a symptom, criteria are the treatment.** Never add or delete rows to reach an expected yield. If the count looks wrong, re-check the criteria on a sample.
7. **Coding and interpretation are separate layers.** The table records what the text does; the summary block says what that might mean. Interpretive claims cite row numbers.
8. **Numbers come from counting.** Frequencies, proportions and comparisons are computed from the table with code, never estimated in prose, and reported in the counting unit of Section 2c.
9. **Name the deviation.** Each method skill states how its procedure differs from the published method it implements, and what that costs. A reviewer will ask.

---

## 2. Input preparation

1. **One document per run, at most 10,000 words.** Never code several documents in one pass; corpus work is a loop of single-document runs. A document longer than 10,000 words is coded in parts or batches of at most 10,000 words, chosen at intake (`SKILL.md`, Section 0). Each batch is its own run; tables are joined afterwards.
2. **Location system.** Use, in order of preference:
   - page markers if the text has them (`<!-- PAGE N START -->` / `## Page N` from a PDF-to-Markdown converter) → `p.N`;
   - otherwise number paragraphs and sentences before coding → `¶N.sM` (paragraph N, sentence M). Do the numbering once, save the numbered text, and code against it, so both runs of a reliability check share locations.
   - Transcripts and verse: put each speaker turn or line in its own paragraph and use `¶N.sM`.

   Build the location index with `ta_locate.py index` (Section 2a). While coding, write `?` in `loc` and let `ta_locate.py fill` find the location from the span. Hand-typed locations for hundreds of rows are unreliable.
3. **Conversion check.** For PDF-derived text, check before coding: page count vs markers, garbled text layers (broken ToUnicode maps produce gibberish), hyphenation splits, running headers repeated as text. Do not code from a broken conversion; re-acquire or repair first.

   For web exports (wikisource, HTML pages), check for markup inside the text: template JSON, CSS fragments, `<span>` tags (`ta_locate.py index` warns about such lines). Remove it in a working copy saved in the run folder (`data/text_clean.md`) and index the copy. Never edit the user's original file. Record the cleaning in the design note.
4. **Non-text material.** Captions and table text are coded if they are authors' prose. Formulas, code blocks and image placeholders are not.
5. **Quoted voices.** Decide per method whether quoted material is coded as the author's discourse, as reported discourse, or excluded. Default: code it, and record `voice` in notes (`quoted: <source>`) when the method needs to separate authorial and attributed discourse.
6. **Translations:** see `SKILL.md`, "Translation as object" (before Section 0).
7. **Analyst-built objects.** Some methods need an object the analyst constructs before coding: a chronology of story events, an actor inventory, a voice map. Such an object is listed in the design note, saved as its own file in the run folder, and every entry in it cites the row(s) or span(s) it rests on. Entries that rest on world knowledge or inference rather than on the text are flagged `inferred` with the basis in notes, and summaries report findings that depend on inferred entries separately.

### 2a. Location and span-check script

Run `scripts/ta_locate.py` from this skill's folder. Do not retype it. Two steps:
1. `python3 scripts/ta_locate.py index TEXT.md OUT_DIR` builds `OUT_DIR/index.json` and prints the text's word count.
   - With page markers, it works in page mode. Add `--strip-line "Running header"` for each running header that would break spans across pages.
   - Without page markers, it numbers paragraphs and sentences and also writes `numbered_text.md`. Use `--start`/`--stop` to skip front matter or colophons.
2. `python3 scripts/ta_locate.py fill OUT_DIR/index.json table.txt [...]` writes `loc` for every row marked `?` and checks every other span against its `loc`. It reports MISS (span not found: usually a misquote or an OCR form), AMBIGUOUS (span occurs more than once: check which is meant) and BADLOC.

**Long spans.** Some methods code stretches longer than a sentence (a passage of free indirect thought, a narrative segment). Quote them as `first words … last words`: an ellipsis `…` (or `...`) with a space on each side, both ends copied exactly and each end unique enough to locate (5–10 words). `fill` matches the head, then the tail at or after it, and writes a loc covering both. In paragraph mode such a loc may cross paragraphs: `¶4.s2-¶6.s1`. Do not use a spaced ellipsis inside an ordinary span; if the source itself has one, quote around it.

Every table is run through `fill` before counts are computed or a summary is written. A table with problems is not reported.

**Word counts from long spans.** A counting script that expands a long span to its full text must normalise the span and the text the same way before matching: spaces (including non-breaking spaces) and quote and apostrophe styles (’ ‘ “ ” to ' and "). Otherwise a straight apostrophe in the span misses a curly one in the text, the script falls back to the whole loc range, and words are counted twice. Check that level-0 rows add up to the text's word count; a surplus means overlapping rows or a failed expansion.

### 2b. Building tables from compact sources

For tables of more than about 100 rows, do not type pipe rows by hand: column-count errors are certain. Write one source line per row and generate the table with `build_tables.py`:

```
#table: data/spr.txt
#columns: row|loc|span|cat|who|emb|hyp|inf|topic|quote|ru_form|profile|irony|uncertain|alt|notes
#fixed: cat who
#defaults: emb=0
¶9.s1 @ Good morning, @ DS @ LAURA
¶9.s1 @ she said, copying her mother's voice. @ NRS @ LAURA @ notes=Manner: imitation of MOTHER
```

Fields are separated by ` @ `; optional columns follow as `col=value ; col=value`. `row` is numbered automatically; `loc` may be `?` for `fill`. Keep the source file in the run's `scripts/` folder: the table can then be rebuilt and checked at any time. Tested on 803 rows: no column errors.

Run `scripts/build_tables.py` from this skill's folder. Do not retype it.

### 2c. Coverage and counting units

Two independent runs of the same module on the same text can differ twofold in the number of rows without disagreeing on a single code: one coder codes every occurrence, the other the salient ones; one splits a list of actions into rows, the other keeps it as one. Row counts then measure the coder, not the text. Two rules prevent this.

1. **Coverage: exhaustive within scope.** Every column that is counted in a summary is coded exhaustively within the scope of the design note: every unit that meets the module's identification rule gets a row, wherever it occurs. Narrowing the scope is allowed (a module may code only inscribed evaluation, or only clauses with inventory actors), but it is a scope rule, stated in the design note, and coverage inside the narrowed scope is still exhaustive. Selective coding (only the striking cases) is allowed only for examples quoted in notes or summaries; it is declared in the design note and never counted. Quick mode saves passes and validation, not rows.
2. **Counting unit: the sentence, not the row.** The row is the unit of coding. Summary counts are reported as the number of counting units that contain at least one row of the category: sentences by default; paragraphs for long texts or when the method codes stretches longer than a sentence; pages in page mode. A row with a range loc counts for every unit it covers. Shares are computed over the units in scope (for example, authorial sentences in Engagement). The row count is given beside the unit count and labelled as rows. Splitting one occurrence into two rows then changes the row count but not the reported figure.

The design note records both choices on its `Coverage` and `Counting unit` lines (`SKILL.md` §6).

Compute the counts of a summary block with one call per table: `python3 scripts/counts.py INDEX TABLE --schema MODULE [--units-file F] [--part I=1-58] [--words]`. It checks the table against the module's schema first (`scripts/validate.py`), then prints every count the module's summary block reports, in units with rows beside; `--words` adds word shares where the module's schema counts words.

Compute any other unit count with `presence.py`. Run `scripts/presence.py` from this skill's folder. Do not retype it.
- `python3 scripts/presence.py INDEX TABLE COLUMN [COLUMN ...]` counts each value of a column (several columns are combined as `A:B`);
- `--where col=VAL` filters rows (`--where voice=AUTHOR`; a comma list is allowed);
- `--unit paragraph` changes the counting unit;
- `--units-file` takes the denominator from a list of units, or from a voice map (keys whose value is `AUTHOR`);
- `--part I=1-58` reports a paragraph range separately (repeatable).

Run it only on tables that have passed `ta_locate.py fill`.

For the coverage check in Pass 3, run `scripts/uncovered.py` from this skill's folder. Do not retype it.
`python3 scripts/uncovered.py SCOPE_UNITS.json TABLE` lists the sentences in scope that have no row. `SCOPE_UNITS.json` is the list of sentence keys in scope, in reading order (from `index.json`, restricted to the design note's scope); `python3 scripts/ta_locate.py scope INDEX --pars 57-101 --out SCOPE_UNITS.json` writes it.

---

## 3. Pass structure

**Intake (before Pass 0):** see `SKILL.md`, Section 0.

**Pass 0: design note (before reading for codes).** Write the design note from the template in `SKILL.md` §6. Quick mode may leave lines empty, but always fills Question, Modules, Scope rule, Coverage and Counting unit.
- **Inventories** (actors, characters, practices, metaphor targets): one inventory per text across families: CDA actor IDs, narrative character IDs and metaphor target IDs are the same IDs. IDs are not renamed during a run. An ID added during coding takes the prefix `X_` and is noted. IDs must not overlap in reference. Where two IDs could denote the same people or things, the design note gives a one-line test that separates them (example: MANUF = manufacturers as the political camp of free trade; factory owners in production = CAPITALISTS). Added X_ IDs are checked against the same test.

The design note is fixed before Pass 1. If you change method after seeing results, log the change and the reason in the summary block. This is the guard against picking methods for the results they produce.

**Pass 1: identification.** Read the whole document and list candidate units with `loc` and `span`. Apply the method's identification rule only. Do not assign codes yet.

**Pass 2: classification.** Code each candidate using the method's categories, decision rules, tie-break table and lookup (lookup first: listed items get the listed code without re-derivation).

**Pass 3: quality checks.**
- Threshold check: remove units that fail the method's inclusion tests.
- Consistency check: the same item coded the same way across the document, unless context changes it (then a second row, with the reason in notes).
- Duplicate check: per the method's duplicate rule.
- Coverage check: re-read the opening and closing sections; deliberate framing concentrates there. Then list the sentences in scope that have no row (`uncovered.py`, Section 2c) and decide each: a legitimate gap (no unit by the identification rule) or a missed unit. Add the missed units. Record the legitimate gaps in one line in the summary (`uncovered: ¶82.s4, ¶83.s1 — no actor`). In one reliability check, four of seven sentences empty in both runs were missed units, one of each of four kinds: a relation noun repeated in a question, a verb form without a pronoun, a negated reference, a concession in its own sentence.
- Flag budget: if more than ~25% of rows carry `uncertain`, re-read the decision rules and re-check the flagged rows once. Flag genuine toss-ups, not routine caution.

**Pass 4: summary block.** Method-specific (each method skill defines it), always ending with:
```
CHECK BY HAND: [what the researcher should verify by their own reading before building on the result; each module names its items]
DESIGN CHANGES: [none / what changed after Pass 0 and why]
OPEN QUESTIONS: [what the coding could not settle; what further material would settle it]
```

The `CHECK BY HAND` line is never left out or left empty: a run gives the overall picture of a text, and this line tells the researcher where that picture needs their own reading.

---

## 4. Output format

A **pipe-delimited table**, one row per coded unit. Universal columns first, method columns in the middle, flags last:

```
row|loc|span|<method columns>|irony|uncertain|alt|notes
```

| Column | Content |
|---|---|
| `row` | Sequential integer from 1 |
| `loc` | Location per Section 2 (`p.12`, `¶3.s2`) |
| `span` | Exact quoted text in the source language: the minimal span that carries the coded feature, not the whole sentence. Stretches longer than one sentence use the long-span form `first words … last words` (Section 2a) |
| method columns | Defined by each method module; each holds exactly one code from its closed list, or is empty when not applicable |
| `irony` | `yes` or empty (Section 5a) |
| `uncertain` | Empty, `code` (unsure which category), `inclusion` (unsure the unit qualifies), or `boundary` (unsure where the span starts or ends) |
| `alt` | Runner-up code when genuinely torn, written `column=CODE` |
| `notes` | Optional: rule applied, test results, voice, reasoning on a hard case, candidate new category |

**Escaping rules (binding):** no pipe characters inside any field (replace with `/`); straight double quotes only, used only around `span`; a double quote inside a span becomes a single quote; every field on one line.

**Language of fields:** `span` is verbatim source language. Codes are canonical English. `notes` and the summary block are in the language of the text unless the user asks otherwise.

---

## 5. Uncertainty and adjudication

Uncertainty is data. Three flag types go to three review queues:
- `code` → choose between `code` and `alt`, or reassign;
- `inclusion` → keep or delete;
- `boundary` → fix the span.

**Decision order for a human adjudicator:**
1. Lookup table or tie-break table, if they cover the case. Extend the lookup with the ruling so the case never recurs.
2. The method's decision rules and inclusion tests, re-applied.
3. If still undecidable: keep with a note. Contested cases are reportable findings, not embarrassments.

**Budget rule for corpora:** if the queue exceeds ~2,000 rows, adjudicate a stratified random sample of 500, report the change rate, and apply rulings to identical items queue-wide. Adjudicate the full queue only if the change rate exceeds 15%.

**Living lookup.** Each project keeps a lookup appendix per method: item, verdict (IN/OUT), code(s), note, version. Generalisable rulings are appended with a version note. A project lookup overrides general defaults in the method skill.

---

## 5a. Irony

Irony reverses or undercuts the surface meaning of a span. It is common in polemic and satire, and it is the least reliable layer of any coding, so it is always marked and reported separately.

*Identification.* Code a span as ironic only when at least one signal is present, and name the signal in `notes`:
- **contradiction with co-text:** praise of an actor the text attacks elsewhere ("these philanthropists", «люди, полных самоотвержения»);
- **hyperbolic praise or understatement** at odds with the facts given ("only one small inconvenience" before a catastrophe);
- **echoic mention:** the phrase repeats an opponent's wording, often in quotation marks («временные страдания»);
- **ironic markers:** "so-called", "of course" in a mocking frame, Russian «ведь», «дескать», «мол», «якобы», «изволите», ironic diminutives;
- **mock logic:** a conclusion drawn in the opponent's voice that the text then refutes («Получается, что свободная торговля очень выгодна для рабочих»).

Without a signal, do not code irony, however plausible it seems.

*Reporting.* Every summary block gives the share of rows with `irony=yes` and states whether the main findings hold when those rows are removed. A finding that depends on ironic rows is reported as such.

---

## 6. Reliability and validation — moved to `protocol/reliability.md`.

---

## 7. Combining methods

1. **One method module per table.** Each module gets its own pass and its own table, even on the same text. Mixed tables hide which category system produced which judgement.
2. **Join on location.** Cross-method analysis joins tables on `loc` (and span overlap), with code, after coding is finished.
3. **Order:** see `SKILL.md`, Section 4.
4. **Independence.** In research mode, run each module in a fresh session, so one module's codes do not prime another's. In quick mode, a single session is acceptable; say so in the summary.
5. **Overlaps are findings.** When two methods code the same span (a metaphor that also legitimises, an agentless passive that also mitigates), report the overlap. Do not resolve it by deleting one coding.

---

## 8. Modes

**Quick mode** (exploration, teaching, editorial work):
- Passes 1 and 2 can be merged, but rows still carry `loc` and `span`;
- no reliability run; the summary says "single run, unvalidated";
- coverage stays exhaustive for every counted column (Section 2c): quick mode saves passes, not rows;
- flag budget and duplicate rules still apply.

**Research mode** (anything that will be published or used as evidence):
- all passes separate; one module per fresh session;
- pilot gate (Section 6) before corpus production;
- project lookup maintained and versioned;
- summary reports the pilot figures.

The mode is chosen at intake, for each text, unattended runs included: see `SKILL.md`, Section 0.

---

## 9. Interpretation layer

The summary block is where interpretation happens, under rules:
- every claim cites rows (`rows 4, 9, 17`) or a computed count;
- report frequency in the counting unit of Section 2c, with the row count beside it;
- distinguish frequency (how often) from salience (where: title, lead, conclusion) and from distribution (who or what gets which coding);
- name the strongest alternative reading of each pattern;
- say what the method cannot see in this text (e.g., transitivity cannot see agency expressed outside the clause; a single document cannot show what is typical of a genre);
- keep the coder's political or moral assessment out of the coding columns. Critical evaluation, if the user wants it, comes after the description and is labelled as evaluation.

---

## 10. What the toolbox does not do — moved to `SKILL.md`, section "Core §10".

---

## 11. Template for a new method skill — moved to `docs/CONTRIBUTING.md` (maintainer documentation in the source tree; not part of the installed skill).
