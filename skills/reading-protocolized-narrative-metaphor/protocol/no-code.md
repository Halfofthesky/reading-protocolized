# Working without code execution

Read this file when the environment cannot run code: no scripts, no computed counts. The rest of the protocol applies; this file says what changes.

1. **Word count at intake.** Estimate the length from the text (pages, paragraphs, a counted sample) and say that it is an estimate. Apply the 10,000-word rule of `SKILL.md`, Section 0, to the estimate; when in doubt, segment.
2. **Locations by hand.** Number the paragraphs and sentences once (core §2, item 2), save or show the numbered copy, and take every `loc` from it. Never write `?` in `loc`: nothing will fill it.
3. **Tables.** Write the pipe table directly, in the frame of core §4. Mark the head of every table `spans not verified`: no script has checked that each span occurs at its `loc`.
4. **Coverage check.** List the in-scope sentences without a row by reading, not by script (core §3, Pass 3), and say in the summary that the list was made by hand.
5. **Figures.** The report gives no figures, or marks every figure it gives `uncounted` (a tally by reading, not computed from the table). Comparisons between parts, texts or runs are stated as observations, not as shares.
6. **Reliability.** Agreement (`protocol/reliability.md`) cannot be computed. Say so at intake: the run is a quick-mode run, whatever depth is chosen.
7. **No commands for the user.** Never ask the user to run a command, a script or a notebook, and never hand over code for them to execute. If they need verified spans and computed counts, say that this needs an environment that can run code.
