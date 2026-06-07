from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

OUT = Path(__file__).resolve().parent / "program_visuals"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1920, 1080
FONT_DIR = Path("C:/Windows/Fonts")
REG = str(FONT_DIR / "arial.ttf")
BOLD = str(FONT_DIR / "arialbd.ttf")


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


TITLE = font(52, True)
LABEL = font(31, True)
SMALL = font(24)
TINY = font(19)

BG1 = "#f8fafc"
INK = "#0f172a"
MUTED = "#475569"
BLUE = "#2563eb"
CYAN = "#0891b2"
GREEN = "#059669"
PURPLE = "#7c3aed"
AMBER = "#d97706"
RED = "#dc2626"
SLATE = "#334155"
LINE = "#94a3b8"
WHITE = "#ffffff"


def base(title, subtitle=None):
    img = Image.new("RGB", (W, H), BG1)
    draw = ImageDraw.Draw(img)
    # subtle radial-like background
    for r, color in [(760, "#eef6ff"), (520, "#f5f3ff"), (330, "#ecfeff")]:
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.ellipse((W // 2 - r, 80 - r // 2, W // 2 + r, 80 + r * 3 // 2), fill=color + "88")
        layer = layer.filter(ImageFilter.GaussianBlur(75))
        img.paste(Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"))
    draw = ImageDraw.Draw(img)
    draw.text((74, 58), title, font=TITLE, fill=INK)
    if subtitle:
        draw.text((78, 126), subtitle, font=SMALL, fill=MUTED)
    return img, draw


def shadow_card(img, box, radius=28, fill=WHITE, outline="#dbe3ef", width=2):
    x1, y1, x2, y2 = box
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle((x1 + 10, y1 + 14, x2 + 10, y2 + 14), radius=radius, fill="#0f172a22")
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    img.paste(Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB"))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)
    return d


def arrow(draw, start, end, color=LINE, width=6, label=None, curve=0):
    x1, y1 = start
    x2, y2 = end
    if curve:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - curve
        points = []
        for i in range(40):
            t = i / 39
            x = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * mx + t**2 * x2
            y = (1 - t) ** 2 * y1 + 2 * (1 - t) * t * my + t**2 * y2
            points.append((x, y))
        draw.line(points, fill=color, width=width, joint="curve")
        angle = math.atan2(points[-1][1] - points[-3][1], points[-1][0] - points[-3][0])
    else:
        draw.line((x1, y1, x2, y2), fill=color, width=width)
        angle = math.atan2(y2 - y1, x2 - x1)
    size = 20
    pts = [
        (x2, y2),
        (x2 - size * math.cos(angle - math.pi / 7), y2 - size * math.sin(angle - math.pi / 7)),
        (x2 - size * math.cos(angle + math.pi / 7), y2 - size * math.sin(angle + math.pi / 7)),
    ]
    draw.polygon(pts, fill=color)
    if label:
        lx, ly = (x1 + x2) / 2, (y1 + y2) / 2 - curve / 2
        bbox = draw.textbbox((0, 0), label, font=TINY)
        pad = 12
        draw.rounded_rectangle((lx - bbox[2] / 2 - pad, ly - 18, lx + bbox[2] / 2 + pad, ly + 16), radius=13, fill=WHITE, outline=color, width=2)
        draw.text((lx - bbox[2] / 2, ly - 12), label, font=TINY, fill=color)


def label(draw, xy, text, color=INK, fnt=LABEL, center=True):
    x, y = xy
    if center:
        bbox = draw.textbbox((0, 0), text, font=fnt)
        draw.text((x - bbox[2] / 2, y), text, font=fnt, fill=color)
    else:
        draw.text((x, y), text, font=fnt, fill=color)


def draw_laptop(img, box, screen="#eff6ff"):
    d = shadow_card(img, box, 30, "#ffffff")
    x1, y1, x2, y2 = box
    d.rounded_rectangle((x1 + 48, y1 + 44, x2 - 48, y2 - 88), radius=22, fill=screen, outline="#bfdbfe", width=3)
    d.rectangle((x1 + 48, y1 + 44, x2 - 48, y1 + 94), fill="#dbeafe")
    d.text((x1 + 76, y1 + 58), "Energy Loss Web", font=SMALL, fill=INK)
    d.rounded_rectangle((x1 + 88, y1 + 136, x1 + 270, y1 + 390), radius=18, fill=WHITE, outline="#bfdbfe", width=2)
    d.text((x1 + 112, y1 + 162), "Parametrler", font=TINY, fill=BLUE)
    for yy in [210, 258, 306]:
        d.rounded_rectangle((x1 + 112, yy, x1 + 245, yy + 28), radius=7, fill="#f8fafc", outline="#bfdbfe")
    d.rounded_rectangle((x1 + 310, y1 + 136, x2 - 90, y1 + 250), radius=18, fill=WHITE, outline="#bbf7d0", width=2)
    d.text((x1 + 336, y1 + 162), "Netijeler", font=TINY, fill=GREEN)
    d.rounded_rectangle((x1 + 310, y1 + 285, x2 - 90, y2 - 130), radius=18, fill="#ecfeff", outline="#a5f3fc", width=2)
    d.line((x1 + 350, y2 - 170, x2 - 135, y1 + 330), fill=CYAN, width=5)
    d.rounded_rectangle((x1 + 12, y2 - 76, x2 - 12, y2 - 35), radius=18, fill="#cbd5e1")
    d.rounded_rectangle((x1 + 185, y2 - 66, x2 - 185, y2 - 48), radius=8, fill="#94a3b8")
    return d


def draw_server(img, box):
    d = shadow_card(img, box, 28, "#ffffff")
    x1, y1, x2, y2 = box
    for i, col in enumerate([GREEN, CYAN, PURPLE]):
        yy = y1 + 54 + i * 95
        d.rounded_rectangle((x1 + 46, yy, x2 - 46, yy + 62), radius=14, fill="#f8fafc", outline="#cbd5e1", width=2)
        d.ellipse((x1 + 70, yy + 20, x1 + 92, yy + 42), fill=col)
        d.line((x1 + 120, yy + 31, x2 - 90, yy + 31), fill="#cbd5e1", width=5)
    return d


def draw_cloud(img, center, size, color=PURPLE):
    d = ImageDraw.Draw(img)
    cx, cy = center
    w, h = size
    points = [
        (cx - w * 0.32, cy + h * 0.18, cx + w * 0.35, cy + h * 0.36),
        (cx - w * 0.42, cy - h * 0.02, cx - w * 0.10, cy + h * 0.32),
        (cx - w * 0.18, cy - h * 0.30, cx + w * 0.14, cy + h * 0.22),
        (cx + w * 0.04, cy - h * 0.22, cx + w * 0.42, cy + h * 0.28),
    ]
    for p in points:
        d.ellipse(p, fill="#ffffff", outline="#ddd6fe", width=4)
    d.rounded_rectangle((cx - w * 0.42, cy + h * 0.05, cx + w * 0.42, cy + h * 0.36), radius=34, fill="#ffffff", outline="#ddd6fe", width=4)
    d.text((cx - 70, cy + 5), "Gemini", font=LABEL, fill=color)
    d.text((cx - 42, cy + 48), "AI", font=LABEL, fill=color)


def draw_chip(img, box, color=AMBER, text="Calc"):
    d = shadow_card(img, box, 24, "#fff7ed", "#fed7aa")
    x1, y1, x2, y2 = box
    for xx in range(x1 + 24, x2 - 20, 52):
        d.line((xx, y1 - 14, xx, y1), fill=color, width=4)
        d.line((xx, y2, xx, y2 + 14), fill=color, width=4)
    for yy in range(y1 + 24, y2 - 20, 52):
        d.line((x1 - 14, yy, x1, yy), fill=color, width=4)
        d.line((x2, yy, x2 + 14, yy), fill=color, width=4)
    label(d, ((x1 + x2) / 2, y1 + 55), text, color, LABEL)
    d.text((x1 + 46, y1 + 116), "P_loss = 3 · I² · R", font=SMALL, fill=INK)
    return d


def save(img, name):
    path = OUT / name
    img.save(path, quality=95)
    return path


paths = []

# 1. Main software ecosystem
img, d = base("Programma bölekleriniň baglanyşygy", "Frontend, backend, hasaplama moduly we AI bir ulgamda")
draw_laptop(img, (80, 250, 560, 760))
draw_server(img, (720, 270, 1020, 700))
draw_chip(img, (1120, 340, 1440, 610), AMBER, "Hasaplama")
draw_cloud(img, (1640, 430), (360, 260), PURPLE)
label(d, (320, 790), "React UI", BLUE)
label(d, (870, 725), "FastAPI", GREEN)
arrow(d, (560, 455), (720, 455), BLUE, 6, "REST / JSON")
arrow(d, (1020, 455), (1120, 455), GREEN, 6, "/calculate")
arrow(d, (1440, 430), (1510, 430), PURPLE, 6, "/chat")
arrow(d, (1120, 540), (1020, 590), AMBER, 6, "results[]", curve=-60)
d.text((210, 910), "Brauzer", font=LABEL, fill=BLUE)
d.text((760, 910), "Serwer", font=LABEL, fill=GREEN)
d.text((1180, 910), "Model", font=LABEL, fill=AMBER)
d.text((1560, 910), "AI", font=LABEL, fill=PURPLE)
paths.append(save(img, "01_programma_bolekleri_baglanysygy.png"))

# 2. Request journey
img, d = base("Hasaplama soragynyň ýoly", "Bir düwmeden JSON netijä çenli")
points = [(180, 600), (470, 420), (790, 600), (1110, 420), (1430, 600), (1700, 430)]
colors = [BLUE, CYAN, GREEN, AMBER, PURPLE, BLUE]
names = ["Parametr", "JSON", "Walidasiýa", "Formula", "results[]", "UI"]
for i in range(len(points) - 1):
    arrow(d, points[i], points[i + 1], colors[i], 8, None, curve=90 if i % 2 == 0 else -90)
for (x, y), col, name in zip(points, colors, names):
    d.ellipse((x - 74, y - 74, x + 74, y + 74), fill=WHITE, outline=col, width=7)
    label(d, (x, y - 18), name, col, SMALL)
d.text((115, 825), "Ulanyjy parametr girizýär", font=SMALL, fill=MUTED)
d.text((550, 825), "Backend barlaýar", font=SMALL, fill=MUTED)
d.text((990, 825), "Model hasaplaýar", font=SMALL, fill=MUTED)
d.text((1360, 825), "Frontend görkezýär", font=SMALL, fill=MUTED)
paths.append(save(img, "02_hasaplama_soragynyn_yoly.png"))

# 3. Frontend visual
img, d = base("Frontend gatlagynyň işi", "Ulanyjy hereketleri brauzerde React ýagdaýlaryna öwrülýär")
draw_laptop(img, (190, 230, 1010, 820), "#f0f9ff")
for x, y, txt, col in [
    (1180, 330, "useState", BLUE),
    (1450, 330, "fetch()", GREEN),
    (1180, 560, "Recharts", CYAN),
    (1450, 560, "MUI", PURPLE),
]:
    d.ellipse((x - 95, y - 95, x + 95, y + 95), fill=WHITE, outline=col, width=6)
    label(d, (x, y - 16), txt, col, SMALL)
arrow(d, (1010, 410), (1085, 330), BLUE, 5)
arrow(d, (1275, 330), (1355, 330), GREEN, 5)
arrow(d, (1010, 590), (1085, 560), CYAN, 5)
arrow(d, (1275, 560), (1355, 560), PURPLE, 5)
d.text((260, 900), "Parametrler · Grafikler · Tablisa · AI panel", font=LABEL, fill=INK)
paths.append(save(img, "03_frontend_gatlagynyn_isi.png"))

# 4. Backend visual
img, d = base("Backend gatlagynyň işi", "FastAPI soragy kabul edýär, barlaýar we hasaplaýar")
draw_server(img, (170, 260, 510, 760))
draw_chip(img, (720, 330, 1070, 620), GREEN, "API")
draw_chip(img, (1260, 330, 1610, 620), AMBER, "Model")
arrow(d, (510, 500), (720, 500), BLUE, 7, "POST")
arrow(d, (1070, 500), (1260, 500), GREEN, 7, "validated")
arrow(d, (1260, 610), (510, 690), AMBER, 7, "JSON", curve=-120)
d.text((190, 815), "uvicorn", font=LABEL, fill=SLATE)
d.text((765, 690), "Pydantic", font=LABEL, fill=GREEN)
d.text((1325, 690), "NumPy", font=LABEL, fill=AMBER)
paths.append(save(img, "04_backend_gatlagynyn_isi.png"))

# 5. AI integration visual
img, d = base("AI kömekçi integrasiýasy", "Hasaplama esasy ulgamdan aýry saklanýar")
draw_laptop(img, (130, 330, 590, 760), "#f5f3ff")
draw_server(img, (760, 300, 1080, 740))
draw_cloud(img, (1450, 430), (520, 340), PURPLE)
arrow(d, (590, 500), (760, 500), BLUE, 7, "question")
arrow(d, (1080, 445), (1230, 410), PURPLE, 7, "prompt")
arrow(d, (1230, 520), (1080, 585), PURPLE, 7, "answer")
d.rounded_rectangle((1280, 710, 1630, 805), radius=28, fill="#fff7ed", outline="#fed7aa", width=3)
d.text((1325, 738), "GOOGLE_API_KEY", font=SMALL, fill=AMBER)
d.line((1450, 710, 1450, 600), fill=AMBER, width=5)
d.text((715, 860), "Açar ýok bolsa: /calculate işleýär, AI hyzmaty 503 jogap berýär", font=LABEL, fill=SLATE)
paths.append(save(img, "05_ai_komekci_integrasiyasy.png"))

# 6. Local demo/deployment visual
img, d = base("Lokal demo gurşawy", "Gorag wagtynda frontend we backend aýratyn portlarda işleýär")
d.rounded_rectangle((150, 250, 760, 780), radius=38, fill=WHITE, outline="#cbd5e1", width=4)
d.text((215, 300), "Kompýuter", font=LABEL, fill=INK)
draw_laptop(img, (220, 340, 720, 760), "#eff6ff")
d.rounded_rectangle((950, 280, 1300, 470), radius=30, fill=WHITE, outline="#bfdbfe", width=4)
d.text((1000, 330), "Frontend", font=LABEL, fill=BLUE)
d.text((1010, 382), "127.0.0.1:5173", font=SMALL, fill=MUTED)
d.rounded_rectangle((950, 585, 1300, 775), radius=30, fill=WHITE, outline="#bbf7d0", width=4)
d.text((1000, 635), "Backend", font=LABEL, fill=GREEN)
d.text((1010, 687), "127.0.0.1:8000", font=SMALL, fill=MUTED)
draw_cloud(img, (1600, 525), (360, 260), PURPLE)
arrow(d, (760, 500), (950, 375), BLUE, 7, "Vite")
arrow(d, (760, 565), (950, 680), GREEN, 7, "FastAPI")
arrow(d, (1300, 680), (1460, 585), PURPLE, 7, "AI")
d.text((210, 885), "Bir kompýuterde iki serwer: brauzer interfeýsi we hasaplama API-si", font=LABEL, fill=SLATE)
paths.append(save(img, "06_lokal_demo_gursawy.png"))

# Preview sheet
sheet = Image.new("RGB", (1200, 1260), "white")
sd = ImageDraw.Draw(sheet)
for idx, path in enumerate(paths):
    im = Image.open(path).resize((560, 315))
    x = 25 + (idx % 2) * 590
    y = 25 + (idx // 2) * 410
    sheet.paste(im, (x, y))
    sd.text((x, y + 326), path.name, font=font(22), fill=INK)
sheet.save(OUT / "preview_program_visuals.png", quality=95)

for path in paths:
    print(path)
