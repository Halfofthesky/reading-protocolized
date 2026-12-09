## Module LG — Legitimation

### LG.1 Positioning
Implements van Leeuwen (2007; 2008, ch. 6): four categories of legitimation, each with subtypes. The same categories code delegitimation. An optional extension adds three categories from Reyes (2011) for political speech.

**Deviations:**
- Single vs multiple legitimation is coded by allowing several rows per span (each linked in notes), not by a separate column.
- Mythopoesis subtypes "single determination" and "overdetermination" are recorded in notes only.

### LG.2 Unit and identification
Unit: **a legitimation move:** the minimal clause that answers, explicitly or implicitly, "why should this practice be done / done this way / accepted?" (or "why not?") for a practice in the inventory. A span covers more than one sentence only for MYTHOPOESIS, where the story is the move. Coordinated predicates with the same category and voice are one row ("it will push families closer to poverty, create a two-tier system and deepen inequalities" = one INSTR_EFFECT row); different categories are separate rows. Reliability for LG is judged at sentence level (core, Section 6). Pass 1: for each practice, find every such clause that gives a reason for or against it, in every voice (rule 0.9: exhaustive, not only the main arguments). A span may contain several moves; each category used is a separate row.

**Inventory the alternatives.** When a text attacks a practice, it usually legitimates an alternative: persuasion instead of coercion ("remonstrating with him", "let them send missionaries"), reform instead of revolution. Add the alternative to the practice inventory in Pass 0 and code its legitimation too. Otherwise the coding shows only what the text is against.

### LG.3 Columns and codes
`row|loc|span|practice|direction|category|subtype|voice|deployed|irony|uncertain|alt|notes`

| Column | Codes |
|---|---|
| `practice` | practice inventory ID |
| `direction` | `LEGITIMATE` · `DELEGITIMATE` |
| `category` | `AUTHORISATION` · `MORAL_EVALUATION` · `RATIONALISATION` · `MYTHOPOESIS` · `EXTENSION` |
| `subtype` | see the table below |
| `voice` | `AUTHOR` or the actor ID of the quoted or reported source |
| `deployed` | empty · `LEGITIMATE` · `DELEGITIMATE` | Only when `voice` is not AUTHOR and the author uses the quoted move in the opposite direction, or uses a neutral source for or against the practice. `direction` records the source's own direction; `deployed` records the direction in the author's use. Example: an economist's neutral law quoted to show free trade lowers wages → direction as in the source (or LEGITIMATE if the source argues for it), deployed=DELEGITIMATE |

| Category | Subtype | Definition | Typical realisations |
|---|---|---|---|
| AUTHORISATION | `PERSONAL` | Authority of status or role | "because the president ordered it", "по поручению главы" |
| | `EXPERT` | Authority of expertise | "experts agree", "according to leading economists", credentials |
| | `ROLE_MODEL` | Example of admired figures or peers | celebrities, "leading companies already…", opinion leaders |
| | `IMPERSONAL` | Laws, rules, regulations, procedures | "in accordance with the law", "в установленном порядке", "согласно регламенту" |
| | `TRADITION` | Custom, how it has always been done | "it is our tradition", "так было всегда", "исторически сложилось" |
| | `CONFORMITY` | What everyone or most do | "everyone does it", "most countries have adopted…", "как и во всём мире" |
| MORAL_EVALUATION | `EVALUATION` | Evaluative adjectives attached to the practice that carry value (normal, natural, healthy, responsible, safe) | "a normal practice", "естественный процесс", "ответственный подход" |
| | `ABSTRACTION` | The practice named by a moralised quality distilled from it | "they go to school" → "they gain independence"; "collecting data" → "improving the experience"; "мобилизация" → "патриотический долг" |
| | `ANALOGY` | Comparison with an activity of known value | "like any responsible parent", "это как прививка" |
| RATIONALISATION | `INSTR_GOAL` | The practice serves a purpose | "in order to", "to ensure", "в целях", "для обеспечения" |
| | `INSTR_MEANS` | The practice is a means to something | "by doing X we achieve…", "путём", "посредством" |
| | `INSTR_EFFECT` | The practice has a result | "this has led to", "so that", "в результате" |
| | `THEOR_DEFINITION` | The practice defined as another, already legitimate, practice | "this is simply…", "это не что иное, как…" |
| | `THEOR_EXPLANATION` | Explanation from the nature of the actors or the world | "children need structure", "people want security" |
| | `THEOR_PREDICTION` | Prediction about the world, independent of the practice, making it appropriate | "demand will keep growing", "без этого экономика рухнет" (see rule 3) |
| MYTHOPOESIS | `MORAL_TALE` | A story in which someone doing the legitimate thing is rewarded | success stories, exemplary cases |
| | `CAUTIONARY_TALE` | A story in which someone breaking the norm suffers | warning examples |
| EXTENSION (Reyes 2011; only if the design note includes it) | `EMOTION` | Appeal to feelings (fear, pride, compassion) as the reason | "think of the families" |
| | `HYPOTHETICAL_FUTURE` | A threat or promise about the future requiring action now | "if we don't act today…" |
| | `ALTRUISM` | The practice serves others, not the speaker | "for the sake of our children", "ради народа" |

