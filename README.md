# The Lodestar Standards for Digital Learning Quality

**Second Edition, version 2.0.0**

Published 24 December 2026 by the Lodestar Collaborative, convened by Dr. Babu George.

[Visit the website](https://professorgeorge.github.io/lodestar-standards/) · [Read the guide](https://professorgeorge.github.io/lodestar-standards/reader.html) · [Download the review kit](https://professorgeorge.github.io/lodestar-standards/downloads/Lodestar-Review-Kit.zip)

Two learners submit the same correct forecast. One caught a duplicate transaction. The other accepted the first suggestion a tool offered. How would a reviewer tell which graduate could make the next decision?

Lodestar gives universities and accreditation teams a method for testing a specific credential promise. Observe independent judgment, examine how a learner uses or refuses AI, then change the problem and check again after a delay. Keep assistive technology and equivalent ways to demonstrate the skill. The seven standards ask whether the evidence is trustworthy and whether the institution acts responsibly.

## For a first meeting

Begin with the [three-page leadership brief](downloads/Lodestar-Brief.pdf). The [full handbook](downloads/Lodestar-Standards.pdf) includes the seven standards, 14 criteria, eight measures and a worked example. Use the [editable forms](downloads/Lodestar-Review-Forms.docx) to prepare a review.

The kit includes offline copies of the guide and interactive case. Extract the files together and open `index.html`. The fictional case stores nothing and sends no data.

| Who | Start here | Decision |
|---|---|---|
| Provost or dean | [Leadership brief](briefs/executive-brief.md) and [12-week review cycle](briefs/review-cycle.md) | Select one program outcome, approve time and set a cost ceiling. |
| Accreditation team | [Accreditation crosswalk](briefs/accreditor-brief.md) | Trace a self-study claim to student work and identify what remains outside its scope. |
| Faculty and learner partners | [The Lodestar Test](standards/02-the-lodestar-test.md) and [learner notice](instruments/learner-notice.md) | Define the judgment to observe and preserve equivalent access. |
| Reviewers | [Handbook](handbook/reviewers-handbook.md) and [practice cases](examples/calibration.md) | Calibrate independently and record disagreements before a live review. |

For a ten-minute demonstration, give the audience [Rivergate's exercise](examples/worked-example-rivergate.md). Ask whether 24 successes in 30 returning learners justify a claim about 36 eligible learners. Inspect the [evidence](examples/rivergate-record.md) and [finding](examples/rivergate-finding.md). On the site, try three successful returns, then switch on the automated block. Discuss which rule takes priority.

## Run a review

1. Read the [scope](standards/00-preamble.md), [principles](standards/01-first-principles.md) and [engagement process](standards/11-engagement-process.md). Sign the [program self-assessment](instruments/self-assessment.md) before viewing results.
2. Review [durability](standards/03-durable-capability.md), [integrity](standards/04-integrity-by-design.md), [AI partnership](standards/05-partnership-with-ai.md), [human support](standards/06-human-core.md), [personalization](standards/07-personalization.md), [governance](standards/08-governance.md) and [improvement](standards/09-living-practice.md).
3. Specify the [eight measures](standards/10-outcome-measures.md) and [missing evidence rules](handbook/evidence-rules.md) in an [evidence register](instruments/evidence-register.md).
4. Follow the [review protocol](handbook/review-protocol.md), complete separate [decision records](instruments/decision-record.md) and allow [correction and appeal](handbook/due-process.md). Keep student data and complaints out of GitHub.
5. Maintain the [program coverage record](handbook/program-review.md). A single finding cannot substantiate a whole credential.

## Evidence and governance

Read the [research rationale](standards/12-the-opportunity.md), [sources](standards/13-sources.md) and [guide to the Second Edition](REVIEW.md). Rivergate is fictional. Institutions set and justify their own targets. Lodestar reviews confer no accreditation or certification.

The [Lodestar Collaborative](MAINTAINERS.md) stewards the project. See [governance](GOVERNANCE.md), [versioning](VERSIONING.md), [change history](CHANGELOG.md) and [contribution guidance](CONTRIBUTING.md). [VERSION](VERSION) and [CITATION.cff](CITATION.cff) describe the published release. The [Founding Edition](https://github.com/professorgeorge/lodestar-standards/tree/v1.0.0) remains available for historical reference.

## Build and verify

Markdown in `standards/`, `handbook/`, `instruments/`, `examples/` and `briefs/` is canonical. Regenerate the reader after source edits. The files in `downloads/` are the publication copies. See [build instructions](tools/build-docx/README.md).

```sh
python tools/build-docx/build.py --html reader.html --docx tools/build-docx/Lodestar-Standards.docx
python tools/check.py
node --test tools/rivergate.test.js
```

The site can be served from the repository root with GitHub Pages. No remote fonts, tracking services or server-side application are required. [Content is CC BY 4.0 and tooling is MIT](LICENSE).
