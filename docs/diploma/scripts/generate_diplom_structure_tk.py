from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


OUT_DOCX = Path("docs") / "diplom_tazelenen_gurlus_turkmen.docx"
OUT_TXT = Path("docs") / "diplom_tazelenen_gurlus_turkmen.txt"


STRUCTURE = [
    (
        "GIRIŞ",
        [
            "Temanyň wajyplygy, energetika pudagynda energiýa ýitgilerini azaltmagyň ähmiýeti, kompýuter tehnologiýalary arkaly hasaplamalary awtomatlaşdyrmagyň zerurlygy.",
        ],
    ),
    (
        "DIPLOM IŞINIŇ UMUMY HÄSIÝETNAMASY",
        [
            "Derňewiň obýekti, işiň maksady, wajyplygy, amaly gymmatlygy, garaşylýan netijeler we teklipler.",
        ],
    ),
    (
        "BÖLÜM 1. ELEKTRIK GEÇIRIJI LINIÝALARDA ENERGIÝA ÝITGILERINI HASAPLAMAGYŇ PREDMET ESASLARY WE MESELÄNIŇ GOÝLUŞY",
        [
            "1.1. Elektrik energiýasynyň ýitgileriniň mazmuny we ähmiýeti",
            "1.2. Elektrik geçiriji liniýanyň hasaplama parametrleri",
            "1.3. Tok güýjüniň we kuwwat koeffisiýentiniň ýitgilere täsiri",
            "1.4. Reaktiw kuwwat we kompensasiýanyň orny",
            "1.5. Hasaplama meselesiniň algoritmik goýluşy",
            "1.6. El bilen hasaplamanyň çäklendirmeleri we awtomatlaşdyrmagyň zerurlygy",
            "1.7. Programma üpjünçiligine goýulýan predmet talaplary",
        ],
    ),
    (
        "BÖLÜM 2. WEB-PROGRAMMANYŇ TASLANYLYŞY WE PROGRAMMA ARHITEKTURASY",
        [
            "2.1. Programma ulgamynyň umumy gurluşy we ulanyjy ssenarisi",
            "2.2. Müşderi-serwer arhitekturasy",
            "2.3. Backend böleginiň taslanylyşy",
            "2.4. REST API, JSON we maglumat modeli",
            "2.5. Frontend böleginiň taslanylyşy we ulanylan tehnologiýalar",
            "2.6. Wizualizasiýa, lokalizasiýa we ulanyjy interfeýsi",
            "2.7. AI kömekçi, konfigurasiýa we ulgamyň giňeldilmegi",
        ],
    ),
    (
        "BÖLÜM 3. PROGRAMMA ÜPJÜNÇILIGINIŇ IŞLENIP DÜZÜLIŞI, SYNAGY WE NETIJELERI",
        [
            "3.1. Hasaplama algoritminiň programma kodunda ýerine ýetirilişi",
            "3.2. Backend API endpointleriniň işleýiş tertibi",
            "3.3. Frontend komponentleriniň we sahypa gurluşynyň ýerine ýetirilişi",
            "3.4. AI chat we iki dilli interfeýsiň amaly işleýşi",
            "3.5. Synag maglumatlary we hasaplama netijeleriniň barlanylyşy",
            "3.6. Grafikler, tablisa we netijeleriň seljerilişi",
            "3.7. Programma işiniň netijelerine baha bermek",
        ],
    ),
    (
        "BÖLÜM 4. PROGRAMMA ÜPJÜNÇILIGINIŇ AMALY ULANYLYŞY WE ULANYJY GOLLANMASY",
        [
            "4.1. Programmany lokal gurşawda işe goýbermegiň tertibi",
            "4.2. Başlangyç parametrleri girizmek we hasaplama geçirmek",
            "4.3. Netijeler kartlaryny we esasy görkezijileri okamak",
            "4.4. Grafikler bilen işlemek we maglumatlary deňeşdirmek",
            "4.5. Hasaplama tablisasyndan peýdalanmak",
            "4.6. AI kömekçi bilen sorag-jogap etmek",
            "4.7. Türkmen we rus dilli interfeýsi ulanmak",
        ],
    ),
    (
        "BÖLÜM 5. PROGRAMMA ULGAMYNY KÄMILLEŞDIRMEK, ÝAÝRATMAK WE GELJEKDE ÖSDÜRMEK MÜMKINÇILIKLERI",
        [
            "5.1. Web-programmany serwerde ýerleşdirmegiň mümkinçilikleri",
            "5.2. Hasaplamalaryň taryhyny saklamak üçin maglumat bazasyny goşmak",
            "5.3. PDF we Excel görnüşinde hasabat eksportyny döretmek",
            "5.4. Hasaplama modelini täze parametrler bilen giňeltmek",
            "5.5. AI kömekçiniň düşündiriş mümkinçiliklerini kämilleşdirmek",
            "5.6. Ulgamyň öndürijiligini we ygtybarlylygyny ýokarlandyrmak",
            "5.7. Programma çözgüdiniň okuw we önümçilik şertlerinde ulanylyş mümkinçilikleri",
        ],
    ),
    (
        "ZÄHMETI GORAMAK",
        [
            "Kompýuter bilen işlemekde zähmeti goramak talaplary, iş ýeriniň guralyşy, elektrik howpsuzlygy we programma bilen işlenende ulanyjynyň saglygyny goramak çäreleri aýratyn bölüm hökmünde berilýär.",
        ],
    ),
    (
        "YKDYSADY BÖLÜM",
        [
            "Programma çözgüdiniň ykdysady netijeliligi, hasaplamalary awtomatlaşdyrmagyň wagt tygşytlylygy, energiýa ýitgilerini seljermegiň peýdasy we ykdysady görkezijiler aýratyn bölüm hökmünde beýan edilýär.",
        ],
    ),
    (
        "NETIJE",
        [
            "Diplom işinde ýerine ýetirilen esasy işler, alnan netijeler, programma çözgüdiniň amaly ähmiýeti we geljekde kämilleşdirmegiň ugurlary.",
        ],
    ),
    (
        "PEÝDALANYLAN EDEBIÝATLAR",
        [
            "Energetika, elektrik geçiriji liniýalar, web-programmirleme, Python, FastAPI, React, maglumat howpsuzlygy we emeli aň boýunça çeşmeler.",
        ],
    ),
    (
        "GOŞUNDYLAR",
        [
            "Programma interfeýsiniň suratlary, API jogaplarynyň mysallary, hasaplama tablisalary, esasy kod bölekleri we synag netijeleri.",
        ],
    ),
]


def set_font(run, size=14, bold=False):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold


def add_paragraph(doc, text, bold=False, centered=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if centered else WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Cm(0 if centered else 1.25)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(text)
    set_font(run, bold=bold)


def build_document():
    doc = Document()
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(3)
    section.right_margin = Cm(1.5)
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(14)

    add_paragraph(doc, "DIPLOM IŞINIŇ TÄZELENEN GURLUŞY", bold=True, centered=True)

    txt_lines = ["DIPLOM IŞINIŇ TÄZELENEN GURLUŞY", ""]
    for title, items in STRUCTURE:
        add_paragraph(doc, title, bold=True)
        txt_lines.append(title)
        for item in items:
            add_paragraph(doc, item)
            txt_lines.append(item)
        txt_lines.append("")

    doc.save(OUT_DOCX)
    OUT_TXT.write_text("\n".join(txt_lines), encoding="utf-8")


if __name__ == "__main__":
    build_document()
    with ZipFile(OUT_DOCX) as zf:
        xml = zf.read("word/document.xml").decode("utf-8")
    print(OUT_DOCX.resolve())
    print(f"question_marks={xml.count('?')}")
