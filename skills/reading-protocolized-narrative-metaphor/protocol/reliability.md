## 6. Reliability and validation

Reliability is designed before the production run, not reconstructed afterwards.

**Phase A: pilot (gates production in research mode).**
- Select 3–5 documents stratified by the corpus's main variables (genre, period, source).
- Code each document **twice in independent fresh sessions** (same model, same skill, no shared context). If a human coder is available, one human-coded document anchors both machine runs.
- Compute agreement with the script below, per method column.

**Default thresholds** (adjust per method, and state any change in the design note):
- identification Jaccard (matched units / all units) ≥ 0.70;
- low-inference columns (grammatical categories, explicit markers): agreement ≥ 85%, Krippendorff's α ≥ 0.80;
- high-inference columns (invoked evaluation, moral evaluation, topoi, implicit agency): α ≥ 0.667 is the conventional floor for tentative conclusions (Krippendorff 2004). Report it as such; do not present such a column as settled.

**Two measures, always both.**
- **Row level** (`agreement.py`): units match when the sentences their `loc` values cover intersect (with the location index; otherwise when they share `loc`) and their spans overlap. This measures identification and coding together.
- **Sentence level** (`agreement.py` with `--index`, below): every level-0 row is projected onto the sentences its `loc` covers, and each sentence takes the value of the row covering most of it. This measures coding independently of how the coders cut units.

Where cutting units is itself part of coding (narrative segments, legitimation moves, long stretches), the row-level Jaccard can fail while codes agree: report both, and judge identification and the coding columns by the sentence level, which is then the primary metric; the row level is reference only. In one reliability check, LG row Jaccard was 0.47, mostly because the same reading was cut into different spans (44 of 98 unmatched rows), while practice κ at sentence level was 0.91. In another, GEN segments had Jaccard 0.29 while sentence-level α for level, anachrony and movement was 0.81–0.96.

**Primary codes, `alt`, tolerant identification.** Agreement is reported on the primary codes. Where rows carry `alt` (core §4), a second figure may be given beside it: a pair agrees when one run's code equals the other's code or the other's `alt` value for that column. Report it with the share of matched pairs in which a row carries `alt`, and never alone: it shows how much of the disagreement lies between two readings the rules admit, not that the runs agree. Identification is reported strict (row Jaccard) and, beside it, tolerant: rows that the matching leaves apart but that share a word in the same sentence count as one unit (boundary, split and merge differences), and a unit with rows of both runs is identified. `agreement.py` prints all these figures. SACT `agency` is reported first on a two-way code, AGENTIALISED against the other three values (`agreement.py --collapse agency=AGENTIALISED`), and on its four codes beside it.

**Rare categories.** For a column where one value dominates (a rare flag such as `hyp`, `alter`, or `freq` outside SING), α and κ collapse with one or two disagreements (prevalence effect). Report percent agreement next to α, and judge such a column by the disagreeing rows rather than by α alone.

**Convention gaps vs reading gaps.** Before revising a rule after a failed threshold, check whether the disagreements are systematic (one coder always writes X where the other writes Y). Systematic disagreement means the rule is underspecified, and the fix is a definition. Scattered disagreement means the category is hard, and the fix is examples or a merged category.

If a threshold fails: find which section of the method skill caused the divergence (read the unmatched and disagreeing rows), revise the rule, extend the lookup, and re-pilot. Production does not start until the pilot passes.

**Phase B: production.** Same model and skill version as the passing pilot.

**Phase C: second-coder check (optional, strongest claim).** An earlier coding, a second model, or a human-coded subsample serves as second coder. Rows found by one coder only become a recall checklist.

### Agreement script

Run `scripts/agreement.py` from this skill's folder. Do not retype it. Run it on two tables:
`python3 scripts/agreement.py run_a.txt run_b.txt --cols role,incl`

### Sentence-level agreement script

The same script gives the sentence level when it has the shared location index; it then reports both levels, and α and κ at the sentence level:
`python3 scripts/agreement.py run_a.txt run_b.txt --cols cat,who --index index.json --emb0` (`--emb0` restricts the sentence level to level-0 rows, for tables with embedded rows; `--level sentence` prints the sentence level only).

Limits of the script: kappa and alpha here are for two coders and nominal codes only. Matching depends on shared `loc` values, which is why the numbered text from Section 2 must be reused across runs. Empty method columns count as a category ("not applicable"); drop them from the comparison if that inflates agreement.
