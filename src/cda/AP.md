## Module AP — Appraisal

### AP.1 Positioning
Implements Martin & White (2005) in two tables: **AP-ATT** (Attitude, with Graduation attached as a column) and **AP-ENG** (Engagement). Graduation of non-attitudinal items (quantification such as "thousands") is not coded unless the design note asks for a separate table. The stepwise procedure (identify the span, then the system, then the category) follows Fuoli (2018).

**Deviations:**
- Invoked attitude is coded only in research mode, and reported separately (realisation codes PROVOKED, FLAGGED, AFFORDED). In quick mode, code INSCRIBED only, and say so in the summary. This narrows the scope, not the coverage: every inscribed evaluation in scope is coded (rule 0.9).
- Monogloss is not subdivided into "taken for granted" and "at issue"; note the difference when it matters.
- Concur is not split into affirm and concede (note it).
- Irony is coded in its own column, by rule 0.7, and reported separately.
- Deontic modality (obligation) is not coded in Engagement (rule 14). Martin & White (2005, ch. 3) place it under ENTERTAIN; it is left out here to keep the expanding share for epistemic markers.
- Negation (rule 10): every negated predicate is DENY by default, with a closed list of exceptions, so that runs agree on which negations get a row; the definition in the table stays, but the default does not test it case by case.

### AP-ATT: Attitude

**Unit and identification.** Unit: **a span that evaluates something,** at word or phrase level, together with its target. Pass 1 lists evaluative spans; Pass 2 assigns type. One span with two targets → two rows.

**Columns:**
`row|loc|span|type|subtype|polarity|realisation|target|source|grad|irony|uncertain|alt|notes`

| Column | Codes |
|---|---|
| `type` | `AFFECT` · `JUDGEMENT` · `APPRECIATION` |
| `subtype` | AFFECT: `HAPPINESS` · `SECURITY` · `SATISFACTION` · `INCLINATION`. JUDGEMENT: `NORMALITY` · `CAPACITY` · `TENACITY` · `VERACITY` · `PROPRIETY`. APPRECIATION: `REACTION` · `COMPOSITION` · `VALUATION` |
| `polarity` | `POS` · `NEG` |
| `realisation` | `INSCRIBED` · `PROVOKED` · `FLAGGED` · `AFFORDED` |
| `target` | actor or practice ID, or short label of the thing evaluated |
| `source` | who evaluates (the appraiser, or the emoter for AFFECT): `AUTHOR` or an actor ID for quoted or reported evaluations |
| `grad` | empty · `FORCE_UP` · `FORCE_DOWN` · `FOCUS_SHARPEN` · `FOCUS_SOFTEN` |

**Category definitions (with typical realisations):**
- **AFFECT:** an emotion felt by a conscious emoter. HAPPINESS: sad, cheerful, grief. SECURITY: anxious, afraid, confident, trust. SATISFACTION: angry, bored, pleased, fed up. INCLINATION: desire or fear towards something not yet real (want, long for, dread).
- **JUDGEMENT:** human behaviour assessed against norms.
  - Social esteem: NORMALITY (how special or usual: lucky, odd, celebrated, obscure); CAPACITY (how able: skilled, clever, incompetent, naive); TENACITY (how dependable or resolute: brave, cowardly, reliable, stubborn, loyal).
  - Social sanction: VERACITY (how honest: truthful, deceptive, manipulative); PROPRIETY (how ethical: fair, corrupt, cruel, lawful).
- **APPRECIATION:** things, texts, processes, states of affairs. REACTION (impact: striking, boring; quality: lovely, ugly); COMPOSITION (balance: coherent, contradictory; complexity: simple, convoluted); VALUATION (worth: significant, harmful, useless, valuable).

**Realisation:**
- INSCRIBED: the evaluative meaning is in the wording itself ("corrupt officials").
- PROVOKED: lexical metaphor or evaluatively loaded imagery carries it ("the ministry *bulldozed* the objections").
- FLAGGED: graduation or counter-expectation signals it without stating it ("*even* the deputy minister admitted").
- AFFORDED: plain facts that invite evaluation in the reader's culture ("pickers were paid 2 dollars for a 12-hour day").

