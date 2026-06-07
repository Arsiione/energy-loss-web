from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


OUT_DOCX = Path("docs") / "diplom_sozbashy_giris_turkmen.docx"
OUT_TXT = Path("docs") / "diplom_sozbashy_giris_turkmen.txt"
CHAPTER1_TXT = Path("docs") / "diplom_bolum_1_turkmen.txt"
CHAPTER2_TXT = Path("docs") / "diplom_bolum_2_turkmen.txt"
ILLUSTRATION_DIR = Path("docs") / "illustrations"
IMAGE_INSERTIONS = {
    CHAPTER1_TXT: {
        "1.1. Elektrik energiýasynyň ýitgileriniň mazmuny we ähmiýeti": [
            (
                ILLUSTRATION_DIR / "bolum1_1_energiya_yitgileri.png",
                "Surat 1.1. Elektrik energiýasynyň geçirilişinde ýitgileriň döreýiş shemasy.",
            )
        ],
        "1.3. Tok güýjüniň we kuwwat koeffisiýentiniň ýitgilere täsiri": [
            (
                ILLUSTRATION_DIR / "bolum1_2_parametr_tasiri.png",
                "Surat 1.2. Tok güýji we cos φ bahasynyň energiýa ýitgilerine täsiri.",
            )
        ],
    },
    CHAPTER2_TXT: {
        "2.2. Müşderi-serwer arhitekturasy": [
            (
                ILLUSTRATION_DIR / "bolum2_1_arhitektura.png",
                "Surat 2.1. Web-programmanyň müşderi-serwer arhitekturasy.",
            )
        ],
        "2.4. REST API, JSON we maglumat modeli": [
            (
                ILLUSTRATION_DIR / "bolum2_2_maglumat_akymy.png",
                "Surat 2.2. Hasaplama maglumatlarynyň frontend, backend we AI kömekçi boýunça hereketi.",
            )
        ],
    },
}


