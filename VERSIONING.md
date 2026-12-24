# Versioning

The published framework carries a single version number in [VERSION](VERSION), written as
`MAJOR.MINOR.PATCH`. The current release is **2.0.0**, the Second Edition.

The scheme borrows from semantic versioning, adapted for a standards document. The question
that decides which number moves is always the same: how much does this change what a program
is held to?

## MAJOR

Increment when the change alters the framework's architecture or what compliance means:

- adding or removing one of the seven standards,
- redefining the Lodestar Test,
- changing the maturity continuum's stages,
- any change that could move a program's honest self-assessment without the program changing
  its practice.

Major releases require a steward vote and a one-month comment window. They are expected to be
rare, on the order of once every few years, because adopters build their work on this and
should not be whipsawed.

## MINOR

Increment for backward-compatible additions and substantive but non-breaking edits:

- a new outcome measure,
- a new worked example or brief,
- sharpening a standard's rationale or "What a program shows" list without changing its
  meaning,
- new companion material.

A program that met version `1.1.0` still meets `1.0.0`. Minor releases need two maintainer
approvals and a one-week comment window.

## PATCH

Increment for clarifications, corrections, broken links, and wording fixes that change nothing
about what programs are held to. One maintainer approves.

## Per-file versions

Each standard file also carries its own `version` and `last_updated` in frontmatter, so a
reader can see when that specific standard last moved, independent of the framework release.
Per-file versions follow the same MAJOR.MINOR.PATCH logic scoped to that file.

## Consultation drafts

While an incompatible proposal is under review, the working tree may include a
`DRAFT` marker with a prerelease identifier. It labels the proposed text and generated
materials. The published VERSION and CITATION.cff remain unchanged. Use the
release tag to read a published edition. Record the proposal under Unreleased.

Only after the required review and decision, remove the marker, reconcile file
versions and statuses, update the release metadata, site and change history,
regenerate both editions and run the checks before tagging.

## Releases and tags

Each framework release is tagged in Git (for example, `v2.0.0`) and recorded in
[CHANGELOG.md](CHANGELOG.md). The build script stamps the version onto the generated Word
edition, so a printed copy always names the version it came from.

## Deprecation

When a standard or measure is retired, it is marked `status: deprecated` in its frontmatter
for at least one minor cycle before removal, with a note pointing to what replaces it. Nothing
disappears silently.