**Graduation (`grad`):**
- FORCE_UP / FORCE_DOWN: intensity or amount, as a separate word ("very", "крайне", "slightly") or built into the word ("catastrophic" vs "bad"; note `infused`). Repetition and lists also count; note them.
- FOCUS_SHARPEN / FOCUS_SOFTEN: prototypicality ("a *real* crisis", "*genuine* reform"; "*kind of* reform", "*so-called* reform", "*своего рода*").

**Decision rules (Attitude):**
1. **AFFECT needs an emoter.** A quality ascribed to a thing is APPRECIATION:REACTION, even when it names an emotion ("a sad story", "тревожные новости"). "People are worried about the law" is AFFECT with source = PEOPLE.
2. **JUDGEMENT vs APPRECIATION:** if human behaviour is evaluated, including institutional behaviour and behaviour named by a noun ("the ministry's negligence"), JUDGEMENT. If an object, product or state of affairs is evaluated as such, APPRECIATION. "A poorly drafted law" is APPRECIATION:COMPOSITION (inscribed); in research mode, add a second row for the drafters: JUDGEMENT:CAPACITY, `realisation=AFFORDED`, note `dual coding`.
3. **Polarity is the evaluator's.** Code polarity from the stance signalled in the co-text. For irony with a signal, code the intended polarity, `irony=yes`, surface polarity in notes (rule 0.7). If the co-text does not fix it, `uncertain=code` and note the two readings.
4. **Source tracking.** Evaluations inside quotations or reported speech have the quoted actor as `source`. Whether the author aligns with them is an Engagement question (AP-ENG), not an Attitude code.
5. **Do not code** evaluative lexis that is terminological in the field ("negative feedback", "positive control", "hostile takeover") unless the co-text revives the evaluation.

**Tie-breaks (Attitude):**

| Item | Default |
|---|---|
| "important / significant / важный" | APPRECIATION:VALUATION |
| "successful / effective" said of a person | JUDGEMENT:CAPACITY; said of a policy or thing: APPRECIATION:VALUATION |
| "illegal / незаконный" | JUDGEMENT:PROPRIETY when it describes behaviour; APPRECIATION:VALUATION when it classifies an object ("an illegal shipment"), with a note |
| "controversial / спорный" | APPRECIATION:VALUATION, NEG, note `attributes disagreement to others` |
| "victim / жертва" | not Attitude by itself (a categorisation, see SA); AFFORDED JUDGEMENT of the perpetrator in research mode |

### AP-ENG: Engagement

**Unit and identification.** Unit: **a proposition** (a finite main clause making a claim, with any clauses it projects). Pass 1 segments the text into propositions within scope. Pass 2 codes every Engagement marker in the proposition as a separate row: every marker type listed in the table below, wherever it occurs in scope (rule 0.9). A proposition with no marker gets one row coded MONOGLOSS.

**Candidates.** Make the list only once the voice map is final; if the voice map changes later, make it again under a new file name and carry the dispositions over by hand. Pass 1 starts from a list made by script: `python3 scripts/eng_candidates.py list INDEX CANDIDATES [--voice-map VOICE_MAP.json] [--units-file SCOPE_UNITS.json]` writes one row for every marker of the table below (from `schemas/markers-ru.json` or `schemas/markers-en.json`), every question mark and every pair of quotation marks in the authorial sentences in scope, with the marker found in `marker`, a few words of co-text as `span`, and the table's code in `cand`. Dispose of every candidate in `eng`: a code, or `NOT_MARKER` with its reason in notes: the number of the rule that excludes it (`rule 13`), or `unit` when the word is simply not an Engagement marker here (a modal of ability, a noun of the same stem). Add, as rows with `marker` `manual`, what no script finds: attribution frames (rule 15) and DISTANCE without a lexical marker (rule 17). Check the file with `python3 scripts/validate.py CANDIDATES --schema AP-ENG`; then `python3 scripts/eng_candidates.py apply INDEX CANDIDATES MARKERS_TABLE` writes the marker table in text order for `monogloss.py` (rule 9) and keeps the `NOT_MARKER` rows in a side file next to it. `MONOGLOSS` rows are never written by hand: they come from `monogloss.py`. A row with the author as `source` in a sentence that the voice map gives to another voice is an error to correct, not a warning to pass: `monogloss.py` stops on it and writes no table.