SOZBASHY = [
    "Häzirki döwürde dünýäde sanly tehnologiýalaryň çalt depginler bilen ösmegi energetika, senagat, bilim, hyzmatlar ulgamy we gündelik durmuş bilen gönüden-göni baglanyşyklydyr. Kompýuter ulgamlary, web-programmalar, maglumatlary gaýtadan işleýän serwer tehnologiýalary, emeli aň, maglumatlaryň wizualizasiýasy we awtomatlaşdyrylan hasaplama ulgamlary häzirki zaman jemgyýetiniň möhüm bölegine öwrülýär. Şol sebäpli tehniki hasaplamalary sanly serişdeler arkaly ýerine ýetirmek, netijeleri çalt almak we olary ulanyja düşnükli görnüşde görkezmek döwrebap ösüşiň wajyp ugurlarynyň biri bolup durýar.",
    "Elektrik energetikasy milli ykdysadyýetiň esasy pudaklarynyň biri bolup, elektrik energiýasyny öndürmek, geçirmek, paýlamak we sarp edijilere ygtybarly ýetirmek ýaly möhüm wezipeleri ýerine ýetirýär. Elektrik energiýasy uzak aralyklar boýunça geçiriji liniýalar arkaly iberilende onuň belli bir bölegi ýitgi görnüşinde ýüze çykýar. Bu ýitgiler geçirijileriň garşylygy, tok güýji, naprýaženiýe derejesi, kuwwat koeffisiýenti, reaktiw kuwwat we liniýanyň iş düzgüni bilen baglanyşyklydyr.",
    "Energiýa ýitgileriniň dogry hasaplanylmagy elektrik ulgamynyň tygşytly, ygtybarly we netijeli işlemegi üçin möhüm ähmiýete eýedir. Ýitgileriň artmagy öndürilýän energiýanyň peýdaly sarp edijä ýetýän bölegini azaldýar, ykdysady çykdajylary ýokarlandyrýar we elektrik ulgamynyň işiniň hiline täsir edýär. Şonuň üçin elektrik geçiriji liniýalarda tok güýjüniň, cos φ bahasynyň, reaktiw kuwwatyň we beýleki parametrleriň ýitgilere edýän täsirini öwrenmek wajyp meseleleriň biri hasaplanýar.",
    "Adaty ýagdaýda şeýle hasaplamalar el bilen ýa-da ýönekeý tablisalar arkaly ýerine ýetirilip bilner. Emma dürli tok aralyklary, kuwwat koeffisiýentleri we reaktiw kuwwat bahalary boýunça köp sanly wariantlary deňeşdirmek zerur bolanda el bilen hasaplamak köp wagt talap edýär. Mundan başga-da, gaýtalanýan hasaplamalarda adam ýalňyşlyklarynyň ýüze çykmak ähtimallygy ýokarlanýar. Bu ýagdaý inženerçilik hasaplamalaryny awtomatlaşdyrmagyň zerurdygyny görkezýär.",
    "Bu diplom işinde ýokary naprýaženiýeli elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak we seljermek üçin web-programma işläp taýýarlamak meselesi garalýar. Programma ulanyjydan başlangyç parametrleri kabul edýär, backend böleginde hasaplama algoritmini ýerine ýetirýär, frontend böleginde bolsa netijeleri kartlar, grafikler we tablisa görnüşinde görkezýär. Şeýle çemeleşme hasaplama prosesini çaltlaşdyrýar we netijeleriň seljermesini ulanyjy üçin has düşnükli edýär.",
    "Taslamanyň esasy aýratynlygy onuň kompýuter ylymlarynyň häzirki zaman serişdelerine esaslanmagyndadyr. Frontend bölegi React, TypeScript, Vite, Material UI we Recharts tehnologiýalary arkaly döredilýär. Backend bölegi Python, FastAPI, Pydantic we NumPy serişdeleri bilen işlenip düzülýär. Frontend we backend bölekleriniň arasynda maglumat alyş-çalşygy REST API we JSON formaty arkaly amala aşyrylýar. Bu gurluş programma üpjünçiligini modully, giňeldip bolýan we ulanyjy üçin amatly görnüşde döretmäge mümkinçilik berýär.",
    "Diplom işinde döredilýän web-programmada emeli aň kömekçisi hem göz öňünde tutulýar. AI kömekçi hasaplama netijelerini düşündirmek, ulanyjynyň soraglaryna jogap bermek we parametrleriň ýitgilere edýän täsirini düşündirmek üçin ulanylýar. Mundan başga-da, programma türkmen we rus dillerinde işlemek mümkinçiligi bilen üpjün edilýär. Iki dilli interfeýs programma bilen dürli ulanyjylaryň amatly işlemegine ýardam berýär.",
    "Diplom işiniň amaly ähmiýeti, işlenip taýýarlanylýan web-programmanyň okuw prosesinde, inženerçilik hasaplamalarynda, laboratoriýa işlerinde we elektrik energetikasy bilen baglanyşykly başlangyç seljerme işlerinde ulanylyp bilinmegindedir. Programma ulanyja energiýa ýitgileriniň üýtgeýşini grafikler arkaly görmäge, tablisa maglumatlaryny deňeşdirmäge we AI kömekçiniň düşündirişi arkaly hasaplama netijelerine has gowy düşünmäge mümkinçilik berýär.",
    "Şeýlelikde, elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplaýan web-programmany işläp taýýarlamak energetika pudagynyň amaly meseleleri bilen kompýuter tehnologiýalarynyň mümkinçiliklerini birleşdirýär. Bu taslama energiýa ýitgilerini seljermek, hasaplamalary awtomatlaşdyrmak, netijeleri wizual görkezmek we ulanyjy bilen interaktiw aragatnaşyk gurmak boýunça ähmiýetli programma çözgüdi bolup durýar.",
]


