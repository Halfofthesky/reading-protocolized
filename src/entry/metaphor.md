<!-- BLOCK:intake -->
**Metaphor projects.** When the metaphor module is chosen, also ask the domain-track question (closed list or project-built groupings; `metaphor/index.md`, rule 0.0) **once per project**, not per text; later texts of the project reuse the answer.
<!-- END -->

<!-- BLOCK:map -->
| which conceptual frames structure a topic; source domains; novel metaphors and allusions; personification and reification; how metaphors evaluate | Conceptual metaphor (CM): source domains (closed list) or project-built groupings, personification, evaluation | `metaphor/index.md`. For texts about AI, add the lookup pack `metaphor/lookup-ai-discourse.md` |
<!-- END -->

<!-- BLOCK:fit -->
- **Conceptual metaphor** is made for argumentative prose (speeches, essays, journalism, political and scholarly writing), where metaphor carries the argument. On fiction and poetry it gives a sketch only: say so before running it.
<!-- END -->

<!-- BLOCK:seq -->
3. Metaphor at any point; it is independent of the others. With CDA or narrative on the same text, use the shared actor IDs as metaphor targets.
<!-- END -->

<!-- BLOCK:filemap -->
| `metaphor/index.md` | when module CM is chosen (family rules and the module) |
| `metaphor/domains-md1.md` | track A; in track B, for the crosswalk to MD-1 |
| `metaphor/track-b.md` | track B |
| `metaphor/lookup-ai-discourse.md` | only for texts about AI or LLMs, when named on the Domains line |
| `metaphor/bibliography.md` | only when writing the report |
<!-- END -->

<!-- BLOCK:commands -->
| `scripts/cm_summary.py` | CM types, resonance, macro groups, density, chains, clusters, and the lists for CHECK BY HAND (§9) | `python3 scripts/cm_summary.py INDEX TABLE [--units-file SCOPE.json] [--crosswalk CW.json] [--cluster-window 5] [--min-lemma 3] [--domains FILE]` |
| `scripts/fill_groups.py` | track B: fills `domain` from the groups file by lemma (§4B, B3a) | `python3 scripts/fill_groups.py GROUPS.md TABLE [OVERRIDES.txt]` |
| `scripts/group_agreement.py` | adjusted Rand index between two track-B groupings (§11) | `python3 scripts/group_agreement.py TABLE_A TABLE_B` |
<!-- END -->

<!-- BLOCK:schemas -->
- Metaphor: `schemas/CM.json` (track B: pass the frozen groups file with `--domains`)
<!-- END -->
