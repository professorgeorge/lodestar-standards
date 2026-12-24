"""Extract meeting and field copies from a freshly built Word edition."""
from argparse import ArgumentParser
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

from build import chapters


def extract(book, folder, group, title, filename):
    doc = Document(book)
    sequence = list(chapters())
    headings = [p for p in doc.paragraphs if p.style.name == "Heading 1"]
    if [p.text for p in headings] != [entry[2] for entry in sequence]:
        raise ValueError("Build the Word edition again before extracting copies.")
    boundaries = {p._p: entry[0] for p, entry in zip(headings, sequence)}
    current = None
    body = doc._element.body
    for part in list(body):
        current = boundaries.get(part, current)
        if current not in (group if isinstance(group, tuple) else (group,)) and part.tag != qn("w:sectPr"):
            body.remove(part)
    doc.paragraphs[0].paragraph_format.page_break_before = False
    section = doc.sections[0]
    section.different_first_page_header_footer = False
    section.header.paragraphs[0].text = "LODESTAR STANDARDS     /     " + title.upper()
    doc.core_properties.title = "Lodestar Standards for Digital Learning Quality, " + title
    doc.core_properties.last_modified_by = "The Lodestar Collaborative"
    doc.save(folder / filename)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("book", type=Path)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    args.folder.mkdir(exist_ok=True, parents=True)
    extract(args.book, args.folder, "Leadership briefs", "Leadership brief",
            "Lodestar-Brief.docx")
    extract(args.book, args.folder, "Forms", "Review forms", "Lodestar-Review-Forms.docx")

    extract(args.book, args.folder, ("Agency operations", "Agency records"),
            "Agency operations and records", "Lodestar-Agency.docx")
