from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


OUT_DOCX = Path("docs") / "diplom_bolum_1_turkmen.docx"
OUT_TXT = Path("docs") / "diplom_bolum_1_turkmen.txt"


CHAPTER = {
    "title": "BÖLÜM 1. ELEKTRIK GEÇIRIJI LINIÝALARDA ENERGIÝA ÝITGILERINI HASAPLAMAGYŇ PREDMET ESASLARY WE MESELÄNIŇ GOÝLUŞY",
    "intro": [
        "Elektrik energiýasy öndürilenden soň sarp edijilere elektrik geçiriji liniýalar arkaly ýetirilýär. Bu geçiriş prosesinde liniýanyň geçirijilerinde, transformatorlarda, kompensasiýa enjamlarynda we elektrik ulgamynyň beýleki elementlerinde energiýanyň belli bir bölegi ýitýär. Ýitgiler energetika ulgamynyň ykdysady netijeliligine, enjamlaryň iş düzgünine we elektrik üpjünçiliginiň hiline göni täsir edýär.",
        "Şu diplom işiniň predmet bölegi ýokary naprýaženiýeli elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak meselesi bilen baglanyşyklydyr. Meseläniň düýp mazmuny tok güýjüniň, naprýaženiýäniň, kuwwat koeffisiýentiniň, reaktiw kuwwatyň we hasaplama ädimleriniň üýtgemeginiň energiýa ýitgilerine nähili täsir edýändigini sanly usulda kesgitlemekden ybaratdyr.",
        "Bu bölümde programma üpjünçiliginiň tehnologiýalary däl-de, ilki bilen hasaplanýan predmetiň mazmuny beýan edilýär. Ýagny elektrik geçiriji liniýalarda ýitgileriň döreýiş sebäpleri, hasaplamada ulanylýan başlangyç parametrler, reaktiw kuwwatyň orny, cos φ görkezijisiniň ähmiýeti we meseläni awtomatlaşdyrmak üçin zerur bolan funksional talaplar seljerilýär. Şeýlelikde, birinji bölüm programma döretmegiň ylmy we inženerçilik esasyny emele getirýär.",
    ],
    "sections": [
        (
            "1.1. Elektrik energiýasynyň ýitgileriniň mazmuny we ähmiýeti",
            [
                "Elektrik energiýasynyň ýitgileri elektrik ulgamynda energiýa öndürilen pursatdan başlap sarp edijä ýetirilýänçä ýüze çykýan tapawudy aňladýar. Elektrik geçiriji liniýalarda ýitgiler esasan geçirijiniň aktiw garşylygy bilen baglanyşyklydyr. Tok geçirijiden geçende onuň belli bir bölegi ýylylyk energiýasyna öwrülýär we peýdaly sarp edilişe ýetmän ýitýär.",
                "Ýitgileriň ululygy elektrik ulgamynyň iş düzgünine baglylykda üýtgeýär. Tok güýji näçe ýokary bolsa, geçirijidäki ýylylyk ýitgileri hem şonça artýar. Şonuň üçin ýokary ýüklenme şertlerinde energiýa ýitgilerini hasaplamak we olaryň çäkden çykmaýandygyny barlamak möhüm hasaplanýar.",
                "Energiýa ýitgileri diňe tehniki görkeziji bolman, ykdysady görkeziji hökmünde hem seredilýär. Ýitgileriň köpelmegi öndürilen elektrik energiýasynyň belli bir böleginiň peýdasyz sarp edilmegine getirýär. Bu bolsa elektrik ulgamynyň netijeliligini peseldýär, önümçilik çykdajylaryny artdyrýar we energiýany tygşytly ulanmak meselelerini has-da wajyp edýär.",
                "Diplom işinde ýitgileri hasaplamak meselesi sanly maglumatlar esasynda öwrenilýär. Bu çemeleşme dürli tok aralyklaryny, kuwwat koeffisiýentlerini we reaktiw kuwwat bahalaryny deňeşdirmäge mümkinçilik berýär. Netijede ulanyjy elektrik ulgamynyň haýsy iş düzgüninde ýitgileriň artýandygyny we haýsy parametrleriň has täsirli bolýandygyny görüp bilýär.",
            ],
        ),
        (
            "1.2. Elektrik geçiriji liniýanyň hasaplama parametrleri",
            [
                "Elektrik geçiriji liniýanyň iş düzgünini seljermek üçin birnäçe esasy parametr ulanylýar. Olara tok güýji, naprýaženiýe, kuwwat koeffisiýenti, aktiw kuwwat, reaktiw kuwwat, liniýanyň garşylygy we hasaplama ädimi degişlidir. Bu parametrleriň her biri energiýa ýitgilerini hasaplamakda aýratyn orun eýeleýär.",
                "Tok güýji liniýadan geçýän elektrik akymynyň esasy ölçegidir. Programma üçin tok aralygy minimal we maksimal baha görnüşinde berilýär. Şeýlelikde, diňe bir nokat boýunça däl, eýsem birnäçe iş düzgünleri boýunça hasaplama geçirmek mümkin bolýar. Bu aýratynlyk parametrleriň täsirini deňeşdirmek üçin zerurdyr.",
                "Naprýaženiýe elektrik energiýasynyň geçirilýän derejesini görkezýär. Ýokary naprýaženiýeli liniýalarda şol bir kuwwaty geçirmek üçin tok peselýär, bu bolsa aktiw ýitgileri azaltmaga mümkinçilik berýär. Şonuň üçin naprýaženiýe derejesi energiýa geçirişiniň netijeliligini kesgitleýän möhüm görkezijileriň biridir.",
                "Kuwwat koeffisiýenti cos φ elektrik ulgamynda aktiw we doly kuwwatyň gatnaşygyny häsiýetlendirýär. Cos φ pes bolanda reaktiw kuwwatyň paýy artýar, liniýadan geçýän umumy tok köpelýär we netijede ýitgiler ýokarlanýar. Şol sebäpli hasaplama meselesinde cos φ parametrini aýratyn üns bilen seljermek zerurdyr.",
            ],
        ),
        (
            "1.3. Tok güýjüniň we kuwwat koeffisiýentiniň ýitgilere täsiri",
            [
                "Elektrik geçiriji liniýalarda aktiw ýitgiler tok güýjüniň kwadratyna baglylykda artýar. Bu baglylyk ýitgileriň tokdan örän duýgurdygyny görkezýär. Tok iki esse artsa, diňe beýleki şertler üýtgemeýär diýip kabul edilende, geçirijidäki aktiw ýitgiler takmynan dört esse artýar. Şu aýratynlyk hasaplama algoritminiň esasy nazary binýadynyň biridir.",
                "Kuwwat koeffisiýenti hem ýitgileriň ululygyna güýçli täsir edýär. Cos φ peselende şol bir aktiw kuwwaty geçirmek üçin ulgamdan has köp tok geçmeli bolýar. Tok artansoň liniýanyň aktiw garşylygynda döreýän ýylylyk ýitgileri hem artýar. Şonuň üçin elektrik ulgamlarynda cos φ bahasyny ýokarlandyrmak energiýa tygşytlylygyny gowulandyrmagyň möhüm ugurlaryndan biri hasaplanýar.",
                "Hasaplama meselesinde tok we cos φ parametrlerini bir wagtda üýtgetmek has dogry netijä getirýär. Sebäbi hakyky elektrik ulgamynda ýitgiler diňe bir parametre baglylykda däl, birnäçe parametrleriň bilelikdäki täsirinde ýüze çykýar. Programma arkaly bu parametrleriň dürli kombinasiýalary boýunça netijeleri almak mümkin bolýar.",
                "Tok we cos φ boýunça köp nokatly hasaplama geçirmek grafiki seljerme üçin amatly şert döredýär. Netijeler grafik görnüşinde görkezilende, ulanyjy ýitgileriň haýsy aralykda has çalt artýandygyny, haýsy cos φ bahasynda ulgam has netijeli işleýändigini we reaktiw kuwwat kompensasiýasynyň nähili peýda berýändigini anyk görüp bilýär.",
            ],
        ),
        (
            "1.4. Reaktiw kuwwat we kompensasiýanyň orny",
            [
                "Elektrik ulgamlarynda reaktiw kuwwat magnit we elektrik meýdanlaryny döretmek üçin zerur bolan kuwwat görnüşidir. Ol peýdaly işiň ýerine ýetirilmegine gönüden-göni gatnaşmasa-da, hereketlendirijiler, transformatorlar we beýleki induktiw enjamlaryň işlemegi üçin gerek bolýar. Şeýle-de bolsa, reaktiw kuwwatyň aşa köp bolmagy liniýalarda goşmaça tok akymyny döredýär.",
                "Reaktiw kuwwat köp bolanda kuwwat koeffisiýenti peselýär. Bu ýagdaýda elektrik geçiriji liniýadan geçýän umumy tok artýar we energiýa ýitgileri ýokarlanýar. Şonuň üçin elektrik ulgamlarynda reaktiw kuwwaty sazlamak we gerek ýerinde kompensasiýa enjamlaryny ulanmak möhüm tehniki meseleleriň biridir.",
                "Kompensasiýa reaktiw kuwwatyň belli bir bölegini ýerinde ödemäge gönükdirilen usuldyr. Bu usul cos φ bahasyny ýokarlandyrmaga, liniýadan geçýän artykmaç toguň azalmagyna we aktiw ýitgileriň peselmegine ýardam berýär. Şeýlelikde, kompensasiýa diňe elektrik hilini gowulandyrman, eýsem ykdysady netijelilige hem täsir edýär.",
                "Diplom işindäki programma reaktoryň kuwwaty ýaly parametrleri hasaba alyp, dürli ýagdaýlarda energiýa ýitgilerini deňeşdirmäge mümkinçilik berýär. Bu bolsa ulanyja kompensasiýa derejesiniň netijä nähili täsir edýändigini görmäge we hasaplamalary tejribe görnüşinde seljermäge şert döredýär.",
            ],
        ),
        (
            "1.5. Hasaplama meselesiniň algoritmik goýluşy",
            [
                "Energiýa ýitgilerini hasaplamak meselesi kompýuter programmasynda algoritm görnüşinde beýan edilmelidir. Algoritmik goýluş meseläniň giriş maglumatlaryny, ýerine ýetirilýän hasaplama ädimlerini we çykýan netijeleri anyk kesgitlemegi talap edýär. Bu bolsa programma üpjünçiliginiň soňky taslanylyşy üçin esasy esas bolup hyzmat edýär.",
                "Giriş maglumatlaryna tok aralygy, cos φ aralygy, naprýaženiýe, reaktiw kuwwat, ädim bahalary we beýleki zerur san parametrleri girýär. Bu maglumatlar ulanyjy tarapyndan girizilýär we soňra hasaplama modulyna geçirilýär. Giriş maglumatlarynyň dogry kesgitlenmegi netijeleriň takyklygyna göni täsir edýär.",
                "Hasaplama prosesi birnäçe tapgyrdan durýar. Ilki bilen tok we cos φ boýunça sanlar toplumlary döredilýär. Soňra her bir kombinasiýa üçin aktiw kuwwat, reaktiw kuwwat, naprýaženiýe bilen baglanyşykly görkeziji we aktiw ýitgiler hasaplanýar. Ahyrynda netijeler umumy sanaw görnüşinde jemlenýär.",
                "Çykýan netijelere ortaça ýitgi, minimal ýitgi, maksimal ýitgi, hasaplama nokatlarynyň sany we her bir nokat boýunça jikme-jik maglumatlar degişlidir. Şeýle netijeler programma interfeýsinde kartlar, grafikler we tablisa arkaly görkezilip bilner. Bu ýerde algoritm bilen ulanyjy interfeýsiniň arasynda göni baglanyşyk emele gelýär.",
            ],
        ),
        (
            "1.6. El bilen hasaplamanyň çäklendirmeleri we awtomatlaşdyrmagyň zerurlygy",
            [
                "Elektrik energiýasynyň ýitgilerini el bilen hasaplamak kiçi sanly mysallar üçin mümkin bolsa-da, köp parametrli seljerme üçin amatsyzdyr. Tok we cos φ aralyklary boýunça onlarça ýa-da ýüzlerçe kombinasiýa seredilende hasaplamalary elde geçirmek köp wagt alýar. Şeýle ýagdaýda ýalňyşlyk goýbermek ähtimallygy hem ýokarlanýar.",
                "Awtomatlaşdyrylan hasaplama ulgamy bu kynçylyklary azaltmaga mümkinçilik berýär. Ulanyjy diňe başlangyç parametrleri girizýär, programma bolsa ähli kombinasiýalary yzygiderli hasaplaýar. Bu çemeleşme hasaplamanyň tizligini ýokarlandyrýar, netijeleriň gurluşyny birmeňzeş saklaýar we soňky seljermäni ýeňilleşdirýär.",
                "Awtomatlaşdyrmagyň ýene bir artykmaçlygy netijeleri wizual görkezmek mümkinçiligidir. Grafikler arkaly ulanyjy diňe sanlary däl, eýsem parametrleriň arasyndaky tendensiýalary hem görýär. Bu aýratynlyk okuw prosesinde, laboratoriýa işlerinde we inženerçilik seljermelerinde uly ähmiýete eýedir.",
                "Şeýlelikde, diplom işinde web-programma döretmek zerurlygy diňe tehniki gyzyklanma bilen däl, predmet meselesiniň aýratynlyklary bilen hem esaslandyrylýar. Energiýa ýitgilerini köp parametr boýunça çalt, takyk we düşnükli hasaplamak üçin programma üpjünçiligi iň amatly çözgütleriň biri bolup durýar.",
            ],
        ),
        (
            "1.7. Programma üpjünçiligine goýulýan predmet talaplary",
            [
                "Predmet meselesiniň seljermesi programma üpjünçiligine birnäçe talaplary kesgitleýär. Ilki bilen programma tok, cos φ, naprýaženiýe, reaktiw kuwwat we hasaplama ädimi ýaly başlangyç parametrleri kabul edip bilmelidir. Bu parametrler ulanyjy üçin düşnükli meýdanlar görnüşinde berilmelidir.",
                "Ikinjiden, programma hasaplama netijelerini diňe bir umumy san hökmünde däl, birnäçe görnüşde görkezmelidir. Ortaça, minimal we maksimal ýitgiler umumy bahalandyrmak üçin, tablisa jikme-jik maglumat üçin, grafikler bolsa tendensiýalary görmek üçin zerurdyr. Şol sebäpli interfeýsde bu üç görnüşiň hemmesi göz öňünde tutulmalydyr.",
                "Üçünjiden, programma ulanyja netijeleri düşündirmäge kömek etmelidir. Energiýa ýitgileri bilen işleýän ulanyjy käwagt diňe san netijesini däl, şol netijäniň sebäbini hem bilmek isleýär. Şonuň üçin düşündiriş berýän kömekçi modulyň bolmagy programma ulgamynyň amaly ähmiýetini ýokarlandyrýar.",
                "Dördünjiden, programma ýerli ulanyjylar üçin amatly bolmalydyr. Türkmen we rus dilleriniň goldanylmagy okuw hem-de amaly ulanma şertlerinde programma bilen işlemegi ýeňilleşdirýär. Şeýle talaplar ikinji bölümde beýan ediljek programma arhitekturasynyň, interfeýsiň we maglumat alyş-çalşygynyň taslanylyşyna esas bolup hyzmat edýär.",
            ],
        ),
    ],
}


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


