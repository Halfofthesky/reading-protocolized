## Module DHA — Discourse-historical strategies

### DHA.1 Positioning
Implements the five discursive strategies of the discourse-historical approach (Reisigl & Wodak 2001; 2016) at text level, with the topos list from Reisigl & Wodak (2001). The historical and socio-political context layers of DHA are not coded: they enter the summary only through context documents the user supplies, cited as such.

Apply the economy rule (0.5): if SA, AP or LG are run on the same text, skip NOMINATION and PREDICATION here and join with those tables.

### DHA.2 Unit and identification
Unit: **a span realising one strategy** with respect to a referent (a person, group, object, event or process). Pass 1: list references to the in-group and the out-group(s) named in the design note, and the argumentative, perspectivising and intensifying or mitigating devices attached to them.

**Candidates.** Pass 1 starts from a list made by script: `python3 scripts/dha_candidates.py list INDEX CANDIDATES [--units-file SCOPE_UNITS.json]` writes one row for every word of the lists in DHA.3 (from `schemas/markers-ru.json` or `schemas/markers-en.json`) and every pair of quotation marks in scope, with the word found in `marker`, a few words of co-text as `span`, and the device in `cand`. Dispose of every candidate in `strategy`: a strategy, with its device and the other columns, or `NOT_UNIT` with its reason in notes: the number of the rule that excludes it (`rule 9`), or `unit` when the word realises no strategy here (DHA.2). Add, as rows with `marker` `manual`, the units no script finds: arguments (rules 5 and 6), staged speech (rule 7), nomination and predication. Check the file with `python3 scripts/validate.py CANDIDATES --schema DHA`; then `python3 scripts/dha_candidates.py apply INDEX CANDIDATES TABLE` writes the DHA table in text order and keeps the `NOT_UNIT` rows in a side file next to it.

### DHA.3 Columns and codes
`row|loc|span|strategy|device|referent|topos|presentation|voice|irony|uncertain|alt|notes`

| Column | Codes |
|---|---|
| `strategy` | `NOMINATION` · `PREDICATION` · `ARGUMENTATION` · `PERSPECTIVISATION` · `INTENSIFICATION` · `MITIGATION` |
| `device` | see per-strategy lists below |
| `referent` | actor or object inventory ID |
| `topos` | only for ARGUMENTATION; list below |
| `presentation` | `POS_SELF` · `NEG_SELF` · `POS_INTERNAL` · `NEG_INTERNAL` · `POS_OTHER` · `NEG_OTHER` · `NA` | Relative to the groups declared in the design note. INTERNAL is for internal out-groups: subgroups of the in-group that the text treats as a group apart (e.g. "the deficient" or "bad workmen" inside "civilised society"). Declare them in the design note; otherwise their presentation is SELF |
| `voice` | `AUTHOR` or actor ID | Whose strategy this is: the author's, or a quoted, reported or proleptic speaker's |

**Strategies and devices** (each strategy answers one of the five DHA questions):

1. **NOMINATION:** how are persons, objects, events named? Devices: `MEMBERSHIP_CATEGORY` (ethnonyms, politonyms, occupational and religious categories), `DEICTIC` ("we", "they", "here", "наши"), `ANTHROPONYM` (proper names), `METAPHOR`, `METONYMY`, `SYNECDOCHE` ("the American", "русский человек" for a group), `PROCESS_NOUN` (naming events and actions: "invasion", "спецоперация").
2. **PREDICATION:** what qualities are attributed? Devices: `EVALUATIVE_ATTRIBUTE`, `EXPLICIT_PREDICATE`, `COLLOCATION` (habitual pairings: "illegal immigrants", "братский народ"), `COMPARISON`, `ALLUSION`, `IMPLICATURE`.
3. **ARGUMENTATION:** what justifies the claims? Devices: `TOPOS` (code the topos column), `FALLACY` (name it in notes; full fallacy analysis is outside this toolbox).
4. **PERSPECTIVISATION:** from whose point of view? Devices: `DEICTIC`, `DIRECT_SPEECH`, `INDIRECT_SPEECH`, `FREE_INDIRECT`, `QUOTATION_MARKS`, `DISCOURSE_MARKER`.
5. **INTENSIFICATION / MITIGATION:** is it said overtly, intensified or mitigated? Devices: `DIMINUTIVE_AUGMENTATIVE` (Russian suffixes -ишк-, -ищ-, -еньк-), `PARTICLE` ("ведь", "же", "just", "even"), `MODAL`, `HEDGE`, `HYPERBOLE`, `LITOTES`, `INDIRECT_SPEECH_ACT`, `VAGUE_EXPRESSION`, `VERB_OF_SAYING_FEELING` (choice of "admitted" vs "said"), `DEGREE` (superlatives and degree adverbs, rule 10).

