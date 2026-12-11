## [Русская версия →](RELIABILITY.ru.md)

# How far you can trust the analysis: module by module

The table says, for each module, what held from run to run in my tests and what did not. You can build on the left-hand column. Treat what is in the right-hand column as provisional: before you rest an argument on it, reread the passages yourself.

| Module | What you can build on | Reread yourself |
|---|---|---|
| SA | who the text mentions most often, and how it usually names each of them: by name, by role, through a group | whether the main actor is active or more often the object of action (in one test the two runs decided this differently); whom the text pushes into the background or leaves unnamed |
| SACT | how often the text presents actions without a named agent (across the text as a whole); which practice it most often makes impersonal | the same figures for the other practices; nominalisations and passives without an agent |
| TR | which processes dominate (material, mental, verbal, relational) and who most often acts | sentences in which the actor goes unnamed; at whom or what an action is directed |
| AP, Engagement | the devices the author most often uses to respond to other views (negation, concession, modal words, references); whose words are quoted or reported; roughly, how many statements argue against another view, how many allow for it and how many ignore it altogether | other people's words given without 'according to' or a similar marker; negation in subordinate clauses and in suppositions ('if it were not for…'); irony |
| AP, Attitude | whom and what the text evaluates positively and whom negatively, where the evaluation is stated outright | whether the list of evaluations is complete; indirect evaluation; its strength |
| LG | what the text justifies and what it condemns, and what it mainly relies on: authority, moral evaluation, rational calculation or a cautionary tale | practices with almost as many justifying as condemning passages; subtypes of argument (expert authority, theoretical prediction, analogy); arguments the author cites in order to refute them |
| DHA | who is shown in a positive light and who in a negative one; which strategies occur more often and which less | which topoi dominate; which arguments make it into the coding |
| SPR | for characters whose speech and thought are rendered many times: in which form — direct, indirect or free indirect speech, or narrative report | characters whose speech is rendered only a few times; speech and thought the narrator infers |
| FOC | whose point of view the narration takes on each of Uspensky's planes, where the plane has many clear markers in the text | planes with few such markers; the phraseological plane; the ideological plane where other people's speech is retold |
| GEN | how many flashbacks and flash-forwards the text has, what share embedded narratives take up, and how scene, summary, ellipsis and pause are balanced | episode boundaries: runs divide the text differently; repeated events narrated once |
| LW | which of Labov's sections the narrative consists of, in what order they come and how many episodes it has | the devices by which the narrator evaluates events; the classification of clauses |
| CM | which source domains the text most often draws its images from, to which target domains it applies them, and where in the text metaphors are densest | single coded cases; frequent words, until a dictionary check confirms that their meaning is metaphorical |

## How it was tested

1. Each module was run at least twice on the same text in independent sessions; the runs were compared row by row and sentence by sentence.
2. SACT, TR, AP, DHA, LW and CM were compared across two models (Claude Opus 5.5 and GPT Sol 6). SA, LG, SPR, FOC and GEN were compared only between runs of Claude; how they behave on other models is not yet known.
3. The texts were Russian and English; the two-model tests of the critical discourse analysis modules ran on one Russian text, and the English negation markers of AP were tested on one short English text.
4. The tests are still small: they show how the analysis behaves on the texts tested, and on texts of another kind the results may differ. Where your argument rests on an observation, run the text twice and compare the results: the skill has a 'reliability check' mode for this.

## Figures

Two runs of a module can differ in two ways: in which passages they code, and in how they code the passages both of them found. The table gives the first as the share of rows found by both runs (Jaccard, from 0 to 1) and the second as Cohen's κ on those rows (Krippendorff's α where marked). As a rough guide, κ above 0.8 is usually read as good agreement and 0.6–0.8 as acceptable. In most modules the runs agree more on how to code than on what to code.

Agreement between runs shows that a result is stable, not that it is right: two runs, or two models, can make the same mistake.

Version 1.0 of the skill is pre-release 3.6.3; version 1.0.1 (pre-release 3.6.4) changes only how the metaphor module counts names of models and products, so the figures below hold for it too. Several modules were tested on earlier pre-releases, and their rules have changed since; the version of each test is given.

| Module | Compared | Text | Tested on | Same places found | Coded the same | Where the runs differed |
|---|---|---|---|---|---|---|
| SA | two runs of Claude Opus 5.5 | Marx, speech on free trade (Russian), part I, 92 sentences | 2.1 | 0.92 | actor κ 0.98; role κ 0.95 | whether an actor named through a relation noun is included, κ 0.47 (a rule added after the test) |
| LG | two runs of Claude Opus 5.5 | the same | 2.1 | 0.75 | practice κ 0.95; direction κ 0.92; category κ 0.79 | whether a move is the author's own or one the author cites to refute, κ 0.50 (rule changed after the test) |
| SACT | Claude Opus 5.5 and GPT Sol 6, one run each | Marx, speech on free trade (Russian) | 3.6.1 | 0.68 | human doer or none κ 0.77 (88.6% of 167 rows) | the four agency codes, κ 0.56; `abstraction`, κ 0.36; on 30 hard sentences (3.6.2) a human doer or none, κ 0.37 |
| TR | Claude Opus 5.5 and GPT Sol 6 | the same | 3.6.1 | 0.79 | process, voice, first participant κ 0.85–0.89 | the second participant's role, κ 0.65 |
| AP, Engagement | Claude Opus 5.5 and GPT Sol 6 | the same | 3.6.1 | 0.58 | markers both runs found κ 0.96 | which negations count as denials (23 rows against 11); bare sentences (38 and 54 of 105) |
| AP, Engagement (English) | Claude Opus 5.5 and GPT Sol 6 | H. C. Carey, *The Harmony of Interests* (1851), 42 sentences | 3.6.3 | 0.79 | κ 0.86 | two of nine negations; the test is small |
| AP, Attitude | Claude Opus 5.5 and GPT Sol 6 | Marx, speech on free trade (Russian) | 3.6.1 | 0.51 | polarity κ 0.86 | how evaluation is realised, its strength and its target, κ 0.41–0.63 |
| DHA | Claude Opus 5.5 and GPT Sol 6 | the same | 3.6.1 | 0.47 | positive or negative presentation κ 0.82; the order of strategies the same | the leading topos |
| SPR | two runs of Claude Sonnet 5.5 | a memoir (Russian) | 3.3 | 0.94 | form of speech presentation κ 0.91 | — |
| FOC | two runs of Claude Sonnet 5.5 | the same | 3.3 | 0.67 | temporal plane κ 0.65 | ideological plane, κ 0.51: the position of others in retold speech |
| GEN | Claude Opus and Claude Sonnet | Chekhov, "The Student" (Russian) | narrative 1 | segments 0.29 | sentence by sentence: level α 0.96, anachrony α 0.93, scene/summary α 0.81 | episode boundaries |
| LW | two runs of one model, one of another | a personal narrative (Russian) | 3.5 | 0.66 (0.96 allowing for different boundaries) | within one model: section κ 0.45, device κ 0.50 | between models: section κ 0.21 and 0.36; whether the story has one resolution or two |
| CM | three runs, two models | one argumentative text; two more texts, one run per model | 3.4–3.5 | 0.54 and 0.72 (the two further texts) | in all three runs: the leading source domain, four of the top five, the five main targets and their order | conventionality of a metaphor, κ 0.41 and 0.47; the target of a single row (58%); the number of rows (78 to 124) |
