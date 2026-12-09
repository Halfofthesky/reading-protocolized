<!-- BLOCK:map -->
| whose words and thoughts are on the page and how directly they are rendered; free indirect discourse; coloured narration | Speech, thought and writing presentation (SPR) | `narrative/index.md` |
| through whose eyes, language and evaluation a passage is told; who knows what; point of view | Point of view (FOC; run after SPR) | `narrative/index.md` |
| how time is handled: what is told when, how fast, how often, by which narrating instance | Narrative time (GEN) | `narrative/index.md` |
| how a personal account, testimony, interview or memoir episode is built and where its point is made | Personal-experience narrative (LW) | `narrative/index.md` |
<!-- END -->

<!-- BLOCK:fit -->
- **Narrative modules:** SPR applies to any text that reports speech, thought or writing, news included. FOC and GEN need a narrated story world (fiction, reportage, memoir, testimony). LW needs a personal-experience narrative: on fiction or third-person news it gives odd results. GEN needs a chronology the analyst builds first; on texts with almost no temporal markers it says little.
<!-- END -->

<!-- BLOCK:seq -->
3a. Narrative family: SPR before FOC (FOC takes the phraseological and evaluative planes from SPR's voice profile); GEN after both; LW on its own. With CDA on the same text, reuse SA actor IDs as character IDs.
<!-- END -->

<!-- BLOCK:filemap -->
| `narrative/index.md` | when any narrative module is chosen (family rules) |
| `narrative/voice-profile.md` | with SPR or FOC (rule 0.5) |
| `narrative/SPR.md` | module SPR |
| `narrative/FOC.md` | module FOC |
| `narrative/GEN.md` | module GEN |
| `narrative/LW.md` | module LW |
| `narrative/bibliography.md` | only when writing the report |
<!-- END -->

<!-- BLOCK:commands -->
| `scripts/foc_types.py` | derived FOC types per section (FOC.5a) | `python3 scripts/foc_types.py INDEX FOC_TABLE --section S1=A-B [...] [--group ID=A,B] [--unit sentence]` |
| `scripts/foc_ideo.py` | derived `ideo` in first-person retrospective telling (FOC.5b) | `python3 scripts/foc_ideo.py INDEX SPR_TABLE FOC_TABLE [--narr NARR] [--write]` |
<!-- END -->

<!-- BLOCK:schemas -->
- Narrative: `schemas/SPR.json` · `schemas/FOC.json` · `schemas/GEN.json` · `schemas/LW.json`
<!-- END -->