def add_heading(doc, text, level=1):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER if level == 1 else WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.paragraph_format.line_spacing = 1.5
    paragraph.paragraph_format.space_before = Pt(0)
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

    add_heading(doc, CHAPTER["title"], level=1)
    for paragraph in CHAPTER["intro"]:
        add_paragraph(doc, paragraph)

    for index, (title, paragraphs) in enumerate(CHAPTER["sections"], start=1):
        add_heading(doc, title, level=2)
        for paragraph in paragraphs:
            add_paragraph(doc, paragraph)
        if index in {2, 4, 6}:
            doc.add_page_break()

    doc.save(OUT_DOCX)

    txt_lines = [CHAPTER["title"], ""]
    txt_lines.extend(CHAPTER["intro"])
    txt_lines.append("")
    for title, paragraphs in CHAPTER["sections"]:
        txt_lines.append(title)
        txt_lines.extend(paragraphs)
        txt_lines.append("")
    OUT_TXT.write_text("\n\n".join(txt_lines), encoding="utf-8")


if __name__ == "__main__":
    build_document()
    with ZipFile(OUT_DOCX) as zf:
        xml = zf.read("word/document.xml").decode("utf-8")
    print(OUT_DOCX.resolve())
    print(f"question_marks={xml.count('?')}")
