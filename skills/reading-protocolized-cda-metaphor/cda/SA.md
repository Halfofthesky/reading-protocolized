## Module SA — Social actor representation

### SA.1 Positioning
Implements van Leeuwen's social actor network (1996; 2008, ch. 2). The network is socio-semantic: it starts from who takes part in a practice and asks how the text represents them, regardless of grammatical slot. This is why SA catches agency that transitivity misses ("her teaching" activates "her" without a clause).

**Deviations:**
- Association/dissociation and overdetermination (inversion, symbolisation, connotation, distillation) are not coded in columns. Record them in notes when they occur. They are rare and high-inference.
- Indetermination is coded as a value of `naming` rather than as a separate system, because in practice an anonymous reference is neither nominated nor categorised.
- `assim` (collectivisation, aggregation) is coded for GENERIC as well as SPECIFIC actors. Collective agents such as "society", "the public", "the people", "the working class" are usually generic, and the network gave them no other home.
- `naming` is coded only for personalised actors; for impersonalised actors it is `NA`.
- Two `person` values are added to the network: `STRUCTURAL` (non-human agents in their own right) and `REIFIED` (persons represented as things). See rule 0.8 and SA.4.
- A `voice` column records whose representation each row is (author or quoted/staged speaker).

### SA.2 Unit and identification (Pass 1)
Unit: **an actor–action pair.** For each action in scope (an action belonging to a practice in the inventory), list every inventory actor involved in it:
- actors mentioned in relation to the action (any grammatical form: subject, object, by-phrase, possessive, premodifier, prepositional phrase);
- actors whose involvement is implied but not mentioned. Cues for implied actors: agentless passive; nominalised process ("the dispersal of the rally"); non-finite clause without a subject; participial adjective ("detained activists"); in Russian, the constructions listed in SA.7.

The span is the actor reference if present. If the actor is excluded, the span is the action expression whose agent or patient is missing.

Coverage is exhaustive (rule 0.9): every action in scope gets a row for every inventory actor involved in it, included or excluded, in every voice, not only the salient actors or the first mention.

### SA.3 Columns and codes
`row|loc|span|actor|incl|role|gen|assim|naming|person|appraise|voice|irony|uncertain|alt|notes`

| Column | Codes | Definition and coding rule |
|---|---|---|
| `actor` | actor inventory ID | Which actor this row is about |
| `incl` | `INCLUDED` · `SUPPRESSED` · `BACKGROUNDED` | INCLUDED: mentioned in relation to this action. SUPPRESSED: not mentioned anywhere in the document; involvement recoverable only from the action. BACKGROUNDED: not mentioned in relation to this action but mentioned elsewhere in the document, so the reader can infer them. Test: search the whole document for the actor before choosing between the two exclusions. For excluded actors, `gen`, `assim` and `person` are empty and `naming` is NA |
| `role` | `ACTIVATED` · `SUBJECTED` · `BENEFICIALISED` | ACTIVATED: represented as the active, dynamic force in the action. SUBJECTED: undergoes the action or a change of state: the goal of a material process, and also whoever perishes, starves, falls ill, is dismissed or becomes poor, even with no agent named and in intransitive clauses. BENEFICIALISED: a third party to the action, its recipient or client, who gains or loses from an action directed at something else. Cues: recipient (give, pay, bring *to someone*; дать, платить, нести *кому*), client (*for someone*; *для кого*), *in favour of / at the expense of* (*в пользу / в ущерб кому*), and the addressee of a verbal process ("they told us", «нам возразят»). Rule SA.4.11 gives the test. For excluded actors, code the role they would have, and write `inferred role` in notes |
| `gen` | `GENERIC` · `SPECIFIC` | GENERIC: a class ("migrants", "the migrant", "people like this"). SPECIFIC: identifiable individuals or groups in this event. Test: if "which ones?" has an answer in the text, SPECIFIC. Empty when `incl` is not INCLUDED |
| `assim` | `INDIVIDUALISED` · `COLLECTIVISED` · `AGGREGATED` | For GENERIC and SPECIFIC actors. INDIVIDUALISED: singular individuals, incl. generic singulars ("the individual", "the worker"). COLLECTIVISED: plurals, group nouns, mass nouns, collective agents ("society", "the public", «народ»), "we/they", without numbers. AGGREGATED: quantified, statistical ("thousands of protesters", "73% of respondents", "the majority") |
| `naming` | `NOMINATED` · `FUNCTIONALISED` · `CLASSIFIED` · `REL_IDENTIFIED` · `PHYS_IDENTIFIED` · `INDETERMINATE` · `NA` | NOMINATED: proper name, with or without title (note formality and titulation in notes). FUNCTIONALISED: by what the actor does, including habitual conduct and character shown in conduct ("teachers", "investigators", "силовики"; "a person who shows rashness", "the vicious", "those who fought the Ten Hours Bill"); fill `appraise` when the conduct is evaluated. CLASSIFIED: by age, gender, origin, class, religion, ethnicity ("a young woman", "Uzbeks"). REL_IDENTIFIED: by kinship, friendship or work relation ("his wife", "colleagues"). PHYS_IDENTIFIED: by physical features. INDETERMINATE: anonymous ("someone", "some people", "certain circles"). NA: actor is impersonalised (see `person`) or SUPPRESSED |
| `person` | `PERSONAL` · `ABSTRACTION` · `SPATIALISED` · `UTTERANCE` · `INSTRUMENT` · `SOMATISED` · `REIFIED` · `STRUCTURAL` | PERSONAL: represented as human. ABSTRACTION: a human actor named by a quality ("the threat", "the problem"). SPATIALISED: by a place associated with them ("the Kremlin", "Brussels", "Tashkent"). UTTERANCE: by their utterance ("the report says", "в заявлении говорится"). INSTRUMENT: a human actor hidden behind the instrument they use ("the drone struck", "rubber bullets injured"). SOMATISED: by a body part ("hands", "eyes", «рабочие руки»). REIFIED: a human actor represented *as* a thing: machine, material, resource, commodity, means of production ("human resources", "labour costs" for workers, «машина, которая именуется рабочим»). STRUCTURAL: a non-human entity acting in its own right ("capital", "the market", "progress", "history", «капитал»); the actor ID is the entity's own, not a human group's |
| `appraise` | `POS` · `NEG` · empty | The reference itself evaluates the actor ("the culprits", "heroes", "провокаторы"). Empty if neutral. Under irony, the intended evaluation (rule 0.7) |
| `voice` | `AUTHOR` or actor ID | Whose representation this is: the author's, or that of a quoted, reported or staged speaker |
| `irony` | `yes` · empty | Rule 0.7 |

