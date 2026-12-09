# Contributing

Thank you for wanting to improve *Reading, protocolized*. There are three ways to help.

## Report a problem

Open an issue and say:

1. which version of the skill you used and with which model;
2. which module (for example, SA or CM);
3. what the skill did and what you expected, with a short excerpt of the text and the sentence numbers.

Quote only short excerpts. Do not paste whole texts that are under copyright.

## Send feedback or a language request

Write to skillsfeedback@auctor.ink.

## Propose a change

The rules of the skills are plain Markdown files in `src/`: one file per module, the common coding rules in `src/protocol/core.md`, the workflow in `src/entry/`. The seven versions are built from `src/` according to `editions.json` and stored, ready to install, in `skills/`. Do not edit `skills/`; propose changes to `src/`, and I will rebuild the versions.

Open a pull request against `src/` and describe what the change fixes, ideally with a text on which you tested it. I review every change before it goes into a release.

## Licence of contributions

By submitting a contribution you agree that it is licensed under CC BY-NC 4.0, and you grant the author of *Reading, protocolized* a perpetual, non-exclusive right to use and license your contribution under any other terms, including commercial ones. You confirm that the contribution is your own work.
