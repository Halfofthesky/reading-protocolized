# Textual-analysis toolbox — metaphor family

One coding module, CM (conceptual metaphor), run under the shared protocol in `protocol/core.md` (load it first: input preparation, location index, pass structure, output format, coverage and counting units, uncertainty flags, adjudication, reliability). If the method is not yet chosen, `SKILL.md` writes the design note first.

| Module | Code | Answers | Source |
|---|---|---|---|
| Conceptual metaphor | CM | which source domains structure which targets, where novel metaphors and allusions stand, what they personify, reify and evaluate | Lakoff & Johnson 1980; an earlier, corpus-specific version of this protocol (v.5.1); MIPVU (Steen et al. 2010) for identification rules |

**Two tracks for source domains.** Track A codes against a closed list of 47 domains (MD-1, §4): comparable across texts and with the literature. Track B builds the project's own groupings bottom-up from its vehicles (Cameron & Maslen 2010), freezes them, and then counts as in track A (§4B). The user chooses at the start of the project (0.0).

**Scope.** The module is made for argumentative prose (speeches, essays, journalism, political and scholarly writing), where metaphor carries the argument. On fiction and poetry it gives a sketch only: in tests on literary prose many vehicles stayed outside the table, explicit comparisons among them. When the text is literary, say so on the `Risks` line of the design note and at the head of the summary.

Instructions are in English. Write notes and summaries in the language of the analysed text unless the user asks otherwise. Codes are always in canonical English.

**Translations.** When the text is a translation, every metaphor in the table is the translator's. Translators add metaphors where the original has none and remove or replace others (Toury 1995; Newmark 1981; Schäffner 2004). No claim about the author follows from a coding of the translation. See `SKILL.md`, "Translation as object".

---

## 0. Family-level rules

**0.0 Choose the domain track (once per project).** Before the first CM run of a project, ask the user, in their language, which track to use, and explain the choice in a few lines:
- **A. Closed list (MD-1).** Results are comparable between texts and with published studies; agreement between runs is higher. Labels are general («MILITARY», not «trench warfare»).
- **B. Project-built groupings** (Cameron & Maslen 2010). Groupings come from the text's own vehicles, with labels close to its words. Suited to exploratory and qualitative work, and to studies of how particular authors or informants speak. Costs: no direct comparison with other studies (unless the optional crosswalk to MD-1 is filled), an extra grouping pass, and a grouping that is harder to check.

Record the answer on the Domains line of the design note. Later texts of the same project use the same track. If the user cannot be asked (unattended run), use track A and say so at the top of the run.

**0.1 Design-note lines for CM.** Besides the core lines (core §3), the design note fixes:
```
Targets:    inventory of target IDs (below, 0.2); OTHER for the rest
Primary:    exclude | code            (§3, rule 3.3; default exclude)
Exclusions: the default list of §3.4, plus any project additions
Domains:    track A: MD-1 (47) [+ project domains, each with scope and keywords]
            | track B: project-built, groups file G-n [crosswalk to MD-1: yes | no]
Dictionaries: for the checks after the run (§9), a run opens none: EN Macmillan, Longman | RU МАС (Словарь русского языка, 1981–1984), Ожегов–Шведова
Coverage:   exhaustive [scope restrictions]
Counting unit: sentence
```

**0.2 Target inventory.** List the targets the research question is about, each with a short ID and one line: `ECONOMY market, trade, prices`; `STATE government, the state as institution`; `NATION the country as a whole`. Actor IDs from the shared inventory (core §3, Pass 0) are allowed as target IDs; then the metaphor table joins on `target` with the tables of any other family run on the same text. Metaphors whose target is outside the inventory get `OTHER` with the target in notes; this keeps coverage exhaustive. A design note may narrow the scope to inventory targets only; then say so on the Coverage line.

**0.3 Closed domain list.** In track A the source-domain list (§4) is closed within a run (track B: §4B). A project may add domains in the design note before coding, each with a scope line and keywords. During coding, an expression that fits no domain gets the closest one and a candidate name in notes (`candidate domain: X`); candidates are listed in the summary block. New general domains enter only in a new version of this skill, when a candidate recurs across runs and carries different entailments from its nearest domain (domains stay split when they distribute responsibility or ontology differently).

**0.3a Lookup packs.** A project lookup (core §5) fixes verdicts and codes for recurring lemmas. `metaphor/lookup-ai-discourse.md` is an example pack for texts about AI and LLMs (from the earlier version v.5.1), with its own target inventory; name it on the Domains line to use it.

