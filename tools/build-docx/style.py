"""Apply Lodestar's house styles and create a linked contents page in the DOCX."""
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

NAVY, GOLD, TEAL = "142941", "845623", "006362"


def element(tag, **attrs):
    node = OxmlElement("w:" + tag)
    for attr, value in attrs.items():
        node.set(qn("w:" + attr), str(value))
    return node


def field(p, code):
    p._p.append(element("fldSimple", instr=code))


def font(style, face, size, color):
    style.font.name = face
    style.font.size = Pt(size)
    style.font.color.rgb = RGBColor.from_string(color)
    props = style.element.get_or_add_rPr().rFonts
    for name in ("asciiTheme", "hAnsiTheme"):
        props.attrib.pop(qn("w:" + name), None)


def format_book(source, dest, edition, items):
    doc = Document(source)
    section = doc.sections[0]
    section.page_width, section.page_height = Inches(8.5), Inches(11)
    section.left_margin = section.right_margin = Inches(.95)
    section.top_margin = section.bottom_margin = Inches(.94)
    section.header_distance = section.footer_distance = Inches(.49)
    section.different_first_page_header_footer = True
    styles = doc.styles
    font(styles["Normal"], "Georgia", 11, NAVY)
    for name in ("Normal", "Body Text", "First Paragraph", "Compact", "Block Text"):
        if name in styles:
            fmt = styles[name].paragraph_format
            fmt.space_before, fmt.space_after, fmt.line_spacing = Pt(0), Pt(6), 1.09
    for name, size, color in (("Heading 1", 21, NAVY), ("Heading 2", 13, TEAL)):
        s = next(style for style in styles if style.name == name)
        font(s, "Arial", size, color)
        s.paragraph_format.keep_with_next = True
        s.paragraph_format.space_before = Pt(10 if size == 13 else 0)
        s.paragraph_format.space_after = Pt(6 if size == 13 else 15)
    if "Hyperlink" in styles:
        styles["Hyperlink"].font.color.rgb = RGBColor.from_string(TEAL)
        styles["Hyperlink"].font.underline = True
    for name, size, color in (("Book mark", 9, GOLD), ("Book contents", 10, NAVY),
                              ("Book cell", 10.5, NAVY), ("Book byline", 13, NAVY)):
        style = styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = styles["Normal"]
        font(style, "Arial", size, color)
        pf = style.paragraph_format
        pf.space_before, pf.space_after, pf.line_spacing = Pt(0), Pt(2.5), 1.03
    styles["Book mark"].font.bold = True
    styles["Book contents"].paragraph_format.tab_stops.add_tab_stop(
        Inches(6.56), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    header = section.header.paragraphs[0]
    header.clear()
    header.style = "Book mark"
    header.add_run("LODESTAR     /     DIGITAL LEARNING QUALITY")
    footer = section.footer.paragraphs[0]
    footer.clear()
    footer.style = "Book mark"
    footer.paragraph_format.tab_stops.add_tab_stop(Inches(6.56), WD_TAB_ALIGNMENT.RIGHT)
    footer.add_run(edition + "\t")
    field(footer, "PAGE")

    headings = [p for p in doc.paragraphs if p.style.name == "Heading 1"]
    if len(headings) != len(items):
        raise ValueError("Expect one H1 per chapter")
    first = headings[0]
    # Replace the converter's metadata layout, keeping the original cover text.
    for p in doc.paragraphs:
        if p._p is first._p:
            break
        if p.style.name == "Title":
            label = p.insert_paragraph_before("UNIVERSITY AND ACCREDITOR REVIEW", "Book mark")
            label.paragraph_format.space_before = Pt(86)
            label.paragraph_format.space_after = Pt(22)
            font(styles["Title"], "Arial", 31, NAVY)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.text = p.text.replace(" for Digital", "\nfor Digital")
            p.paragraph_format.space_after = Pt(15)
        elif p.style.name == "Subtitle":
            font(styles["Subtitle"], "Georgia", 14, TEAL)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(84)
        elif p.style.name == "Author":
            p.style = "Book byline"
        elif p.style.name == "Date":
            p.style = "Book mark"
            p.paragraph_format.space_before = Pt(24)
    note = first.insert_paragraph_before(
        "A guide to evaluating student learning and operating an independent review process for "
        "universities and agency teams. This proposal confers no accreditation.", "Body Text")
    note.paragraph_format.space_before = Pt(12)
    first.insert_paragraph_before("Content licensed under CC BY 4.0", "Book mark")
    contents = first.insert_paragraph_before("Contents", "Book byline")
    contents.paragraph_format.page_break_before = True
    contents.runs[0].font.size = Pt(20)
    contents.runs[0].bold = True
    previous = None
    for idx, ((group, key, title, _), heading) in enumerate(zip(items, headings)):
        anchor = "Lodestar" + str(idx)
        heading.paragraph_format.page_break_before = True
        heading._p.insert(1, element("bookmarkStart", id=1000+idx, name=anchor))
        heading._p.append(element("bookmarkEnd", id=1000+idx))
        if group != previous:
            section_name = first.insert_paragraph_before(group.upper(), "Book mark")
            section_name.paragraph_format.space_before = Pt(6)
            if group == "Agency operations":
                section_name.paragraph_format.page_break_before = True
            previous = group
        entry = first.insert_paragraph_before(style="Book contents")
        link = element("hyperlink", anchor=anchor)
        link.append(entry.add_run(title)._r)
        entry._p.append(link)
        entry.add_run("\t")
        field(entry, "PAGEREF " + anchor + " \\h")

    for p in doc.paragraphs:
        prev = p._p.getprevious()
        if prev is not None and prev.tag == qn("w:tbl"):
            p.paragraph_format.space_before = Pt(9)
    for table in doc.tables:
        table.autofit = False
        count = len(table._tbl.tr_lst[0].tc_lst)
        # Earlier Pandoc versions leave the grid empty for unsized columns.
        grid = table._tbl.tblGrid
        if not len(grid):
            for _ in range(count):
                grid.append(element("gridCol"))
        proportions = {2: (.3, .7), 3: (.27, .395, .335), 5: (.34, .1, .1, .1, .36)}[count]
        if table.cell(0, 0).text == "Record":
            proportions = (.19, .48, .33)
        for i, ratio in enumerate(proportions):
            table.columns[i].width = Inches(6.6 * ratio)
        for row_index, row in enumerate(table.rows):
            props = row._tr.get_or_add_trPr()
            props.append(element("cantSplit"))
            if not row_index:
                props.append(element("tblHeader"))
            for i, cell in enumerate(row.cells):
                cell.width = Inches(6.6 * proportions[i])
                shade = NAVY if not row_index else ("EAF1F1" if row_index % 2 else "F6F8F7")
                cell._tc.get_or_add_tcPr().append(element("shd", fill=shade))
                for p in cell.paragraphs:
                    p.style = "Book cell"
                    p.paragraph_format.space_before = Pt(4)
                    p.paragraph_format.space_after = Pt(4)
                    if not row_index:
                        for run in p.runs:
                            run.bold = True
                            run.font.color.rgb = RGBColor.from_string("FFFFFF")
    doc.core_properties.author = "The Lodestar Collaborative"
    doc.core_properties.subject = edition
    doc.save(dest)
