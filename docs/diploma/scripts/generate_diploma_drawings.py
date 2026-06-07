from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

OUT = Path(__file__).resolve().parent / "diploma_drawings"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1600, 1000
BG = "#f8fafc"
TEXT = "#111827"
MUTED = "#475569"
BLUE = "#2563eb"
GREEN = "#059669"
AMBER = "#d97706"
RED = "#dc2626"
PURPLE = "#7c3aed"
CYAN = "#0891b2"
GRAY = "#64748b"
BORDER = "#cbd5e1"
WHITE = "#ffffff"

FONT_DIR = Path("C:/Windows/Fonts")
REG = str(FONT_DIR / "arial.ttf")
BOLD = str(FONT_DIR / "arialbd.ttf")


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


F_TITLE = font(44, True)
F_SUB = font(27, True)
F_BODY = font(24)
F_SMALL = font(20)
F_FORMULA = font(28, True)


def wrap_text(draw, text, fnt, max_width):
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            candidate = f"{line} {word}"
            if draw.textbbox((0, 0), candidate, font=fnt)[2] <= max_width:
                line = candidate
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def draw_box(draw, xy, title, body=None, color=BLUE):
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle(xy, radius=22, fill=WHITE, outline=BORDER, width=3)
    draw.rectangle((x1, y1, x2, y1 + 12), fill=color)
    draw.text((x1 + 24, y1 + 28), title, font=F_SUB, fill=TEXT)
    if body:
        y = y1 + 78
        for line in wrap_text(draw, body, F_BODY, x2 - x1 - 48):
            draw.text((x1 + 24, y), line, font=F_BODY, fill=MUTED)
            y += 34


def arrow(draw, start, end, color=GRAY, width=5):
    x1, y1 = start
    x2, y2 = end
    draw.line((x1, y1, x2, y2), fill=color, width=width)
    angle = math.atan2(y2 - y1, x2 - x1)
    size = 18
    points = [
        (x2, y2),
        (x2 - size * math.cos(angle - math.pi / 7), y2 - size * math.sin(angle - math.pi / 7)),
        (x2 - size * math.cos(angle + math.pi / 7), y2 - size * math.sin(angle + math.pi / 7)),
    ]
    draw.polygon(points, fill=color)


def draw_title(draw, text, subtitle=None):
    draw.text((70, 50), text, font=F_TITLE, fill=TEXT)
    if subtitle:
        draw.text((72, 108), subtitle, font=F_BODY, fill=MUTED)


def save(img, filename):
    path = OUT / filename
    img.save(path, quality=95)
    return path


