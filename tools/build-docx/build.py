"""Build the Word edition and offline reader from the same ordered sources."""
import argparse
import hashlib
import html
import os
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DRAFT = (ROOT / "DRAFT").exists()
VERSION = (ROOT / ("DRAFT" if DRAFT else "VERSION")).read_text().strip()
EDITION = ("Consultation draft " if DRAFT else "Version ") + VERSION


def chapters():
    group = ""
    for line in (HERE / "manifest.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            group = line[2:]
        elif line and not line.startswith("#"):
            source = (ROOT / line).read_text(encoding="utf-8")
            _, meta, body = source.split("---\n", 2)
            key = re.search(r"^id: (.+)$", meta, re.M)[1]
            title = body.strip().splitlines()[0].removeprefix("# ")
            yield group, key, title, body.strip()


def pandoc(markdown, *args):
    command = [os.getenv("PANDOC", "pandoc"), "-f", "markdown-smart-implicit_figures",
               *map(str, args)]
    return subprocess.run(command, input=markdown.encode(), check=True,
                          stdout=subprocess.PIPE).stdout.decode()


def fingerprint(items):
    content = repr((EDITION, items, (HERE / "reader.html.in").read_text(encoding="utf-8")))
    return hashlib.sha256(content.encode()).hexdigest()


def reader(items, destination):
    # Separate chapters before generating the contents, keeping stable public IDs.
    marker = "<!-- chapter -->"
    body = pandoc(("\n\n" + marker + "\n\n").join(x[3] for x in items),
                  "-t", "html5", "--wrap=none")
    parts = body.split(marker)
    assert len(parts) == len(items)
    links, sections, prev = [], [], None
    for (group, key, title, _), part in zip(items, parts):
        if group != prev:
            links.append(f"<strong>{html.escape(group)}</strong>")
            prev = group
        links.append(f'<a href="#{key}">{html.escape(title)}</a>')
        part = re.sub(r' id="[^"]+"', '', part)
        part = re.sub(r'<colgroup>.*?</colgroup>', '', part, flags=re.S)
        part = re.sub(r'</(p|table|tr|li|h[12])>', r'</\1>\n', part)
        part = part.replace('<th>', '<th scope="col">')
        part = part.replace('<table>', '<div class="scroll" tabindex="0"><table>')
        part = part.replace('</table>', '</table></div>')
        sections.append(f'<article id="{key}"><p class="label">{html.escape(group)}</p>'
                        f'{part.strip()}<a class="back" href="#contents">Contents ↑</a></article>')
    frame = (HERE / "reader.html.in").read_text(encoding="utf-8")
    output = frame.replace("@EDITION@", EDITION).replace("@LINKS@", "\n".join(links))
    output = output.replace("@SOURCE@", fingerprint(items))
    destination.write_text(output.replace("@BODY@", "\n".join(sections)), encoding="utf-8")


def word(items, destination):
    from style import format_book
    # The reference document supplies the project heading styles.
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "book.docx"
        pandoc("\n\n".join(x[3] for x in items), "--metadata-file", HERE / "metadata.yaml",
               "--metadata", "date:" + EDITION, "--reference-doc", HERE / "reference.docx",
               "-o", path)
        format_book(path, destination, EDITION, items)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docx", type=Path, help="Word file to generate")
    parser.add_argument("--html", type=Path, help="HTML reader to generate")
    args = parser.parse_args()
    if not args.docx and not args.html:
        parser.error("select --docx and/or --html with an output filename")
    items = list(chapters())
    if args.html:
        reader(items, args.html)
    if args.docx:
        word(items, args.docx)
