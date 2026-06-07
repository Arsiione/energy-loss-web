from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


OUT_DOCX = Path("docs") / "diplom_dernew_giris_turkmen.docx"
OUT_TXT = Path("docs") / "diplom_dernew_giris_turkmen.txt"


ITEMS = [
    (
        "Derňewiň obýekti:",
        "ýokary naprýaženiýeli elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak we olary web-programma arkaly seljermek ulgamy.",
    ),
    (
        "Işiň maksady:",
        "elektrik geçiriji liniýalarda tok, kuwwat koeffisiýenti, naprýaženiýe we reaktoryň kuwwaty ýaly parametrleriň energiýa ýitgilerine edýän täsirini öwrenmek, ýitgileri hasaplamak üçin algoritm döretmek we bu algoritmi web-programma görnüşinde amala aşyrmak.",
    ),
    (
        "Wajyplygy.",
        "Garaşsyz, hemişelik Bitarap Türkmenistanyň milli ykdysadyýeti yzygiderli ösüş ýolundan barýar. Ýurdumyzda energetika pudagyny döwrebaplaşdyrmak, elektrik energiýasynyň öndürilişini artdyrmak, sarp edijileri ygtybarly elektrik energiýasy bilen üpjün etmek we energiýa serişdelerini tygşytly ulanmak boýunça giň gerimli işler alnyp barylýar.",
    ),
    (
        "",
        "Energetika pudagy milli ykdysadyýetimiziň ösüşinde möhüm orun eýeleýär. Täze elektrik stansiýalaryň, podstansiýalaryň we ýokary naprýaženiýeli elektrik geçiriji liniýalaryň gurulmagy, öňden ulanylýan energetika desgalarynyň döwrebaplaşdyrylmagy pudagyň netijeliligini ýokarlandyrmaga gönükdirilendir. Elektrik energiýasy sarp edijilere uzak aralyklar boýunça geçirilende geçiriji liniýalarda energiýanyň belli bir bölegi ýitgi görnüşinde sarp edilýär. Bu ýitgiler geçirijileriň aktiw garşylygy, tok güýji, kuwwat koeffisiýenti, naprýaženiýe derejesi we reaktiw kuwwatyň sazlanmagy bilen baglanyşyklydyr.",
    ),
    (
        "",
        "Ýokary naprýaženiýeli liniýalarda energiýa ýitgileriniň dogry hasaplanylmagy elektrik ulgamynyň tygşytly we ygtybarly işlemegini üpjün etmek üçin möhüm ähmiýete eýedir. Tok güýjüniň ýokarlanmagy, cos φ bahasynyň peselmegi ýa-da reaktiw kuwwatyň nädogry sazlanmagy aktiw ýitgileriň artmagyna getirip biler. Şonuň üçin şeýle parametrleriň täsirini öňünden seljermek, dürli iş režimlerinde ýitgileriň ortaça, minimal we maksimal bahalaryny kesgitlemek hem-de netijeleri grafikler arkaly görkezmek wajyp meseleleriň biridir.",
    ),
    (
        "",
        "Häzirki wagtda inženerçilik hasaplamalaryny awtomatlaşdyrmakda kompýuter tehnologiýalarynyň orny barha artýar. Web-programmalaryň, müşderi-serwer arhitekturasynyň, maglumatlary JSON görnüşinde alyş-çalyş etmegiň, interaktiw grafikleriň we emeli aň kömekçileriniň ulanylmagy tehniki hasaplamalary has düşnükli, çalt we amatly ýerine ýetirmäge mümkinçilik berýär. Şu nukdaýnazardan, energiýa ýitgilerini hasaplamak üçin döredilen web-programma elektrik energetikasy bilen kompýuter ylymlarynyň özara baglanyşygyny görkezýär.",
    ),
    (
        "Amaly gymmatlygy:",
        "ýokary naprýaženiýeli elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak, tok we kuwwat koeffisiýentiniň täsirini seljermek, reaktoryň reaktiw kuwwata edýän täsirini bahalandyrmak, netijeleri tablisa we grafik görnüşinde görkezmek hem-de AI kömekçiniň üsti bilen hasaplamalara düşündiriş bermek mümkinçiliklerini öz içine alýan web-programmany döretmekden ybaratdyr. Bu programma inženerçilik hasaplamalaryny awtomatlaşdyrmakda, okuw prosesinde we energiýa ýitgilerini seljermekde peýdalanylyp bilner.",
    ),
    (
        "Garaşylýan netijeler:",
        "elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak üçin algoritmiň işlenip düzülmegi, frontend we backend böleklerinden ybarat web-programmanyň döredilmegi, hasaplama netijeleriniň grafik we tablisa görnüşinde görkezilmegi, iki dilli interfeýsiň üpjün edilmegi, AI kömekçiniň programma goşulmagy we ulanyjynyň dürli iş režimlerinde energiýa ýitgilerini çalt seljerip bilmegi.",
    ),
    (
        "Teklip:",
        "döredilen web-programma elektrik energetikasy pudagynda, okuw edaralarynda, inženerçilik hasaplamalarynda we ýokary naprýaženiýeli elektrik geçiriji liniýalaryň iş režimlerini seljermekde ulanylyp bilner. Programma energiýa ýitgilerini hasaplamagy awtomatlaşdyrmaga, netijeleri aýdyň görkezmäge we energiýany tygşytly ulanmagyň mümkinçiliklerini öwrenmäge ýardam berer.",
    ),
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


def add_item(doc, label, text):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    paragraph.paragraph_format.first_line_indent = Cm(1.25)
    paragraph.paragraph_format.line_spacing = 1.5
    paragraph.paragraph_format.space_after = Pt(0)

    if label:
        label_run = paragraph.add_run(label + " ")
        set_font(label_run, bold=True)

    text_run = paragraph.add_run(text)
    set_font(text_run)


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

    for label, text in ITEMS:
        add_item(doc, label, text)

    doc.save(OUT_DOCX)

    lines = []
    for label, text in ITEMS:
        lines.append((label + " " if label else "") + text)
    OUT_TXT.write_text("\n\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    build_document()
    with ZipFile(OUT_DOCX) as zf:
        xml = zf.read("word/document.xml").decode("utf-8")
    print(OUT_DOCX.resolve())
    print(f"question_marks={xml.count('?')}")