GIRIS = [
    ("Derňewiň obýekti:", "ýokary naprýaženiýeli elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak, bu hasaplamalary web-programma arkaly awtomatlaşdyrmak we netijeleri grafik, tablisa hem-de AI düşündirişi görnüşinde seljermek ulgamy."),
    ("Işiň maksady:", "elektrik geçiriji liniýalarda tok güýji, kuwwat koeffisiýenti, naprýaženiýe we reaktiw kuwwat ýaly parametrleriň energiýa ýitgilerine edýän täsirini hasaplaýan, netijeleri wizual görnüşde görkezýän, türkmen we rus dillerini goldaýan hem-de AI kömekçi arkaly düşündiriş berýän web-programmany taslamak we işläp taýýarlamak."),
    ("Wajyplygy.", "Häzirki döwürde energetika pudagynda elektrik energiýasyny tygşytly ulanmak, ýitgileri azaltmak we elektrik geçiriji ulgamlaryň netijeliligini ýokarlandyrmak möhüm meseleleriň biri bolup durýar. Elektrik energiýasy öndürilenden soň sarp edijilere uzak aralyklar boýunça ýetirilýär. Bu prosesde geçiriji liniýalarda ýüze çykýan aktiw we reaktiw häsiýetli hadysalar energiýanyň belli bir böleginiň ýitmegine getirýär."),
    ("", "Ýokary naprýaženiýeli liniýalarda energiýa ýitgileri tok güýjüniň, cos φ bahasynyň, naprýaženiýäniň we reaktiw kuwwatyň üýtgemegine baglylykda dürli derejede ýüze çykýar. Bu parametrleriň täsirini el bilen seljermek çylşyrymly bolup, köp sanly hasaplama kombinasiýalaryny talap edýär. Şonuň üçin şeýle hasaplamalary programma üpjünçiligi arkaly awtomatlaşdyrmak hem wagt tygşytlylygy, hem-de netijeleriň takyklygy üçin ähmiýetlidir."),
    ("", "Kompýuter tehnologiýalarynyň ösmegi inženerçilik hasaplamalaryny täze derejä çykarmaga mümkinçilik berýär. Web-programmalar aýratyn gurnama talap etmezden brauzer arkaly ulanylyp bilýär. Frontend we backend böleklerine bölünen müşderi-serwer arhitekturasy hasaplama logikasyny interfeýsden aýyrmak, maglumatlary REST API arkaly geçirmek we netijeleri grafiki görnüşde görkezmek üçin amatly şert döredýär."),
    ("", "Şu diplom işiniň wajyplygy elektrik energetikasyndaky amaly hasaplama meselesini kompýuter ylymlarynyň häzirki zaman usullary bilen çözmäge gönükdirilendigindedir. Programma arkaly ulanyjy başlangyç parametrleri girizýär, hasaplama algoritmi backend böleginde ýerine ýetirilýär, netijeler frontend böleginde kartlar, grafikler we tablisa görnüşinde görkezilýär. AI kömekçi bolsa ulanyja alnan netijeleri düşündirmäge ýardam berýär."),
    ("Amaly gymmatlygy:", "işlenip taýýarlanylýan web-programma elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak we seljermek üçin ulanylyp bilner. Programma tok aralyklaryny, cos φ bahalaryny, naprýaženiýe we reaktiw kuwwat parametrlerini girizmäge, dürli iş düzgünleri boýunça hasaplama geçirmäge, ortaça, minimal we maksimal ýitgileri görkezmäge, netijeleri grafik we tablisa görnüşinde deňeşdirmäge mümkinçilik berýär."),
    ("", "Işiň dowamynda frontend böleginde React, TypeScript, Vite, Material UI we Recharts tehnologiýalary ulanylýar. Backend bölegi Python programmirleme dili, FastAPI framework-i, Pydantic maglumat modelleri we NumPy sanly hasaplama kitaphanasy esasynda döredilýär. Maglumat alyş-çalşygy REST API we JSON formaty arkaly amala aşyrylýar. AI kömekçi bilen integrasiýa bolsa ulanyjynyň hasaplama netijeleri boýunça soraglaryna jogap bermäge mümkinçilik döredýär."),
    ("Garaşylýan netijeler:", "ýokary naprýaženiýeli elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak üçin algoritmiň işlenip düzülmegi, web-programmanyň frontend we backend bölekleriniň döredilmegi, REST API arkaly maglumat alyş-çalşygynyň üpjün edilmegi, grafikleriň we tablisalaryň döredilmegi, türkmen-rus dilli interfeýsiň goşulmagy hem-de AI kömekçiniň hasaplama netijelerini düşündirmek üçin ulanylmagy göz öňünde tutulýar."),
    ("Teklip:", "döredilýän web-programmany elektrik energetikasy boýunça okuw işlerinde, laboratoriýa sapaklarynda, başlangyç inženerçilik hasaplamalarynda we energiýa ýitgilerini seljermek bilen baglanyşykly amaly meselelerde ulanmak maksadalaýykdyr. Programma ulanyja hasaplama prosesini awtomatlaşdyrmaga, netijeleri tiz deňeşdirmäge we energiýa ýitgilerine täsir edýän parametrleri has düşnükli öwrenmäge ýardam berer."),
]


