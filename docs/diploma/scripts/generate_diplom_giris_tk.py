from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


OUT_DOCX = Path("docs") / "diplom_giris_turkmen.docx"
OUT_TXT = Path("docs") / "diplom_giris_turkmen.txt"


TITLE = "GIRIŞ"

PARAGRAPHS = [
    "Hemişelik Bitaraplyk ýyllary içinde, ylaýta-da Berkarar döwletiň täze eýýamynyň Galkynyşy döwründe ýurdumyzyň ykdysadyýetini ösdürmekde, senagat pudaklaryny döwrebaplaşdyrmakda we ilatyň ýaşaýyş-durmuş derejesini ýokarlandyrmakda uly işler amala aşyrylýar. Türkmen döwletiniň ykdysady kuwwatynyň berkemegi, milli ykdysadyýetimiziň durnukly ösüşi we halkymyzyň geljegi ýurdumyzyň energetika ulgamynyň öňünde durýan möhüm wezipeler bilen berk baglanyşyklydyr. Energetika pudagyny ösdürmekde alnyp barylýan döwlet syýasaty, ilkinji nobatda, elektrik energiýasynyň öndürilişini artdyrmaga, onuň sarp edijilere ygtybarly ýetirilmegini üpjün etmäge, energiýa serişdelerini tygşytly ulanmaga we pudaga innowasion tehnologiýalary ornaşdyrmaga gönükdirilendir.",
    "Häzirki wagtda ýurdumyzda kuwwatly energetika infrastrukturasyny döretmek, elektrik energiýasynyň öndürilişini we geçirilişini kämilleşdirmek, elektrik ulgamlarynyň netijeliligini ýokarlandyrmak boýunça giň gerimli işler alnyp barylýar. Elektrik energiýasynyň ulanylyşynyň netijeliligini ýokarlandyrmak, energiýa ýitgilerini azaltmak, häzirki zaman awtomatlaşdyrylan dolandyryş we hasaplama usullaryny ornaşdyrmak energetika pudagynyň möhüm ugurlarynyň biri bolup durýar. Şeýle şertlerde ýokary naprýaženiýeli elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak, seljermek we olary azaltmagyň mümkinçiliklerini öwrenmek aýratyn ähmiýete eýedir.",
    "Elektrik energetikasy milli ykdysadyýetimiziň ösmeginiň, senagat önümçiliginiň, durmuş üpjünçiliginiň we döwletara ykdysady gatnaşyklarynyň esasy bolup durýar. Bu pudak elektrik energiýasyny öndürmek, geçirmek, paýlamak we sarp edijilere ýetirmek bilen baglanyşykly önümçilik-tehnologik toplumy öz içine alýar. Elektrik energiýasynyň aýratynlygy onuň öndürilişi bilen sarp edilişiniň wagt boýunça deň gelmegidir. Şonuň üçin elektrik ulgamlarynda öndürilýän we sarp edilýän kuwwatyň deňagramlylygyny saklamak, geçiriji liniýalaryň iş režimini dogry dolandyrmak we energiýa ýitgilerini azaltmak möhüm meseleleriň biridir.",
    "Elektrik energiýasy elektrik stansiýalarynda öndürilenden soň sarp edijilere uzak aralyklar boýunça elektrik geçiriji liniýalar arkaly ýetirilýär. Bu prosesde geçirijileriň aktiw garşylygy, liniýanyň induktiw we sygym häsiýetleri, tok güýji, kuwwat koeffisiýenti we reaktiw kuwwatyň täsiri netijesinde energiýanyň belli bir bölegi ýitgi görnüşinde sarp edilýär. Ýokary naprýaženiýeli liniýalarda tok režiminiň üýtgemegi, cos φ bahasynyň peselmegi ýa-da reaktiw kuwwatyň nädogry sazlanmagy aktiw ýitgileriň artmagyna getirip biler.",
    "Elektrik energiýasynyň ýitgilerini azaltmak diňe bir tehniki mesele bolman, eýsem ykdysady taýdan hem möhüm ähmiýete eýedir. Energiýa ýitgileriniň peseldilmegi öndürilýän elektrik energiýasynyň has netijeli ulanylmagyna, önümçilik çykdajylarynyň azalmagyna, elektrik enjamlarynyň ygtybarly işlemegine we sarp edijilere berilýän energiýanyň hiliniň ýokarlanmagyna ýardam berýär. Şol sebäpli elektrik geçiriji liniýalaryň iş režimlerini hasaplamak, ýitgileriň ortaça, minimal we maksimal bahalaryny kesgitlemek, tok we kuwwat koeffisiýentiniň täsirini grafikler arkaly seljermek häzirki döwrüň möhüm wezipeleriniň biri bolup durýar.",
    "Türkmenistanyň energetika pudagyny ösdürmek boýunça kabul edilýän maksatnamalarda elektrik energiýasynyň öndürilişini artdyrmak, içerki sarp edijileri ygtybarly üpjün etmek, eksport mümkinçiliklerini giňeltmek we energiýa tygşytlaýjy tehnologiýalary ornaşdyrmak esasy ugurlaryň hatarynda durýar. Şeýle şertlerde energetika ulgamynda sanly tehnologiýalary, web-programmalary, awtomatlaşdyrylan hasaplama ulgamlaryny we maglumatlary wizual görkezmegiň usullaryny ulanmak aýratyn ähmiýete eýedir.",
    "Şu diplom işinde ýokary naprýaženiýeli elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak we seljermek üçin web-programma işlenip düzüldi. Programma ulanyjynyň girizen başlangyç maglumatlaryna esaslanyp, tok aralygy, kuwwat koeffisiýenti, reaktoryň kuwwaty we beýleki parametrler boýunça hasaplama geçirýär. Netijede aktiw ýitgiler, naprýaženiýe, aktiw kuwwat we reaktiw kuwwat kesgitlenýär. Alnan maglumatlar tablisa we grafik görnüşinde görkezilýär.",
    "Diplom işiniň aýratynlygy diňe elektrik hasaplamalaryny ýerine ýetirmek bilen çäklenmän, eýsem kompýuter ylymlarynyň häzirki zaman usullaryny ulanmagyndadyr. Programma müşderi-serwer arhitekturasy esasynda döredildi. Frontend bölegi ulanyjy interfeýsini, parametrleriň girizilmegini, grafikleriň we tablisalaryň görkezilmegini üpjün edýär. Backend bölegi bolsa hasaplama algoritmlerini ýerine ýetirýär we netijeleri JSON görnüşinde frontend bölegine iberýär. Şeýle gurluş programma ulgamynyň giňeldilmegine we kämilleşdirilmegine amatly şert döredýär.",
    "Şeýle hem programma iki dilli interfeýs bilen üpjün edildi. Ulanyjy rus ýa-da türkmen dilini saýlap, programma bilen özüne amatly dilde işläp bilýär. Mundan başga-da, AI kömekçi goşulyp, hasaplama netijelerini düşündirmek, ulanyjynyň soraglaryna jogap bermek we energiýa ýitgileriniň sebäplerini has düşnükli düşündirmek mümkinçiligi döredildi. Bu bolsa programmany diňe bir hasaplaýjy gural däl, eýsem okuw we seljerme serişdesi hökmünde hem peýdaly edýär.",
    "Energiýa ýitgilerini hasaplamak üçin döredilen şeýle web-programmalar elektrik energetikasy pudagynda innowasion tehnologiýalary ornaşdyrmak, hasaplamalary awtomatlaşdyrmak, maglumatlary seljermek we energiýa tygşytlylygyny ýokarlandyrmak babatynda möhüm ähmiýete eýedir. Bu diplom işi hem ýokary naprýaženiýeli elektrik geçiriji liniýalarda energiýa ýitgilerini azaltmagyň we olary kompýuter tehnologiýalarynyň kömegi bilen seljermegiň amaly mümkinçiliklerini öwrenmäge bagyşlanýar.",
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


def add_paragraph(doc, text):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    paragraph.paragraph_format.first_line_indent = Cm(1.25)
    paragraph.paragraph_format.line_spacing = 1.5
    paragraph.paragraph_format.space_after = Pt(0)
    run = paragraph.add_run(text)
    set_font(run)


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

    heading = doc.add_paragraph()
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    heading.paragraph_format.line_spacing = 1.5
    heading.paragraph_format.space_after = Pt(6)
    run = heading.add_run(TITLE)
    set_font(run, bold=True)

    for paragraph in PARAGRAPHS:
        add_paragraph(doc, paragraph)

    doc.save(OUT_DOCX)
    OUT_TXT.write_text(TITLE + "\n\n" + "\n\n".join(PARAGRAPHS), encoding="utf-8")


if __name__ == "__main__":
    build_document()
    with ZipFile(OUT_DOCX) as zf:
        xml = zf.read("word/document.xml").decode("utf-8")
    print(OUT_DOCX.resolve())
    print(f"question_marks={xml.count('?')}")
