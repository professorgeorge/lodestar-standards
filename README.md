# The Lodestar Standards for Digital Learning Quality

A framework for defining, seeing, and improving the quality of digital education in the age of capable AI. Community-maintained, openly versioned, and free to adopt.

**Current version:** 1.0.0 (Founding Edition, 2026)
**License:** content under [CC BY 4.0](LICENSE); tooling under MIT (see `tools/`).
**Maintained by:** the Lodestar Collaborative ([MAINTAINERS.md](MAINTAINERS.md)).

---

## The idea in short

Quality used to be a property of the course. You could inspect a fixed shell against a checklist before a single student arrived. Capable AI has dissolved that, because the path through a course now bends to each learner, and a polished assignment no longer proves who did the thinking.

The Lodestar Standards move the definition of quality from the course to the learner. The whole framework turns on one question, the **Lodestar Test**: what can the learner still do when the tools are taken away? Seven standards put that question to work, programs locate themselves on a four-stage maturity continuum instead of passing or failing, and quality is reviewed continuously by peers rather than stamped once.

## Why it lives on GitHub

A quality framework that claims to keep pace with AI cannot be frozen in a PDF. Keeping the source in plain Markdown means every change is proposed in the open, discussed, recorded, and attributable. Anyone can read the full history, suggest an edit, or fork the framework for their own context. That is the versioned, community-driven process the framework asks of the programs it serves, applied to the framework itself.

## How the repository is organized

| Path | What lives there |
|------|------------------|
| `index.html` | The public landing page, served by GitHub Pages. |
| `standards/` | The framework itself, one file per part and per standard. |
| `handbook/` | The reviewer's handbook (how a peer review runs). |
| `instruments/` | The self-assessment worksheet programs fill in. |
| `examples/` | Worked examples that show the tools in motion. |
| `briefs/` | Short briefs aimed at specific audiences. |
| `tools/build-docx/` | Generates the formatted Word edition from the Markdown source. |
| `.github/` | Issue and pull-request templates that structure proposals. |

The Markdown under `standards/`, `handbook/`, `instruments/`, `examples/`, and `briefs/` is the **canonical source**. The Word document is a generated release artifact and is never edited directly.

## Reading order

1. [Why the Old Map No Longer Works](standards/00-preamble.md)
2. [First Principles](standards/01-first-principles.md)
3. [The Lodestar Test](standards/02-the-lodestar-test.md)
4. The seven standards: [Durable Capability](standards/03-durable-capability.md), [Integrity by Design](standards/04-integrity-by-design.md), [Partnership with AI](standards/05-partnership-with-ai.md), [The Human Core](standards/06-human-core.md), [Personalization](standards/07-personalization.md), [Governance](standards/08-governance.md), [Living Practice](standards/09-living-practice.md)
5. [Outcome Measures for the AI Era](standards/10-outcome-measures.md)
6. [How a Program Engages](standards/11-engagement-process.md)
7. [The Opportunity](standards/12-the-opportunity.md)

Companion material: the [Reviewer's Handbook](handbook/reviewers-handbook.md), the [Self-Assessment Instrument](instruments/self-assessment.md), a [worked example](examples/worked-example-rivergate.md), and the [executive brief](briefs/executive-brief.md).

## Propose a change

Read [CONTRIBUTING.md](CONTRIBUTING.md). The short version: open an issue with the matching template, or open a pull request that edits the relevant file and explains why. Every change to a standard records its rationale, so the reasoning travels with the text.

## Build the Word edition

```bash
cd tools/build-docx
./build.sh          # requires pandoc; writes Lodestar-Standards.docx
```

See [tools/build-docx/README.md](tools/build-docx/README.md) for options and styling.

## Govern and version

- How decisions get made: [GOVERNANCE.md](GOVERNANCE.md)
- How versions work: [VERSIONING.md](VERSIONING.md)
- What changed and when: [CHANGELOG.md](CHANGELOG.md)

## Cite it

Citation metadata is in [CITATION.cff](CITATION.cff). GitHub renders a "Cite this repository" button from it.

## Website

`index.html` is a self-contained landing page with no build step. Turn on GitHub Pages
(Settings → Pages → Deploy from a branch → `main` → `/root`) and it publishes at
`https://USERNAME.github.io/lodestar-standards/`. Before you do, open `index.html` and replace
`USERNAME` with your GitHub username so the links point to your repository.

