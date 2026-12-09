## Module SACT — Social action representation

### SACT.1 Positioning
Implements van Leeuwen's social action network (2008, ch. 4) in reduced form: action type, agency, activation and abstraction. Not coded: transactive/non-transactive, instrumental/interactive and behaviouralisation subdistinctions (note them if relevant).

### SACT.2 Unit and identification
Unit: **each representation of an action belonging to a practice in the inventory**, whether realised as a verb, a nominalisation, a participle, an adjective or an existential clause.

Speech about a practice (arguments, answers, consolations, sophisms) is not a unit of SACT unless the practice inventory names it; it is covered by DHA.

**Inventory test for effects.** A row exists only if the head predicate of its span (SACT.4 rule 6) names an action of a practice in the inventory. What a practice brings about — for its participants («дети остались без уроков») or for anything else («село опустело», «река обмелела») — gets a row only when the inventory names it as a practice of its own. If the only link to the inventory is that a practice caused it, there is no row and no `uncertain=inclusion`: the effect is covered by TR.

A cause named inside such an effect keeps its row: in «село опустело после закрытия школы», with school closures in the inventory, «закрытия школы» is coded and «опустело» is not.

If effects matter for the research question, add them to the practice inventory in the design note; do not code them ad hoc.

### SACT.3 Columns and codes
`row|loc|span|practice|type|agency|activation|abstraction|irony|uncertain|alt|notes`

| Column | Codes | Definition |
|---|---|---|
| `practice` | practice inventory ID | |
| `type` | `MATERIAL` · `SEMIOTIC` · `REACTION` | MATERIAL: doing to the world. SEMIOTIC: meaning-making (saying, writing, signalling). REACTION: cognitive, perceptive or affective response ("they feared", "they noticed") |
| `agency` | `AGENTIALISED` · `EVENTUATED` · `EXISTENTIALISED` · `NATURALISED` | AGENTIALISED: brought about by a (possibly excluded) human agent ("police dispersed the rally"; also "the rally was dispersed"). EVENTUATED: shown as an event without human agency ("clashes broke out", "the meeting took place"). EXISTENTIALISED: shown as simply existing ("there was violence", "были задержания"). NATURALISED: shown as a natural process ("tensions rose", "prices grew", "the conflict evolved") |
| `activation` | `ACTIVATED` · `OBJECTIVATED` · `DESCRIPTIVISED` | ACTIVATED: realised dynamically, as a verb. OBJECTIVATED: realised as a thing, by nominalisation or process noun ("the crackdown", "зачистка"). DESCRIPTIVISED: realised as a stable quality of an actor ("unemployed", "displaced persons", "репрессированные") |
| `abstraction` | `SPECIFIC` · `GENERALISED` · `ABSTRACTED` | GENERALISED: a series of specific actions named by a higher-level term ("they cooked, cleaned" → "domestic duties"; "security measures"). ABSTRACTED: a quality distilled from the action and used to name it ("playing" → "learning"; "detentions" → "restoring order") |