### SA.4 Decision rules
1. **One row per actor per action.** A sentence with two actions involving the same actor gets two rows.
2. **Exclusion is relative to the document,** not the sentence. Decide SUPPRESSED vs BACKGROUNDED only after Pass 1 is complete for the whole text.
3. **Role is about representation, not reality.** Activists who were beaten but are written as "clashing with police" are ACTIVATED.
4. **Impersonalisation over naming.** If `person` is not PERSONAL, `naming` is NA. Record which human actor is behind the impersonal reference in `actor`.
5. **Plural without numbers is COLLECTIVISED; numbers make it AGGREGATED,** including vague quantifiers ("dozens", "the majority", "большинство").
6. **Metonymy and metaphor naming actors.** "The Kremlin decided" → `person=SPATIALISED`; "the hawks in the cabinet" → `naming=FUNCTIONALISED` (or CLASSIFIED) with `appraise` and a note `metaphorical naming` (cross-reference to metaphor coding if run).
7. **Pronouns.** Code the pronoun itself, not its antecedent's naming: `assim` = COLLECTIVISED or INDIVIDUALISED, `naming=NA`, and the antecedent's ID in `actor`. "We" that includes the reader → COLLECTIVISED, note `inclusive we`.
8. **Structural agents.** Give a non-human agent its own inventory ID (CAPITAL, MARKET, PROGRESS) and code `person=STRUCTURAL`, `naming=NA`. In notes, record whether a human referent is recoverable (`human referent: CAPITALISTS` or `human referent: none`). Keep the human group, if the text also names it, as a separate actor. Then the shift between personal and structural agency can be counted ("the manufacturers lower wages" vs "capital squeezes the worker"). `gen` and `assim` are coded for a structural agent as for a collective or mass noun: usually GENERIC, COLLECTIVISED; SPECIFIC when "which one?" has an answer in the text (a named law, this market).
   *Test against ABSTRACTION, SPATIALISED and INSTRUMENT:* substitute the human group for the entity. If the claim survives unchanged ("Brussels insists" → "the EU officials insist"), it is impersonalisation of a human actor: ABSTRACTION, SPATIALISED or INSTRUMENT. If it changes or becomes odd ("the growth of capital compels the capitalists" → "the capitalists compel the capitalists"), the entity is a STRUCTURAL agent.