### LG.4 Decision rules
1. **Identify the practice first.** No practice, no legitimation code. Evaluation that is not a reason for or against a practice belongs in AP.
2. **Multiple categories in one span are normal.** "Studies show this measure will reduce crime" = EXPERT + INSTR_EFFECT: two rows, linked in notes (`co-occurs with row N`).
3. **INSTR_EFFECT vs THEOR_PREDICTION.** Ask what produces the outcome.
   - The practice produces it, directly or down a chain of effects → INSTR_EFFECT ("the Bill will push 150,000 disabled people into poverty"; «пошлины разорят потребителя»).
   - The absence of the practice produces it, or the world produces it regardless ("without this", "if we do not…", «без этого», «если X не…») → THEOR_PREDICTION ("if we do not, we are in a death spiral as a country"; «без пошлин наша промышленность погибнет»; "crime will keep rising").
   - An opponent's forecast of the practice's effects is INSTR_EFFECT with the opponent's `voice` (a minister's "this Bill will help people who can work to do so", quoted by a critic: voice=MINISTER, `deployed` as the critic uses it).
4. **EXPERT only when authority is the reason.** Code EXPERT when a speaker (the author or a reported speaker) offers someone's expertise or standing as a reason for or against the practice ("According to the Government's own impact assessment, the Bill will push hundreds of thousands of people into poverty" = EXPERT + INSTR_EFFECT, two rows). The content of the explanation is a second row (THEOR_EXPLANATION, INSTR_EFFECT, …). A school's or opponent's view retold in order to refute it is not EXPERT: code its content category with that school's `voice` ("Some argue for means-testing, but disability imposes costs irrespective of income" → the means-testing argument: voice=X_MEANS_TESTERS, content category; the refutation: a separate authorial row).
5. **EVALUATION vs AP coding:** the same adjective is coded in both modules if it attaches to the practice and serves as a reason. AP records the evaluation; LG records its legitimating function.
6. **ANALOGY and metaphor:** implicit analogies realised by metaphor ("a vaccination against extremism") → ANALOGY, note `metaphorical`, and cross-reference to the metaphor coding if it is run.
7. **Delegitimation** uses the same subtypes with `direction=DELEGITIMATE` ("contrary to international law" = IMPERSONAL, DELEGITIMATE).
8. **Ironic legitimation** (rule 0.7): code the move as the ironised voice makes it (`voice` = that actor, `direction` as that actor means it), with `irony=yes`. Do not add an authorial counter-row unless the text makes the counter-move explicitly.
9. **Concessions.** A concession or endorsement in its own sentence ("That much is true.", «С этим необходимо согласиться.», «С этим не поспоришь.») gets its own row: practice, direction, category and subtype of the conceded claim, `voice=AUTHOR`, note `concession → ¶N.sM`. The conceded claim keeps its own source's voice. A concession inside the sentence of the claim ("I agree that the welfare bill is too high, but…", «Само собой разумеется, что…») is one row with `voice=AUTHOR` and note `concession`. The concession row records that the author accepts the premise; whether the author then turns it against the practice is the next row's direction. A concession by a quoted or staged speaker («Вы правы, господа рабочие», said by the manufacturers) is coded the same way, with that speaker's `voice`.
10. **`deployed` and refutation elsewhere.** Fill `deployed` whenever the author turns a move in another voice against its direction, not only at the quotation: by refuting this move explicitly, or by discrediting its source explicitly, anywhere in the text (note where: `refuted at ¶31.s1`). An ironic move in another voice (rule 8) is turned against its direction by the irony itself: fill `deployed` there too. A staged or reported move that the author never answers keeps `deployed` empty.
11. **Discrediting the proponents.** An attack on the people who champion or carry out the practice («своих величайших врагов и самых бесстыдных лицемеров», "the same people who fought the Ten Hours Bill") delegitimates it through their authority: AUTHORISATION with the subtype of the authority attacked (ROLE_MODEL for advocates and opinion leaders, PERSONAL for office holders, EXPERT for experts), `direction=DELEGITIMATE`, note `discredits proponents`. It is not MORAL_EVALUATION, which evaluates the practice itself.

