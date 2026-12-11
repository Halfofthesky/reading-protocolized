# Example lookup pack: AI / LLM research discourse

From an earlier, corpus-specific version of this protocol (v.5.1), derived from a frequency census of 23,990 legacy extraction rows (299 documents, 2023–2025). Use it as a **project lookup** (core §5) only for texts about AI or LLMs, by naming it on the design note's Domains line. It is binding for listed lemmas when in use.

**Target inventory** that goes with it (v.5.1's target codes): `MODEL` the model as entity; `TRAINING` training processes and data; `CAPABILITY` understanding, knowledge, reasoning; `BEHAVIOR` outputs and actions; `ERROR` failures; `EVALUATION` benchmarks, testing; `INTERACTION` human–model; `SAFETY` safety, alignment, control; `DEVELOPMENT` building, improving, deploying; `FIELD` the research field, AI progress at large.

**Form:** v.5.1 judged conventionality by presence in standard ML vocabulary. Its value CONVENTIONAL is written `LEXICALISED` here: the run's value for an expression in common use (§6). The split into erased and conventional is the researcher's step after the run (§10). All domains exist in MD-1.

**Brand names.** A name of a model or product (Gemini, Opus, Sol) gets a row only as a metaphorical name (index §3.4, item 5): one row per name per text, `uncertain=inclusion`, notes beginning with `brand name`, in English whatever the language of the report. `cm_summary.py` lists these rows apart and leaves them out of the domain and macro profiles, chains, density windows, lemma lists and the domain ranking: on a short text a few names can move the leader.

| Lemma | Verdict | Target | Domain | Form | Note |
|---|---|---|---|---|---|
| hallucination | IN | ERROR | PSYCHIATRY | LEXICALISED | Paradigm case |
| catastrophic forgetting | IN | ERROR | PSYCHIATRY | LEXICALISED | Amnesia/trauma framing |
| training / training data / pre-training | IN | TRAINING | PEDAGOGY | LEXICALISED |  |
| fine-tuning | IN | DEVELOPMENT | ENGINEERING | LEXICALISED | Never MUSIC (tie-break) |
| neural network | IN | MODEL | BIOLOGY | LEXICALISED |  |
| attention / attention mechanism / attention head | IN | MODEL | PSYCHOLOGY | LEXICALISED |  |
| pipeline | IN | DEVELOPMENT | ENGINEERING | LEXICALISED | Never HYDRAULICS |
| backbone (model) | IN | MODEL | MEDICINE | LEXICALISED | Anatomy |
| foundation model | IN | MODEL | ARCHITECTURE | LEXICALISED |  |
| base model | IN | MODEL | ARCHITECTURE | LEXICALISED |  |
| chain-of-thought | IN | CAPABILITY | PHYS_FORCE | LEXICALISED | Linked sequence |
| in-context learning | IN | CAPABILITY | PSYCHOLOGY | LEXICALISED | Learning as mental process; container reading → notes |
| transfer learning | IN | TRAINING | PEDAGOGY | LEXICALISED | Knowledge transfer |
| knowledge distillation | IN | TRAINING | CHEMISTRY | LEXICALISED |  |
| reinforcement learning (from human feedback) / RLHF | IN | TRAINING | PSYCHOLOGY | LEXICALISED | Behaviorist conditioning; HUSBANDRY only for explicit animal vocab |
| reward model / reward signal | IN | TRAINING | PSYCHOLOGY | LEXICALISED |  |
| emergent abilities / emergent capabilities | IN | CAPABILITY | BIOLOGY | LEXICALISED |  |
| ground truth | IN | EVALUATION | CARTOGRAPHY | LEXICALISED | Surveying origin |
| benchmark | IN | EVALUATION | CARTOGRAPHY | LEXICALISED | Surveyor's mark; lexicalization borderline — keep consistent |
| baseline | IN | EVALUATION | CARTOGRAPHY | LEXICALISED |  |
| gold standard | IN | EVALUATION | ECONOMICS | LEXICALISED |  |
| zero-shot / few-shot / one-shot | IN | CAPABILITY | PHOTOGRAPHY | LEXICALISED | Fixed; etymology contested — do not relitigate |
| black box | IN | MODEL | CONTAINER | LEXICALISED | Sealed opaque unit; alt OPTICS |
| transparency / opacity (of models) | IN | MODEL | OPTICS | LEXICALISED |  |
| explainability | IN | MODEL | OPTICS | LEXICALISED | Making visible |
| alignment | IN | SAFETY | CONTROL | LEXICALISED |  |
| guardrails | IN | SAFETY | CONTROL | LEXICALISED |  |
| steering / steerability | IN | SAFETY | CONTROL | LEXICALISED |  |
| human-in-the-loop | IN | INTERACTION | CONTROL | LEXICALISED | Control-loop image |
| feedback loop | IN | SAFETY | CONTROL | LEXICALISED |  |
| jailbreak(ing) | IN | SAFETY | LEGAL | LEXICALISED | Incarceration framing |
| adversarial attack | IN | SAFETY | MILITARY | LEXICALISED |  |
| penetration testing / red-teaming | IN | SAFETY | MILITARY | LEXICALISED |  |
| data poisoning | IN | SAFETY | CHEMISTRY | LEXICALISED |  |
| toxicity / toxic output | IN | ERROR | CHEMISTRY | LEXICALISED |  |
| harness(ing) | IN | CAPABILITY | HUSBANDRY | LEXICALISED |  |
| unleash(ing) | IN | CAPABILITY | HUSBANDRY | LEXICALISED |  |
| stochastic parrot | IN | MODEL | BIOLOGY | NOVEL | Animal mimicry; explicit-comparison contexts → form explicit |
| embedding | IN | MODEL | SPATIAL | LEXICALISED | Placement in space |
| deep learning / deep understanding | IN | MODEL / CAPABILITY | SPATIAL | LEXICALISED | Depth |
| layer (network layer) | IN | MODEL | GEOLOGY | LEXICALISED | Strata |
| frozen (parameters/weights/layers) | IN | DEVELOPMENT | THERMODYNAMICS | LEXICALISED | NOT novel |
| distillation | IN | TRAINING | CHEMISTRY | LEXICALISED |  |
| scaling law | IN | MODEL | PHYS_FORCE | LEXICALISED | Physical-law framing |
| robust / robustness | IN | MODEL | PHYS_FORCE | LEXICALISED |  |
| bottleneck | IN | DEVELOPMENT | HYDRAULICS | LEXICALISED |  |
| downstream / upstream (tasks) | IN | DEVELOPMENT | HYDRAULICS | LEXICALISED |  |
| context window | IN | MODEL | CONTAINER | LEXICALISED |  |
| knowledge base | IN | CAPABILITY | LIBRARY | LEXICALISED |  |
| retrieval-augmented generation / retrieval | IN | CAPABILITY | LIBRARY | LEXICALISED |  |
| memory footprint / carbon footprint | IN | MODEL / FIELD | SPATIAL / ECOLOGY | LEXICALISED | Carbon → ECOLOGY |
| model family | IN | MODEL | BIOLOGY | LEXICALISED | Kinship |
| prompt / prompting | IN | INTERACTION | THEATER | LEXICALISED | Theatrical cue; note if judged lexicalized |
| prompt engineering | IN | INTERACTION | ENGINEERING | LEXICALISED | Head noun governs |
| bridge the gap | IN | FIELD | ARCHITECTURE | LEXICALISED |  |
| breakthrough | IN | FIELD | MILITARY | LEXICALISED | Breaching a line; alt PHYS_FORCE |
| revolution(ize) | IN | FIELD | POLITICS | LEXICALISED |  |
| democratize / democratization | IN | FIELD | POLITICS | LEXICALISED |  |
| federated learning | IN | TRAINING | POLITICS | LEXICALISED | Federation |
| sycophancy | IN | BEHAVIOR | SOCIAL | LEXICALISED |  |
| instruction following | IN | BEHAVIOR | PEDAGOGY | LEXICALISED |  |
| co-pilot | IN | INTERACTION | TRANSPORTATION | LEXICALISED |  |
| feed (the model data) | IN | TRAINING | CULINARY | LEXICALISED | Active feeding only; "feed-forward" → OUT |
| edge case | IN | EVALUATION | SPATIAL | LEXICALISED |  |
| tokenization / token (budget, cost) | IN | TRAINING | ECONOMICS | LEXICALISED | Unit-of-exchange reading; bare technical counts → OUT |
| weights (model weights) | OUT | — | — | — | Lexicalized; entailments inert |
| parameter | OUT | — | — | — | Literal (protocol's canonical exclusion) |
| state-of-the-art | OUT | — | — | — | Frozen idiom; entailments inert |
| transformer | OUT | — | — | — | Architecture proper name |
| encoder / decoder | IN | MODEL | ELECTRONICS | LEXICALISED | Encode/decode still active |
| corpus | OUT | — | — | — | Lexicalized linguistics term (home domain) |
| overfitting | OUT | — | — | — | Lexicalized statistical term; reasoning runs via memorize/generalize, not tailoring |
| feed-forward | OUT | — | — | — | Lexicalized architecture term |
| beam search / greedy decoding / nucleus sampling | OUT | — | — | — | Algorithm proper names; entailments inert |
| random seed | OUT | — | — | — | Lexicalized |
| debugging | OUT | — | — | — | Lexicalized; insect etymology inert |
| Turing test | OUT | — | — | — | Proper name |
| paradigm shift | OUT | — | — | — | Philosophy-of-science term used in home sense |
| names of models and products (Llama, Falcon, Gemini, Opus...) | IN | MODEL | per name (BIOLOGY etc.) | LEXICALISED | One row per name per document; uncertain=inclusion; notes begin with `brand name` |