9. **Reified persons.** When a human actor is represented as a thing, code `person=REIFIED`, `naming=NA`, and record the thing-category in notes (`as machine`, `as material`, `as resource`, `as commodity`). Always fill `voice`: reification is often attributed to an opponent and criticised by the author, which is the opposite of the author reifying.
   *Test against INSTRUMENT:* in INSTRUMENT the person disappears behind a tool they use (the actor is the user of the thing); in REIFIED the person *is* the thing (the actor is the thing). *Test against SOMATISED:* a body part standing for a person ("hands") is SOMATISED, even in economic contexts.
10. **Actors recoverable only from outside the text** (prior inhabitants of a land described as newly "made habitable"; the operators of a policy the text presents as self-executing). The text gives no cue at all; only world knowledge brings them in. Code `incl=SUPPRESSED` with `uncertain=inclusion` and the source of the knowledge in notes (`world knowledge: …`). Report these rows separately in the summary as analyst-supplied. They are often the most important exclusions, and they are also the least textual.
11. **SUBJECTED vs BENEFICIALISED (test).** Ask what the action is directed at. If it is directed at the actor, or the actor undergoes the change, SUBJECTED. If it is directed at something else (money, help, a message, a law) and the actor receives it or is affected by it as a third party, BENEFICIALISED. Harm alone does not make an actor BENEFICIALISED: "the workers perish" is SUBJECTED; "the duty was abolished at the expense of the workers" is BENEFICIALISED.
12. **Sides of a relation** ("the antagonism between X and Y", «конкуренция между рабочими», «посредник между бедными и богатыми»): code both sides ACTIVATED, note `relation`. One row per side.
13. **Nominalised processes and relation nouns.** Unpack a nominalised process to its congruent clause, as in TR.1, and code the roles of that clause: «порабощение одних людей другими» → другие порабощают одних: «одних людей» SUBJECTED, «другими» ACTIVATED; "the eviction of tenants" → TENANTS SUBJECTED; "the growth of capital" → CAPITAL ACTIVATED. Relation nouns that imply an actor ("wages", "pay", «заработная плата», «цена труда» for workers) are actor references at every occurrence, in questions and definitions too; code the role of the unpacked clause (wages = someone pays workers → WORKERS BENEFICIALISED). A relation noun is a reference to its actor even without a possessor («высокая заработная плата», "falling wages"): `incl=INCLUDED`, and it is coded as rule 7 codes a pronoun: `naming=NA`, `person=PERSONAL`, `gen` and `assim` from whom it refers to (wages in general → GENERIC, COLLECTIVISED). Nouns for the other shares of an exchange are relation nouns in the same way: rent («рента») refers to those who receive it (usually landowners), profit («прибыль») to those who take it (the party the co-text names: capitalists, tenant farmers).
14. **Addressee of a verbal process** ("constituents have told me", «нам возразят», «говорил мне») is BENEFICIALISED; the sayer is ACTIVATED.
15. **Excluded actors: threshold.** Add a SUPPRESSED or BACKGROUNDED row only if (a) the process belongs to a practice in the inventory and (b) one inventory ID is obvious from the same paragraph. One row per process, however many excluded actors could be construed. If two IDs are equally plausible, choose none and note `agent unclear` on the included actor's row. Rule 10 (world knowledge) is unchanged and is reported separately.
16. **Verb forms without a pronoun.** A personal verb form refers to its actor as a pronoun would: Russian 1st person plural and imperatives («подведем итоги», «приведем», «возьмем для примера», «устраните»), English subjectless imperatives ("consider the case of…"). Code them as rule 7 codes pronouns: SPEAKER or AUDIENCE, `naming=NA`; inclusive forms («возьмем») note `inclusive we`.
17. **Negated references** ("not freedom of the individual", «целью их стал не народ, а государство», "not for herself but for disabled people"): the denied actor gets a row, coded as the clause represents it (often BENEFICIALISED), with `negated` in notes; add an X_ ID if the actor is not in the inventory. Summary blocks report negated rows separately and state whether findings hold without them.
18. **Forms of address.** A bare polite form of address («господа», "ladies and gentlemen") is coded as rule 7 codes a pronoun: `naming=NA`, note `address`. An address with a noun that categorises the addressees («господа рабочие», "вы, фабриканты") takes `naming` from that noun (FUNCTIONALISED, CLASSIFIED, …).

### SA.5 Tie-breaks