### LG.5 Hard cases
- **Moral evaluation is often invisible.** Words like "normal", "natural", "modern", "efficient" carry values without arguing for them. Code them when they attach to the practice; note `submerged value` when the value is not stated.
- **Impersonal authority in bureaucratic language** ("в установленном порядке", "as required") often coincides with SACT objectivation; code both.
- **Mythopoesis in news** usually appears as exemplary cases ("Dilnoza, a mother of three, now earns…"). Code MORAL_TALE only when the story serves as a reason for the practice, not as illustration of a fact.
- **Martyrdom and atrocity narratives** delegitimate a practice by showing its victims suffering, not by showing norm-breakers punished. Van Leeuwen's cautionary tale does not fit them: there, the protagonist who breaks the norm suffers. Code them `MYTHOPOESIS:CAUTIONARY_TALE` with a note `victim narrative`: the practice's agents are the norm-breakers, its victims the ones who suffer. Report victim narratives separately in the summary.

### LG.6 Worked examples

| Span | Coding | Why not the neighbour |
|---|---|---|
| "Сбор хлопка проводится в соответствии с законодательством" (PR2) | AUTHORISATION:IMPERSONAL, LEGITIMATE | Not EXPERT: no person or expertise invoked |
| "to protect the integrity of the harvest" (PR2) | RATIONALISATION:INSTR_GOAL | Not EVALUATION: purpose structure |
| "a time-honoured tradition of collective work" (PR2) | AUTHORISATION:TRADITION + MORAL_EVALUATION:ABSTRACTION (two rows) | "Collective work" renames forced mobilisation by a moralised quality |
| "practices that violate ILO conventions" (PR2) | AUTHORISATION:IMPERSONAL, DELEGITIMATE | Conventions are rules |
| "Without this, the economy will collapse" | RATIONALISATION:THEOR_PREDICTION | Collapse is presented as a world tendency, not an effect of the practice |
| "if we do not, we are in a death spiral as a country" (Hansard, HC, 1 July 2025; welfare reform) | RATIONALISATION:THEOR_PREDICTION, LEGITIMATE | Outcome of the absence of the practice (rule 3) |
| "the Bill will push 150,000 disabled people into poverty" (Hansard) | RATIONALISATION:INSTR_EFFECT, DELEGITIMATE | Outcome produced by the practice |
| "According to the Government's own impact assessment, the Bill will push…" (Hansard) | AUTHORISATION:EXPERT + RATIONALISATION:INSTR_EFFECT, DELEGITIMATE (two rows) | Authority offered as the reason (rule 4) |
| "Some argue for means-testing, but disability imposes costs irrespective of income." (Hansard) | content row, voice=X_MEANS_TESTERS; authorial counter-row; no EXPERT | View retold to refute (rule 4) |
| «Расходы на пособия выросли. С этим не поспоришь.» (constructed) | second sentence: own row, voice=AUTHOR, note `concession → s1` | Concession in its own sentence (rule 9) |

### LG.7 Summary block
```
LEGITIMATION PROFILE: [sentences by category and subtype per practice and direction, rows beside, computed (rule 0.9)]
WHO LEGITIMATES: [author vs quoted sources; which voices carry which strategies]
DOMINANT STRATEGY: [top two subtypes by sentence count; what kind of authority the text relies on]
CONTEST: [where legitimation and delegitimation of the same practice meet; cite rows]
CHECK BY HAND: [practices whose legitimation and delegitimation counts are close: the rows of both directions; the rows with `deployed`: is the argument turned against its holder?]
DESIGN CHANGES: …
OPEN QUESTIONS: …
```

---
