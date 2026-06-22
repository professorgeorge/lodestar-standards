# Building the Word edition

The Markdown under `standards/`, `handbook/`, `instruments/`, `examples/`, and `briefs/`
is the canonical source. The Word document is generated from it, so no one edits the `.docx`
by hand.

## Build it

```bash
./build.sh                 # writes Lodestar-Standards.docx
./build.sh MyName.docx     # choose the output filename
```

You need [pandoc](https://pandoc.org/installing.html) installed. The script reads the file
order from `manifest.txt`, strips each file's frontmatter, inserts page breaks between
sections, stamps the current `VERSION` onto the title, and builds a table of contents.

## House styling (optional)

Drop a `reference.docx` in this directory and the script will style the output from it.
To create a starting point you can customize in Word:

```bash
pandoc -o reference.docx --print-default-data-file reference.docx
```

Edit the styles (Title, Heading 1, Heading 2, Normal, Table) in that file, save it, and
rebuild. Suggested house styles: Georgia for body, a sans for headings, a deep navy for
heading text, and light table borders.

## Changing what goes in, or the order

Edit `manifest.txt`. Lines beginning with `#` are ignored. Paths are relative to the
repository root.