| Collision | Default |
|---|---|
| suppressed vs backgrounded | BACKGROUNDED if the actor is named anywhere in the document; otherwise SUPPRESSED |
| functionalised vs classified ("migrant workers") | the head noun governs: "workers" → FUNCTIONALISED; note the classifier |
| spatialised vs collectivised ("Moscow said") | SPATIALISED (impersonalisation takes precedence) |
| utterance vs nominated ("Smith's report says") | UTTERANCE for the reporting act; the possessor "Smith" is a separate row if relevant |
| instrument vs actor ("the drone struck") | INSTRUMENT when a human operator is recoverable from co-text or common knowledge; if the text gives no human operator at all, still INSTRUMENT, note `no operator recoverable` |
| "the algorithm decided" with no operator implied and the algorithm treated as deciding in its own right | STRUCTURAL, note `human referent: none`; INSTRUMENT if the text implies people using it |
| "the market punishes", "capital demands" | STRUCTURAL (substitution test fails) |
| "labour", «ручной труд» standing for workers | ABSTRACTION (a quality of the actors); REIFIED only if the text treats them as material, machine or commodity |
| «рабочие руки», "hands" | SOMATISED, not REIFIED |
| "human resources", "human capital", "labour costs" for staff | REIFIED, note `as resource` / `as commodity` |
| harmed party with no recipient structure ("pushed into poverty", «нищают») vs BENEFICIALISED | SUBJECTED (rule 11) |
| addressee vs SUBJECTED ("he was told", «ему сказали») | BENEFICIALISED: the message, not the addressee, is what is said (rule 14) |

### SA.6 Hard cases
- **Agentless passives in reporting style.** News often deletes the agent because it is obvious ("he was arrested", police implied). That is still exclusion; the question of whether it is ideologically significant belongs in the summary, not the code.
- **Institutional actors** ("the ministry", "the company") are COLLECTIVISED, `naming=FUNCTIONALISED` when named by function, NOMINATED when by proper name ("Uzbekneftegaz").
- **Generic vs specific with definite plurals** ("the migrants" can be either). Use the "which ones?" test against the co-text; if the text alternates, code each occurrence by its own context.

### SA.7 Language notes

**Russian:**
- **Неопределённо-личные предложения** ("Его задержали у входа", "Мне позвонили") delete the agent while keeping an active verb: the agent is SUPPRESSED or BACKGROUNDED, with `inferred role ACTIVATED`. These are the most frequent agent-deletion device in Russian news and testimony.
- **Безличные предложения** ("Его ранило осколком", "Село затопило"): the human agent is excluded; any instrumental-case noun may realise INSTRUMENT.
- **Short passive participles** ("задержан", "было принято решение") and **-ся passives** ("решения принимаются") work like agentless passives.
- **Spatialisation** is very common: "Москва", "Кремль", "Ташкент", "Белый дом".
- **Indetermination devices:** "некие лица", "определённые круги", "неустановленные лица", "кто-то".
- **Functionalised collectives with evaluation:** "силовики", "оппозиционеры", "иноагенты". Code `naming=FUNCTIONALISED`, and fill `appraise` only if the co-text or the label itself evaluates.

**English:** agentless passive, get-passive, nominalisation, middle verbs ("tensions escalated"), "there were arrests".

### SA.8 Worked examples