ZAHMETI_GORAMAK = [
    ("sub", "Taslanýan obýektiň zähmeti goramak boýunça häsiýetnamasy"),
    ("p", "Taslanýan obýekt ýokary naprýaženiýeli elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplamak üçin döredilýän web-programmadyr. Programma bilen işlemek esasan kompýuter, monitor, klawiatura, syçanjyk, lokal serwer we internet ulgamy arkaly amala aşyrylýar. Şonuň üçin bu bölümde esasy üns elektrik howpsuzlygyna, kompýuter bilen işlemekde ergonomika talaplaryna, iş otagynyň mikroklimatyna, ýagtylandyrylyşyna, ýangyn howpsuzlygyna we maglumat howpsuzlygyna gönükdirilýär."),
    ("p", "Web-programma gönüden-göni ýokary naprýaženiýeli elektrik enjamlaryny dolandyrmaýar. Emma programma elektrik energetikasy bilen baglanyşykly hasaplamalary ýerine ýetirýär we kompýuter tehnikasynyň kömegi bilen ulanylýar. Şol sebäpli zähmeti goramak çäreleri hem iki ugur boýunça seredilýär: kompýuter bilen işleýän ulanyjynyň saglygyny goramak we elektrik enjamlary bilen işlenende umumy howpsuzlyk düzgünlerini berjaý etmek."),
    ("sub", "Kompýuter bilen işlemekde zähmeti goramak"),
    ("p", "Zähmeti goramak işgärleriň zähmet çekýän mahalynda saglygyny we ömrüni goramagy üpjün edýän guramaçylyk, tehniki, sanitar-gigiýeniki, hukuk we bejeriş-profilaktiki çäreleriň ulgamydyr. Kompýuter bilen uzak wagtlap işlenende gözüň ýadamagy, oňurganyň dartgynlygy, elleriň we boýnuň agyrmagy, psihologik ýadawlyk ýaly ýagdaýlar ýüze çykyp biler. Şonuň üçin iş ýeriniň dogry guralmagy möhüm ähmiýete eýedir."),
    ("p", "Monitor ulanyjynyň gözünden takmynan 50-70 sm aralykda ýerleşdirilmelidir. Monitoryň ýokarky bölegi gözüň derejesine golaý bolmaly, ekran bolsa aşa ýagty ýa-da aşa garaňky bolmaly däldir. Klawiatura we syçanjyk ulanyjynyň eli tebigy ýagdaýda ýerleşer ýaly goýulmalydyr. Oturgyç beýikligi sazlanylýan, arkasy goldaw berýän görnüşde bolmaly."),
    ("p", "Kompýuter bilen işlenende her 45-60 minutdan soň 5-10 minutlyk arakesme etmek maslahat berilýär. Arakesmede gözi dynç almak, ýeňil maşklar etmek we otagyň howasyny täzelemek peýdalydyr. Bu çäreler ulanyjynyň iş öndürijiligini saklamaga we saglyk bilen bagly töwekgelçilikleri azaltmaga ýardam berýär."),
    ("sub", "Elektrik howpsuzlygy"),
    ("p", "Elektrik togy adam üçin howply fiziki faktordyr. Kompýuter enjamlary adatça 220 V naprýaženiýeli elektrik setinden iýmitlenýär. Şonuň üçin kompýuter, monitor, marşrutizator, zarýad beriji enjamlar we beýleki elektrik serişdeleri diňe abat rozetkalar arkaly birikdirilmelidir. Zeper ýeten kabelleri, açyk simleri ýa-da nädogry işleýän uzaldyjylary ulanmak gadagan edilýär."),
    ("p", "Kompýuter enjamlaryny ulanýan iş ýerinde goragly ýere birikdirilen rozetkalaryň, naprýaženiýeden goraýan süzgüçleriň we zerur ýagdaýda üznüksiz iýmit çeşmesiniň ulanylmagy maksadalaýykdyr. Enjamlar tok astynda bolanda olaryň içki böleklerini açmak, çygly el bilen elektrik simlerine degmek ýa-da suwuklygyň elektrik enjamlaryna dökülmegine ýol bermek bolmaýar."),
    ("p", "Elektrik togyndan zeper ýeten adama ilkinji kömek berlende ilki bilen toguň täsirini togtatmaly. Munuň üçin elektrik iýmitini öçürmek, ejir çekeni tok geçiriji bölekden izolirleýji serişde bilen aýyrmak we tiz wagtda lukmançylyk kömegini çagyrmak zerurdyr. Ejir çekeniň dem alşy we ýürek urşy bolmasa, lukman gelýänçä emeli dem bermek we ýürek massažyny geçirmek dowam etdirilmelidir."),
    ("sub", "Iş otagynyň mikroklimaty we howa çalşygy"),
    ("p", "Kompýuter bilen işlenilýän otagda mikroklimatyň kadaly bolmagy ulanyjynyň iş ukybyna göni täsir edýär. Otagyň temperaturasy, howanyň çyglylygy we hereket tizligi sanitar-gigiýeniki talaplara laýyk saklanmalydyr. Ofis we kompýuter otaglarynda amatly temperatura 20-24 °C, otnositel çyglylyk 40-60 %, howa hereketiniň tizligi bolsa takmynan 0,1-0,2 m/sek aralygynda bolmalydyr."),
    ("p", "Taslanýan programma bilen işlenilýän kompýuter otagynyň ölçeglerini A·B·H = 6·5·3 m diýip kabul edýäris. Bu ýagdaýda otagyň göwrümi aşakdaky formula boýunça kesgitlenýär:"),
    ("formula", "V = A·B·H = 6·5·3 = 90 m³."),
    ("p", "Kompýuter otagy üçin howa çalyşygynyň kratnostyny K = 3 1/sag diýip kabul edýäris. Talap edilýän howa çalyşygynyň möçberi şu formula boýunça hasaplanylýar:"),
    ("formula", "L = K·V = 3·90 = 270 m³/sag."),
    ("p", "Eger otagda 4 adam işleýär diýip kabul edilse we bir adam üçin zerur arassa howanyň möçberi 60 m³/sag bolsa, sanitar talap boýunça zerur howa möçberi Ls = 4·60 = 240 m³/sag bolýar. Hasaplanan 270 m³/sag baha bu talapdan uly bolany üçin, otagyň howa çalşygy kompýuter bilen işlemek üçin ýeterlik hasaplanýar."),
    ("sub", "Iş ýeriniň ýagtylandyrylyşy"),
    ("p", "Ýagtylandyryşyň ýeterlik bolmazlygy gözüň ýadamagyna, ünsüň peselmegine we iş öndürijiliginiň azalmagyna getirip biler. Kompýuter bilen işlenilýän otagda ýagtylyk ekranda şöhlelenme döretmeli däldir. Tebigy we emeli ýagtylandyryş bilelikde ulanylanda iş ýeriniň ýagtylygy deň paýlanmalydyr."),
    ("p", "Kompýuter otagy üçin talap edilýän ýagtylandyryşy E = 300 lk diýip kabul edýäris. Otagyň meýdany S = A·B = 6·5 = 30 m². Ätiýaçlyk koeffisiýentini k = 1,5, ýagtylygyň birmeňzeş düşme koeffisiýentini z = 1,1, ýagtylyk akymynyň peýdalanyş koeffisiýentini η = 0,5 diýip kabul edýäris. Gerek bolan umumy ýagtylyk akymy şeýle hasaplanylýar:"),
    ("formula", "Ф = (E·S·k·z) / η = (300·30·1,5·1,1) / 0,5 = 29700 lm."),
    ("p", "Eger bir LED çyranyň ýagtylyk akymy 3600 lm bolsa, gerekli çyralaryň sany aşakdaky ýaly kesgitlenýär:"),
    ("formula", "N = Ф / Фl = 29700 / 3600 = 8,25."),
    ("p", "Hasaplama netijesinde çyralaryň sanyny ýokary tarapa tegelekläp, N = 9 sany LED çyra kabul edilýär. Şeýle ýerleşdiriş kompýuter otagynyň ýagtylandyrylyşynyň kadaly bolmagyny üpjün edýär."),
    ("sub", "Ýangyn howpsuzlygy"),
    ("p", "Kompýuter otaglarynda ýangyn howpy esasan elektrik simleriniň aşa gyzmagy, nädogry birikdirilen uzaldyjylar, tozanlanan elektrik enjamlary we naprýaženiýe üýtgemeleri bilen baglanyşykly bolup biler. Şonuň üçin ähli elektrik enjamlary abat ýagdaýda saklanmaly, rozetkalara rugsat edilenden artyk ýük salynmaly däldir."),
    ("p", "Naprýaženiýe astyndaky elektrik enjamlarynda ýüze çykýan ýangyny suw bilen söndürmek bolmaýar. Şeýle ýagdaýlarda kömürturşy gazly ýa-da poroşok görnüşli ýangyn söndürijiler ulanylmalydyr. Iş otagynda ýangyn söndüriji serişde, ýangyn barada habar beriş tertibi we ewakuasiýa ýoly görkezilen bolmalydyr."),
    ("sub", "Programma bilen işlemekde maglumat howpsuzlygy"),
    ("p", "Taslanýan web-programma hasaplama maglumatlary we AI kömekçi bilen aragatnaşyk etmek üçin API hyzmatlaryny ulanýar. Maglumat howpsuzlygyny üpjün etmek üçin API açarlary programma kodunyň içinde açyk görnüşde saklanmaly däldir. Olar serweriň gurşaw üýtgeýjilerinde ýa-da aýratyn goragly konfigurasiýa faýlynda ýerleşdirilmelidir."),
    ("p", "Programma bilen işlenende ulanyjynyň girizen parametrleri dogry barlanmalydyr. Nädogry san bahalary, boş meýdanlar ýa-da çäkden çykýan maglumatlar hasaplama netijelerine täsir edip biler. Şonuň üçin frontend we backend derejelerinde giriş maglumatlaryny barlamak zähmeti goramak we ygtybarly programma üpjünçiligi nukdaýnazaryndan hem möhüm hasaplanýar."),
    ("sub", "Zähmeti goramak boýunça netije"),
    ("p", "Şeýlelikde, taslanýan web-programmany işläp düzmek we ulanmak bilen bagly zähmeti goramak çäreleri kompýuter iş ýeriniň dogry guralyşyny, elektrik howpsuzlygyny, mikroklimatyň kadalaşdyrylmagyny, ýagtylandyryşyň hasaplanylmagyny, ýangyn howpsuzlygyny we maglumat howpsuzlygyny öz içine alýar. Bu çäreleriň ýerine ýetirilmegi ulanyjynyň saglygyny goramaga, işiň netijeliligini ýokarlandyrmaga we programma ulgamynyň ygtybarly işlemegine ýardam berýär."),
]


