"""Collect the checked Word and PDF copies and the self-contained review kit."""
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile, ZIP_DEFLATED

from build import DRAFT, HERE, ROOT, VERSION

status = "Adoption proposal" if DRAFT else "Version"

out = ROOT / "downloads"
out.mkdir(exist_ok=True)
files = []
for base in ("Lodestar-Standards", "Lodestar-Brief", "Lodestar-Review-Forms", "Lodestar-Agency"):
    folder = HERE if base == "Lodestar-Standards" else ROOT / "output"
    for source in (folder / (base + ".docx"), ROOT / "output" / "pdf" / (base + ".pdf")):
        target = out / source.name
        copyfile(source, target)
        files.append(target)

# The offline copy already includes the kit. Avoid a circular link to itself.
html = (ROOT / "index.html").read_text(encoding="utf-8")
link = '<a href="downloads/Lodestar-Review-Kit.zip" download>Download the complete kit (ZIP)</a>'
if html.count(link) != 1:
    raise ValueError("Update the offline kit link in package.py")
html = html.replace(link, '<a href="downloads/Lodestar-Standards.docx">Editable handbook (Word)</a>')
with ZipFile(out / "Lodestar-Review-Kit.zip", "w", ZIP_DEFLATED) as bundle:
    bundle.writestr("Start here.txt", f"""The Lodestar Standards for Digital Learning Quality
{status} {VERSION}
The Lodestar Collaborative, convened by Dr. Babu George

Extract all files together. Open index.html in a browser for the offline guide.
Use the Downloads section to read or print the documents. The downloads folder
contains the handbook, leadership brief, agency manual and review forms in Word and PDF.

For a meeting, start with Lodestar-Brief.pdf. In the Rivergate case, set the first
two sliders to three. Vary the third, then try the automated block. Discuss why the
finding changes. The fictional case works offline and stores no learner data.

Open board.html to save an evidence register for your planning route.
The agency manual includes governance, decision and recognition records.
Agency use requires separate establishment and adoption.
Adapt Lodestar-Review-Forms.docx in a secure institutional workspace.
Keep completed forms and learner records private.

External references require internet access. The framework grants no
accreditation or certification. Content is licensed under CC BY 4.0.
Credit the Lodestar Collaborative and identify adaptations. See LICENSE.
""")
    bundle.writestr("index.html", html)
    for path in [ROOT / "reader.html", ROOT / "board.html", ROOT / "tools/rivergate.js", ROOT / "LICENSE", *files]:
        bundle.write(path, path.relative_to(ROOT).as_posix())
