# Build the guide and offline reader

Run from the repository root with Python 3.9 or newer and Pandoc on PATH. If necessary, set the PANDOC environment variable to its executable path. The Word build also uses python-docx.

```sh
python -m pip install "python-docx>=1.1,<2"
python tools/build-docx/build.py --html reader.html --docx tools/build-docx/Lodestar-Standards.docx
python tools/build-docx/extract.py tools/build-docx/Lodestar-Standards.docx output
python tools/check.py
node --test tools/rivergate.test.js
```

Each build flag can be used alone. Pass an existing destination directory to the builder. The optional Bash wrapper still accepts a filename relative to this folder, for example `bash build.sh MyGuide.docx`. The extraction step creates separate Word copies of the leadership briefs, agency operations and records, and review forms in the output folder.

## Sources and versions

[manifest.txt](manifest.txt) sets reading order. Lines beginning with a hash and a space name groups. Each chapter has YAML frontmatter and exactly one top-level heading. The reader links to the stable frontmatter ID. Edit the Markdown, [reader template](reader.html.in), [cover metadata](metadata.yaml) or [style rules](style.py) and regenerate. Keep the generated root reader in the same change as its source.

[reference.docx](reference.docx) supplies the underlying styles. The build adds heading pagination, a linked contents page, running headers, page fields and table formatting. For future consultations a DRAFT marker takes priority over VERSION. The release workflow rejects tags that would ship a draft or mismatch VERSION.

## Print and distribution

Open the generated Word file and update all fields after pagination (Ctrl+A, F9 in Word for Windows). Check the contents and the last lines of tables. Export to PDF with heading bookmarks and document tags. Print layouts may vary with available fonts and renderer. Only distribute the generated edition. The style reference is for the build.

For the offline site, retain the relative locations of `index.html`, `reader.html`, `board.html` and `tools/rivergate.js`. Only external source and repository links require a connection.

For a proposal or release, update the fields in all four Word documents and export each
to `output/pdf/` under its matching filename. After visual inspection run
`python tools/build-docx/package.py` to populate `downloads/` and create the
offline ZIP. Include the publication copies and the generated reader in the
release commit. The tag workflow attaches those checked copies to GitHub Releases.
