## Module TR — Transitivity

### TR.1 Positioning
Implements the experiential system of the clause from Halliday & Matthiessen (2014): process types, participant roles, voice, and an ergative reading for agency. Grammar-based, so it complements SA (which is meaning-based).

**Deviations:**
- Circumstances are not coded in columns, except Angle ("according to X") and Agent-like circumstances, which go into notes.
- Nominalised processes (grammatical metaphor) are coded at the congruent level when the process belongs to a practice in scope. They are unpacked to a clause, coded, and marked `clause_voice=NOMINALISED`; the unpacked form goes into notes. Other nominalisations are not coded.

### TR.2 Unit and identification
Unit: **the ranking clause** (finite or non-finite) whose process belongs to a practice in scope, or whose participants include an inventory actor. Embedded clauses are coded only if they meet the same criterion. In quick mode, code only clauses with inventory actors.

An implied participant counts as an inventory actor only when the clause grammar points to it: ellipsis of a subject named in the co-text, a first- or second-person verb form, an imperative. A deontic or impersonal clause with no such trace («С этим придётся смириться», «Нет смысла торопиться») is included only if its process belongs to a practice in scope.

### TR.3 Columns and codes
`row|loc|span|process|subtype|p1_role|p1|p2_role|p2|clause_voice|irony|uncertain|alt|notes`

| Column | Codes |
|---|---|
| `process` | `MATERIAL` · `MENTAL` · `VERBAL` · `BEHAVIOURAL` · `RELATIONAL` · `EXISTENTIAL` |
| `subtype` | MENTAL: `PERCEPTION` · `COGNITION` · `DESIDERATION` · `EMOTION`. RELATIONAL: `ATTRIBUTIVE` · `IDENTIFYING`. Otherwise empty |
| `p1_role` | first (agent-like) participant: `ACTOR` · `SENSER` · `SAYER` · `BEHAVER` · `CARRIER` · `TOKEN` · `EXISTENT` · `NONE` |
| `p1` | actor inventory ID, or a short label, or `∅` if absent from the clause |
| `p2_role` | second participant: `GOAL` · `SCOPE` · `RECIPIENT` · `CLIENT` · `PHENOMENON` · `RECEIVER` · `TARGET` · `VERBIAGE` · `ATTRIBUTE` · `VALUE` · `NONE` |
| `p2` | ID, label or `∅` |
| `clause_voice` | `OPERATIVE` · `RECEPTIVE_AGENT` · `RECEPTIVE_NO_AGENT` · `MIDDLE` · `NOMINALISED` · `NONFINITE` · `INDEF_PERSONAL` · `IMPERSONAL` |

**Process type definitions and tests:**
- **MATERIAL:** doing and happening. Test: "what did X do (to Y)?" works. Roles: Actor, Goal (affected), Scope (domain or range, not affected: "climb *the mountain*"), Recipient, Client.
- **MENTAL:** sensing. Test: can project a clause ("she *knew* that…") and takes present simple for present time in English. The Senser is construed as conscious, which is why coding inanimate Sensers matters. Roles: Senser, Phenomenon.
- **VERBAL:** saying. The Sayer need not be conscious ("the report says"). Roles: Sayer, Receiver, Verbiage, Target ("*criticised the minister*").
- **BEHAVIOURAL:** physiological and psychological behaviour (laugh, cry, stare, listen, sleep). Single participant Behaver, conscious. Borderline with MENTAL (watch/see) and MATERIAL.
- **RELATIONAL:** being and having. ATTRIBUTIVE (Carrier + Attribute: "the law is unjust") is not reversible. IDENTIFYING (Token + Value: "this law is the main instrument of repression") is reversible and defines: test by swapping the participants.
- **EXISTENTIAL:** "there is/are", "имеется", "есть", "существует". Single participant Existent.

**Voice (`clause_voice`):**
- OPERATIVE: active with an Actor/Agent in the clause.
- RECEPTIVE_AGENT: passive with a by-phrase ("by police", Russian instrumental "полицией").
- RECEPTIVE_NO_AGENT: agentless passive.
- MIDDLE: no external Agent is construed, though one could be ("the boat sank", "prices rose", "дверь открылась"). This is Halliday's ergative middle and the key agency-deleting choice that passives do not cover.
- NOMINALISED: see TR.1.
- NONFINITE: non-finite clause with an implicit subject ("having dispersed the crowd, …", деепричастный оборот).
- INDEF_PERSONAL, IMPERSONAL: Russian constructions, see TR.6.

### TR.4 Decision rules
1. **Process type by the verb in this context,** not by the lexeme in general. "She *saw* the danger" (MENTAL: PERCEPTION) vs "she *saw* to the arrangements" (MATERIAL).
2. **Mental vs behavioural:** if the clause can project ("saw that…"), MENTAL; if it cannot and is a bodily activity, BEHAVIOURAL.
3. **Verbal vs material for institutional acts** ("the court sentenced him"): the act changes the world → MATERIAL; reporting or announcing → VERBAL. Note the borderline in notes.
4. **Relational with an evaluative attribute** also feeds Appraisal; code here as RELATIONAL ATTRIBUTIVE, and code the evaluation in AP.
5. **Ergative check for agency.** For every MATERIAL clause without an Actor, ask whether an Agent is construable. If yes and there is no passive morphology → MIDDLE. If passive morphology → RECEPTIVE_NO_AGENT.
6. **Inanimate Senser** ("the system knows", "the market wants"): code MENTAL with the inanimate p1; note `inanimate senser`. This is often a finding.
7. **Structural agents as participants.** When p1 is a non-human entity acting in its own right (SA rule 8), give its inventory ID in `p1` and note `structural actor`. When a person is construed as an object of a material process in the role of a thing ("to maintain this machine called a worker"), note `reified` (SA rule 9).
8. **Absent first participant.** `p1_role` names the role the process gives its first participant, whether or not the participant appears in the clause. An agentless passive, an indefinite-personal or impersonal clause, a nominalisation or a non-finite clause with a material process takes `p1_role=ACTOR`, `p1=∅`; a verbal process takes SAYER, a mental one SENSER. Absence is shown by `p1=∅` and `clause_voice`, never by the role. `NONE` is only for a process with no first participant at all («Светает», «Темнеет»).