**0.4 Quoted voices.** Metaphors in quotations and staged voices are coded, with `voice`. (Protocol v.5.1 excluded unadopted quotations; the toolbox codes them and separates them by voice.)

**0.5 Irony.** See core §5a. `eval` is the intended evaluation.

**0.6 Coverage and counting.** Coverage is exhaustive within scope (core §2c): every vehicle that passes identification gets a row, at every occurrence, in every voice. Counts are reported in sentences, with rows, types and resonance beside them (§9).

---

## Module CM — Conceptual metaphor

### 1. Positioning

Implements conceptual metaphor analysis (Lakoff & Johnson 1980, 1999) through an earlier, corpus-specific version of this protocol (v.5.1; validated on 299 documents: inclusion confirmation 80%, domain κ = 0.842), generalised beyond its corpus, with identification rules from MIPVU (Steen et al. 2010) and the vehicle unit of Cameron & Maslen (2010).

**Deviations.**
- **Not MIP/MIPVU.** MIPVU codes every metaphor-related *word*, exhaustively, by dictionary comparison. CM codes **vehicles** (words or phrases) that pass a three-test battery and carry a conceptual mapping. It keeps MIPVU's contrast of contextual and basic meaning (Test 1) and its operational rules (§2), and adds CMT's systematicity and an entailment criterion. It sacrifices word-level exhaustiveness: counts are not comparable with MIPVU percentages (13–18% of words in news and academic prose).
- **Primary metaphors** (Grady 1997) are excluded by default (§3.3). In word-level procedures they make up a large share of all metaphor (spatial prepositions alone are about a third of metaphor-related words in academic prose: Steen et al. 2010: 202–204). Excluding them keeps the table about image-rich mappings; it must be stated, and agreement figures must be reported with the exclusion list (Low & Todd 2010: 222).
- **Two tracks for the source side.** Track A: a closed source-domain list (§4). Closed lists are more reliable and comparable across texts; they fix the level of abstraction in advance, which Musolff (2016: 13–14) shows to be otherwise arbitrary; the cost is labels more general than the text's own words (the `cm` column keeps the text-near wording). Track B: bottom-up vehicle groupings (Cameron, Low & Maslen 2010), closer to the discourse; to keep counts and checks possible, the groupings are **frozen** into a closed project list before counting (§4B), a step the discourse-dynamics approach itself treats as provisional (ibid.: 120, 126).
- **Personification is a column (`shift`), not a domain.** The Russian tradition counts personification as a model, often the largest (Baranov & Karaulov 1994: 9.6% of 9,525 metaphors). Here the domain records which role is projected (FAMILY, BODY, THEATER), and `shift` records that a non-person is made a person; personification counts come from `shift`.
- **Scenarios and frames** (Musolff 2016; Chudinov 2001) are not coded; they belong to interpretation (§9) and need co-occurring rows as evidence.

### 2. Unit and identification (Pass 1)

**Read first.** Read the whole text in scope before the first row is written. If a reading was cut short (a tool limit, a long file read in parts), read the missing part before coding. Home-domain vocabulary (3.2), targets and sister expressions (Test 2) can be judged only against the whole text.

**Unit: a metaphor vehicle** — the word or phrase whose basic meaning belongs to another domain than its topic in context (Cameron & Maslen 2010: 103). One row per vehicle per occurrence.

**Cutting the span.** Start from the most incongruous word and extend to adjacent words that share its basic domain and act as one expression («опорный столб экономики», *opposing sides*, *face up to*); leave out words that do the same job for topic and vehicle (numerals, articles, the topic noun itself). Phrasal verbs, conventional compounds and dictionary idioms are one vehicle. Two vehicles from different domains in one phrase are two rows.

