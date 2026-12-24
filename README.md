# The Lodestar Standards for Digital Learning Quality

**Third Edition proposal for adoption • 3.0.0-draft.1**

The Lodestar Collaborative, convened by Dr. Babu George

[Website](https://professorgeorge.github.io/lodestar-standards/) · [Full guide](https://professorgeorge.github.io/lodestar-standards/reader.html) · [Complete offline kit](downloads/Lodestar-Review-Kit.zip) · [Published Second Edition](https://github.com/professorgeorge/lodestar-standards/releases/tag/v2.0.0)

What can graduates independently judge, responsibly delegate, verify and safely stop as the intelligence available to them changes? How can a review team demonstrate that its answer is trustworthy?

The [five-layer system](briefs/system-map.md) connects enduring principles to seven standards, 14 criteria, nine measures, technology tests and independent oversight. The separate agency model examines ten broader quality domains. A learning finding cannot confer accreditation. No recognition, open application service or agency authority is claimed.

## Where to begin

| Team | First working session | Output |
|---|---|---|
| University | Read the [leadership brief](downloads/Lodestar-Brief.pdf) and [12-week plan](briefs/review-cycle.md). | Sign the scope and [review forms](downloads/Lodestar-Review-Forms.docx) before seeing scores. |
| Peer reviewers | Use the [evidence matrix](handbook/evidence-matrix.md), [measurement rules](handbook/validity.md), [joint attainment](handbook/joint-attainment.md) and [technology tests](handbook/technology.md). | Complete separate ratings and a scoped finding under the [review protocol](handbook/review-protocol.md). |
| Organizing board | Review the [agency manual](downloads/Lodestar-Agency.pdf), [U.S. routes](agency/recognition.md) and [adoption steps](agency/adoption.md). | Use the [interactive register](https://professorgeorge.github.io/lodestar-standards/board.html) to assign evidence and record gaps. |
| Independent evaluators | Rehearse [contested cases](examples/assurance-cases.md) and [audit the agency](agency/assurance.md). | Report decision errors, harms, costs and verified remedies. |

For the fictional Rivergate case, set the first two sliders to three. Vary the correction misses. Separate rates stay fixed while the number meeting every requirement changes. Inspect the [underlying record](examples/rivergate-record.md). Extract the whole kit and open index.html for offline use.

## Governance and consultation

Read the [transition guide](REVIEW.md), [governance model](GOVERNANCE.md), [version policy](VERSIONING.md) and [changelog](CHANGELOG.md). The working edition is identified by [DRAFT](DRAFT). VERSION and CITATION.cff identify the last released edition. When citing this proposal use its exact identifier and commit. Comment in [public issues](https://github.com/professorgeorge/lodestar-standards/issues) using examples without personal data. Never post actual case records, applications or complaints.

## Build and verify

Markdown in `standards/`, `handbook/`, `instruments/`, `examples/`, `briefs/` and `agency/` is canonical. Regenerate the reader after source edits. The files in `downloads/` are the working edition copies. See [build instructions](tools/build-docx/README.md).

```sh
python tools/build-docx/build.py --html reader.html --docx tools/build-docx/Lodestar-Standards.docx
python tools/check.py
node --test tools/rivergate.test.js
```

The site can be served from the repository root with GitHub Pages. No remote fonts, tracking services or server-side application are required. [Content is CC BY 4.0 and tooling is MIT](LICENSE).
