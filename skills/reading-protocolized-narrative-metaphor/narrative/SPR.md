## Module SPR — Speech, thought and writing presentation

### SPR.1 Positioning

Implements the speech, writing and thought presentation scales of Semino & Short 2004 (revised from Leech & Short 1981), with their tag set and affixes (Semino & Short 2004: 49, 235–6). Adds two layers:
- the voice profile (rule 0.5), from Schmid's model of text interference (Шмид 2008: 190–8);
- for Russian, Schmid's form labels (`ru_form`) for the types that Semino & Short do not distinguish.

**Deviations and their cost:**
- Semino & Short define FIS by family resemblance, with no criterial feature (Leech & Short 2007: 264). This skill states a minimal profile condition for FI forms (SPR.5.5), so that the decision can be checked. Cost: some passages that a reader would call FIS on lexis alone fall below the condition and are coded `IS` or `N` with `alt`.
- Semino & Short tag perception as `N` (2004: 46). This skill keeps that, but records Schmid's несобственно-прямое восприятие in `ru_form`. FOC codes perception on the psychological plane in any case.
- The `who` and `next` attributes of the original annotation become the `who` column; `next` is not used, because it is recoverable from row order.

### SPR.2 Unit and identification (Pass 1)

The unit is a **stretch**: a maximal stretch of text with one presentation category, one speaker or thinker, and one set of affixes. The whole text is segmented, so narration between presentations is also a row (`N`), as in Semino & Short (2004: 32). Reporting clauses and other reporting signals are separate rows (NRS, NRT, NRW). Long stretches use the long-span form.

Pass 1 lists stretch boundaries only. Cut a new stretch where:
- the category changes;
- the speaker or thinker changes;
- an embedded presentation begins or ends (the embedded part is its own row with `emb` ≥ 1, and the outer row continues after it).

### SPR.3 Scope

Everything in the document is in scope, including epigraphs and quoted documents, which are coded as DW. A run on a long text may restrict scope to selected chapters at intake; the restriction is stated in the design note.

### SPR.4 Columns and codes

`row|loc|span|cat|who|emb|hyp|inf|topic|quote|ru_form|profile|irony|uncertain|alt|notes`