**Word lists for the candidate script** (`dha_candidates.py`, through `schemas/markers-ru.json` and `schemas/markers-en.json`; they list candidates, they do not decide the code):
- `PARTICLE`: ведь, же, уж, даже, лишь, только, именно, просто, всего лишь; just, even, only, simply, merely.
- `MODAL`: конечно, разумеется, безусловно, несомненно, очевидно, вероятно, возможно, видимо, по-видимому, должно быть, необходимо, неизбежно; certainly, of course, obviously, clearly, surely, perhaps, probably, possibly, apparently, necessarily, inevitably.
- `DEGREE`: самый, наиболее, совершенно, вполне, крайне, весьма, чрезвычайно, абсолютно, полностью, слишком; most, utterly, completely, entirely, absolutely, extremely, highly, totally, quite, too.
- `VERB_OF_SAYING_FEELING` (verbs and nouns of saying, rule 11; found in every form): признать, признание, утверждать, утверждение, уверять, уверение, заявлять, заявление, жаловаться, жалоба, обещать, обещание, скрывать, возражать, возражение, проповедовать, восхвалять; admit, admission, claim, insist, assure, assurance, complain, complaint, concede, confess, boast, promise, allege, console, consolation.
- `QUOTATION_MARKS`: every pair of quotation marks.

**Topoi** (Reisigl & Wodak 2001). A topos is a content-related warrant, a conclusion rule of the form "if…, then…". Code a topos only if you can write its conclusion rule for this span in notes.

| Code | Conclusion rule |
|---|---|
| `USEFULNESS` | If an action is useful from a specific point of view, one should perform it |
| `USELESSNESS` | If one can anticipate that the consequences will not occur or are not useful, the action should be rejected |
| `DEFINITION` | If an action, thing or person is named X, it carries the qualities contained in the meaning of X |
| `DANGER` | If an action has dangerous consequences, one should not perform it (or should act against the threat) |
| `HUMANITARIANISM` | If an action does not conform to human rights or humanitarian values, one should not perform it |
| `JUSTICE` | If people or actors are equal in specific respects, they should be treated equally |
| `RESPONSIBILITY` | Because a state or group is responsible for a problem, it should act to solve it |
| `BURDENING` | If a person, institution or country is burdened by problems, one should act to diminish the burden |
| `FINANCES` | If a situation causes a loss of money, one should act to diminish the costs |
| `REALITY` | Because reality is as it is, a specific action should be performed |
| `NUMBERS` | If the numbers prove a claim, a specific action should (not) be performed |
| `LAW` | If a law prescribes or forbids an action, the action has to be performed or omitted |
| `HISTORY` | Because history teaches that specific actions have specific consequences, one should (not) perform a specific action in a comparable situation |
| `CULTURE` | Because the culture of a group is as it is, specific problems arise in specific situations |
| `ABUSE` | If a right or an offer of help is abused, the right should be changed or the help withdrawn |

### DHA.4 Decision rules
1. **Presentation is relative to the declared groups.** Fix the in-group, the internal out-groups (if any) and the out-group(s) in the design note, from the text's own perspective, not the analyst's. Declare an internal out-group when the text repeatedly sets a subgroup of the in-group apart by naming or predication; do not create one for a single mention.
   **Presentation needs an evaluation of the referent.** Code POS_ or NEG_ only when the span, read with its sentence, evaluates the referent: its qualities, conduct, claims, or the legitimacy of its position. A declared group that is only named, counted, located, quoted or described takes NA. A group's suffering or loss is not by itself a presentation of the group: code NA and note `victim` (this keeps victimisation visible without merging it with praise). The speaker's text-organising moves («Перейдём к выводам») take NA. For ARGUMENTATION, code the polarity the warrant gives the referent (DANGER coming from an out-group → NEG_OTHER); NA if the warrant evaluates no declared group. If AP-ATT is run on the same text, every POS_/NEG_ row should match an ATT row on the same target in the same sentence; name it in notes.
