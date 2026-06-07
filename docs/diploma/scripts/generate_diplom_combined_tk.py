from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


OUT_DOCX = Path("docs") / "diplom_yazgylary_birlesdirilen_turkmen.docx"
OUT_TXT = Path("docs") / "diplom_yazgylary_birlesdirilen_turkmen.txt"

SOURCES = [
    ("docs/diplom_giris_turkmen.txt", None),
    ("docs/diplom_dernew_giris_turkmen.txt", "DIPLOM IŞINIŇ UMUMY HÄSIÝETNAMASY"),
    ("docs/diplom_bolum_1_turkmen.txt", None),
    ("docs/diplom_bolum_2_turkmen.txt", None),
]


def set_font(run, size=14, bold=False):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold


def add_page_number(section):
    footer = section.footer
    paragraph = footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    field_start = OxmlElement("w:fldChar")
    field_start.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    field_end = OxmlElement("w:fldChar")
    field_end.set(qn("w:fldCharType"), "end")
    run._r.append(field_start)
    run._r.append(instr)
    run._r.append(field_end)
    set_font(run, size=12)


def normalize_blocks(text):
    blocks = []
    current = []
    for line in text.replace("\r\n", "\n").split("\n"):
        stripped = line.strip()
        if not stripped:
            if current:
                blocks.append(" ".join(current).strip())
                current = []
            continue
        current.append(stripped)
    if current:
        blocks.append(" ".join(current).strip())
    return blocks


def is_main_heading(text):
    return text == "GIRIŞ" or text.startswith("BÖLÜM ")


def is_sub_heading(text):
    if len(text) > 120:
        return False
    return any(text.startswith(f"{chapter}.{section}.") for chapter in range(1, 6) for section in range(1, 12))


def split_label(text):
    labels = [
        "Derňewiň obýekti:",
        "Işiň maksady:",
        "Wajyplygy.",
        "Amaly gymmatlygy:",
        "Garaşylýan netijeler:",
        "Teklip:",
    ]
    for label in labels:
        if text.startswith(label):
            return label, text[len(label):].strip()
    return "", text


def add_paragraph(doc, text, bold=False, centered=False, label_bold=False):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER if centered else WD_ALIGN_PARAGRAPH.JUSTIFY
    paragraph.paragraph_format.first_line_indent = Cm(0 if centered else 1.25)
    paragraph.paragraph_format.line_spacing = 1.5
    paragraph.paragraph_format.space_after = Pt(0)

    if label_bold:
        label, body = split_label(text)
        if label:
            label_run = paragraph.add_run(label + " ")
            set_font(label_run, bold=True)
            body_run = paragraph.add_run(body)
            set_font(body_run)
            return paragraph

    run = paragraph.add_run(text)
    set_font(run, bold=bold)
    return paragraph


def add_heading(doc, text, main=False):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER if main else WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.paragraph_format.line_spacing = 1.5
    paragraph.paragraph_format.space_after = Pt(6)
    run = paragraph.add_run(text)
    set_font(run, bold=True)


def build_document():
    doc = Document()
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(3)
    section.right_margin = Cm(1.5)
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    add_page_number(section)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(14)

    combined_text = []

    for source_index, (source, inserted_heading) in enumerate(SOURCES):
        source_path = Path(source)
        if not source_path.exists():
            raise FileNotFoundError(source)

        if source_index > 0:
            doc.add_page_break()
            combined_text.append("\n")

        if inserted_heading:
            add_heading(doc, inserted_heading, main=True)
            combined_text.append(inserted_heading)
            combined_text.append("")

        blocks = normalize_blocks(source_path.read_text(encoding="utf-8"))
        for block in blocks:
            combined_text.append(block)
            combined_text.append("")
            if is_main_heading(block):
                add_heading(doc, block, main=True)
            elif is_sub_heading(block):
                add_heading(doc, block, main=False)
            else:
                add_paragraph(doc, block, label_bold=True)

    doc.save(OUT_DOCX)
    OUT_TXT.write_text("\n".join(combined_text).strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_document()
    with ZipFile(OUT_DOCX) as zf:
        xml = zf.read("word/document.xml").decode("utf-8")
    print(OUT_DOCX.resolve())
    print(f"question_marks={xml.count('?')}")