YKDYSADY = [
    ("sub", "Programma üpjünçiligini işläp taýýarlamagyň ykdysady esaslandyrylyşy"),
    ("p", "Diplom taslamasynyň ykdysady bölüminde ýokary naprýaženiýeli elektrik geçiriji liniýalarda energiýa ýitgilerini hasaplaýan web-programmany işläp taýýarlamak üçin sarp edilýän zähmet, çykdajylar we garaşylýan ykdysady netijelilik hasaplanylýar. Taslamanyň ykdysady ähmiýeti hasaplamalary el bilen ýerine ýetirmek üçin sarp edilýän wagty azaltmakdan, netijeleriň takyklygyny ýokarlandyrmakdan we inženerçilik seljermesini awtomatlaşdyrmakdan ybaratdyr."),
    ("p", "Programma üpjünçiligi açyk çeşmeli tehnologiýalaryň, ýagny React, TypeScript, Vite, Python, FastAPI, NumPy we Recharts ýaly serişdeleriň kömegi bilen döredilýär. Bu tehnologiýalaryň ulanylmagy lisenzion programma satyn almak çykdajylaryny azaltmaga mümkinçilik berýär. Esasy çykdajylar programma işläp düzmek üçin sarp edilýän zähmet hakyndan, kompýuter enjamlarynyň ulanylyşyndan, internet we serwer hyzmatlaryndan hem-de resminamalaşdyrma çykdajylaryndan ybaratdyr."),
    ("sub", "Işleriň zähmet talap edişiniň hasaplanylyşy"),
    ("p", "Programmany işläp taýýarlamak üçin ýerine ýetirilýän işler birnäçe tapgyra bölünýär: predmet meselesini seljermek, hasaplama algoritmini düzmek, backend API hyzmatlaryny döretmek, frontend interfeýsini taýýarlamak, grafik we tablisa böleklerini goşmak, AI kömekçi we iki dilli interfeýsi sazlamak, synag geçirmek we resminama taýýarlamak."),
    ("p", "Işleriň zähmet talap edişini aşakdaky ýaly kabul edýäris:"),
    ("formula", "Predmet meselesini seljermek - 24 sagat;"),
    ("formula", "Hasaplama algoritmini düzmek - 24 sagat;"),
    ("formula", "Backend bölegini işläp düzmek - 40 sagat;"),
    ("formula", "Frontend interfeýsini işläp düzmek - 56 sagat;"),
    ("formula", "Grafikleri, tablisany we netijeler kartlaryny goşmak - 24 sagat;"),
    ("formula", "AI kömekçi we iki dilli interfeýsi sazlamak - 24 sagat;"),
    ("formula", "Synag geçirmek we resminama taýýarlamak - 32 sagat."),
    ("p", "Şeýlelikde, taslamanyň umumy zähmet talap edişi şuňa deňdir:"),
    ("formula", "Tum = 24 + 24 + 40 + 56 + 24 + 24 + 32 = 224 sagat."),
    ("p", "Bir işgäriň bir aýlyk iş wagtyny Faý = 160 sagat diýip kabul edýäris. Programma işläp taýýarlamak üçin zerur işçi sany aşakdaky formula boýunça kesgitlenýär:"),
    ("formula", "N = Tum / Faý = 224 / 160 = 1,4."),
    ("p", "Hasaplama netijesine görä, taslamany bellenen wagtda ýerine ýetirmek üçin 2 işgär kabul edilýär: programma düzüji we synag-resminama işleri bilen meşgullanýan hünärmen. Kiçi taslama hökmünde bu işi bir programma düzüji hem 1,4 aýyň dowamynda ýerine ýetirip biler."),
    ("sub", "Zähmet hakynyň hasaplanylyşy"),
    ("p", "Programma üpjünçiligini işläp taýýarlamaga gatnaşýan hünärmeniň ortaça bir sagatlyk tölegini Csag = 20 manat diýip kabul edýäris. Tarif boýunça zähmet haky aşakdaky formula bilen hasaplanylýar:"),
    ("formula", "Ztar = Tum · Csag = 224 · 20 = 4480 manat."),
    ("p", "Baýrak tölegi tarif zähmet hakynyň 10 %-i möçberinde kabul edilýär:"),
    ("formula", "Zbaýr = Ztar · 10 % = 4480 · 0,10 = 448 manat."),
    ("p", "Esasy zähmet haky tarif töleginden we baýrakdan ybaratdyr:"),
    ("formula", "Zes = Ztar + Zbaýr = 4480 + 448 = 4928 manat."),
    ("p", "Goşmaça zähmet haky esasy zähmet hakynyň 10 %-i möçberinde kabul edilýär:"),
    ("formula", "Zgoş = Zes · 10 % = 4928 · 0,10 = 492,8 manat."),
    ("p", "Umumy zähmet haky aşakdaky ýaly kesgitlenýär:"),
    ("formula", "Zum = Zes + Zgoş = 4928 + 492,8 = 5420,8 manat."),
    ("p", "Sosial gorag üçin geçirimleri umumy zähmet hakynyň 20 %-i möçberinde kabul edýäris:"),
    ("formula", "Ssos = Zum · 20 % = 5420,8 · 0,20 = 1084,16 manat."),
    ("sub", "Programma işläp düzmek üçin beýleki çykdajylar"),
    ("p", "Programmany döretmekde ulanylýan esasy programma serişdeleri açyk çeşmeli bolany üçin lisenzion programma satyn almak üçin goşmaça çykdajy göz öňünde tutulmaýar. Emma kompýuter enjamlarynyň ulanylyşy, internet, serwer synagy, elektrik energiýasy we resminamalaşdyrma üçin harajatlar hasaba alynýar."),
    ("p", "Kompýuter enjamlarynyň amortizasiýasyny hasaplamak üçin kompýuteriň bahasyny 6000 manat, ulanylyş möhletini 3 ýyl, aýlyk iş wagtyny 160 sagat diýip kabul edýäris. Taslama üçin 224 sagat sarp edilende amortizasiýa çykdajysy şeýle bolýar:"),
    ("formula", "Akomp = 6000 / (3·12·160) · 224 = 233,33 manat."),
    ("p", "Internet we lokal serwer synagy üçin çykdajylary 150 manat, resminamalaşdyrma we çap işleri üçin 200 manat, elektrik energiýasy we ownuk harajatlar üçin 100 manat diýip kabul edýäris. Şonda beýleki çykdajylaryň jemi:"),
    ("formula", "Çbeý = 233,33 + 150 + 200 + 100 = 683,33 manat."),
    ("p", "Seh we dolandyryş harajatlaryny esasy zähmet hakynyň 15 %-i möçberinde kabul edýäris:"),
    ("formula", "Çdol = Zes · 15 % = 4928 · 0,15 = 739,2 manat."),
    ("p", "Taslamanyň umumy özüne düşýän gymmaty aşakdaky ýaly kesgitlenýär:"),
    ("formula", "K = Zum + Ssos + Çbeý + Çdol = 5420,8 + 1084,16 + 683,33 + 739,2 = 7927,49 manat."),
    ("sub", "Programmany ulanmagyň ykdysady netijeliligi"),
    ("p", "Web-programmany ulanmagyň ykdysady peýdasy hasaplamalara sarp edilýän wagty azaltmak bilen baglanyşyklydyr. El bilen ýa-da ýönekeý tablisa arkaly bir doly hasaplama seljermesini geçirmek üçin ortaça 3 sagat wagt sarp edilýär diýip kabul edýäris. Programma arkaly şol hasaplama 0,25 sagatda ýerine ýetirilýär."),
    ("formula", "Ttyg = 3 - 0,25 = 2,75 sagat."),
    ("p", "Eger ýylyň dowamynda 150 sany hasaplama seljermesi geçirilse, onda tygşytlanýan umumy iş wagty aşakdaky ýaly bolýar:"),
    ("formula", "Týyl = 150 · 2,75 = 412,5 sagat."),
    ("p", "Bir sagatlyk iş wagtynyň bahasyny 20 manat diýip kabul etsek, ýyllyk zähmet tygşytlylygy şeýle kesgitlenýär:"),
    ("formula", "Eýyl = 412,5 · 20 = 8250 manat."),
    ("p", "Programma netijeleriň takyklygyny ýokarlandyrýar, gaýtalanýan hasaplamalarda ýalňyşlyklary azaltmaga we netijeleri grafik görnüşinde çalt seljermäge mümkinçilik berýär. Bu goşmaça peýdany ýyllyk tygşytlylygyň 10 %-i möçberinde kabul edýäris:"),
    ("formula", "Egoş = Eýyl · 10 % = 8250 · 0,10 = 825 manat."),
    ("p", "Umumy ýyllyk ykdysady netijelilik aşakdaky ýaly bolýar:"),
    ("formula", "Eum = Eýyl + Egoş = 8250 + 825 = 9075 manat."),
    ("p", "Taslamanyň özüni ödeýiş möhleti şu formula boýunça kesgitlenýär:"),
    ("formula", "Töz.öd. = K / Eum = 7927,49 / 9075 = 0,87 ýyl."),
    ("p", "Hasaplama netijesine görä, web-programmany işläp taýýarlamak üçin sarp edilen çykdajylar takmynan 0,87 ýylda özüni ödeýär. Bu bolsa taslamanyň ykdysady taýdan maksadalaýykdygyny görkezýär."),
    ("sub", "Ykdysady bölüm boýunça netije"),
    ("p", "Şeýlelikde, energiýa ýitgilerini hasaplaýan web-programmany işläp taýýarlamak üçin esasy çykdajylar zähmet haky, sosial geçirimler, kompýuter enjamlarynyň ulanylyşy we dolandyryş harajatlary bilen baglanyşyklydyr. Programma hasaplama wagtyny tygşytlaýar, netijeleriň takyklygyny ýokarlandyrýar we inženerçilik seljermesini awtomatlaşdyrýar. Alnan ykdysady görkezijiler taslamanyň amaly we ykdysady taýdan netijelidigini subut edýär."),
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


def add_heading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    set_font(run, bold=True)


def add_subheading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(text)
    set_font(run, bold=True)


def add_paragraph(doc, text, label="", centered=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if centered else WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Cm(0 if centered else 1.25)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(0)
    if label:
        label_run = p.add_run(label + " ")
        set_font(label_run, bold=True)
    run = p.add_run(text)
    set_font(run)


def add_figure(doc, image_path, caption):
    if not image_path.exists():
        raise FileNotFoundError(image_path)
    image_paragraph = doc.add_paragraph()
    image_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    image_paragraph.paragraph_format.first_line_indent = Cm(0)
    image_paragraph.paragraph_format.line_spacing = 1.0
    image_run = image_paragraph.add_run()
    image_run.add_picture(str(image_path), width=Cm(15.5))

    caption_paragraph = doc.add_paragraph()
    caption_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption_paragraph.paragraph_format.first_line_indent = Cm(0)
    caption_paragraph.paragraph_format.line_spacing = 1.5
    caption_paragraph.paragraph_format.space_after = Pt(6)
    caption_run = caption_paragraph.add_run(caption)
    set_font(caption_run, size=12)


def add_blocks(doc, blocks):
    for kind, text in blocks:
        if kind == "sub":
            add_subheading(doc, text)
        elif kind == "formula":
            add_paragraph(doc, text, centered=True)
        else:
            add_paragraph(doc, text)


def normalize_text_blocks(text):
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


def is_numbered_heading(text):
    return any(text.startswith(f"{chapter}.{index}.") for chapter in range(1, 6) for index in range(1, 20))


def add_chapter_from_txt(doc, path):
    blocks = normalize_text_blocks(path.read_text(encoding="utf-8"))
    output_blocks = []
    insertions = IMAGE_INSERTIONS.get(path, {})
    for index, block in enumerate(blocks):
        if index == 0:
            add_heading(doc, block)
        elif is_numbered_heading(block):
            add_subheading(doc, block)
        else:
            add_paragraph(doc, block)
        output_blocks.append(block)
        for image_path, caption in insertions.get(block, []):
            add_figure(doc, image_path, caption)
            output_blocks.append(caption)
    return output_blocks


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

    add_heading(doc, "SÖZBAŞY")
    for paragraph in SOZBASHY:
        add_paragraph(doc, paragraph)

    doc.add_page_break()
    add_heading(doc, "GIRIŞ")
    for label, paragraph in GIRIS:
        add_paragraph(doc, paragraph, label=label)

    doc.add_page_break()
    chapter1_blocks = add_chapter_from_txt(doc, CHAPTER1_TXT)

    doc.add_page_break()
    chapter2_blocks = add_chapter_from_txt(doc, CHAPTER2_TXT)

    doc.add_page_break()
    add_heading(doc, "ZÄHMETI GORAMAK")
    add_blocks(doc, ZAHMETI_GORAMAK)

    doc.add_page_break()
    add_heading(doc, "YKDYSADY BÖLÜM")
    add_blocks(doc, YKDYSADY)

    doc.save(OUT_DOCX)

    txt_lines = ["SÖZBAŞY", ""]
    txt_lines.extend(SOZBASHY)
    txt_lines.extend(["", "GIRIŞ", ""])
    for label, paragraph in GIRIS:
        txt_lines.append((label + " " + paragraph).strip())
    txt_lines.extend([""])
    txt_lines.extend(chapter1_blocks)
    txt_lines.extend([""])
    txt_lines.extend(chapter2_blocks)
    txt_lines.extend(["", "ZÄHMETI GORAMAK", ""])
    for kind, text in ZAHMETI_GORAMAK:
        txt_lines.append(text)
    txt_lines.extend(["", "YKDYSADY BÖLÜM", ""])
    for kind, text in YKDYSADY:
        txt_lines.append(text)
    OUT_TXT.write_text("\n\n".join(txt_lines), encoding="utf-8")


if __name__ == "__main__":
    build_document()
    with ZipFile(OUT_DOCX) as zf:
        xml = zf.read("word/document.xml").decode("utf-8")
    print(OUT_DOCX.resolve())
    print(f"question_marks={xml.count('?')}")