| Span | Codes | Why this, not the neighbour |
|---|---|---|
| "Его задержали у входа в суд" (actor POLICE) | incl=SUPPRESSED, role=ACTIVATED (inferred) | No mention of police anywhere in the text; would be BACKGROUNDED if police appeared elsewhere |
| "Workers were not paid for six months" (actor EMPLOYER) | incl=BACKGROUNDED, role=ACTIVATED (inferred) | The employer is named in ¶1, so the reader can infer it; not SUPPRESSED |
| "Workers were not paid…" (actor WORKERS) | incl=INCLUDED, role=SUBJECTED, gen=SPECIFIC, assim=COLLECTIVISED, naming=FUNCTIONALISED | Not AGGREGATED: no number |
| "Around 3,000 pickers were mobilised" | role=SUBJECTED, assim=AGGREGATED, naming=FUNCTIONALISED | Number present |
| "Tashkent insists the harvest is voluntary" (actor GOVT) | person=SPATIALISED, naming=NA, role=ACTIVATED | Impersonalised, so naming is NA |
| "Неустановленные лица избили журналиста" | naming=INDETERMINATE, role=ACTIVATED | Anonymous, not categorised |
| "a mother of three from Andijan" | naming=REL_IDENTIFIED, note: also CLASSIFIED (origin) | Head "mother" is relational |
| «Рост производительного капитала заставляет промышленных капиталистов вести дело» (actor CAPITAL) | person=STRUCTURAL, role=ACTIVATED, note `human referent: none` | Not ABSTRACTION: replacing capital with capitalists breaks the claim |
| same span (actor CAPITALISTS) | role=SUBJECTED, naming=FUNCTIONALISED | The human group is compelled by the structural agent |
| «предметы, необходимые для содержания этой машины, которая именуется рабочим» (WORKERS) | person=REIFIED, note `as machine`, voice=AUTHOR, irony=yes | Not INSTRUMENT: the worker *is* the machine; ironic adoption of the economists' view |
| "these philanthropists" said of mill-owners attacked throughout | appraise=NEG, irony=yes, note `surface POS; contradiction with co-text` | Intended evaluation coded |
| «Рабочим выдали пособие» / «Рабочие обнищали» (constructed pair) | BENEFICIALISED / SUBJECTED | Recipient of a thing given vs undergoer of a state (rule 11) |
| "The council paid the carers a grant" / "The carers fell into debt" (constructed pair) | BENEFICIALISED / SUBJECTED | Same contrast in English |
| «…нам, богатым, помочь бедным городским» (Толстой, «Так что же нам делать?», гл. XIV) (POOR) | BENEFICIALISED; RICH: ACTIVATED | Dative recipient of help |
| «Так как же, им так и умирать с голода и холода?» (Толстой, гл. XIV) (POOR) | SUBJECTED | Undergoes a state; no recipient structure, no agent |
| "What has been announced will, I hope, give clarity to claimants" (Hansard, HC, 1 July 2025) (CLAIMANTS) | BENEFICIALISED | Recipient of what is given |
| "These young people will fall through the cracks and be pushed into poverty." (Hansard) (YOUNG_PEOPLE) | SUBJECTED (two rows); GOVT: BACKGROUNDED, ACTIVATED, one row (rule 15) | Harm without recipient structure; the agent of "pushed" is obvious from the paragraph |
| «Отчего происходит порабощение одних людей другими?» (Толстой, гл. XVII) | «одних людей» SUBJECTED; «другими» ACTIVATED (rule 13) | Unpacked: другие порабощают одних |
| «…служить посредниками между бедными и богатыми» (Толстой, гл. III) | POOR ACTIVATED, RICH ACTIVATED, note `relation` (rule 12) | Sides of a relation; neither undergoes nor receives |
| "Constituents have told me that…" (Hansard) | CONSTITUENTS ACTIVATED; SPEAKER BENEFICIALISED (rule 14) | Addressee of a verbal process |
| «Возьмем для примера молодого человека…» (Толстой, гл. XXXIX) | SPEAKER, ACTIVATED, note `inclusive we` (rule 16) | Verb form without a pronoun |
| «Целью их стал не народ, а государство» (Толстой, гл. XXXIII) | НАРОД: BENEFICIALISED, note `negated`; ГОСУДАРСТВО: BENEFICIALISED (rule 17) | A denied actor is still represented |
| "…she wanted to speak up not for herself but for that future community of disabled people" (Hansard) | SARAH: ACTIVATED (speaking) and BENEFICIALISED `negated`; DISABLED_PEOPLE: BENEFICIALISED | Client structure *for someone*, one side negated |
| "a 17% pay gap for disabled people" (Hansard) | DISABLED_PEOPLE BENEFICIALISED (rule 13, relation noun "pay") | The relation noun implies the paid party |

### SA.9 Summary block
```
ACTOR PROFILE: [per actor ID: sentences with INCLUDED/SUPPRESSED/BACKGROUNDED and ACTIVATED/SUBJECTED, rows beside, computed (rule 0.9)]
ASYMMETRIES: [which actors are activated vs subjected, named vs categorised vs impersonalised; cite rows]
EXCLUSIONS THAT MATTER: [excluded actors whose absence changes who appears responsible; cite rows; list analyst-supplied exclusions (rule 10) separately]
STRUCTURAL AND REIFIED: [which entities act as STRUCTURAL agents and where they replace human actors; who is REIFIED and in whose voice; cite rows]
IRONY: [share of rows with irony=yes; do the findings hold without them?]
NEGATED: [rows with `negated` (rule 17); do the findings hold without them?]
CHECK BY HAND: [for the two or three most frequent actors: the rows behind the dominant role (in one test two runs gave the main actor different dominant roles); for actors that are often BACKGROUNDED or SUPPRESSED: the places themselves, by `loc` (runs differed on whether an actor named through its action or its property is included)]
DESIGN CHANGES: …
OPEN QUESTIONS: …
```

---