**Identification: the three-test battery** (from v.5.1). A candidate qualifies if it passes **Test 1 AND at least one of Tests 2–3**.
1. **Paraphrase.** The contextual meaning contrasts with a more basic meaning, and a literal paraphrase loses something. Operational rules (MIPVU, Steen et al. 2010: 32–38):
   - the **basic meaning** is more concrete (easier to see, hear, touch), related to bodily action, more precise; it must be in a general dictionary; historical priority is not the test;
   - compare meanings **within the same word class** (noun with noun, transitive with transitive); not across conversion;
   - the relation must be **similarity**, not class inclusion: a general sense derived by generalisation from a specialised one is not metaphor;
   - the standard is the **general reader** of the text's language, not the specialist, not etymology and not the author's own theory: a word that the author's doctrine treats as a plain term is judged as the general reader takes it (*the invisible hand* in an economist's essay is still a hand). A technical term whose general sense the reader cannot check, but which could be metaphorical, is kept with `uncertain=inclusion` (MIPVU's WIDLII).
2. **Extension.** The vehicle belongs to a coherent source field with sister expressions in the same text («штурм», «фронт», «отступление»).
3. **Entailment.** The source generates entailments about the target that a literal description would not («паралич экономики»: the economy is a body that cannot move and needs treatment). The entailment must come from a source scene: something with parts or participants that a reader can picture. A vehicle whose only entailment is that of a primary mapping (§3.3: cause as source or transfer, difficulty as weight, amount as height) or of bare causation does not pass: «привести к убыткам», «вызвать недовольство», «тяжёлый выбор»; *give rise to*, *bring about*, *a heavy responsibility*. It passes when the co-text unfolds the scene (§3.3, "Primary or complex?").

Passing only Test 1 means decorative, not conceptual: exclude.

**Direct metaphor** (MIPVU): a word used in its basic meaning inside an explicit cross-domain comparison («как бульдозер», *like a whirlwind*). Code the compared vehicle with `mode=DIRECT`; write the marker in notes (`marker: как`). A literal comparison (*like her sister*) is not a metaphor. `DIRECT` needs a comparison marker (*like*, *as … as*, *as if*; Russian markers in §10). Without one the row is `INDIRECT`: an identification («X — это Y», «X есть Y»; *X is Y*) gets `identification` in notes; a hedge («как бы», «своего рода», «так сказать»; *a kind of*, *so to speak*) gets `hedge`.

**Implicit target.** When only the vehicle is in the text and the target comes from the topic («уже одной ногой в могиле» said of a technology), code the target from co-text and write `target inferred from topic` in notes (Badryzlova et al. 2013: 85).

### 3. Scope rule

**3.1** Everything in the design-note scope is coded, whatever the target (named targets or `OTHER`), in every voice.

**3.2 Home-domain literal.** The text's own field vocabulary used in its home sense is not metaphor: economic terms in an economic text («цена», «капитал», «прибыль»), mathematical terms in a mathematical one. It becomes metaphor only when mapped onto something outside that field (from v.5.1, generalised). What counts as field vocabulary is decided by the general reader (Test 1), not by the author's theory.
- **Established terms stay literal even when their origin is figurative,** as long as the general reader meets them as the field's ordinary names: in an economic text the vocabulary of the cycle («подъём», «рецессия»; *boom*, *slump*, *recovery*) and compound terms by which the field classifies its objects («рынок труда», «трудовые ресурсы»; *labour market*, *human resources*).
- **A field term used outside its field is coded,** with `field term` in notes: «инфляция обещаний», «девальвация слов»; *moral bankruptcy*. The same holds for a term of another field brought into this one. Add `uncertain=inclusion` only when it is unclear whether the use has left the field.
- **A word of the author's doctrine** that the general reader takes as an image goes through the battery like any other vehicle.

**3.3 Primary metaphors.** A primary metaphor maps one basic experience onto another with no rich source scene (Grady 1997). With `Primary: exclude` (default), vehicles that realise **only** a primary mapping from the list below are not coded. With `Primary: code`, they get a row with `primary` set to the code and the nearest domain; summaries report them separately.

| Code | Primary metaphor | Typical realisations |
|---|---|---|
| `MORE_IS_UP` | QUANTITY IS VERTICAL ELEVATION | rise, fall, high/low prices; рост, падение, высокий/низкий (о величинах), поднять цены |
| `MORE_IS_BIGGER` | QUANTITY IS SIZE | huge amount, small sum; огромная сумма, крупный капитал (о величине) |
| `IMPORTANT_IS_BIG` | IMPORTANCE IS SIZE / WEIGHT | big day, weighty issue; крупный вопрос, весомый довод |
| `CONTROL_IS_UP` | BEING IN CONTROL IS BEING ABOVE | under control, top officials; под властью, верхи, подчинённый |
| `GOOD_IS_UP` | GOOD IS UP / BAD IS DOWN | high standards, low trick; высокий идеал, низкий поступок |
| `STATES_ARE_LOCATIONS` | STATES ARE LOCATIONS | in crisis, out of danger; в кризисе, вне опасности, в положении |
| `CATEGORIES_ARE_CONTAINERS` | CATEGORIES ARE BOUNDED REGIONS | in this group, within the framework; в рамках, в пределах, входит в число |
| `TIME_IS_CONTAINER` | TIME PERIODS ARE CONTAINERS | in 1848, during, within a year; в течение, в 1848 году, за год |
| `TIME_MOVES` | MOMENTS ARE OBJECTS IN MOTION / OBSERVER MOVES | the time will come, ahead of us; время идёт, наступил момент, впереди |
| `CHANGE_IS_MOTION` | AN EVENT IS MOTION; STATES CHANGE AS LOCATION CHANGE | go bankrupt, fall into poverty, come to a conclusion; прийти к выводу, впасть в нищету, перейти к |
| `PURPOSE_IS_DESTINATION` | ACHIEVING A PURPOSE IS ARRIVING | reach a goal, get there; достичь цели, прийти к соглашению |
| `CAUSES_ARE_SOURCES` | CAUSES ARE SOURCES; EFFECTS EMERGE | stem from, follow from, result in; вытекать из, следовать из, приводить к |
| `CAUSATION_IS_CONNECTION` | CAUSAL RELATEDNESS IS PHYSICAL CONNECTION | linked to, tied to; связан с, зависит от |
| `EFFECTS_ARE_TRANSFERS` | EFFECTS ARE TRANSFERRED OBJECTS | give a chance, bring benefit; давать возможность, приносить пользу |
| `COMPULSION_IS_FORCE` | COMPULSION IS A COMPELLING FORCE | be forced to, pressure to; вынужден, давление обстоятельств |
| `KNOWING_IS_SEEING` | KNOWING IS SEEING | I see, clear, obvious; ясно, видно, очевидно |
| `SIMILAR_IS_CLOSE` | SIMILARITY IS PROXIMITY | close to, far from the truth; близкий к, далёк от истины |
| `DIFFICULT_IS_HEAVY` | DIFFICULTY IS WEIGHT / HARDNESS | hard, heavy task; тяжёлое положение, трудный (lexicalised) |
| `ESSENTIAL_IS_INTERNAL` | ESSENTIAL IS INTERNAL | at its core, deep down; по сути, в глубине, внутренняя причина |

**Primary or complex?** A vehicle that realises a primary mapping but whose co-text elaborates a rich source scene is complex: «падение» alone is `MORE_IS_UP`; «падение в пропасть кризиса» is a vehicle of SPATIAL/GEOLOGY with entailments (abyss, no way out). «Рост цен» is primary; «рост, цветение и плоды торговли» is AGRICULTURE/BIOLOGY. When torn, code as complex with `alt=primary=CODE` and `uncertain=code`.

**3.4 Default exclusion list** (stated in the design note; add, never silently drop):
1. light-verb and support-verb constructions: the verb in «принять решение», «оказать влияние», «иметь место», «давать возможность» (unless `Primary: code`); *have, do, get, make, give, take* + deverbal noun;
2. function words without a clear spatial basic meaning (*of, for, by*; «у», «для», «о»); spatial prepositions are handled under 3.3;
3. polywords and discourse connectives («в самом деле», «с другой стороны», «в первую очередь», «тем не менее»; *of course, in fact, on the other hand*);
4. auxiliary, modal and linking verbs;
5. proper names, except metaphorical names and titles (one row per name per text);
6. home-domain terminology (3.2).

### 4. Source domains, track A (MD-1, 47 domains) — moved to `metaphor/domains-md1.md`.

### 4B. Source groupings, track B (project-built) — moved to `metaphor/track-b.md`.

### 5. Target and the `cm` column

`target` is an ID from the design-note inventory, or `OTHER`. `cm` (conceptual metaphor) is written TARGET IS SOURCE: the target side from the target's contextual meaning, the source side from the vehicle's basic meaning (Badryzlova et al. 2013: 84), as near to the text's words as possible: «рынок лихорадит» → `MARKET IS A FEVERISH PATIENT`. `cm` is descriptive; identity across rows and texts is established by (`target`, `domain`), not by the string.

**Which participant is the target.**
- *Verbal vehicle:* the participant that the verb's basic meaning reclassifies. «Кризис пожирает сбережения»: «пожирать» needs an eater, so the crisis is reclassified and is the target, not the savings. «Неугодных выкорчёвывают»: «корчевать» is done to stumps, so the people removed are reclassified and are the target, whoever removes them. When the verb reclassifies both participants («реформа душит село»: a strangler and a living body), the target is the one who acts, and the other goes into `alt` (`alt=target=ID`).
- *Relation noun* («война между ведомствами», «брак по расчёту» of two parties; *a war between*, *a marriage of convenience*): the relation itself, when the target inventory has an ID for it; otherwise the party the statement is about, with the other party in notes.

### 6. Columns and codes

`row|loc|span|lemma|target|cm|domain|primary|form|mode|shift|eval|voice|irony|uncertain|alt|notes`

| Column | Codes | Rule |
|---|---|---|
| `lemma` | free, lowercase citation form of the vehicle's head (multiword vehicles: the phrase in citation form) | Types are counted by lemma: «паралич экономики» and «парализованная экономика» share lemma «паралич» only if the head is the same word; else two lemmas |
| `target` | inventory ID · `OTHER` | 0.2 |
| `cm` | TARGET IS SOURCE, uppercase | §5 |
| `domain` | track A: MD-1 code (§4) or project domain; track B: group ID from the frozen groups file (§4B) | One only |
| `primary` | primary code (§3.3) · empty | Filled only with `Primary: code`; the row is then reported separately |
| `form` | `LEXICALISED` · `NOVEL` | Two values in a run; the run opens no dictionary. NOVEL when one of three holds: (a) the vehicle alludes to a precedent text or event (§7.2); (b) the author builds the image in the co-text: a comparison spelled out, a scene continued over a clause or more; (c) the wording is the author's own: the general reader would not expect to meet this expression, in this sense, in other texts. Otherwise LEXICALISED: the expression is in common use, whether or not a dictionary records its figurative sense. When torn, LEXICALISED. Splitting LEXICALISED into erased and conventional by dictionary is the researcher's step after the run (§9, §10) |
| `mode` | `INDIRECT` · `DIRECT` | DIRECT = explicit cross-domain comparison with a comparison marker (§2); identifications and hedges are INDIRECT |
| `shift` | `PERSONIFICATION` · `REIFICATION` · `DEPERSONIFICATION` · empty | PERSONIFICATION: something inanimate or abstract given human or animate agency, body, feelings, kinship («капитал требует», «душа рынка»). REIFICATION: an abstraction treated as a concrete thing or substance («груз ошибок», «запас доверия»). DEPERSONIFICATION: a person treated as a thing, animal, machine or material («винтик системы», «человеческий материал») (Charteris-Black 2004: 21) |
| `eval` | `POS` · `NEG` · empty | The vehicle's own evaluation of the target: what the source image itself presents as good or bad («оздоровление» POS, «паразиты» NEG). Not the sentence's: a neutral image in a sentence that blames or praises leaves the cell empty («механизм власти» in an attack on the authorities: empty). Under irony, the intended evaluation |
| `voice` | `AUTHOR` · actor ID | Whose metaphor this is |
| `irony` | `yes` · empty | 0.5 |

Universal columns as in core §4. Useful notes: `marker: как`, `allusion: <source>`, `target inferred from topic`, `candidate domain: X`, `lookup`, `identification`, `hedge` (§2), `field term` (3.2), `brand name` (names of models and products, `metaphor/lookup-ai-discourse.md`).

### 7. Hard cases and checks

1. **Metonymy vs metaphor.** Rule out literal and metonymic readings before coding («Кремль решил» is metonymy, not metaphor; «рабочие руки» is metonymy/SOMATISED in CDA). Teacher as "contracted professional" is literal (Low & Todd 2010: 226–227).
2. **Allusions and precedent texts** («пиррова победа», «троянский конь», *Waterloo*): code as vehicles, `form=NOVEL`, domain of the alluded event, `allusion:` in notes. They work through cultural memory as a second-order source script (Musolff 2016: 21–22).
3. **Over-identification from consistency** is the commonest error in metaphor studies: a word merely consistent with a posited metaphor is not a vehicle (Low & Todd 2010: 224). Each row must pass the battery on its own.
4. **Resonance.** Near a striking metaphor, neighbouring words start to look metaphorical. Recheck rows added near rich metaphors on a second pass, without the striking one in view (Low & Todd 2010: 225–226).
5. **Historical texts.** Basic and contextual meanings are judged against the language of the text being coded (for a translation, the translation's language and period); note period usage where the modern dictionary misleads (Cameron & Maslen 2010: 113).
6. **Quick-reference check (Pass 3).** In addition to core Pass 3: (a) any row whose `cm` source side is not the vehicle's basic meaning → recheck; (b) any lemma coded with two domains in the same text without a change of context → recheck (consistency); (c) list vehicles with `uncertain=inclusion` per domain: if one domain carries most of them, its scope line is unclear; (d) the resonance recheck of item 4: read again, on their own, the rows added next to each striking metaphor.

### 8. Worked examples (not from pilot texts)

| Span | Codes | Why this, not the neighbour |
|---|---|---|
| «паралич экономики» | target=ECONOMY, cm=THE ECONOMY IS A PARALYSED BODY, domain=MEDICINE, form=LEXICALISED, shift=PERSONIFICATION, eval=NEG | MEDICINE, not BODY: the illness carries the entailments (Baranov et al. 2004: 40) |
| «реформы буксуют» | domain=TRANSPORTATION, form=LEXICALISED, eval=NEG | a vehicle stuck in mud, not a path (NAVIGATION) |
| «рулевой пытается убедить гребцов» | domain=TRANSPORTATION, cm=THE GOVERNOR IS A HELMSMAN | ship and crew scene (Chudinov 2001: 43) |
| «оттепель» (of politics) | domain=WEATHER, form=LEXICALISED, eval=POS | in common use; whether a dictionary records the sense is the researcher's check after the run |
| «бюджетный пирог» | domain=CULINARY, cm=THE BUDGET IS A PIE TO BE SHARED, form=LEXICALISED | not ECONOMICS: the pie, not the money, carries the image (Chudinov 2001: 175) |
| «шайка олигархов» | domain=CRIME, eval=NEG | gang, not SOCIAL group |
| «стадо избирателей» | domain=ANIMALS, shift=DEPERSONIFICATION, eval=NEG | people as animals; HUSBANDRY only if someone herds them |
| «винтик системы» | domain=ENGINEERING, shift=DEPERSONIFICATION | the person is a machine part |
| «экономика вышла из кризиса» | with `Primary: exclude` → no row (STATES_ARE_LOCATIONS); with `Primary: code` → primary=STATES_ARE_LOCATIONS, domain=SPATIAL | no rich scene |
| «экономика рухнула в пропасть» | domain=GEOLOGY, eval=NEG | abyss elaborates a fall into a rich scene; not primary |
| *back in a fight with the Tories* | *fight* → domain=MILITARY, form=LEXICALISED | tie-break *fight*: generic conflict stays MILITARY; SPORTS only with match or ring lexis |
| *the people have given me strength* | *strength* → PHYS_FORCE (mental energy as physical capacity, Cameron & Maslen 2010: 106); *given* → primary `EFFECTS_ARE_TRANSFERS` (excluded by default) | |
| *like a whirlwind* (of a person) | domain=WEATHER, mode=DIRECT, marker *like* | metaphorical simile; *like her sister* is literal |
| «школа — это конвейер» | domain=MANUFACTURING, mode=INDIRECT, notes `identification` | no comparison marker, so not DIRECT (§2) |
| *a kind of safety valve* (of a street protest) | domain=ENGINEERING, mode=INDIRECT, notes `hedge` | a hedge is not a comparison marker |
| «инфляция обещаний» | domain=ECONOMICS, form=LEXICALISED, eval=NEG, notes `field term` | an economic term outside economics is coded (3.2); «инфляция» in a text about prices is home vocabulary: no row |
| «привести к убыткам» | no row | bare causation, no source scene: Test 3 is not passed (§2) |
| «министерство — оркестр, где каждый играет по своим нотам, а дирижёр ушёл обедать» | domain=MUSIC, form=NOVEL, mode=INDIRECT, notes `identification` | the author builds the scene over the clause: NOVEL by test (b) of §6 |
| «механизм власти» (in a sentence that attacks the authorities) | domain=ENGINEERING, `eval` empty | the image is neutral; the blame belongs to the sentence (§6, `eval`) |

### 9. Summary block and counts

Compute with code after `ta_locate.py fill` has passed:
```
python3 scripts/counts.py INDEX TABLE --schema CM [--units-file SCOPE.json] [--domains FILE]
                                                             # validation; sentences and rows per domain, target × domain,
                                                             # shift, eval, form, voice, primary, irony
python3 scripts/cm_summary.py INDEX TABLE [--units-file SCOPE.json] [--crosswalk CW.json] [--cluster-window 5] [--cluster-top 10] [--min-lemma 3] [--domains FILE]
                                                             # types, resonance, macro groups, density, chains, clusters;
                                                             # for CHECK BY HAND: frequent lemmas and shared words, sentences without
                                                             # rows in the densest stretches; for RELIABILITY: the domain ranking
```

```
DOMAIN PROFILE: [top domains (track B: groups) by sentences, rows beside; types; resonance (rows × types); macro groups (track B: via the crosswalk); density per 1,000 words]
CLUSTERS: [the densest stretches, as `cm_summary.py` lists them: the top tenth of five-sentence windows, each with its density as a multiple of the run's mean (the older criterion, 2 × the mean, Maslen 2010: 191, is printed for reference: a run that codes densely everywhere reaches it nowhere); what happens there; cite rows]
TARGET PROFILE: [per target: domains by sentences; which sources structure which targets; cite rows]
SHIFTS: [personification, reification, depersonification: of what, in whose voice; cite rows; link to CDA STRUCTURAL/REIFIED where both are run]
EVALUATION: [POS/NEG by target and domain; cite rows]
NOVEL METAPHORS: [NOVEL rows and allusions: which, and where they stand (salience: title, opening, ending); cite rows. No shares of `form` values: the column did not hold between runs (§11)]
CONCEPTUAL METAPHORS (track B: SYSTEMATIC METAPHORS, §4B B6): [only those supported by ≥2 distinct vehicles (lemmas) with the same target and domain, plus co-occurrence (chains or the same passage); name the evidence; state the strongest alternative reading]
PRIMARY: [only if coded: counts by code, separately]
IRONY: [share of rows with irony=yes; do the findings hold without them?]
NEW DOMAIN CANDIDATES: [candidates from notes, with rows; or None. Track B: groups added or changed since the frozen version]
RELIABILITY: [two lines copied from §11 about the earlier tests of this module, not about this run: what held between runs and models there, and what did not. A single run has no agreement figure of its own: do not report that it lacks one. Add the line on the domain ranking that `cm_summary.py` prints]
CHECK BY HAND: [(1) the lemmas, and the words shared by lemmas, with three or more rows, as listed by `cm_summary.py`: for each, a dictionary check (is the sense in the text the word's first, literal sense?) and a decision whether its domain keeps the rows; (2) the split of LEXICALISED rows into erased and conventional by dictionary, if the question needs it (§10); (3) the sentences without rows inside the densest stretches, as listed by `cm_summary.py`: missed vehicles lie next to found ones; (4) the leading target : domain pairings: read their rows, not the counts]
DESIGN CHANGES: …
OPEN QUESTIONS: …
```

**Interpretation rules** (core §9 plus): a conceptual metaphor, frame or scenario spanning rows needs more than one linguistic form motivated by the same idea and co-occurrence evidence, not consistency alone (Charteris-Black 2004: 38; Low & Todd 2010: 224–225; Musolff 2016: 15–16). Evidence for persuasive or ideological function comes from the text (distribution, voice, evaluation, salience), not from the analyst's intuition (Charteris-Black 2004: 39). Say what the metaphor does *not* transfer from its source (ibid.: 42).

Run `scripts/cm_summary.py` from this skill's folder. Do not retype it. Rows whose notes begin with `brand name` are printed apart and are not in its counts; in DOMAINS name them as names, not as evidence for a domain.

### 10. Language notes

**Russian** (Badryzlova et al. 2013; Чудинов 2001).
- **Dictionaries, after the run.** A run opens no dictionary. For the researcher's checks (§9, CHECK BY HAND): МАС (Словарь русского языка, 1981–1984) first, Ожегов–Шведова second. (1) If the sense a lemma has in the text is the dictionary's first, literal sense, its rows fail Test 1 and are dropped. (2) A LEXICALISED row whose figurative sense the dictionary marks *перен.* or lists as a separate sense is an erased metaphor; one whose sense it does not record is conventional (Baranov et al. 2004: 45).
- **A set of basic meanings.** When no single basic meaning stands out, take the group of senses that are concrete, bodily and precise; the contextual meaning must contrast with all of them (Badryzlova et al. 2013: 79). This raised agreement from κ 0.68 to 0.90 in their tests.
- **Definitions through other forms.** Russian dictionaries define deverbal nouns, participles and adverbs through their verbs, imperfectives through perfectives, passives through actives. Look up the defining word's entry for the basic meaning, but compare within the word class of the form in the text (Badryzlova et al. 2013: 79).
- **Prefixed verbs** («выжимать», «подорвать», «втянуть») are one lexical unit; the prefix's spatial sense is part of the verb's basic meaning, not a separate row.
- **Phraseologisms** («камень преткновения», «одной ногой в могиле») are one vehicle; their dictionary definition is the contextual meaning (Badryzlova et al. 2013: 83). They go through the battery like any vehicle; if they pass, `form=LEXICALISED`.
- **Instrumental of comparison** («пролетел стрелой», «стоять стеной») is a direct comparison: `mode=DIRECT`, `marker: творительный сравнения`. Other markers: как, словно, точно, будто, подобно, напоминать, похожий на. «Как бы» and «вроде» are markers only when a compared thing follows («вроде флюгера»); before a verb or an abstract phrase they are hedges («как бы оцепенел»): `INDIRECT`, `hedge` in notes.
- **Regular polysemy of motion verbs** (Чудинов 2001: 39–41): «идти вперёд», «подниматься», «падать» for social change are realisations of CHANGE_IS_MOTION and MORE_IS_UP unless co-text unfolds a journey or vehicle scene (path, crossroads, ship, crew → NAVIGATION or TRANSPORTATION).
- **Typical Russian political models** to watch (Baranov et al. 2004: 51): ВОЙНА, ИГРА, ПРЕСТУПНЫЙ МИР, ТЕАТР, СТРОИТЕЛЬСТВО, МЕХАНИЗМ, ОРГАНИЗМ/БОЛЕЗНЬ, ПУТЬ, ПОГОДА, РЕЛИГИЯ; ПЕРСОНИФИКАЦИЯ is coded here as `shift`.

**English** (Steen et al. 2010; Cameron & Maslen 2010).
- Phrasal verbs (*set up, face up to*) are one unit; prepositional verbs are two (Steen et al. 2010: 28–30).
- Delexical verbs (*make, do, have, get, take, give*) are excluded in light-verb constructions (3.4).
- Personification ambiguity (*this essay argues, furious debate*): code with `shift=PERSONIFICATION` and `uncertain=code` when a metonymic reading (the author argues) is equally available (Steen et al. 2010: 34).

### 11. Known reliability

- MIPVU, binary per word, four registers: Fleiss' κ ≈ 0.85 (EN), 0.82 (NL), with significant analyst bias (Steen et al. 2010: 161–164). These figures are inflated by the ~80% of words everyone codes as non-metaphorical; agreement on the metaphorical cases is lower.
- MIPVU on Russian: κ 0.68 without Russian rules, 0.90 with them (Badryzlova et al. 2013: 78). No figure is published for conceptual-metaphor ("deep") annotation.
- Protocol v.5.1 (expression level, LLM corpus): human confirmation of inclusion 80.0% (CI 73.9–85.0); domain κ = 0.842 on confirmed rows; form 92.5%.
- An agreement index is interpretable only with its exclusion list and with a description of how coders interacted before it was computed (Low & Todd 2010: 222).
- **This module, picture level** (three runs of one argumentative text, two models). Held in all three: the leading domain and four domains of the top five; the five main targets and their order; three of the top five target : domain pairings; which participants are personified and which depersonified; the densest stretches. Did not hold: the number of rows (78 to 124); the tail of the domain profile; the full target × domain table; `form` in its former three values (κ 0.05 and 0.13 across models; for the two values of §6 see below); the `target` of a single row (the three runs agreed on 58% of shared rows); the `uncertain` flag (κ about 0). On two further texts, one run per model each (v.3.5): the order of the main targets held on both; who is personified and who depersonified held where there were enough rows; the leading domain did not; row Jaccard 0.54 and 0.72; `form` with the two values of §6, κ 0.41 and 0.47.
- **Domain ranking in one run.** When no domain dominates, the order of domains from one run is not to be trusted: report the leading group of domains, not their order. In the tests the leader held between runs and models where it had at least 1.5 times the rows of the second domain (2.2, 2.4 and 1.75 on the argumentative text), and did not hold where it had less (1.0–1.45 on the two further texts). `cm_summary.py` prints the ratio in its last line; the threshold is fitted on these seven runs.
- **High-inference columns:** `form` (conventionality boundaries differ between speakers: Charteris-Black 2004: 19), `shift` (personification vs metonymy), `eval`, `irony`, `cm` wording. Report them separately in a reliability check. Low-inference: `domain` given the vehicle, `mode`.
- **In a reliability check** report first whether the two runs give the same picture (leading domains, order of the main targets, leading target : domain pairings, pattern of shifts, clusters), then identification agreement on vehicles (Jaccard on matched `loc` + span), then `domain`, `target`, `form`, `shift`, `eval` agreement on matched rows (core §6 scripts), and the exclusion list in force.
- **Track B** needs two checks. (1) *Application*: the second run codes the text with the frozen groups file of the first; report identification and `domain` agreement as above. (2) *Grouping*: the second run builds its own groupings independently (B2–B4); compare the two partitions of the shared lemmas with `group_agreement.py` (adjusted Rand index; Hubert & Arabie 1985) and list the best-matching group pairs. No published threshold exists for grouping agreement; the discourse-dynamics literature treats grouping as hermeneutic and checks it by discussion and record-keeping (Cameron et al. 2010: 120; Maslen 2010: 185–186). Report the figure as descriptive.

Run `scripts/group_agreement.py` from this skill's folder. Do not retype it.

### 12. References — moved to `metaphor/bibliography.md`.
