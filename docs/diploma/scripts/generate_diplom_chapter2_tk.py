from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


OUT_DOCX = Path("docs") / "diplom_bolum_2_turkmen.docx"
OUT_TXT = Path("docs") / "diplom_bolum_2_turkmen.txt"


CHAPTER = {
    "title": "BÖLÜM 2. WEB-PROGRAMMANYŇ TASLANYLYŞY WE PROGRAMMA ARHITEKTURASY",
    "intro": [
        "Birinji bölümde elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak meselesiniň predmet esaslary we programma üpjünçiligine goýulýan talaplar kesgitlenildi. Şol talaplaryň esasynda ikinji bölümde web-programmanyň gurluşy, saýlanan tehnologiýalar, maglumat alyş-çalşygy, ulanyjy interfeýsi we emeli aň kömekçisi bilen integrasiýa beýan edilýär.",
        "Diplom işinde döredilen programma müşderi-serwer arhitekturasyna esaslanýar. Bu çemeleşmede frontend bölegi ulanyjy interfeýsini görkezýär, backend bölegi bolsa hasaplama logikasyny ýerine ýetirýär we netijeleri JSON görnüşinde yzyna berýär. Şeýle gurluş programma böleklerini tertipli bölmäge, koduň okalmagyny gowulandyrmaga we geljekde ulgamy giňeltmäge mümkinçilik berýär.",
        "Bu bölümde esasy üns elektrik ýitgileriniň nazary taraplaryny gaýtalamaga däl-de, şol meseläni çözýän programma ulgamynyň taslanylyşyna gönükdirilýär. Şonuň üçin React, TypeScript, Vite, Material UI, Recharts, Python, FastAPI, Pydantic, NumPy, REST API, JSON, lokalizasiýa we AI integrasiýasy ýaly programma serişdeleri aýratynlykda seljerilýär.",
    ],
    "sections": [
        (
            "2.1. Programma ulgamynyň umumy gurluşy we ulanyjy ssenarisi",
            [
                "Web-programmanyň umumy gurluşy ulanyjynyň hasaplama bilen işleýän ssenarisine laýyklykda taslanyldy. Ulanyjy ilki bilen giriş parametrlerini girizýär, soňra hasaplama düwmesini basýar, programma backend böleginde algoritmi ýerine ýetirýär we netijeleri interfeýsde görkezýär. Netijeler kartlar, grafikler, tablisa we AI düşündirişi görnüşinde berilýär.",
                "Ulanyjy ssenarisiniň esasy maksady hasaplama prosesini mümkin boldugyça düşnükli etmekdir. Parametrler paneli başlangyç maglumatlary girizmek üçin niýetlenýär. Netijeler kartlary umumy bahalary görkezýär. Grafik paneli parametrleriň arasyndaky baglylygy görkezýär. Tablisa bolsa her bir hasaplama nokadynyň san maglumatlaryny berýär.",
                "Programmada AI kömekçi aýratyn interaktiw gatlak hökmünde göz öňünde tutuldy. Ulanyjy hasaplamadan soň ýüze çykan soraglaryny ýazyp bilýär. Mysal üçin, maksimal ýitginiň näme üçin ýokarlanandygyny ýa-da cos φ bahasynyň netijä nähili täsir edýändigini sorap bolýar. Şeýlelikde, programma diňe hasaplaýjy däl, düşündiriji ulgam hökmünde hem işleýär.",
                "Umumy gurluş şeýle böleklere bölünýär: frontend interfeýsi, backend API hyzmatlary, hasaplama algoritmi, maglumatlary wizualizasiýa edýän komponentler, dil saýlaýjy modul we AI chat moduly. Bu bölünişik her bölegiň aýratyn wezipesini anyk kesgitleýär we programmany geljekde kämilleşdirmegi ýeňilleşdirýär.",
            ],
        ),
        (
            "2.2. Müşderi-serwer arhitekturasy",
            [
                "Müşderi-serwer arhitekturasy häzirki zaman web-programmalarynda giňden ulanylýan gurluşdyr. Bu arhitekturada müşderi bölegi brauzerde işleýär we ulanyjy bilen göni aragatnaşyk edýär. Serwer bölegi bolsa maglumatlary kabul edýär, hasaplama amallaryny ýerine ýetirýär we jogaby müşderä iberýär.",
                "Diplom işindäki frontend bölegi React esasynda döredildi we brauzerde işleýär. Frontend ulanyjydan parametrleri alýar, hasaplama soragyny backend bölegine iberýär, gelen netijeleri kabul edýär we olary ekranda görkezýär. Şeýlelikde, frontend programma ulgamynyň görünýän we interaktiw bölegi bolup durýar.",
                "Backend bölegi Python we FastAPI esasynda döredildi. Backend hasaplama algoritmini, maglumat modellerini, API endpointlerini we AI bilen aragatnaşygy öz içine alýar. Frontend bilen backend arasynda maglumat alyş-çalşygy HTTP soraglary arkaly amala aşyrylýar.",
                "Bu arhitektura programmanyň böleklerini biri-birinden belli derejede garaşsyz edýär. Interfeýsiň dizaýny üýtgedilende hasaplama algoritmini doly täzeden ýazmak zerur bolmaýar. Şeýle hem backend bölegine täze hasaplama formulalary goşulanda frontend diňe gelen maglumatlaryň görnüşine laýyklaşdyrylyp bilner.",
            ],
        ),
        (
            "2.3. Backend böleginiň taslanylyşy",
            [
                "Backend programma ulgamynyň hasaplaýjy we maglumatlary gaýtadan işleýän merkezi hökmünde çykyş edýär. Diplom işinde backend üçin Python programmirleme dili saýlandy. Python sanly hasaplamalar, maglumatlary işlemek we web API döretmek üçin amatly diliň biri hasaplanýar.",
                "FastAPI framework-i REST API hyzmatlaryny döretmek üçin ulanyldy. FastAPI soraglary kabul etmek, jogaplary JSON görnüşinde gaýtarmak, maglumat modelleri bilen işlemek we API dokumentasiýasyny awtomatik emele getirmek ýaly mümkinçilikleri berýär. Bu aýratynlyklar backend bölegini tertipli gurmaga kömek edýär.",
                "Pydantic modelleri giriş maglumatlarynyň gurluşyny kesgitlemek üçin ulanylýar. Mysal üçin, tok aralygy, cos φ bahalary, reaktoryň kuwwaty we ädimler aýratyn meýdanlar hökmünde berilýär. Model derejesinde maglumatlaryň görnüşini barlamak backend böleginiň ygtybarlylygyny ýokarlandyrýar.",
                "Sanly hasaplamalarda NumPy kitaphanasynyň mümkinçiliklerinden peýdalanylýar. NumPy sanlar toplumlaryny döretmegi, aralyklar boýunça bahalary emele getirmegi, ortaça, minimal we maksimal bahalary tapmagy ýeňilleşdirýär. Bu bolsa köp nokatly hasaplamalary çalt ýerine ýetirmäge şert döredýär.",
                "Backendde iki esasy API ugry göz öňünde tutuldy. Birinjisi /calculate endpointi bolup, hasaplama netijelerini almak üçin ulanylýar. Ikinjisi /chat endpointi bolup, AI kömekçi bilen sorag-jogap etmek üçin hyzmat edýär. Her endpointiň aýratyn wezipesiniň bolmagy programma logikasyny düşnükli edýär.",
            ],
        ),
        (
            "2.4. REST API, JSON we maglumat modeli",
            [
                "Frontend we backend bölekleriniň arasynda maglumat alyş-çalşygy REST API ýörelgesine esaslanýar. REST API web-programmalarda müşderi bilen serweriň HTTP protokoly arkaly standart görnüşde aragatnaşyk etmegine mümkinçilik berýär. Bu programma gurluşyny düşnükli we giňeldip bolýan görnüşde saklaýar.",
                "Ulanyjy hasaplama düwmesini basanda frontend /calculate endpointine POST soragyny iberýär. Soragyň içinde başlangyç parametrler JSON görnüşinde ýerleşýär. JSON ýeňil we strukturalaşdyrylan format bolany üçin, ol JavaScript we Python arasynda maglumat alyş-çalşygy üçin amatlydyr.",
                "Backend gelen JSON maglumatlaryny Pydantic modeli arkaly barlaýar we hasaplama algoritmine geçirýär. Hasaplama tamamlanandan soň jogapda umumy görkeziji bahalar we nokatlar sanawy gaýtarylýar. Her nokatda tok, kuwwat koeffisiýenti, naprýaženiýe, aktiw kuwwat, reaktiw kuwwat we aktiw ýitgi ýaly meýdanlar saklanýar.",
                "Şeýle maglumat modeli frontend böleginde netijeleri dürli görnüşde görkezmäge mümkinçilik berýär. Kartlar umumy görkezijileri ulanýar, grafikler nokatlar sanawyndan degişli koordinatalary alýar, tablisa bolsa şol sanawdaky ähli maglumatlary setirler görnüşinde görkezýär.",
                "JSON modeliniň açyk gurluşy geljekki giňeltmeler üçin hem amatlydyr. Mysal üçin, soňra liniýanyň uzynlygy, geçirijiniň garşylygy, temperatura koeffisiýenti ýa-da dürli liniýa görnüşleri goşulsa, API jogabyna täze meýdanlar girizmek arkaly programma kämilleşdirilip bilner.",
            ],
        ),
        (
            "2.5. Frontend böleginiň taslanylyşy we ulanylan tehnologiýalar",
            [
                "Frontend bölegi ulanyjy bilen programma ulgamynyň arasynda esasy interaktiw gatlakdyr. Diplom işinde frontend React tehnologiýasy esasynda döredildi. React interfeýsi komponentler görnüşinde gurmaga mümkinçilik berýär. Bu çemeleşme parametrler panelini, netijeler kartlaryny, grafik panelini, tablisa bölegini we AI chat panelini aýratyn bölekler hökmünde gurmaga şert döredýär.",
                "TypeScript ulanylmagy frontend kodunyň ygtybarlylygyny ýokarlandyrýar. Hasaplama netijeleriniň görnüşleri öňünden kesgitlenende, programma ýazylýan wagtynda käbir ýalňyşlyklary öňünden ýüze çykarmak mümkin bolýar. Bu aýratynlyk sanly maglumatlar bilen işleýän hasaplama programmasy üçin örän peýdalydyr.",
                "Vite gurşawy frontend taslamasyny işläp düzmek we ýygnamak üçin ulanyldy. Vite lokal serweri çalt işe goýberýär, kod üýtgän wagty interfeýsi tiz täzeläp görkezýär we taslamany önümçilik görnüşinde ýygnamaga mümkinçilik berýär. Bu dörediş prosesini ýeňilleşdirýär.",
                "Interfeýs elementleri üçin Material UI komponentleri ulanyldy. Tekst meýdanlary, düwmeler, kartlar, segmentlenen dolandyryjylar we ikonlar tertipli görnüşde berilýär. Şeýle taýýar komponentleriň ulanylmagy interfeýsiň birmeňzeş stilini saklamaga we ulanyja düşnükli iş tertibini döretmäge kömek edýär.",
                "Grafikler üçin Recharts kitaphanasy saýlandy. Recharts React bilen amatly işleýär we çyzykly grafikler, oklar, düşündiriş bellikleri we interaktiw maglumat görkezmeleri ýaly mümkinçilikleri berýär. Programmadaky tok, naprýaženiýe, aktiw kuwwat, reaktiw kuwwat we ýitgi baglylyklary şu kitaphana arkaly görkezilýär.",
            ],
        ),
        (
            "2.6. Wizualizasiýa, lokalizasiýa we ulanyjy interfeýsi",
            [
                "Ulanyjy interfeýsiniň esasy wezipesi hasaplama prosesini düşnükli we çalt ýerine ýetirmäge kömek etmekdir. Şonuň üçin sahypada giriş maglumatlary, esasy netijeler, grafikler, AI kömekçi we tablisa logiki tertipde ýerleşdirildi. Artykmaç uzyn skroll meselesini azaltmak üçin grafikler bir panelde režim boýunça çalşylýar.",
                "Netijeler kartlar görnüşinde görkezilýär. Ortaça ýitgi, minimal ýitgi, maksimal ýitgi we hasaplama nokatlarynyň sany ulanyja umumy ýagdaýy çalt bahalandyrmaga mümkinçilik berýär. Bu kartlar hasaplama tamamlanan badyna täzelenýär.",
                "Grafikler tehniki netijeleriň iň möhüm wizual bölegidir. Ulanyjy ýitgileriň tokdan baglylygyny, naprýaženiýäniň üýtgemegini, aktiw we reaktiw kuwwatyň ýagdaýyny hem-de cos φ boýunça deňeşdirmäni görüp bilýär. Grafikleriň bir panelde berilmegi interfeýsi has ykjam edýär.",
                "Tablisa jikme-jik san maglumatlaryny görkezmek üçin ulanylýar. Grafik umumy tendensiýany görkezýän bolsa, tablisa her bir hasaplama nokadynyň anyk bahalaryny görkezýär. Şeýlelikde, ulanyjy hem umumy seljermäni, hem-de anyk san maglumatlaryny bir programmada alyp bilýär.",
                "Programmada türkmen we rus dilleri goldanylýar. Dil saýlanylanda interfeýsdäki ýazgylar, düwmeler, grafik atlary, tablisa sütünleri we AI kömekçiniň başlangyç habarlary degişli dile geçirilýär. Lokalizasiýa programma bilen ýerli ulanyjylaryň has amatly işlemegine mümkinçilik berýär.",
            ],
        ),
        (
            "2.7. AI kömekçi, konfigurasiýa we ulgamyň giňeldilmegi",
            [
                "AI kömekçi programma ulgamyna düşündiriş beriji modul hökmünde goşuldy. Ulanyjy hasaplama netijelerini alandan soň, şol netijeler boýunça goşmaça düşündiriş sorap bilýär. Bu aýratynlyk programma üpjünçiligini diňe sanlary görkezýän gural däl-de, interaktiw okuw we maslahat beriji ulgam derejesine çykarýar.",
                "AI kömekçiniň işleýşi frontend we backend arasynda aýratyn /chat endpointi arkaly amala aşyrylýar. Frontend ulanyjynyň soragyny, saýlanan dili we hasaplama netijeleriniň gysga mazmunyny backend bölegine iberýär. Backend bu maglumatlar esasynda AI modeline niýetlenen prompt taýýarlaýar we jogaby frontend bölegine gaýtaryp berýär.",
                "AI integrasiýasynda konfigurasiýa meselesi aýratyn ähmiýete eýedir. API açary programma kodunyň içinde açyk saklanmaly däldir. Has dogry usul açary serwer gurşawynyň üýtgeýjisi hökmünde saklamakdyr. Bu çemeleşme howpsuzlygy ýokarlandyrýar we programma ýerleşdirilende gizlin maglumatlaryň goralmagyna kömek edýär.",
                "Programma ulgamynyň giňeldilmegi üçin birnäçe ugur göz öňünde tutulyp bilner. Geljekde PDF ýa-da Excel hasabat eksporty, hasaplamalaryň taryhy, maglumat bazasy, ulanyjy hasaplary, dürli liniýa görnüşleri, geçirijiniň materialyna bagly hasaplama we has çuň AI seljerme mümkinçilikleri goşulyp bilner.",
                "Şeýlelikde, ikinji bölümde web-programmanyň taslanylyşy kompýuter ylymlary nukdaýnazaryndan beýan edildi. Bu bölüm birinji bölümde kesgitlenen predmet meselesini gaýtalaman, ony çözmek üçin döredilen programma arhitekturasyny, tehnologiýalary, API gurluşyny, interfeýsi, lokalizasiýany we AI integrasiýasyny açyp görkezýär.",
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