def make_preview(paths):
    sheet = Image.new("RGB", (1000, 980), "white")
    draw = ImageDraw.Draw(sheet)
    small_font = font(18)
    for idx, path in enumerate(paths):
        image = Image.open(path).resize((480, 300))
        x = 20 + (idx % 2) * 500
        y = 20 + (idx // 2) * 320
        sheet.paste(image, (x, y))
        draw.text((x, y + 304), path.name, font=small_font, fill=TEXT)
    sheet.save(OUT / "preview_6_drawings.png", quality=95)


paths = []

# 1. Energy losses in a transmission line
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
draw_title(d, "Elektrik geçiriji liniýalarda energiýa ýitgileri", "Energy Loss Web taslamasynyň predmet esaslary")
draw_box(d, (70, 250, 330, 430), "Elektrik çeşmesi", "P, U, I", BLUE)
draw_box(d, (470, 230, 760, 450), "Ýokary naprýaženiýeli liniýa", "L = 300 km\nR = 0,02 Om/km", AMBER)
draw_box(d, (920, 250, 1180, 430), "Sarp ediji", "Peýdaly kuwwat", GREEN)
arrow(d, (330, 340), (470, 340), BLUE)
arrow(d, (760, 340), (920, 340), GREEN)
d.line((505, 505, 725, 505), fill=RED, width=7)
d.text((485, 535), "Ýylylyk ýitgileri", font=F_SUB, fill=RED)
d.text((478, 592), "P_loss = 3 · I^2 · R / 10^6", font=F_FORMULA, fill=TEXT)
d.text((110, 720), "Tok güýçlenende geçirijidäki I^2R görnüşli ýitgiler çalt artýar.", font=F_BODY, fill=MUTED)
d.text((110, 765), "Programma bu baglylygy sanly görnüşde hasaplaýar we grafikde görkezýär.", font=F_BODY, fill=MUTED)
paths.append(save(img, "01_elektrik_geciriji_liniyalarda_yitgiler.png"))

# 2. Calculation model
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
draw_title(d, "Hasaplama modeliniň umumy shemasy", "Giriş parametrlerinden netijelere çenli ýol")
draw_box(d, (70, 220, 430, 430), "Giriş parametrleri", "current_min/current_max\nstep_current\npf_min/pf_max\nreactor_mvar", BLUE)
draw_box(d, (620, 220, 980, 430), "Model hemişelikleri", "LINE_LENGTH = 300 km\nR_PER_KM = 0,02 Om/km\nU_NOMINAL = 500 kV", PURPLE)
draw_box(d, (1170, 220, 1530, 430), "Hasaplama", "P_loss = 3 · I^2 · R / 10^6\nP, Q, U bahalary", AMBER)
draw_box(d, (620, 610, 980, 815), "JSON netije", "mean_loss\nmin_loss / max_loss\nresults[]", GREEN)
arrow(d, (430, 325), (620, 325), GRAY)
arrow(d, (980, 325), (1170, 325), GRAY)
arrow(d, (1350, 430), (980, 610), GRAY)
arrow(d, (620, 710), (430, 430), GRAY)
d.text((115, 885), "Netije frontendde kartlar, grafikler we doly tablisa görnüşinde görkezilýär.", font=F_BODY, fill=MUTED)
paths.append(save(img, "02_hasaplama_modelinin_shemasy.png"))

# 3. System architecture
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
draw_title(d, "Energy Loss Web arhitekturasy", "Frontend, backend, hasaplama we AI modullary")
draw_box(d, (70, 250, 390, 500), "Brauzer", "Ulanyjy parametrleri girizýär\nNetijeleri görýär", BLUE)
draw_box(d, (500, 210, 850, 540), "Frontend", "React + TypeScript\nMUI komponentleri\nRecharts grafikler", CYAN)
draw_box(d, (960, 210, 1280, 540), "Backend", "FastAPI\nPydantic walidasiýa\nNumPy hasaplama", GREEN)
draw_box(d, (1320, 250, 1530, 500), "Gemini AI", "Chat we düşündiriş\nGOOGLE_API_KEY", PURPLE)
arrow(d, (390, 375), (500, 375), BLUE)
arrow(d, (850, 355), (960, 355), GREEN)
arrow(d, (1280, 355), (1320, 355), PURPLE)
d.text((867, 315), "REST / JSON", font=F_SUB, fill=TEXT)
d.text((1040, 620), "/calculate", font=F_FORMULA, fill=GREEN)
d.text((1305, 620), "/chat, /explain", font=F_FORMULA, fill=PURPLE)
d.text((170, 720), "AI açary bolmasa-da /calculate işleýär, AI endpointleri bolsa 503 jogap berýär.", font=F_BODY, fill=MUTED)
paths.append(save(img, "03_programma_arhitekturasy.png"))

# 4. API data flow
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
draw_title(d, "REST API arkaly maglumat alyş-çalşygy", "Frontend bilen backend arasynda JSON akymy")
draw_box(d, (80, 210, 430, 390), "1. Ulanyjy", "Parametrleri girizýär\nHasapla düwmesini basýar", BLUE)
draw_box(d, (610, 210, 990, 390), "2. POST /calculate", "JSON sorag\ncurrent, pf, reactor", CYAN)
draw_box(d, (1170, 210, 1520, 390), "3. Backend", "Walidasiýa\nHasaplama\nJSON jogap", GREEN)
draw_box(d, (610, 590, 990, 790), "4. Frontend netije", "Kartlar\nGrafikler\nÄhli bahalar tablisasy", AMBER)
arrow(d, (430, 300), (610, 300), BLUE)
arrow(d, (990, 300), (1170, 300), GREEN)
arrow(d, (1345, 390), (990, 590), GREEN)
arrow(d, (610, 690), (430, 390), AMBER)
d.text((1040, 515), "Ýalňyş parametrlerde: validation error", font=F_BODY, fill=RED)
d.text((1040, 555), "AI sazlanmasa: /chat we /explain → 503", font=F_BODY, fill=PURPLE)
paths.append(save(img, "04_rest_api_maglumat_akymy.png"))

# 5. UI layout
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
draw_title(d, "Ulanyjy interfeýsiniň ekran gurluşy", "Hasaplama, seljerme we AI kömekçi bir sahypada")
d.rounded_rectangle((80, 170, 1520, 860), radius=28, fill=WHITE, outline=BORDER, width=4)
d.rectangle((80, 170, 1520, 230), fill="#e2e8f0")
d.text((115, 188), "Energy Loss Web", font=F_SUB, fill=TEXT)
d.rounded_rectangle((120, 270, 470, 790), radius=18, fill="#eff6ff", outline="#bfdbfe", width=3)
d.text((145, 300), "Parametrler", font=F_SUB, fill=BLUE)
for y0, label in [(365, "Tok aralygy"), (435, "cos φ aralygy"), (505, "Ädimler"), (575, "Reaktor Mvar")]:
    d.rounded_rectangle((145, y0, 440, y0 + 44), radius=10, fill=WHITE, outline="#bfdbfe", width=2)
    d.text((160, y0 + 10), label, font=F_SMALL, fill=MUTED)
d.rounded_rectangle((145, 670, 440, 735), radius=14, fill=BLUE)
d.text((230, 690), "Hasapla", font=F_SUB, fill=WHITE)
for xy, label, col in [
    ((520, 270, 760, 380), "Ortaça ýitgi", GREEN),
    ((790, 270, 1030, 380), "Min / Max", AMBER),
    ((1060, 270, 1300, 380), "Nokat sany", PURPLE),
]:
    d.rounded_rectangle(xy, radius=16, fill="#f8fafc", outline=BORDER, width=3)
    d.text((xy[0] + 25, xy[1] + 25), label, font=F_BODY, fill=col)
d.rounded_rectangle((520, 430, 1040, 790), radius=18, fill="#ecfeff", outline="#a5f3fc", width=3)
d.text((550, 460), "Grafikler", font=F_SUB, fill=CYAN)
d.line((580, 720, 970, 500), fill=CYAN, width=6)
d.rounded_rectangle((1080, 430, 1480, 790), radius=18, fill="#f5f3ff", outline="#ddd6fe", width=3)
d.text((1110, 460), "AI kömekçi / tablisa", font=F_SUB, fill=PURPLE)
for i in range(5):
    d.line((1120, 530 + i * 45, 1440, 530 + i * 45), fill="#c4b5fd", width=2)
paths.append(save(img, "05_ulanyjy_interfejsinin_gurlusy.png"))

# 6. Testing and effectiveness
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
draw_title(d, "Synagdan geçirmek we netijeliligi bahalandyrmak", "Programma goraga taýýarlygyny görkezýän barlaglar")
items = [
    ((90, 230, 450, 400), "Dogry parametrler", "/calculate → success\nresults[] döredilýär", GREEN),
    ((620, 230, 980, 400), "Nädogry parametrler", "negative current\nstep = 0\npf > 1", RED),
    ((1150, 230, 1510, 400), "AI sazlanmadyk", "/calculate işleýär\n/chat → 503", PURPLE),
    ((90, 590, 450, 760), "Frontend synagy", "RU/TK\ngrafikler\ntablisa", BLUE),
    ((620, 590, 980, 760), "Build", "npm run build\nVite ýygnama", CYAN),
    ((1150, 590, 1510, 760), "Netije", "Durnukly iş\nGoraga taýýar", AMBER),
]
for xy, t, b, c in items:
    draw_box(d, xy, t, b, c)
arrow(d, (450, 315), (620, 315), GRAY)
arrow(d, (980, 315), (1150, 315), GRAY)
arrow(d, (1330, 400), (1330, 590), GRAY)
arrow(d, (1150, 675), (980, 675), GRAY)
arrow(d, (620, 675), (450, 675), GRAY)
d.text((150, 870), "Synaglar programma funksiýalaryny, ýalňyşlyk ýagdaýlaryny we ulanyjy interfeýsini barlaýar.", font=F_BODY, fill=MUTED)
paths.append(save(img, "06_synag_we_netijelilik_shemasy.png"))

make_preview(paths)

for path in paths:
    print(path)