2. **TOPOS vs LG:** if LG is also run, a span can be coded in both. LG records the type of legitimation; DHA records the warrant. A topos of LAW often coincides with LG IMPERSONAL authority; that is expected, not double counting, because the two modules answer different questions.
3. **INTENSIFICATION vs MITIGATION:** judge relative to the force of the plain statement ("не совсем добровольно" mitigates "принудительно" = LITOTES, MITIGATION).
4. **Perspectivisation** is coded when the choice of voice or deixis positions the reader ("our soldiers", free indirect discourse adopting a group's view), not for every quotation.
5. **Threshold for a topos.** Code a topos when you can write a conclusion rule whose «then» part is an action or a stance towards a practice or a thesis in scope; accepting or rejecting a thesis counts as an action. The conclusion must be stated in the same paragraph or follow unambiguously from the frame («Оппоненты скажут…»). A causal link or a conditional clause without such a conclusion gets no row.
6. **One row per argument.** The row goes on the sentence that states the conclusion; if the conclusion is not expressed, on the last premise. The other premises are listed in notes with their `loc`; they get no rows of their own.
7. **Staged and reported speech.** One PERSPECTIVISATION row on the sentence that opens another voice; the sentences that continue it get no further row. An authorial frame that ascribes a position to an opponent («делает вид, будто», «выдаёт за») is PERSPECTIVISATION too.
8. **Two strategies on one span are two rows.** The strategies do not exclude each other.
9. **HYPERBOLE** only when the wording clearly exceeds what the co-text supports; the notes say what is overstated. A literally possible event («разорится») is not hyperbole.
10. **Degree words.** Superlatives and degree adverbs («самый», «наиболее», «совершенно», «вполне») take the device `DEGREE` (INTENSIFICATION or MITIGATION by rule 3).
11. **Nouns of saying** («признания», «жалобы») are coded under `VERB_OF_SAYING_FEELING`.
12. **Span.** The shortest span that carries the device; for an argument, the clause with the conclusion.

### DHA.5 Worked examples

| Span | Coding |
|---|---|
| "наши ребята" (referent: soldiers, in-group) | NOMINATION, DEICTIC, POS_SELF; note: diminutive-affective "ребята" (also INTENSIFICATION) |
| "a flood of migrants" | NOMINATION, METAPHOR, NEG_OTHER (cross-reference metaphor coding) |
| "Migrants overburden our hospitals, so quotas are needed" | ARGUMENTATION, TOPOS=BURDENING, NEG_OTHER |
| "не совсем добровольное участие" | MITIGATION, LITOTES |
| "мол, это всё ради экономики" | PERSPECTIVISATION, DISCOURSE_MARKER; note: distancing voice (cf. AP DISTANCE) |
| «Пошлина обходится каждой семье в сто рублей в месяц, поэтому её надо отменить» | ARGUMENTATION, TOPOS=FINANCES, referent=TARIFF, NA (the warrant evaluates no declared group, rule 1); conclusion rule in notes: if a tariff costs families money, abolish it (rule 5) |
| «Цены выросли, потому что подорожало топливо» | no row: a causal link without a conclusion about an action or a stance (rule 5) |
| «Завод закрыли в марте. Сотни семей остались без дохода. Значит, город должен открыть биржу труда.» | one row, on the third sentence: ARGUMENTATION, TOPOS=RESPONSIBILITY; the first two sentences are premises, named in notes with their `loc` (rule 6) |
| «Министр уверяет, будто всё под контролем. Цены, по его словам, скоро упадут.» | one row, on the first sentence: PERSPECTIVISATION, INDIRECT_SPEECH; the second sentence continues the same voice and gets no row (rule 7) |
| «совершенно бесполезная реформа» | INTENSIFICATION, DEGREE (rule 10); a second row: PREDICATION, EVALUATIVE_ATTRIBUTE (rule 8) |

### DHA.6 Summary block
```
GROUP CONSTRUCTION: [how in-group and out-groups are named and characterised; sentences by presentation, rows beside, computed (rule 0.9)]
VICTIMS: [declared groups shown as suffering or losing (rows with note `victim`): sentences by group, rows beside, computed (rule 0.9); say whose voice presents them]
TOPOI: [sentences with each topos by referent, computed; the conclusion rules the text relies on]
PERSPECTIVE: [whose viewpoint the text adopts and where it shifts; cite rows]
INTENSIFICATION/MITIGATION: [what is amplified, what is softened; cite rows]
CONTEXT LINKS: [only if the user supplied context documents: connections, cited to those documents]
CHECK BY HAND: [the selection of ARGUMENTATION rows (rules 5 and 6) and of INTENSIFICATION rows added by hand, and `referent`, which drives `presentation`. Tested with v.3.6.1 (one run each of two models, on one text): `presentation` agreed well (κ 0.82) and the order of the strategies was the same; the runs differed on which spans get a row (row Jaccard 0.47; rows added by hand 72 against 36, INTENSIFICATION among them 20 against 1) and on the leading topos, which is therefore no finding. Name the rows behind each leading value so that the researcher can read them before building on the result]
DESIGN CHANGES: …
OPEN QUESTIONS: …
```

---
