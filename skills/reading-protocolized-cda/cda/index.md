# Textual-analysis toolbox — CDA family

Six coding modules for critical discourse analysis, each run as its own pass with its own table under the shared protocol in `protocol/core.md` (load it first: input preparation, pass structure, output format, uncertainty flags, adjudication, reliability). If the method is not yet chosen, `SKILL.md` writes the design note first.

| Module | Code | Answers | Source |
|---|---|---|---|
| Social actor representation | SA | who is included, excluded, named, categorised, impersonalised | van Leeuwen 1996, 2008 ch. 2 |
| Social action representation | SACT | how actions are shown: as actions, events, natural processes, qualities | van Leeuwen 2008 ch. 4 |
| Transitivity | TR | who does what to whom in the clause grammar; voice and agency | Halliday & Matthiessen 2014 |
| Appraisal | AP | evaluation (Attitude), dialogic positioning (Engagement), scaling (Graduation) | Martin & White 2005 |
| Legitimation | LG | how practices are justified or attacked | van Leeuwen 2007, 2008 ch. 6 |
| Discourse-historical strategies | DHA | in-group/out-group construction, topoi, perspective, intensification and mitigation | Reisigl & Wodak 2001, 2016 |

Instructions are in English. Write notes and summaries in the language of the analysed text unless the user asks otherwise. Codes are always in canonical English.

---

## 0. Family-level rules

**0.1 What this skill covers.** In Fairclough's three-dimensional model (text, discursive practice, social practice), the modules code the **text** dimension and the text-visible part of discursive practice (voices, quotation, intertextual signals). Explanation at the level of social practice is interpretation: it goes into the summary block, cites rows and any context documents the user supplied, and is labelled as interpretation.

**0.2 Inventories, fixed in Pass 0.** Several modules refer to the same entities. The shared-inventory rule (one inventory across families, no renaming, `X_` for added IDs, the overlap test) is in core §3, Pass 0. In the design note, list:
- **Actor inventory:** the social actors relevant to the question, each with a short ID (`POLICE`, `WORKERS`, `MINISTRY`, `AUTHOR`, `READER`).
- **Practice inventory** (for LG and SACT): the social practices in scope (`PR1 detention of protesters`, `PR2 forced cotton harvest`). For SACT, an effect of a practice is coded only if it is listed here as a practice of its own (SACT.2).

**0.3 Module order.** TR and SA first (descriptive, grammatical), then AP (Engagement before Attitude), then SACT, LG, DHA.

**0.4 Quoted voices.** Default: code quoted material, and record the voice in a column (`source` in AP, `voice` in LG) or in notes. The study of how a text handles other voices is part of CDA, so do not exclude quotations unless the design note says so. When two inventory actors speak together (a joint «мы»), the design note may give them a group ID that lists its members; otherwise `voice` takes the first-named actor's ID, with `joint voice: X+Y` in notes.

**0.5 Economy rule for overlapping modules.** DHA nomination overlaps SA, DHA predication overlaps AP-Attitude, and DHA argumentation overlaps LG. If SA, AP or LG are run on the same text, the DHA module codes only what they do not: topoi, perspectivisation, intensification/mitigation, and in-group/out-group presentation. Nomination and predication are then taken from the SA and AP tables by joining on `loc`.

**0.6 Tables and flags.** Table frame and universal columns: core §4. An empty cell means "not applicable" and is a legitimate value; never fill a cell to avoid emptiness.

**0.7 Irony.** Definition, identification and reporting: core §5a (`protocol/core.md`).

*Coding.* `irony=yes`. Then:
- **AP-ATT:** `polarity` is the *intended* evaluation, from co-text; give the surface polarity in notes (`surface POS`). Code the evaluation's `source` as the author, unless the irony voices another speaker's view (then that speaker, with `irony=yes`).
- **AP-ENG:** ironic distancing with an explicit marker is DISTANCE. Ironic distancing without any marker is DISTANCE with `uncertain=code` and `alt=eng=MONOGLOSS`.
- **SA:** `appraise` follows the intended evaluation ("the philanthropists" said of exploiters → NEG).
- **LG:** code the legitimation the ironised voice makes (`voice` = that actor, `direction` as that actor means it), with `irony=yes`. The author's counter-move is coded only where the text makes it explicitly.

**0.8 Non-personal agents and reified persons.** Two cases that van Leeuwen's network does not cover cleanly, both frequent in political and economic texts:
- **Structural agents:** non-human entities to which the text gives agency in their own right: "capital", "the market", "progress", "history", "competition", "the economy", "the algorithm" (when no operator is implied). They get their own inventory IDs and `person=STRUCTURAL` (SA.3, SA.4).
- **Reified persons:** human actors represented *as* things: machines, material, resources, commodities, means of production ("human resources", «машина, которая именуется рабочим», «материал для эксплуатации»). They get `person=REIFIED` (SA.3, SA.4).

Both are often voiced by someone other than the author, so SA records `voice` for every row.

**0.9 Coverage and counting (core, Section 2c).** Every module is coded exhaustively within the scope of the design note: every unit that meets the module's identification rule gets a row, in every voice, not only the striking cases. Quick mode does not change this; it may narrow the scope (INSCRIBED only in AP-ATT, inventory-actor clauses only in TR), and the narrowing is stated in the design note. Comparisons between parts of a text, between texts and between runs use unit counts, not row counts.

**Design-note lines for this family** (each is required by the rule cited, which stays where it is):
- actor and practice inventories (0.2);
- in-group, internal out-groups and out-groups, when DHA is run (DHA.4 rule 1);
- whether LG's `EXTENSION` category is used (LG.3).

---

## Cross-module synthesis

Only after the module tables are complete, and computed with code by joining on `loc`:
- **Agency × evaluation:** are the actors who are ACTIVATED (SA) also the targets of negative JUDGEMENT (AP)? Are excluded actors ever evaluated?
- **Agency × legitimation:** are de-agentialised actions (SACT, TR MIDDLE) the ones that receive IMPERSONAL authority or THEOR_PREDICTION (LG)?
- **Voices × stance:** which sources are ENDORSED and which DISTANCED (AP-ENG), and which legitimation strategies come from which voices (LG `voice`)?

Report overlaps as findings (core, Section 7). State what remains interpretive.

---

## References — moved to `cda/bibliography.md`.