### TR.5 Tie-breaks

| Collision | Default |
|---|---|
| "X faced criticism" | VERBAL, from the congruent reading (others criticised X): SAYER, p1=∅, TARGET=X, `clause_voice=NOMINALISED`; note the surface form (material process with Scope) |
| "X suffered injuries" | MATERIAL, p1=X as Actor at the surface, note `congruent: X was injured (agent ∅)` |
| copular + process noun ("the decision was a mistake") | RELATIONAL ATTRIBUTIVE |
| "there were arrests" | EXISTENTIAL, Existent = "arrests"; also code the nominalised process "arrest" if in scope (`clause_voice=NOMINALISED`, ACTOR, p1=∅) |

### TR.6 Language notes

**Russian:**
- **INDEF_PERSONAL** (неопределённо-личное): 3rd person plural or past plural verb, no subject: "Его арестовали", "В городе отключили свет". Active morphology with the Actor deleted. Code p1=∅, `clause_voice=INDEF_PERSONAL`.
- **IMPERSONAL** (безличное): no nominative subject. "Его ранило осколком" (MATERIAL, p1=∅, the instrumental noun goes into notes as `instrument`); "Мне холодно" (RELATIONAL or MENTAL depending on reading); "Его не стало".
- **Passives:** short participle ("задержан", "решение принято") → RECEPTIVE_NO_AGENT, or RECEPTIVE_AGENT with an instrumental agent ("принято комиссией"). For **-ся verbs**, test whether an instrumental agent can be added naturally ("решение принимается комиссией" → passive, RECEPTIVE; "дверь открылась" → MIDDLE).
- **Dative experiencer** ("мне кажется", "ему нравится"): MENTAL, with the dative noun as Senser.
- **Нужно/надо/необходимо + infinitive:** deontic modality with no stated Actor; code the infinitive process with `p1_role` by process type (rule 8), p1=∅, clause_voice=NONFINITE, note `deontic, agent ∅`.
- **Деепричастный оборот:** NONFINITE; its implicit subject is normally the main clause subject; note when it is not.

**English:** get-passive is RECEPTIVE; "there"-clauses are EXISTENTIAL; "it is believed that…" is MENTAL with p1=∅ and RECEPTIVE_NO_AGENT (an impersonal projection, often a source-hiding device).

### TR.7 Worked examples

| Span | Coding |
|---|---|
| "Police dispersed the protesters" | MATERIAL, ACTOR=POLICE, GOAL=PROTESTERS, OPERATIVE |
| "Protesters were dispersed" | MATERIAL, ACTOR, p1=∅, GOAL=PROTESTERS, RECEPTIVE_NO_AGENT |
| "The protest ended" | MATERIAL, ACTOR=PROTEST (surface), MIDDLE; note `ergative: agent construable` |
| "Демонстрантов разогнали" | MATERIAL, ACTOR, p1=∅, GOAL=PROTESTERS, INDEF_PERSONAL |
| "The ministry believes the harvest is voluntary" | MENTAL COGNITION, SENSER=MINISTRY, PHENOMENON=projected clause |
| "The report states that…" | VERBAL, SAYER=report (note: utterance autonomisation, see SA) |
| "Forced labour is a thing of the past" | RELATIONAL ATTRIBUTIVE, CARRIER=forced labour |

### TR.8 Summary block
```
PROCESS PROFILE: [process types per actor ID as p1 and p2, in sentences with rows beside, computed (rule 0.9)]
AGENCY: [share of in-scope material clauses with p1=∅ by voice type, computed; which actors appear as Actor vs Goal]
CONSCIOUSNESS: [which entities appear as Senser or Behaver; inanimate Sensers]
DEFINITIONS: [identifying relational clauses: what is defined as what; cite rows]
CHECK BY HAND: [the value of `p1` in clauses that name no participant (`∅`, or an ID taken from the co-text): read those rows before building on the leading Actor; which clauses are coded NOMINALISED (one test run had 57 such rows, the other 29); `p2_role`. Tested with v.3.6.1 (one run each of two models, on one text): rows found by both 0.79 (row Jaccard); `process`, `clause_voice` and `p1_role` agreed well (κ 0.85–0.89), `p2_role` less (κ 0.65); the leading `p1` of material processes was the same (`∅` first in both); the voice type of clauses with `p1` = ∅ was not (NOMINALISED in one run, RECEPTIVE_NO_AGENT in the other): do not build on it. Name the rows behind each leading value so that the researcher can read them before building on the result]
DESIGN CHANGES: …
OPEN QUESTIONS: …
```

---