| Column | Codes | Definition and coding rule |
|---|---|---|
| `cat` | speech: `NV` `NRSA` `IS` `FIS` `DS` `FDS`; writing: `NW` `NRWA` `IW` `FIW` `DW` `FDW`; thought: `NI` `NRTA` `IT` `FIT` `DT` `FDT`; signals: `NRS` `NRW` `NRT`; `N` | See the category table below |
| `who` | character inventory ID; `NARR` for the narrator's own discourse in N rows | Whose speech, writing or thought is presented. For signals, the reported speaker. N rows with НАП, НП-восприятие or notes `coloured narration` / `free indirect perception` keep `NARR`; the character whose language or perception colours them goes in notes |
| `emb` | `0` `1` `2` `3` | Level of discoursal embedding: a presentation inside another presentation (Semino & Short 2004: 33–5). Embedding need not coincide with syntactic subordination |
| `hyp` | `h` / empty | Hypothetical: presented as not (yet) having occurred in the text world (wishes, intentions, predictions, imagined utterances). Discourse illicitly presented as fact is not `h` (Semino & Short 2004: 56–7) |
| `inf` | `i` / empty | Thought categories only: the presenter has no direct access to the thought or state (news reports, biography of others). Omniscient narration and an autobiographer's own past thoughts are not `i` (Semino & Short 2004: 55–6). Only for the narrator's (or reporter's) presentation: inside a character's retelling (`emb` ≥ 1) the retelling character's limited access is shown by `emb`, and `inf` stays empty |
| `topic` | `p` / empty | On NRSA, NRWA, NRTA: the act is given with an explicit topic but without a separate reported clause (Semino & Short 2004: 52–3) |
| `quote` | `q` / empty | A stretch in quotation marks (or italics standing for them) inside a non-direct category, including one-word quotations inside N (Semino & Short 2004: 54–5) |
| `ru_form` | `ПР` `КР-нарр` `КР-перс` `СКР` `НПР-А` `НПР-Б` `НП-восприятие` `НП-монолог` `прямая_номинация` `НАП` / empty | Russian texts only; Schmid's form label (SPR.8). Coverage: `ПР` for DS, FDS, DT, FDT, DW, FDW; `КР-нарр` by default for IS, IT, IW (`КР-перс` or `СКР` when the rules say so); FI rows `НПР-А`/`НПР-Б`; N, NI, NV, NRSA, NRTA and signals stay empty unless they are НАП, НП-восприятие or прямая номинация. Empty in English texts |
| `profile` | 8 characters from `N` `C` `0` | Rule 0.5. Required as rule 0.5 says; otherwise optional |

**The categories** (definitions after Leech & Short 2007: 255–68 and Semino & Short 2004: 43–57):

| Code | Definition | Anchor example | Boundary with nearest neighbour |
|---|---|---|---|
| `N` | Narration: no speech, thought or writing is presented. Includes perceptions | "She felt a pain in her stomach" | NI: cognitive or emotional state, not a perception |
| `NV` | Someone engages in unspecified verbal activity, or a speech event with many participants is summarised | "She talked on." "An unholy row broke out" | NRSA names the speech act |
| `NRSA` | The speech act is named; no or little content | "He promised his return." "He answered me in the fewest possible words" | IS has a separate reported clause |
| `IS` | Reporting clause + grammatically subordinated reported clause in the reporter's words; non-finite reported clauses count | "He said that he would return the following day." "She told him to go" | FIS: profile condition (SPR.5.5) |
| `FIS` | Free indirect speech: the reported content carries features of the character's text while person (and usually tense) stay those of the narrator's text | "He would come back there to see her again tomorrow" | IS: reporting signal and no character features beyond theme |
| `DS` | Quoted words + a reporting signal within the same paragraph | "'It's a very bitter atmosphere here,' said one journalist" | FDS: no quotation marks, or no speech expression in the same paragraph |
| `FDS` | DS without quotation marks and/or without a reporting signal | "'Thank you.' Louise smiled. 'That's exactly what she used to say.'" | sub-type of DS; report DS + FDS together |
| `NW` … `FDW` | As the speech scale, for writing (letters, notes, newspapers, inscriptions) | "he wrote to me frequently" (NW) | Speech scale: the original is written |
| `NI` | Narration of internal states: cognitive and emotional experience without specific thoughts. Conscious awareness not required | "For a moment she didn't know where she was." «и тотчас ему стало страшно» | N: perception. NRTA: a specific thought act |
| `NRTA` | A specific act of thinking, with or without topic | "She put to herself a series of questions" | IT has a reported clause |
| `IT`, `FIT`, `DT`, `FDT` | As the speech scale, for thought | «Он подумал, что опоздал.» (IT) | As on the speech scale |
| `NRS`, `NRW`, `NRT` | The reporting clause or other reporting signal ("according to X", "calls by X to …") | "A Scotland Yard spokesman said" | Not a scale category; see SPR.5.1 |

### SPR.5 Decision rules

1. **Reporting signals** (Semino & Short 2004: 38–9). A stretch is NRS, NRW or NRT only if:
   - (a) it is in the same sentence as the reported stretch;
   - (b) it contains an expression that, in context, primarily refers to speech, writing or thought;
   - (c) where the reported stretch is not (free) direct, the reported stretch is at least one clause, finite or non-finite.

   A noun such as "calls" with no reported clause ("more calls for tighter gun laws") makes the stretch NRSA. A "turn-over" (a small action before a quotation: "She turns to me, 'What do you think?'") is `N` with note `functions as NRS`.
2. **NV vs NRSA.** If you can say what kind of speech act was performed (promise, warn, ask, blame), code NRSA. Otherwise NV. Cries and screams with no words → `NV` with `uncertain=inclusion`, `alt=cat=N` (Semino & Short 2004: 193).
3. **NRSA + topic vs IS.** IS requires a separate, grammatically subordinated reported clause. A speech act plus a nominal topic ("warned of the dangers of Britain being left behind") is NRSA with `topic=p`, however long (Semino & Short 2004: 52–3, 194).
4. **NI vs N.** States of knowing, feeling, emotion, disorientation → NI. Sensory perception → N. Perception given in the character's language or evaluation can be Schmid's несобственно-прямое восприятие; then it is `cat=N`, `ru_form=НП-восприятие` (Russian) or a note `free indirect perception` (English), with the profile filled. FOC codes it as `psy=INT:<ID>`.
5. **Free indirect forms (FIS, FIT, FIW).** Code FI only if all four hold:
   - (a) no reporting signal that grammatically subordinates the stretch (otherwise IS/IT/IW, rule 7). A signal without subordination does not block FI: a parenthetical ("Oh, how extraordinarily nice workmen were, she thought"; «…, думал он»), or a colon. Profile position 3 decides: `C` (the character's 1st or 2nd person) → FDT/FDS; `N` or `0` → FI with note `signal: parenthetical` (or `colon`). The signal is its own NRS/NRT row;
   - (b) no quotation marks, italics or мол/дескать/-де marking it as another's words (otherwise rule 6);
   - (c) profile position 3 (person) is `N` or `0`;
   - (d) profile positions 1 (theme) and 2 (evaluation) are both `C`, or one is `C` and at least two of positions 5–8 are `C`.

   If (a)–(c) hold and at least one of positions 1–2 is `C` (the stretch is an FI candidate), but (d) fails, code `N` with `alt=cat=FIS` (or FIT) and `uncertain=code`. A stretch with no `C` in positions 1–2 is plain N and needs no `alt`. The FI tie with IS is the most frequent ambiguity in Semino & Short's corpus (IS-FIS 146 of 885 portmanteaus; 2004: 184–5) and the most fluid boundary on all three scales (p. 198). Use `alt` freely here.
6. **Marked words of another inside narration or indirect forms.**
   - Single words or phrases in quotation marks or italics inside N → `N` with `quote=q` (Semino & Short's Nq); in Russian `ru_form=прямая_номинация` (Шмид 2008: 206–7).
   - Inside IS → `IS` with `quote=q`.
   - In Russian, IS that breaks indirect-speech norms → `IS`, `ru_form=СКР`, with the variant named in notes (Шмид 2008: 209–11):
     - (а) interjections;
     - (б) a subordinator plus an interrogative («что почему…»);
     - (в) 1st/2nd person forms of the original speech;
     - (г) прямая номинация;
     - (д–ж) a switch to direct speech marked by quotation marks or by мол/дескать/-де.
7. **Indirect forms with personal colouring.** A reporting signal plus subordinated content that carries the character's lexis, syntax or deixis ("He said he must persuade Billy-Boy … with a bloody great splash"; Leech & Short 2007: 264–5). Code `IS`/`IT` with `alt=cat=FIS`. In Russian, set `ru_form=КР-перс` (all features except person point to the character; Шмид 2008: 209).

   The opposite case, a narratorial paraphrase (only theme and evaluation point to the character), is `ru_form=КР-нарр`.
8. **Coloured narration (НАП).** The narrator's own description or narration takes on a character's (or the character's milieu's) words and evaluations, while the theme remains the narrator's: profile position 1 is `N`, and positions 2 and/or 7 are `C`. Code `N`; `ru_form=НАП` in Russian, note `coloured narration` in English. The diagnostic against FI is the theme: theme ⇒ character in НПР, theme ⇒ narrator in НАП (Шмид 2008: 221). НАП can precede the appearance of the character whose language it borrows (Чехов, «Студент»; Шмид 2008: 221).
9. **DS / FDS** (Semino & Short 2004: 195–6):
   - `DS`: quotation marks + a reporting signal with a speech expression, adjacent within the same paragraph.
   - `DS` with `alt=cat=FDS`: the same, but a paragraph boundary separates signal and quotation.
   - `FDS`: no quotation marks; or quotation marks with no speech expression before or after in the same paragraph. "Louise smiled." does not count as a signal even when it identifies the speaker.
   - The same rules apply to writing and thought. For writing, italics or capitals can replace quotation marks. Thought is often unmarked: FDT is a variant of DT.
10. **Embedding.** Presentation inside presentation gets its own row with `emb` = the level, and the outer row continues. An NRSA noun phrase inside DS ("Mutual apologies between the two captains") is an embedded row even though there is no clausal embedding (Semino & Short 2004: 35).
11. **Speaker unknown.** `who=UNKNOWN` with a note; never guess. Collective or indefinite speakers ("people said", «говорили») get an inventory ID (`PEOPLE`) and `NV` or `NRSA` as the case may be.
12. **Imagined speech** attributed to a face, a smile or a silent person ("their smile seemed to say", "said that sleeping face"): code the category the form shows (DS, FDS), `hyp=h`, `who` = the person whose face it is, note `projection of <ID>` (the imagining character). FOC records the imagining character's `emb`.
13. **Singing and reading aloud.** Sung words are on the speech scale (DS/FDS), note `sung`. Written words read aloud are on the writing scale (DW/FDW), embedded (`emb` ≥ 1) when they occur inside a speech row.
14. **Insertions inside a level-0 stretch.** When narration or a signal interrupts a level-0 stretch, split the outer stretch into rows on either side of the insertion. Rows at the same level never overlap, or words are counted twice. Overlap is allowed only for embedded rows (`emb` ≥ 1).

### SPR.6 Tie-break table

| Collision | Default | Exception |
|---|---|---|
| IS vs FIS | IS if a reporting signal subordinates the content | Rule 7: `alt=cat=FIS` when the content carries character lexis or syntax |
| FI vs FDT/FDS with a parenthetical or colon signal | Profile position 3: `C` → FDT/FDS; `N` or `0` → FI | Rule 5(a) |
| N vs FIT | N unless rule 5(d) holds | `alt=cat=FIT` when rule 5(a)–(c) hold |
| N vs NI | NI for states, N for perceptions | Perception in the character's language → rule 4 |
| NRSA vs IS | NRSA + `topic` if there is no separate reported clause | Non-finite reported clause ("told him to go") → IS |
| DS vs FDS | DS if quotation marks and a speech signal are in the same paragraph | Paragraph boundary → DS + `alt=cat=FDS` |
| FI vs НАП | НАП if the theme is the narrator's | — |
| Inferred vs direct-access thought | `i` in non-fiction about others | First-person narrators about their own past: not `i` |

### SPR.7 Hard cases documented in the literature

- **Ambiguity is data.** Semino & Short tagged 9.3% of presentation stretches as ambiguous and believe the real share is higher (2004: 182–3). Ambiguities between non-adjacent categories (N/FIT, IS/IW) concern the interpretation of the text world; ambiguities between adjacent categories (IS/FIS, IT/FIT, N/NI) concern category boundaries (p. 183). Report the two kinds separately.
- **The faithfulness of DS** is a convention: DS claims the exact words, IS only the content (Leech & Short 2007: 257). DW claims faithfulness more strongly than DS (Semino & Short 2004: 47–8, 50). The thought scale has no anterior discourse at all and is only analogous (p. 50).
- **Direction of irony.** FIS tends to distance the reader from the character, and FIT to bring them closer (Leech & Short 2007: 276). These tendencies are not codes (rule 0.7).
- **FIS in 1st-person and present-tense narration.** Person and tense must fit the primary narration, not indirect speech as such (Leech & Short 2007: 262–4): "Yes, I would devote all my life to the child's welfare" (Lolita) is FIS.
- **Quotation marks placed "illegitimately"**: quoted text that refers to its own speaker in the 3rd person is free indirect, not direct (Pushkin's «Полтава», Падучева 1996: 340–1). Code FI and note it.

### SPR.8 Language notes

**Russian:**
- **No tense backshift in indirect speech.** «Он сказал: „Я болею“» becomes «Он сказал, что он болеет»: only the interpretation of the tense changes, from deictic to relative to the reported speaker (Падучева 1996: 340; Шмид 2008: 208). Tense is therefore no evidence for IS vs FIS in Russian. Use person, deixis, lexis and syntax.
- **Profile position 4 in Russian FI:** present or future tense inside past narration (НПР-А: «Это ужасный Крестьян Иванович!») = `C`; narrative past (НПР-Б) = `N`, even where the character's own thought would also be in the past. Generic present («были, есть и будут») inside a character's thought = `C`.
- **Positions 7 and 8 in Russian:** `C` for lexis only when the word stands out against the narrator's baseline (colloquial, evaluative, diminutive, the character's naming: «Саша» vs «Александр Иванович»), not for vocabulary the narrator also uses. `C` for syntax only for features listed in the profile table (exclamation, question, ellipsis, dash-broken or colloquial order, repetition), not for ordinary literary syntax.
- **НПР types** (Шмид 2008: 215–6):
  - **тип А:** the character's tense («Это не Крестьян Иванович! … Это ужасный Крестьян Иванович!»), profile position 4 = `C`;
  - **тип Б:** narrative past («Все было так натурально!»), position 4 = `N` or `0`.

  Both are common and alternate inside one passage. `ru_form` takes `НПР-А` or `НПР-Б`; a stretch that alternates is split.
- **Particles «мол», «дескать», «-де»** mark another's speech explicitly. A stretch with them is never НПР (Шмид 2008: 213). See rule 6 and rule 0.7.
- **Egocentric elements** are the main evidence for profile positions 2, 5, 6 and 7 (Падучева 1996: 261–2):
  - parenthetical «кажется», «видно», «конечно»;
  - weakly indefinite pronouns («одна полячка»);
  - presuppositions of «но», «даже», «уже»;
  - speaker-anchored nominations («сестра»);
  - evaluative naming.

  In free indirect forms these are interpreted relative to the character (p. 337).
- **First-person narration:** НПР is possible; person and usually lexis are neutralised, so theme and evaluation decide (Шмид 2008: 219; Тургенев, «Ася»).

**English:**
- Backshift and deictic shift are the textbook cues for IS. FIS keeps the narrator's tense and person but can carry "near" deictics ("tomorrow", "now", "here") and the character's lexis and punctuation (Leech & Short 2007: 261–6).
- A single lexical or graphological feature can make an otherwise indirect sentence free indirect ("He said that the bloody train had been late"; "He told her to leave him alone!"; Leech & Short 2007: 266). Under rule 5 this is `IS` with `alt=cat=FIS` unless the profile condition is met.

**False friends between the grammars:** English *would* + infinitive is the free indirect future-in-the-past. In Russian, the free indirect future keeps «будет» / the perfective future. Translations shift the cue; see rule 0.9.

### SPR.9 Worked examples

| Span | Code | Why this | Why not the neighbour |
|---|---|---|---|
| "She talked on." | NV | Verbal activity, no speech act | Not NRSA: no act named |
| "Mr Major warned yesterday of the dangers of Britain being left behind" | NRSA, `topic=p` | Act + nominal topic | Not IS: no separate reported clause |
| "He said the Bosnian situation was 'a disastrous, humiliating affair'." | NRS + IS, `quote=q` | Reporting clause + reported clause with a quoted phrase | Not DS: the quotation is inside a subordinate clause |
| «…стены которой были „под мрамор“» | N, `quote=q`, `ru_form=прямая_номинация` | A single quoted nomination inside narration | Not НПР: graphically marked |
| «Устинья Федоровна… причитала, что загоняли у ней жильца, как цыпленка, и что сгубили его „все те же злые насмешники“» | IS, `quote=q`, `ru_form=СКР` (variant г) | Reporting signal; a quoted nomination breaks the norm of КР | Not НПР: introducing clause present |
| «Все было так натурально! И было отчего сокрушаться, бить такую тревогу!» | FIT, `ru_form=НПР-Б`, profile `CCN0CCC0` | No signal, no marking; person = narrator's; theme, evaluation, function, lexis = character's | Not НАП: the theme is the character's preoccupation |
| «Погода вначале была хорошая, тихая… Запахло зимой.» (Чехов, «Студент») | N, `ru_form=НАП`, `alt=cat=FIT` | Narration infected by the character's perception and evaluation before the character appears; theme = narrator's | Not FIT: no presented thought, theme is the narrator's description (Шмид 2008: 221) |
| "'Thank you,' said Honor Klein. 'Now would you mind helping me stack these boxes on top of each other?'" | DS + NRS + DS | Quotation marks + speech signal in the same paragraph, across a sentence boundary | Not FDS: the signal is in the same paragraph (Semino & Short 2004: 195) |
| "Mrs Thatcher thought the prisoners deserved to die." | NRT `inf=i` + IT `inf=i` | Thought attributed without direct access (press) | Not plain IT: the reporter cannot know |
| "Labour will argue that if the Tories ever gain a large enough majority…" | NRS `hyp=h` + IS `hyp=h` | Predicted speech | Not plain IS: the act has not occurred |

### SPR.10 Summary block

```
CATEGORY PROFILE: [word shares per cat and scale (primary), and sentences containing each cat with rows beside, computed (0.10); DS+FDS reported together]
BY SECTION: [per section of the design note: share of DS+FDS, share of thought categories, FI words of the focal character(s), with and without irony rows, computed]
VOICES: [per who: categories used for this character; who is given DS vs only NRSA/NV; who gets thought presentation at all; cite rows]
FREE INDIRECT AND COLOURED NARRATION: [FI rows and НАП rows; whose; profile features that carry them (computed per position); type А/Б for Russian]
AMBIGUITY: [sentences with alt rows, rows beside; adjacent-category vs non-adjacent-category ambiguities, computed]
INFERRED AND HYPOTHETICAL: [i and h rows; whose minds are claimed without access]
IRONY: [share with irony=yes; findings without them]
CHECK BY HAND: [rows with `inf` or `hyp`, and the categories of a `who` with few rows: read the rows, do not report their shares]
DESIGN CHANGES: …
OPEN QUESTIONS: …
```

### SPR.11 Known reliability

Semino & Short report no agreement statistic. Their tagging was one coder's pass, checked by two or three others and settled in team meetings (2004: 26–7, 39). No figures for Schmid's features exist in the sources used.

| Inference level | Columns | Threshold |
|---|---|---|
| low | `cat` for DS, NRS/NRW/NRT, NRSA, NV; `quote`; `emb`; `hyp` | ≥ 85% / α ≥ 0.80 |
| high | `cat` for FIS/FIT/FIW, NI vs N, IS vs FIS; `ru_form`; profile positions 1, 2 and 7 | α ≥ 0.667 |

Agreement on `profile` is computed per position, so that disagreement can be traced to a feature.

### SPR.12 References — moved to `narrative/bibliography.md`.

---