**Columns:**
`row|loc|span|eng|source|irony|uncertain|alt|notes`

| Code | Group | Definition | English markers | Russian markers |
|---|---|---|---|---|
| `MONOGLOSS` | — | Bare assertion; no other voice acknowledged | (absence of markers) | (absence of markers) |
| `DENY` | contract: disclaim | Negation that invokes and rejects a positive alternative | not (also n't, cannot), never, no, nothing, neither, nor, none, nobody, nowhere, fail to | не, нет, никогда, отнюдь не, вовсе не |
| `COUNTER` | contract: disclaim | Replaces an expected proposition | but, however, yet, although, even, surprisingly, only, actually (counter-expectation) | но, однако, тем не менее, хотя, даже, лишь, только, всего лишь, исключительно, всё же, на самом деле (counter) |
| `CONCUR` | contract: proclaim | Presents the claim as shared or expected | of course, naturally, obviously, admittedly, not surprisingly, leading questions | конечно, разумеется, естественно, безусловно, действительно (affirming), наводящие вопросы (ответ подан как очевидный) |
| `PRONOUNCE` | contract: proclaim | Authorial emphasis or explicit intervention | I contend, the fact is, indeed, it is absolutely clear, we must recognise | следует подчеркнуть, факт остаётся фактом, совершенно ясно, нельзя не признать |
| `ENDORSE` | contract: proclaim | An external source construed as correct | X shows, demonstrates, proves, finds; as X has shown | X показал, доказал, подтверждает, как установило X |
| `ENTERTAIN` | expand | The claim is one possibility among others | may, might, perhaps, probably, it seems, apparently, I think, I suspect, expository questions | может, возможно, вероятно, видимо, по-видимому, наверное, кажется, похоже, вряд ли, очевидно (parenthetical, see rule 4), экспозиционные вопросы (автор на них отвечает) |
| `ACKNOWLEDGE` | expand: attribute | An external source without the author's stance | X said, believes, reports, argues; according to X | X сказал, сообщил, заявил, считает, по словам X, по данным X, как сообщает X |
| `DISTANCE` | expand: attribute | An external source the author explicitly distances from | X claims (in English news), it is rumoured, scare quotes, so-called | якобы, мол, дескать, будто (бы), так называемый, кавычки дистанцирования |

**Decision rules (Engagement):**
1. **One row per marker;** a proposition can carry several ("However, this *may* not…" = COUNTER + ENTERTAIN + DENY).
2. **Reporting verbs:** DISTANCE only when the verb or marker signals the author's dissociation. In English news, "claim" defaults to DISTANCE; "say", "argue", "state" to ACKNOWLEDGE. In Russian news, "заявил", "утверждает", "сообщил" default to ACKNOWLEDGE; "якобы", "мол", "дескать", "будто бы" mark DISTANCE.
3. **ENDORSE vs ACKNOWLEDGE** depends on the verb's factivity: "showed / proved / revealed" present the content as true (ENDORSE); "suggested / reported / said" do not.
4. **Russian false friend: "очевидно".** As a parenthetical word ("Он, очевидно, уехал") it usually means "apparently" → ENTERTAIN. As a predicate ("Очевидно, что…", "это очевидно") it presents the claim as self-evident → CONCUR or PRONOUNCE. Decide by syntax.
5. **"Actually / на самом деле":** COUNTER when it corrects an expectation; PRONOUNCE when it only emphasises.
6. **Negation** in fixed expressions or negative-polarity idioms ("no doubt", "не секрет, что") is not DENY: "no doubt" → CONCUR; "не секрет, что" → CONCUR; «нет ничего удивительного в том, что» → CONCUR.
7. **Scare quotes** are DISTANCE only when the author uses them to dissociate; quotation marks around titles or direct quotation are not Engagement.
8. **Irony** (rule 0.7): ironic distancing marked by an ironic particle («ведь», «дескать», «мол» in a mocking frame) or by a DISTANCE marker of the table is DISTANCE, `irony=yes`; without any marker, DISTANCE with `irony=yes`, `uncertain=code`, `alt=eng=MONOGLOSS`.

   **Irony and a lexical marker.** When an ironic stretch contains another lexical marker of the table, the row keeps the code of that marker, with `irony=yes` and `alt=eng=DISTANCE`; no DISTANCE row is added («для вкладчиков крах банка обернулся всего лишь лёгким испугом», said of people who lost their savings: COUNTER). DISTANCE is given only when the irony is signalled by one of the particles above or by no marker at all. A question in a mocking frame: rule 12.
9. **Unit in long speeches and essays.** When proposition segmentation is impractical, use the sentence as the unit and generate one MONOGLOSS row per unmarked authorial sentence by script, from a sentence-level voice map. Report shares per sentence (marked / unmarked), not per row, because marker rows and sentence rows are different units.
10. **Negation.** Every negated predicate is DENY, one row per predicate, not per negative word («не продал ни одного билета» = one row), unless it falls under one of the exceptions below. A negative imperative with a verb of thinking or concluding («не подумайте, что…», «не верьте, будто…») is DENY: it rejects the proposition in its complement; rule 14 does not apply to it. A negation inside the complement of such an imperative is a predicate of its own and follows this rule. Any other negative imperative tells the addressee what not to do and is not coded (rule 14). The list of exceptions is closed: do not extend it by analogy.

    Not a marker (`NOT_MARKER`, reason `rule 10`):
    1. negation in a restrictive relative clause, one that only picks out who or what is meant («для тех жильцов, которые не платят вовремя»; often after «такой», «тот»). A relative clause that adds a claim of its own and could stand as a separate sentence stays DENY;
    2. negation inside a supposition or a condition («представим, что моста нет», «если дождя не будет»);
    3. a negated verb that is a set way of saying the positive («не отрицает» = admits, «не замедлил явиться») and the fixed expressions of rule 6;
    4. formulas that organise the text («но это ещё не всё», «не будем забегать вперёд»).

    COUNTER, one row: «не более», «не что иное, как», «не только… но и», and a negated comparative that asserts equality or excess («ничуть не хуже, чем», «не меньше, чем») (English: "no more than", "nothing but", "not only… but also", "no less than").
11. **Restrictive and scalar particles.** «только», «лишь», «всего лишь», «исключительно», «даже», «уже только» are COUNTER. Temporal «только что» is not a marker.
12. **Questions.** Every question in authorial text gets a row. A question the speaker goes on to answer is ENTERTAIN, note `expository`. A question whose answer is presented as obvious is CONCUR, note `leading`. A question in a mocking frame follows rule 8 (DISTANCE, `irony=yes`, `alt`).
13. **Conditionals.** «если», «если бы» are not Engagement markers by themselves. A marker inside a conditional clause is coded as usual.
14. **Obligation.** «нужно», «должен», «следует», «нельзя», «нет необходимости», «не нужно» (English: "must", "should", "ought to", "need not", "it is not necessary"), and negative imperatives other than those of rule 10 («не опаздывайте») are not coded (a deviation from Martin & White: AP.1).
15. **Attribution frame.** An authorial sentence that introduces or reports another voice (a verb of saying, a speech noun with its source, the announcement of a quotation) gets one row: ACKNOWLEDGE, DISTANCE or ENDORSE by rules 2 and 3. The span is the frame, not the reported content. A sentence given wholly to another voice in the voice map gets no attribution row.
16. **PRONOUNCE** needs the author's explicit insistence on the truth of the proposition («мы показали, что», «поистине», «остаётся одно из двух»). References that only organise the text («как уже сказано», «как мы увидим ниже») are not markers.
17. **DISTANCE with no lexical marker** (refines rule 8). Code it only when the notes name the signal: quotation marks or italics; a word that devalues the other's speech («словеса», «мнимый», «возомнивших»); an evaluative mismatch («великодушно разрешает»); an echo of the opponent's wording, with its location. No nameable signal, no row.

### AP worked examples

| Span | Table | Coding | Why not the neighbour |
|---|---|---|---|
| "corrupt officials" | ATT | JUDGEMENT:PROPRIETY, NEG, INSCRIBED, target=OFFICIALS | Not VERACITY: corruption is about ethics, not truthfulness |
| "a chaotic and contradictory law" | ATT | APPRECIATION:COMPOSITION, NEG, INSCRIBED, grad=FORCE_UP (note: two coordinated evaluations) | Not JUDGEMENT: the law as object |
| "Родители боятся жаловаться" | ATT | AFFECT:SECURITY, NEG, source=PARENTS | AFFECT has an emoter, the parents |
| "якобы добровольный сбор хлопка" | ENG | DISTANCE | Not ACKNOWLEDGE: "якобы" dissociates the author |
| "The ILO report shows that forced labour declined" | ENG | ENDORSE | Not ACKNOWLEDGE: "shows" is factive |
| "Он, очевидно, не знал о проверке" | ENG | ENTERTAIN + DENY | "очевидно" is parenthetical, so "apparently" |
| «во внезапно пробудившееся человеколюбие фабрикантов» | ATT | JUDGEMENT:PROPRIETY, NEG, irony=yes, note `surface POS; "внезапно пробудившееся" signals` | Intended polarity coded |
| «Получается, что свободная торговля очень выгодна для рабочих» | ENG | DISTANCE, irony=yes, uncertain=code, alt=eng=MONOGLOSS | Mock logic, no explicit marker |

### AP summary block
```
EVALUATIVE PROFILE: [sentences by type/subtype/polarity per target, rows beside, computed (rule 0.9); inscribed vs invoked separately]
WHO EVALUATES: [AUTHOR vs attributed sources; whose evaluations are reported and whose are voiced by the author]
DIALOGIC STANCE: [share of sentences (or propositions) that are MONOGLOSS vs carry contracting vs expanding markers, per section, computed; where the text closes debate and where it opens it]
VOICE OF THE TEXT: [does the author use inscribed judgement (commentator voice) or only attributed/invoked (reporter voice)?]
IRONY: [share of rows with irony=yes in each table; which findings depend on them]
CHECK BY HAND: [Engagement: attribution frames and DISTANCE without a lexical marker (rules 15 and 17), which no script lists; a negation in a relative clause: restrictive (not a marker) or a claim of its own (DENY) (rule 10, exception 1); Attitude: invoked attitude (`realisation`), `target` and `grad`. Tested with v.3.6.1 (one run each of two models, on one text): in Engagement the leading marker was the same and the codes of the markers both runs found agreed (κ 0.96), but the runs differed on which markers get a row (row Jaccard 0.58): above all which negations are DENY (23 DENY rows against 11), which sentences are bare (MONOGLOSS 38 and 54 of 105) and how many rows are added by hand (33 and 18); in Attitude rows found by both 0.51, `polarity` agreed well (κ 0.86), `realisation`, `grad` and `target` least (κ 0.41–0.63). Tested with v.3.6.2 on a stretch of that text: negation candidates disposed alike in 20 of 22; rows added by hand 25 against 13. Name the rows behind each leading value so that the researcher can read them before building on the result]
DESIGN CHANGES: …
OPEN QUESTIONS: …
```

### AP known reliability
Inscribed Attitude and Engagement markers code fairly reliably. Invoked attitude and the JUDGEMENT/APPRECIATION boundary are where coders disagree most; this is documented in the Appraisal annotation literature (Fuoli & Hommerberg 2015; Fuoli 2018). Report the `realisation` and `type` columns separately in the reliability check.

---
