# Changelog

## 1.0.1 — 2026-12-11

- Conceptual metaphor, AI lookup pack (`metaphor/lookup-ai-discourse.md`): names of models and products (Gemini, Opus, Sol…) are coded with `uncertain=inclusion` and notes beginning with `brand name`. `cm_summary.py` lists these rows apart and leaves them out of the domain and macro profiles, chains, density windows, lemma lists and the domain ranking: on a short text a few names could move the leading domain and the densest stretches.
- No other module changed. The editions without the metaphor module have the same content as in 1.0.0.

Version 1.0.1 corresponds to internal build 3.6.4.

## 1.0.0 — 2026-12-09

First public release.

- Three families of methods: critical discourse analysis (SA, SACT, TR, AP, LG, DHA), narrative analysis (SPR, FOC, GEN, LW) and conceptual metaphor analysis (CM).
- Seven versions built from one source: all methods, each method on its own, and each pair of methods. Each version is released as a `.skill` file and as a `.zip` archive.
- Two modes: analysis, and a reliability check that compares two runs on the same text.
- English and Russian texts; the report is written in the language of the text analysed.
- Licence: CC BY-NC 4.0.

Version 1.0.0 corresponds to internal build 3.6.3. The earlier internal builds were not published.
