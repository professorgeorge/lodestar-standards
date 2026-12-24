"""Check the publication, table of contents, criterion keys and offline navigation."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZipFile
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "build-docx"))
from build import DRAFT, HERE, ROOT, VERSION, chapters, fingerprint


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(read(path))
        self.close()

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if "id" in data:
            key = data["id"]
            assert key not in self.ids, f"Repeated HTML ID {key}"
            self.ids.add(key)
        for field in ("href", "src"):
            if field in data:
                self.links.append(data[field])


def check():
    items = list(chapters())
    sources = [line for line in read(HERE / "manifest.txt").splitlines()
               if line and not line.startswith("#")]
    files = {str(p.relative_to(ROOT).as_posix()) for folder in
             ("standards", "examples", "instruments", "handbook", "briefs", "agency")
             for p in (ROOT / folder).glob("*.md")}
    assert files == set(sources) and len(files) == len(sources), "Manifest mismatch"
    assert len({item[1] for item in items}) == len(items), "Duplicate chapter IDs"
    published = read("VERSION").strip()
    assert f"version: {published}" in read("CITATION.cff"), "Published citation mismatch"
    if DRAFT:
        assert re.fullmatch(r"\d+\.\d+\.\d+-draft\.\d+", VERSION) and VERSION != published
    standards = []
    for path, (_, key, title, body) in zip(sources, items):
        source = read(path)
        meta = source.split("---\n", 2)[1]
        assert len(re.findall("^# ", body, re.M)) == 1, path
        assert re.fullmatch(r"[a-z0-9-]+", key), path
        if DRAFT:
            assert "status: draft" in meta and "version: " + VERSION in meta, path
        else:
            assert "status: draft" not in meta and "-draft." not in meta, path
        if path.startswith("examples/"):
            assert "fictional: true" in meta, path
        if "type: standard\n" in meta:
            number = re.search(r"^number: (\d+)$", meta, re.M)[1]
            standards.append(int(number))
            assert title.startswith(number + ". "), path
            assert re.findall(r"^- \*\*(\d+[A-Z])\.", body, re.M) == [number+"A", number+"B"], path
    assert standards == list(range(1, 8)), "Expected seven ordered standards"
    assert re.findall(r"^\| (\d+[AB])\.", read("instruments/decision-record.md"), re.M) == [
        f"{n}{letter}" for n in standards for letter in "AB"]
    assert re.findall(r"^\| \*\*M(\d+)\.", read("standards/10-outcome-measures.md"), re.M) == [
        str(n) for n in range(1, 10)]
    pages = {name: Page(name) for name in ("index.html", "reader.html", "board.html")}
    assert fingerprint(items) in read("reader.html"), "Regenerate reader.html from Markdown"
    if not DRAFT:
        for page in [*pages, "README.md", "CITATION.cff"]:
            assert not re.search(r"consultation draft|\d+-draft\.\d+|12-week pilot", read(page), re.I), page
    else:
        for page in [*pages, "README.md"]:
            assert VERSION in read(page), page
    domains = read("agency/agency-standards.md") + read("agency/agency-safeguards.md")
    for file in [domains, read("agency/case-file.md")]:
        assert re.findall(r"^\| (A\d+)\.", file, re.M) == [f"A{i}" for i in range(1, 11)]
    matrix = read("handbook/evidence-matrix.md")
    assert re.findall(r"^\| ([1-7][AB]) ", matrix, re.M) == [
        f"{n}{letter}" for n in standards for letter in "AB"]
    with ZipFile(ROOT / "downloads/Lodestar-Review-Kit.zip") as kit:
        assert kit.testzip() is None
        for file in ("reader.html", "board.html", "tools/rivergate.js", "LICENSE"):
            assert kit.read(file).decode().splitlines() == read(file).splitlines(), file
        offline = kit.read("index.html").decode()
        assert VERSION in offline and "downloads/Lodestar-Review-Kit.zip" not in offline
        for target in re.findall(r'(?:src|href)="([^"#]+)', offline):
            assert target.startswith("https://") or target in kit.namelist(), target
        for base in ("Lodestar-Standards", "Lodestar-Brief", "Lodestar-Review-Forms", "Lodestar-Agency"):
            for ext in ("pdf", "docx"):
                file = f"downloads/{base}.{ext}"
                assert kit.read(file) == (ROOT / file).read_bytes(), file
            with ZipFile(ROOT / f"downloads/{base}.docx") as doc:
                assert VERSION.encode() in doc.read("docProps/core.xml"), base
    for _, key, _, _ in items:
        assert key in pages["reader.html"].ids, key
    for name, page in pages.items():
        assert VERSION in read(name), name
        for link in page.links:
            parsed = urlsplit(link)
            if parsed.scheme == "https":
                continue
            target = parsed.path or name
            assert not parsed.scheme and (ROOT / target).is_file(), link
            if parsed.fragment:
                assert parsed.fragment in pages[target].ids, link
    board = read("board.html")
    entries = re.findall(r"^\['([BCE]\d+)','[^']+','[^']+','([^']+)'\]", board, re.M)
    assert len(entries) == 22 and len(set(key for key, _ in entries)) == 22
    for _, ref in entries:
        assert ref in pages["reader.html"].ids, ref
    for path in list(ROOT.glob("*.md")) + [ROOT / f for f in files] + [HERE / "README.md"]:
        content = read(path)
        for target in re.findall(r"\]\(([^)]+)\)", content):
            parsed = urlsplit(target)
            if not parsed.scheme and parsed.path:
                assert (path.parent / parsed.path).exists(), f"{path.name} links to {target}"
    for name in list(pages) + ["README.md", "CHANGELOG.md", ".github/ISSUE_TEMPLATE/config.yml"]:
        assert "USERNAME" not in read(name) and "example.org/" not in read(name), name
    print(f"Verified {len(items)} chapters, 14 criteria, 9 measures, 10 agency domains and local links for {VERSION}.")


if __name__ == "__main__":
    check()
