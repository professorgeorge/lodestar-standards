# Contributing to the Lodestar Standards

This framework belongs to the community that uses it. Edits, challenges, new evidence,
and new examples are all welcome. The process below keeps the standards honest and keeps
the reasoning attached to the text.

## Two ways to contribute

**Open an issue** when you want to raise a question, propose a change, or report a
problem before drafting it yourself. Use the template that fits:

- *Propose a change to a standard* — reword, sharpen, or rethink an existing standard.
- *Propose a new outcome measure* — add or revise a measure in `standards/10-outcome-measures.md`.
- *Report a problem* — an error, an ambiguity, or a standard that misfires in practice.

**Open a pull request** when you already have a concrete edit. Edit the relevant Markdown
file directly and explain your reasoning in the pull-request description.

## What every substantive change must carry

A change to a standard, a measure, or the Lodestar Test itself is not just a wording
tweak. It changes what programs are held to. So each such change records:

1. **What changes**, in one or two plain sentences.
2. **Why**, including any evidence or field experience behind it.
3. **Who it affects**, and whether it is backward-compatible (see [VERSIONING.md](VERSIONING.md)).

The pull-request template prompts for all three. Clarifications and typo fixes do not need
this; they can go straight in.

## Writing style

The standards are written to be read by busy practitioners, not parsed by lawyers. Keep
the house style:

- Plain, concrete language. Name the specific thing rather than gesturing at it.
- No em dashes. Use commas, semicolons, parentheses, or separate sentences.
- Vary sentence length. Short sentences carry weight; do not write three of the same length in a row.
- Active voice with a real subject wherever possible.
- Each standard keeps its shape: a one-line principle, a short rationale, and a
  "What a program shows" list.

## File and frontmatter conventions

Each standard file opens with YAML frontmatter that names its `id`, `number`, `title`,
`principle`, `status`, `version`, and `last_updated`. Keep these current when you edit a
file. Tooling and the build script read them, so the fields are not decoration.

## Review

Keep all learner data, confidential case details and complaints out of issues,
pull requests and examples. Share only cleared aggregate results or invented
cases marked as fictional. Follow the institution's private reporting process
for individual concerns.

After a source edit, [rebuild and check the guide](tools/build-docx/README.md).
Use [REVIEW.md](REVIEW.md) to see the rationale for the Third Edition proposal.

A maintainer reviews every pull request against [GOVERNANCE.md](GOVERNANCE.md). Substantive
changes sit open for community comment before merge. The aim is not speed for its own sake;
it is a standard the field can trust.

## Code of conduct

Participation is governed by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Read it before you
engage.
