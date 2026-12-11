## [Русская версия →](README.ru.md)

# Reading, protocolized

**Skills for traceable, LLM-assisted CDA, conceptual metaphor and narrative analysis.**

Version 1.0.1, 11 December 2026.

## Overview

*Reading, protocolized* is a set of skills that let you analyse a text with an LLM by any of three methods: critical discourse analysis (CDA), narrative analysis and conceptual metaphor analysis (CMA). Together they show what a text justifies and what it condemns, whom it brings on stage and whom it leaves offstage, how its story is built, and through which images it speaks of time, money, conflict, power and the like. These three methods were chosen for the first release because each defines its categories tightly enough that assigning a passage to one rests on explicit features. The coding can therefore be checked against the text, and separate runs can be meaningfully compared.

## Who it is for

The skills are meant for researchers who need to describe a text, or a group of texts, systematically, matching each observation to the source. In media studies and propaganda analysis, these methods are used to examine how social actors and actions are represented, how practices are legitimated, and which discursive strategies are at work in news, speeches or official documents. In literary studies, the objects of analysis are speech and thought presentation, the organisation of point of view and narrative time in fiction. In sociology and oral history, they are the structure of personal narrative and the ways participants in events are named (in interviews and memoirs). In political linguistics and the history of ideas, the analysis turns to the conceptual metaphors through which a text describes, for instance, the economy, the state, science or technology.

This README does not explain the methods themselves: I assume you know them. The literature for each method is collected in [BIBLIOGRAPHY](BIBLIOGRAPHY.md). The methods are set out in full — category definitions, coding rules and the sequence of steps for each module — in the skill's own files: in the folders `cda/`, `narrative/` and `metaphor/` (one file per module); the general coding rules are in `protocol/core.md`, and the workflow is in `SKILL.md`. These are ordinary Markdown files written in natural language (English): open these files to read the full instructions the skills follow.¹

The skills require no special technical knowledge: everything happens in an ordinary conversation with the model.

¹ Where necessary, you can adapt the instructions to your task: discuss it with the model you use for the analysis.

## Outcome

The skill draws a map of the text. The map shows which devices dominate, whom or what they attach to, and where in the text they cluster most densely: for example, in which actions the agent goes unmentioned, who is named and who is dissolved into group membership ('migrants', 'the authorities', 'science'), and from which source domains the metaphors are drawn. The skill analyses the text and draws conclusions, showing what each conclusion rests on. These are, however, conclusions from a first reading: the final interpretation is yours.

The result is a report on the analysis: the research question, the methods chosen and the main observations, each backed by quotations from the source. The summary for each module ends with a `CHECK BY HAND` line, which lists what you should reread in the text yourself to decide whether to build on the conclusion. The report comes with tables that match each coded passage to a quotation from the source and a sentence number. Any specific figure in the report can thus be checked: you can see how it was arrived at.

## Installation

Each version of the skill is released in two forms: a `.zip` archive and a `.skill` file.

**The simplest way:** drag the `.zip` into a chat window with Claude, GPT, Gemini or another model and type: 'Install this skill.'²

**Or install the `.skill` file the usual way:**

