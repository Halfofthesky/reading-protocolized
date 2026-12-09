<!-- BLOCK:map -->
| who acts, who is acted upon, who disappears; responsibility and blame | Social actor representation + transitivity (+ social action, for de-agentialised events) | `cda/index.md` |
| how the text evaluates people, things, events; whose voice it aligns with; how it opens or closes debate | Appraisal (Attitude, Engagement, Graduation) | `cda/index.md` |
| how a practice, policy or decision is justified or attacked | Legitimation | `cda/index.md` |
| how in-groups and out-groups are named and characterised; which argument patterns (topoi) recur; nationalism, migration, minorities, "enemies" | Discourse-historical approach (nomination, predication, topoi, perspectivisation, intensification/mitigation) | `cda/index.md` |
<!-- END -->

<!-- BLOCK:fit -->
- **Transitivity** needs running clauses. Bullet lists, tables, headlines-only and heavily nominal policy text give little to code; social actor analysis (which does not depend on clause grammar) carries more there.
- **Social actors** need the actors to be in the text. For a text about abstractions with no human participants, legitimation or metaphor will say more.
- **Appraisal**: inscribed attitude is reliable; invoked attitude depends on cultural knowledge and has the lowest agreement. For research use, code invoked attitude as a separate column and report its reliability separately.
- **Legitimation** needs a practice being justified. Identify the practice first; if there is none (a descriptive report, a poem), the method does not apply.
- **DHA** is built for texts with historical and political context. The text-level strategies can be coded alone; the historical layer needs context documents the user supplies. Without them, say the analysis is text-internal only.
<!-- END -->

<!-- BLOCK:seq -->
1. Descriptive modules first: transitivity, social actors, Appraisal (Engagement and Graduation before Attitude, because they rest on explicit markers).
2. Interpretive modules second: legitimation, DHA topoi, framing.
<!-- END -->

<!-- BLOCK:filemap -->
| `cda/index.md` | when any CDA module is chosen (family rules, cross-module synthesis) |
| `cda/SA.md` | module SA |
| `cda/SACT.md` | module SACT |
| `cda/TR.md` | module TR |
| `cda/AP.md` | module AP (AP-ATT and AP-ENG) |
| `cda/LG.md` | module LG |
| `cda/DHA.md` | module DHA |
| `cda/bibliography.md` | only when writing the report |
<!-- END -->

<!-- BLOCK:commands -->
| `scripts/eng_candidates.py` | the candidate list of AP-ENG: every marker of the Engagement table, every question and pair of quotation marks in scope; after the dispositions, the marker table (AP-ENG, "Candidates") | `python3 scripts/eng_candidates.py list INDEX CANDIDATES [--voice-map VOICE_MAP.json] [--units-file F]` · `python3 scripts/eng_candidates.py apply INDEX CANDIDATES MARKERS_TABLE` |
| `scripts/dha_candidates.py` | the candidate list of DHA: particles, modal and degree words, verbs and nouns of saying, quotation marks; after the dispositions, the DHA table (DHA.2, "Candidates") | `python3 scripts/dha_candidates.py list INDEX CANDIDATES [--units-file F]` · `python3 scripts/dha_candidates.py apply INDEX CANDIDATES TABLE` |
| `scripts/monogloss.py` | the full Engagement table: marker rows plus one MONOGLOSS row per unmarked authorial sentence (AP-ENG rule 9) | `python3 scripts/monogloss.py INDEX MARKERS_TABLE VOICE_MAP.json OUT` |
<!-- END -->

<!-- BLOCK:schemas -->
- CDA: `schemas/SA.json` · `schemas/SACT.json` · `schemas/TR.json` · `schemas/AP-ATT.json` · `schemas/AP-ENG.json` · `schemas/LG.json` · `schemas/DHA.json`; marker lexicons of the candidate scripts: `schemas/markers-ru.json` · `schemas/markers-en.json`
<!-- END -->