### SACT.4 Decision rules
1. Passive with excluded agent is still AGENTIALISED. Agency asks whether the text construes a human doer at all; exclusion of a specific actor is SA's business.
2. EVENTUATED vs NATURALISED: eventuated actions happen at a point ("broke out", "took place", "occurred"); naturalised ones unfold as processes of change ("grew", "escalated", "deepened").
3. A nominalisation is OBJECTIVATED regardless of `agency`; code `agency` from co-text ("the crackdown by police" = AGENTIALISED; "the crackdown came" = EVENTUATED).
4. ABSTRACTED needs a recoverable specific action in the co-text or common knowledge; otherwise code GENERALISED.
5. **Actions with a STRUCTURAL agent** (SA rule 8: "capital concentrates", "the market rewards"). Code `agency=NATURALISED` when the text presents the action as a process of the entity with no human doer recoverable. Code `agency=AGENTIALISED` with a note `via structural agent` when a human doer is recoverable from co-text.
6. **Centre of the unit.** A row codes one action: the head predicate of its span (the finite verb, the participle, or the head noun of a nominalisation). If a span holds a cause and its effect and both are actions of practices in the inventory («рост цен на топливо вызывает забастовки»), make two rows; the causing link itself («вызывает», «приводит к») is coded with the row of the cause. Code `agency` for the head predicate only; an action named inside it (a nominalisation in its subject or object) gets its own row if it belongs to a practice, otherwise it is co-text.
7. **Human doer of this action** (refines rules 1 and 5). `AGENTIALISED` needs a human doer of the coded action itself: named in the clause; or recoverable by ellipsis, a pronoun, a personal verb form or an imperative; or implied by a passive (also a passive in -ся) of a verb that requires a human doer; or named in the same sentence or the one before it and linked to this action by the text. A human who only speaks about the action, hears of it, suffers it or benefits from it is not its doer. A doer named further away counts only if a pronoun or ellipsis in this sentence points to it. Otherwise code by rules 2 and 5.
8. **Priorities between competing readings.** Apply in this order; the first that fits decides.
   1. **-ся forms.** A lexically eventive verb («происходит», «случается», «наступает», «разражается») → `EVENTUATED`; «имеет место» → `EXISTENTIALISED`. A -ся form of a transitive verb whose subject is a human action («заключается договор», «производится», «осуществляется») is a passive → `AGENTIALISED` (rule 1).
   2. **Event or process in one predicate.** Perfective or point meaning («проиграть выборы», «рухнул») → `EVENTUATED`; imperfective verb of change («слабел», «растёт», «вымирающим») → `NATURALISED`. A nominalisation takes the aspect of the verb it derives from («рост» ← «расти» → `NATURALISED`); with no such verb («кризис») rule 2 decides. For other languages the test is the verb's own meaning, punctual or durative; this wording is untested.
   3. **Cause and effect:** rule 6 (two rows).
   4. **Anything else these rules leave open** — above all whether co-text is enough to recover a human doer (rule 7) — the run codes its reading and must fill `alt` with the other code (`agency=CODE`) and give the condition for choosing it in notes.

   Agreement between runs is reported on the primary codes. A second figure counts a pair as agreeing when one run's primary code equals the other's primary or `alt`; it is reported beside the first, with the share of rows that carry `alt`, and never alone (`protocol/reliability.md`).

### SACT.5 Language notes (Russian)
- Existentialisation via "были/имели место задержания", "произошли столкновения" (EVENTUATED or EXISTENTIALISED; "имели место" → EXISTENTIALISED).
- Nominal style in official Russian ("проведение мероприятий", "осуществление контроля") → OBJECTIVATED, usually GENERALISED.
- Euphemistic abstraction is a standing feature of official discourse ("фильтрационные мероприятия", "наведение конституционного порядка"): ABSTRACTED, with the specific action in notes if recoverable.

### SACT.6 Summary block
```
AGENCY: [per practice, sentences with a human doer (AGENTIALISED) against sentences without one (EVENTUATED, EXISTENTIALISED and NATURALISED together), rows beside, computed (rule 0.9)]
AGENCY WITHOUT A HUMAN DOER: [those sentences split into EVENTUATED, EXISTENTIALISED and NATURALISED, per practice, computed; this split agrees less between runs than the line above]
ACTION PROFILE: [sentences by activation per practice, rows beside, computed (rule 0.9)]
DE-AGENTIALISATION: [the share of sentences without a human doer in the text as a whole, and the practice most often presented without one, on the two-way count of AGENCY; cite its rows. The shares and the order of the other practices differ between runs: they are in AGENCY, do not build on them]
ABSTRACTION CHAINS: [specific actions renamed as generalised or abstracted labels; cite rows]
CHECK BY HAND: [which effects of a practice get a row (SACT.2); nominalisations and passives without a named doer: whether they get a row and whether a human doer is restored (rules 7 and 8.4); the split of rows without a human doer into EVENTUATED, EXISTENTIALISED and NATURALISED (rules 2 and 8); `abstraction`; every row that carries `alt` (rule 8). Tested with v.3.6.1 (one run each of two models, on one text): rows found by both 0.68 (row Jaccard); `agency` with its four codes agreed fairly (κ 0.56), as a human doer against none well (κ 0.77, 88.6% of 167 matched rows); most of the remaining disagreement lay inside "no human doer"; `abstraction` agreed least (κ 0.36); the share of rows without a human doer was close for the whole text (59% and 55%) and the leading practice the same; the shares of the other practices were up to 28 points apart. Tested with v.3.6.2 on 30 hard sentences of that text: rows found by both 0.52 (row Jaccard); a human doer against none κ 0.37, one run restoring an implied doer where the other saw none. Name the rows behind each leading value so that the researcher can read them before building on the result]
DESIGN CHANGES: …
OPEN QUESTIONS: …
```

---