| Where | How |
|---|---|
| Claude (web and apps) | Customize → Skills → '+' → Create skill → Upload a skill; in the updated interface, Plugins → Add → Upload plugin |
| Claude Code | unzip the archive into `~/.claude/skills/` (on Windows, `C:\Users\<name>\.claude\skills\`): this creates a folder named after the skill (for example, `reading-protocolized`) with `SKILL.md` and the rest of its files |
| Codex (OpenAI) | unzip the archive into `~/.agents/skills/` (on Windows, `C:\Users\<name>\.agents\skills\`): this creates a folder named after the skill (for example, `reading-protocolized`) with `SKILL.md` and the rest of its files. Codex finds the skill by itself; if it doesn't, restart Codex. Or type `$skill-installer` in Codex and ask it to install the skill from `https://github.com/Halfofthesky/reading-protocolized/tree/main/skills/reading-protocolized` (for another version, replace the last part of the address with its name) |
| Gemini (web and apps) | Customize (if you don't see it, click More first) → Skills → Create → Upload → choose the `.zip` → check the description and instructions → Create |

If the upload window does not accept a `.skill` file, upload the same skill as a `.zip`.

If the model does not install the skill, tell it: 'Unzip this archive and follow the instructions in SKILL.md.' The skill then works within that one conversation. Bear in mind that this way you may run into limits on context size.

² The skill needs code execution, which most apps have switched on by default. Without it, the skill runs in a reduced form.

## Models and token use

I recommend models no weaker than Claude Opus, GPT Sol or Gemini 4 Neon. Analysing long texts, and corpora all the more, can use a great many tokens, especially in research mode (I am working on it).

## Versions

| File | Methods | .zip | .skill |
|---|---|---|---|
| `reading-protocolized` | all methods | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized.zip) | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized.skill) |
| `reading-protocolized-cda` | critical discourse analysis (CDA) | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-cda.zip) | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-cda.skill) |
| `reading-protocolized-narrative` | narrative analysis | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-narrative.zip) | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-narrative.skill) |
| `reading-protocolized-metaphor` | conceptual metaphor analysis (CMA) | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-metaphor.zip) | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-metaphor.skill) |
| `reading-protocolized-cda-narrative` | narrative and critical discourse analysis | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-cda-narrative.zip) | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-cda-narrative.skill) |
| `reading-protocolized-cda-metaphor` | critical discourse analysis and conceptual metaphor analysis | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-cda-metaphor.zip) | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-cda-metaphor.skill) |
| `reading-protocolized-narrative-metaphor` | narrative analysis and conceptual metaphor analysis | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-narrative-metaphor.zip) | [download](https://github.com/Halfofthesky/reading-protocolized/releases/latest/download/reading-protocolized-narrative-metaphor.skill) |

## Getting started

Open a new chat, attach the file with the text or paste the text into the message box, and type a request, for example: 'Analyse this speech using critical discourse analysis' (or '…using narrative analysis', '…using conceptual metaphor analysis'). The skill first asks:

1. what you want to find out: it offers a few tentative research questions; you can pick one or frame your own;
2. how detailed the analysis should be: quick or research;
3. for a text of more than 10,000 words, which part of it to code.

It then shows a short plan of the analysis and, once you agree, codes the text and delivers the report.

**If the text is a translation, the object of analysis is the translation, not the original.** Word choice, grammar and the markers of the author's stance in a translated text belong to the translator as much as to the author. The skill asks at the outset whether the original is available, and a report on a translation says in its first sentence that it describes the translation.

## The methods

### Critical discourse analysis (CDA)

| Module | What it codes | Based on |
|---|---|---|
| SA | how social actors are named (by name, by role, by group), who is included in the text and who is excluded | van Leeuwen |
| SACT | how social action is represented: whether the agent is named | van Leeuwen |
| TR | transitivity: process types and their participants | Halliday and Matthiessen |
| AP | evaluation (Attitude) and dialogic positioning towards other voices (Engagement) | Martin and White |
| LG | legitimation and delegitimation: how the text justifies some practices and condemns others | van Leeuwen |
| DHA | discursive strategies and topoi | Reisigl and Wodak |

Suited to speeches, commentary, news, documents and interviews.

### Narrative analysis

| Module | What it codes | Based on |
|---|---|---|
| SPR | speech, thought and writing presentation: direct, indirect and free indirect speech, narrative report | Leech and Short; Semino and Short |
| FOC | point of view on Uspensky's planes: ideology, phraseology, space and time, psychology | Uspensky; Schmid |
| GEN | narrative time: order, duration, frequency, narrative levels | Genette |
| LW | narrative structure after Labov: orientation, complicating action, evaluation, resolution, coda | Labov and Waletzky |

Suited to fiction, reportage, testimony — any text that tells a story. LW is designed for recollections, spoken and written: interviews, testimonies, memoirs.

### Conceptual metaphor analysis (CMA)

| Module | What it codes | Based on |
|---|---|---|
| CM | conceptual metaphors: the source domain (where the image comes from: war, illness, a journey), the target domain (what is really being talked about: politics, the economy, time) and evaluation | Lakoff and Johnson; Kövecses; Steen et al. (MIPVU) |

Designed for non-fiction: scholarly and political texts, essays, commentary. Of very limited use for fiction.

The literature for all three methods is in [BIBLIOGRAPHY](BIBLIOGRAPHY.md).

## How far you can trust the analysis

On the texts tested, all three methods in most cases give a stable overall picture: rerun, the main findings hold. Details — rare phenomena, episode boundaries, single cases, implied meanings — need separate attention and checking. For a more detailed picture of reliability, module by module, see [RELIABILITY](RELIABILITY.md).

## Languages

English and Russian only, for now. Write to me at skillsfeedback@auctor.ink and tell me which languages you think should come first. By default, the report is written in the language of the text analysed.

## Licence and citation

*Reading, protocolized* © 2026 Yury Sorochkin. It is licensed under CC BY-NC 4.0 (Creative Commons Attribution-NonCommercial 4.0 International; the full text is in `LICENSE`): you may use, share and adapt it for non-commercial purposes, with attribution. The reports and tables you produce with it are yours. For commercial use, write to halfofthesky@gmail.com.

To cite: Sorochkin, Y. (2026). *Reading, protocolized: Skills for traceable, LLM-assisted CDA, conceptual metaphor and narrative analysis* (Version 1.0.1). https://github.com/Halfofthesky/reading-protocolized

---

*Reading, protocolized.* _Distant Close Reading: How Texts Work_
