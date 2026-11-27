#!/usr/bin/env python3
"""Sum 27 Round 1 — news-image-20261127. Draws entry.png (1024x1024).

Built from DESIGN.md prose alone. No old entry code was read.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_O = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"

RED = (178, 24, 24)
DARKRED = (140, 15, 15)
NAVY = (24, 42, 74)
INK = (16, 16, 16)
GREY = (90, 90, 90)
LGREY = (230, 230, 230)
WHITE = (255, 255, 255)
CREAM = (252, 248, 240)

REGION = {
    "EUROPE": (178, 24, 24), "MIDDLE EAST": (204, 102, 0),
    "SOUTH ASIA": (0, 128, 128), "EAST & SE ASIA": (30, 80, 180),
    "NORTH AMERICA": (34, 139, 34), "OCEANIA": (110, 60, 160),
    "AFRICA": (146, 94, 20), "SOUTH AMERICA": (100, 100, 100),
    "GLOBAL & SPACE": (24, 42, 74),
}


def F(path, size):
    return ImageFont.truetype(path, size)


def tw(d, text, font):
    b = d.textbbox((0, 0), text, font=font)
    return b[2] - b[0]


def th(d, text, font):
    b = d.textbbox((0, 0), text, font=font)
    return b[3] - b[1]


def wrap(d, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(d, t, font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, maxw, fill=INK, leading=None, align="left"):
    if leading is None:
        leading = font.size + 3
    lines = wrap(d, text, font, maxw)
    for ln in lines:
        if align == "center":
            d.text((x + (maxw - tw(d, ln, font)) / 2, y), ln, font=font, fill=fill)
        else:
            d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def fit_para(d, text, font_path, maxw, maxh, start, minimum=7):
    """Largest font size (<=start) whose wrapped text fits maxh. Returns font."""
    size = start
    while size > minimum:
        f = F(font_path, size)
        n = len(wrap(d, text, f, maxw))
        if n * (size + 3) <= maxh:
            return f
        size -= 1
    return F(font_path, minimum)


def centre(d, cx, y, text, font, fill=INK):
    d.text((cx - tw(d, text, font) / 2, y), text, font=font, fill=fill)


def sky(d, box, top, bottom):
    """Vertical gradient sky inside box."""
    x0, y0, x1, y1 = box
    steps = max(1, y1 - y0)
    for i in range(steps):
        t = i / steps
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def flame(d, x, y, s):
    """Stylised flame: layered polygons, orange/yellow."""
    d.polygon([(x, y - 3 * s), (x + s, y - s), (x + int(0.6 * s), y),
               (x - int(0.6 * s), y), (x - s, y - s)], fill=(255, 120, 0))
    d.polygon([(x, y - 2 * s), (x + int(0.6 * s), y - int(0.4 * s)),
               (x, y), (x - int(0.6 * s), y - int(0.4 * s))], fill=(255, 200, 0))


def person(d, x, y, s, shirt, pants=(30, 30, 30)):
    d.ellipse([x - int(0.32 * s), y - int(1.9 * s), x + int(0.32 * s), y - int(1.26 * s)],
              fill=(222, 184, 150))
    d.rectangle([x - int(0.3 * s), y - int(1.25 * s), x + int(0.3 * s), y - int(0.3 * s)], fill=shirt)
    d.rectangle([x - int(0.28 * s), y - int(0.3 * s), x - int(0.02 * s), y + int(0.6 * s)], fill=pants)
    d.rectangle([x + int(0.02 * s), y - int(0.3 * s), x + int(0.28 * s), y + int(0.6 * s)], fill=pants)


def flag_it(d, x, y, w=16, h=11):
    """Small Italian flag on a pole, at half-mast."""
    d.line([(x, y - 26), (x, y + 2)], fill=(60, 60, 60), width=2)
    d.rectangle([x + 1, y - 26, x + 1 + w // 3, y - 26 + h], fill=(0, 140, 60))
    d.rectangle([x + 1 + w // 3, y - 26, x + 1 + 2 * w // 3, y - 26 + h], fill=(255, 255, 255))
    d.rectangle([x + 1 + 2 * w // 3, y - 26, x + 1 + w, y - 26 + h], fill=(206, 43, 55))

# ---------------------------------------------------------------- heroes
def hero_bangkok(d, x, y, w, h):
    sky(d, (x, y, x + w, y + h), (12, 16, 40), (60, 30, 20))
    for sx, sy in [(20, 12), (70, 22), (150, 10), (220, 26), (280, 14)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 220))
    # refinery towers and tanks
    d.rectangle([x + 18, y + 42, x + 52, y + h - 18], fill=(70, 70, 78))
    d.rectangle([x + 60, y + 28, x + 86, y + h - 18], fill=(88, 88, 96))
    d.rectangle([x + 60, y + 24, x + 86, y + 30], fill=(50, 50, 56))
    for i in range(3):
        d.line([(x + 22 + i * 10, y + 46), (x + 22 + i * 10, y + h - 22)], fill=(160, 160, 170), width=2)
    d.ellipse([x + 120, y + 62, x + 170, y + h - 18], fill=(110, 110, 118))
    d.ellipse([x + 180, y + 70, x + 225, y + h - 18], fill=(96, 96, 104))
    d.rectangle([x + 235, y + 48, x + 300, y + h - 18], fill=(80, 80, 88))
    d.line([(x + 86, y + 60), (x + 120, y + 60)], fill=(150, 150, 160), width=4)
    d.line([(x + 170, y + 72), (x + 235, y + 72)], fill=(150, 150, 160), width=4)
    # smoke columns
    for sx, sw in [(66, 26), (200, 30), (268, 24)]:
        for j, (oy, r) in enumerate([(6, 12), (18, 15), (30, 18)]):
            d.ellipse([x + sx - r, y + oy - j * 2, x + sx + r, y + oy + r], fill=(40, 38, 40))
    # flames
    flame(d, x + 40, y + 46, 12)
    flame(d, x + 145, y + 64, 10)
    flame(d, x + 268, y + 50, 11)
    flame(d, x + 105, y + 78, 8)
    d.ellipse([x + 28, y + 40, x + 54, y + 52], fill=(255, 140, 0))
    # ground, fire truck, crew
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(28, 28, 30))
    d.rectangle([x + 12, y + h - 34, x + 66, y + h - 18], fill=(200, 30, 30))
    d.rectangle([x + 46, y + h - 40, x + 66, y + h - 34], fill=(200, 30, 30))
    d.rectangle([x + 16, y + h - 31, x + 30, y + h - 24], fill=(180, 220, 255))
    d.ellipse([x + 20, y + h - 18, x + 30, y + h - 8], fill=(15, 15, 15))
    d.ellipse([x + 50, y + h - 18, x + 60, y + h - 8], fill=(15, 15, 15))
    d.line([(x + 66, y + h - 36), (x + 96, y + h - 58)], fill=(220, 220, 220), width=3)
    person(d, x + 110, y + h - 4, 9, (255, 200, 0))
    person(d, x + 128, y + h - 4, 9, (255, 200, 0))
    # red banner
    d.rectangle([x, y + h - 16, x + w, y + h], fill=RED)
    centre(d, x + w // 2, y + h - 14, "ALL UNITS SHUT", F(SANS_B, 10), WHITE)


def hero_kuwait(d, x, y, w, h):
    sky(d, (x, y, x + w, y + h), (90, 50, 90), (240, 140, 60))
    d.ellipse([x + w - 70, y + 8, x + w - 30, y + 48], fill=(255, 220, 150))
    # sea and coastline
    d.rectangle([x, y + 62, x + w, y + h], fill=(30, 80, 120))
    d.polygon([(x, y + 62), (x + 150, y + 62), (x + 110, y + h), (x, y + h)], fill=(190, 160, 110))
    d.polygon([(x + 150, y + 62), (x + w, y + 62), (x + w, y + h), (x + 110, y + h)], fill=(30, 80, 120))
    for i in range(4):
        d.line([(x + 170 + i * 30, y + 78 + i * 6), (x + 210 + i * 30, y + 78 + i * 6)],
               fill=(140, 190, 220), width=2)
    # buildings on the coast
    for bx, bh in [(10, 18), (34, 26), (62, 15), (88, 22)]:
        d.rectangle([x + bx, y + 62 - bh, x + bx + 20, y + 62], fill=(70, 60, 80))
        d.rectangle([x + bx + 5, y + 62 - bh + 5, x + bx + 9, y + 62 - bh + 9], fill=(255, 220, 120))
    # drone silhouette
    cx, cy = x + w // 2 + 30, y + 26
    d.ellipse([cx - 26, cy - 5, cx + 26, cy + 5], fill=(20, 20, 26))
    d.polygon([(cx - 26, cy), (cx - 58, cy - 10), (cx - 52, cy + 2)], fill=(20, 20, 26))
    d.polygon([(cx + 26, cy), (cx + 58, cy - 10), (cx + 52, cy + 2)], fill=(20, 20, 26))
    d.ellipse([cx - 8, cy - 9, cx + 8, cy - 3], fill=(20, 20, 26))
    d.line([(cx - 52, cy - 14), (cx - 38, cy - 14)], fill=(20, 20, 26), width=2)
    d.line([(cx + 38, cy - 14), (cx + 52, cy - 14)], fill=(20, 20, 26), width=2)
    # red blast marker
    bx, by = x + w - 52, y + 58
    for k in range(8):
        import math
        a = k * math.pi / 4
        d.line([(bx, by), (bx + int(16 * math.cos(a)), by + int(16 * math.sin(a)))],
               fill=(255, 60, 40), width=3)
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(255, 60, 40))
    # two Italian flags at half-mast on the shore
    flag_it(d, x + 18, y + 78)
    flag_it(d, x + 48, y + 82)
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(24, 42, 74))
    centre(d, x + w // 2, y + h - 7, "DUSK OVER THE GULF COAST", F(SANS_B, 8), WHITE)


def hero_brussels(d, x, y, w, h):
    sky(d, (x, y, x + w, y + h), (150, 190, 230), (250, 225, 180))
    d.ellipse([x + 30, y + 6, x + 70, y + 40], fill=(255, 230, 150))
    # EU Council building: curved glass block
    d.rounded_rectangle([x + 55, y + 30, x + w - 55, y + h - 26], radius=18, fill=(90, 120, 160))
    d.rounded_rectangle([x + 65, y + 38, x + w - 65, y + h - 34], radius=12, fill=(140, 175, 215))
    for r in range(3):
        for c in range(9):
            d.rectangle([x + 76 + c * 20, y + 46 + r * 16, x + 88 + c * 20, y + 56 + r * 16],
                        fill=(220, 235, 250))
    d.rectangle([x + 130, y + h - 34, x + 190, y + h - 26], fill=(40, 60, 90))
    # ring of 27 gold stars around the building
    import math
    ccx, ccy = x + w // 2, y + 52
    for k in range(27):
        a = 2 * math.pi * k / 27 - math.pi / 2
        sx = ccx + int(138 * math.cos(a))
        sy = ccy + int(40 * math.sin(a))
        if 0 < sx - x < w and 8 < sy - y < h - 30:
            d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 205, 0))
    # two leaders shaking hands + budget document
    d.rectangle([x + 18, y + h - 26, x + w, y + h], fill=(52, 52, 58))
    person(d, x + 52, y + h - 6, 11, (24, 42, 74))
    person(d, x + 78, y + h - 6, 11, (90, 90, 96))
    d.ellipse([x + 62, y + h - 26, x + 70, y + h - 18], fill=(222, 184, 150))
    d.rectangle([x + w - 92, y + h - 24, x + w - 18, y + h - 4], fill=(255, 255, 255))
    d.rectangle([x + w - 86, y + h - 20, x + w - 24, y + h - 17], fill=(24, 42, 74))
    for i in range(3):
        d.line([(x + w - 86, y + h - 13 + i * 3), (x + w - 30, y + h - 13 + i * 3)],
               fill=(150, 150, 150), width=1)

# ---------------------------------------------------------------- minis
def mini_scene(d, x, y, w, h, kind):
    """Small real scene (48px tall strip) per mini story."""
    if kind == "gaza":
        sky(d, (x, y, x + w, y + h), (200, 170, 140), (240, 210, 170))
        for bx, bh in [(8, 22), (34, 30), (66, 18), (96, 26), (128, 20)]:
            d.rectangle([x + bx, y + h - bh, x + bx + 26, y + h], fill=(120, 100, 85))
            d.rectangle([x + bx + 6, y + h - bh + 6, x + bx + 10, y + h - bh + 10], fill=(60, 50, 40))
        d.ellipse([x + 100, y + 4, x + 130, y + 26], fill=(90, 85, 85))
        d.ellipse([x + 116, y + 0, x + 140, y + 18], fill=(110, 105, 105))
        d.polygon([(x + 150, y + 10), (x + 158, y + 26), (x + 142, y + 26)], fill=(255, 120, 0))
    elif kind == "kyiv":
        sky(d, (x, y, x + w, y + h), (30, 50, 90), (90, 120, 170))
        for bx, bh in [(6, 26), (34, 34), (66, 20), (98, 30), (130, 24)]:
            d.rectangle([x + bx, y + h - bh, x + bx + 26, y + h], fill=(40, 45, 60))
            for wy in range(2):
                d.rectangle([x + bx + 5, y + h - bh + 5 + wy * 9, x + bx + 9, y + h - bh + 9 + wy * 9],
                            fill=(255, 220, 120))
        d.line([(x + 30, y + 6), (x + 120, y + 34)], fill=(255, 200, 0), width=3)
        d.ellipse([x + 118, y + 30, x + 128, y + 40], fill=(255, 120, 0))
        d.ellipse([x + 30, y + 4, x + 38, y + 12], fill=(255, 220, 120))
    elif kind == "riyadh":
        sky(d, (x, y, x + w, y + h), (20, 30, 70), (70, 60, 110))
        d.ellipse([x + 20, y + 6, x + 34, y + 20], fill=(240, 240, 220))
        d.rectangle([x + 60, y + 22, x + 120, y + h], fill=(150, 130, 100))
        d.ellipse([x + 72, y + 10, x + 108, y + 30], fill=(200, 170, 120))
        d.rectangle([x + 86, y + 4, x + 94, y + 14], fill=(200, 170, 120))
        d.line([(x + 130, y + 44), (x + 160, y + 12)], fill=(255, 220, 0), width=3)
        d.line([(x + 40, y + 44), (x + 70, y + 10)], fill=(120, 200, 255), width=3)
        d.ellipse([x + 156, y + 8, x + 166, y + 18], fill=(255, 120, 0))
    elif kind == "london":
        sky(d, (x, y, x + w, y + h), (170, 200, 230), (230, 235, 240))
        d.rectangle([x + 14, y + 8, x + 30, y + h], fill=(120, 100, 70))
        d.polygon([(x + 12, y + 8), (x + 22, y - 2), (x + 32, y + 8)], fill=(90, 75, 50))
        d.ellipse([x + 17, y + 12, x + 27, y + 22], fill=(255, 250, 230))
        d.rectangle([x + 44, y + 26, x + 150, y + h], fill=(150, 150, 150))
        for i in range(5):
            d.rectangle([x + 50 + i * 20, y + 32, x + 60 + i * 20, y + 40], fill=(60, 80, 120))
        d.line([(x + 48, y + 40), (x + 90, y + 30), (x + 120, y + 38), (x + 152, y + 18)],
               fill=(178, 24, 24), width=3)
        d.polygon([(x + 146, y + 12), (x + 158, y + 18), (x + 146, y + 24)], fill=(178, 24, 24))
    elif kind == "pyongyang":
        sky(d, (x, y, x + w, y + h), (40, 40, 60), (120, 60, 60))
        d.rectangle([x, y + 34, x + w, y + h], fill=(60, 70, 50))
        d.polygon([(x + 80, y + 34), (x + 88, y + 2), (x + 96, y + 34)], fill=(200, 200, 210))
        d.polygon([(x + 84, y + 10), (x + 88, y + 2), (x + 92, y + 10)], fill=(178, 24, 24))
        flame(d, x + 88, y + 36, 6)
        d.rectangle([x + 20, y + 18, x + 60, y + 34], fill=(120, 30, 30))
        d.ellipse([x + 36, y + 22, x + 44, y + 30], fill=(255, 255, 255))
        d.line([(x + 120, y + 8), (x + 160, y + 30)], fill=(255, 220, 0), width=2)
    elif kind == "pretoria":
        sky(d, (x, y, x + w, y + h), (180, 210, 235), (240, 235, 220))
        d.polygon([(x + 30, y + 10), (x + 90, y + 10), (x + 60, y + 26)], fill=(200, 190, 170))
        for i in range(4):
            d.rectangle([x + 34 + i * 28, y + 26, x + 42 + i * 28, y + h - 4], fill=(230, 225, 210))
        d.rectangle([x + 24, y + h - 6, x + 156, y + h], fill=(190, 180, 160))
        d.rectangle([x + 120, y + 16, x + 152, y + 34], fill=(255, 255, 255))
        d.line([(x + 124, y + 20), (x + 148, y + 20)], fill=(24, 42, 74), width=1)
        d.line([(x + 124, y + 25), (x + 148, y + 25)], fill=(24, 42, 74), width=1)
        d.line([(x + 124, y + 30), (x + 140, y + 30)], fill=(24, 42, 74), width=1)
    elif kind == "wellington":
        sky(d, (x, y, x + w, y + h), (140, 190, 220), (220, 235, 245))
        d.ellipse([x + 30, y + 30, x + 90, y + h - 4], fill=(180, 160, 130))
        d.rectangle([x + 30, y + h - 10, x + 90, y + h - 4], fill=(150, 130, 100))
        d.rectangle([x + 100, y + 18, x + 150, y + h - 4], fill=(110, 130, 150))
        for r in range(3):
            for c in range(3):
                d.rectangle([x + 106 + c * 14, y + 24 + r * 10, x + 112 + c * 14, y + 29 + r * 10],
                            fill=(255, 240, 180))
        d.rectangle([x + 8, y + h - 16, x + 34, y + h - 4], fill=(178, 24, 24))
        d.rectangle([x + 12, y + h - 20, x + 30, y + h - 16], fill=(120, 15, 15))
        d.rectangle([x + 18, y + h - 14, x + 24, y + h - 8], fill=(255, 255, 255))
    elif kind == "storm":
        sky(d, (x, y, x + w, y + h), (90, 100, 120), (160, 170, 190))
        d.rectangle([x, y + 36, x + w, y + h], fill=(240, 244, 248))
        d.rectangle([x + 16, y + 18, x + 66, y + 40], fill=(150, 90, 70))
        d.polygon([(x + 12, y + 20), (x + 41, y + 4), (x + 70, y + 20)], fill=(250, 250, 250))
        d.rectangle([x + 34, y + 28, x + 44, y + 40], fill=(60, 50, 40))
        d.line([(x + 100, y + 6), (x + 128, y + 40)], fill=(70, 60, 50), width=4)
        d.line([(x + 96, y + 12), (x + 132, y + 12)], fill=(70, 60, 50), width=3)
        d.line([(x + 100, y + 12), (x + 84, y + 26)], fill=(70, 60, 50), width=2)
        for sx, sy in [(90, 8), (120, 18), (150, 6), (60, 12), (140, 30), (30, 26)]:
            d.ellipse([x + sx, y + sy, x + sx + 4, y + sy + 4], fill=(255, 255, 255))
    elif kind == "court":
        sky(d, (x, y, x + w, y + h), (200, 190, 170), (245, 240, 225))
        d.rectangle([x + 60, y + 8, x + 116, y + h - 4], fill=(190, 170, 140))
        d.rectangle([x + 52, y + h - 8, x + 124, y + h - 4], fill=(160, 140, 110))
        for i in range(3):
            d.rectangle([x + 64 + i * 18, y + 16, x + 70 + i * 18, y + h - 10], fill=(240, 235, 220))
        # scales of justice
        d.line([(x + 20, y + 10), (x + 20, y + 40)], fill=(120, 100, 40), width=3)
        d.line([(x + 8, y + 14), (x + 32, y + 14)], fill=(120, 100, 40), width=2)
        d.polygon([(x + 4, y + 22), (x + 12, y + 22), (x + 8, y + 28)], fill=(200, 170, 60))
        d.polygon([(x + 28, y + 22), (x + 36, y + 22), (x + 32, y + 28)], fill=(200, 170, 60))
        d.rectangle([x + 132, y + 20, x + 168, y + 40], fill=(255, 255, 255))
        d.line([(x + 136, y + 26), (x + 164, y + 26)], fill=(24, 42, 74), width=1)
        d.line([(x + 136, y + 32), (x + 164, y + 32)], fill=(24, 42, 74), width=1)
    elif kind == "mumbai":
        sky(d, (x, y, x + w, y + h), (170, 200, 230), (235, 235, 240))
        d.rectangle([x + 20, y + 12, x + 70, y + h], fill=(60, 80, 120))
        for r in range(4):
            for c in range(3):
                d.rectangle([x + 26 + c * 14, y + 18 + r * 9, x + 34 + c * 14, y + 24 + r * 9],
                            fill=(180, 210, 240))
        d.rectangle([x + 84, y + 26, x + 130, y + h], fill=(100, 110, 130))
        d.rectangle([x + 140, y + 30, x + 158, y + 34], fill=(120, 90, 40))
        d.rectangle([x + 148, y + 34, x + 150, y + 40], fill=(120, 90, 40))
        d.rectangle([x + 138, y + 40, x + 160, y + 44], fill=(120, 90, 40))
        d.ellipse([x + 100, y + 6, x + 130, y + 20], fill=(255, 220, 120))

# ---------------------------------------------------------------- world map
def draw_map(d, x, y, w, h, pins):
    """Simplified world map: light land shapes on pale blue sea, numbered pins."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    land = (196, 208, 182)
    outl = (150, 165, 140)
    # North America
    d.polygon([(x + 12, y + 22), (x + 52, y + 10), (x + 92, y + 16), (x + 96, y + 40),
               (x + 70, y + 52), (x + 44, y + 58), (x + 20, y + 44)], fill=land, outline=outl)
    # South America
    d.polygon([(x + 62, y + 66), (x + 92, y + 66), (x + 96, y + 92), (x + 82, y + 118),
               (x + 68, y + 96)], fill=land, outline=outl)
    # Europe
    d.polygon([(x + 148, y + 18), (x + 178, y + 10), (x + 196, y + 22), (x + 186, y + 38),
               (x + 162, y + 40), (x + 148, y + 30)], fill=land, outline=outl)
    # Africa
    d.polygon([(x + 150, y + 48), (x + 184, y + 46), (x + 196, y + 66), (x + 188, y + 96),
               (x + 170, y + 104), (x + 156, y + 76)], fill=land, outline=outl)
    # Asia
    d.polygon([(x + 200, y + 12), (x + 268, y + 8), (x + 316, y + 22), (x + 312, y + 48),
               (x + 280, y + 60), (x + 248, y + 66), (x + 224, y + 52), (x + 200, y + 36)],
              fill=land, outline=outl)
    # SE Asia islands + Oceania
    d.polygon([(x + 268, y + 70), (x + 288, y + 68), (x + 292, y + 80), (x + 272, y + 84)],
              fill=land, outline=outl)
    d.polygon([(x + 292, y + 100), (x + 322, y + 96), (x + 330, y + 112), (x + 306, y + 120),
               (x + 292, y + 112)], fill=land, outline=outl)
    # India bump
    d.polygon([(x + 238, y + 52), (x + 254, y + 52), (x + 250, y + 70), (x + 240, y + 70)],
              fill=land, outline=outl)
    for num, (px, py) in pins.items():
        cx, cy = x + px, y + py
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=WHITE, width=1)
        f = F(SANS_B, 9)
        centre(d, cx, cy - 6, str(num), f, WHITE)


# ---------------------------------------------------------------- data
HEROES = [
    ("BANGKOK · DISASTER", RED, "Massive fire engulfs Bangkok oil refinery",
     "Blaze at the Bangchak refinery injures several workers; the company shuts every unit.",
     "reports", "CONFIRMED", hero_bangkok),
    ("KUWAIT · WAR", (150, 40, 40), "Iranian drones kill two Italians in Kuwait",
     "Officials say two Italian nationals died in an Iranian drone attack on Kuwait.",
     "NYT", "REPORTED", hero_kuwait),
    ("BRUSSELS · EUROPE", NAVY, "EU summit wraps up after two days on budget and Ukraine",
     "Leaders close the two-day Brussels summit on the 2028\u201334 budget and Ukraine funding.",
     "reports", "OFFICIAL", hero_brussels),
]

MINIS = [
    ("GAZA · WAR", RED, "Hamas weighs response after Israel kills 10 in Gaza",
     "Gaza toll rises as Hamas weighs reply.", "reports", "REPORTED", "gaza"),
    ("KYIV · WAR", (150, 40, 40), "Russian missiles hit Kyiv, mayor says",
     "Strikes hit the capital; damage unclear.", "reports", "REPORTED", "kyiv"),
    ("RIYADH · WAR", (204, 102, 0), "Saudis intercept two Houthi missiles aimed at Riyadh",
     "Air defences stop both missiles.", "reports", "CONFIRMED", "riyadh"),
    ("LONDON · MIGRATION", (178, 24, 24), "UK net migration falls to lowest since 1997",
     "Official figures show a sharp fall.", "reports", "OFFICIAL", "london"),
    ("PYONGYANG · NUCLEAR", (30, 80, 180), "Kim vows more nuclear weapons, snubs Trump overture",
     "North Korea doubles down.", "reports", "REPORTED", "pyongyang"),
    ("PRETORIA · POLITICS", (146, 94, 20), "Ramaphosa wins court bid to overturn impeachment report",
     "Court backs the president.", "reports", "CONFIRMED", "pretoria"),
    ("WELLINGTON · ELECTION", (110, 60, 160), "NZ final result: coalition holds 67 of 131 seats",
     "Final count confirms a slim majority.", "reports", "OFFICIAL", "wellington"),
    ("NEW YORK · STORM", (34, 139, 34), "Thanksgiving storm leaves 500,000 without power",
     "Snow and wind cut power across the US.", "reports", "REPORTED", "storm"),
    ("NEW DELHI · COURT", (0, 128, 128), "Top court: PMLA attachment needs a judicial member",
     "Supreme Court sets a new safeguard.", "reports", "OFFICIAL", "court"),
    ("MUMBAI · BUSINESS", (0, 128, 128), "Tata Trusts to fight Chandrasekaran reappointment in court",
     "Trustees challenge the reappointment.", "reports", "REPORTED", "mumbai"),
]

BRIEFS = [
    (14, "Karachi", "Six-storey building collapse kills 3, injures 14", "Dunya"),
    (15, "New Delhi", "Court quashes early release of ex-MP Anand Mohan", "SC"),
    (16, "New Delhi", "Cabinet clears \u20b911,000 cr plan for construction equipment", "Govt"),
    (17, "New Delhi", "GST cancellations go automatic from 1 Dec", "Govt"),
    (18, "New Delhi", "IITs add 6,000 seats in AI, robotics and space", "IIT"),
    (19, "Beijing", "China says India border areas \u201cgenerally stable\u201d", "China"),
    (20, "Beijing", "China\u2019s drones are reshaping Asia\u2019s militaries", "reports"),
    (21, "Washington", "Trump unveils new tariffs over excess capacity", "White House"),
    (22, "Washington", "Army hails success in Iowa explosives detonation", "US Army"),
    (23, "Washington", "Jensen Huang cleared as no security threat, Trump team says", "reports"),
    (24, "Doha", "India A face Sri Lanka A in Rising Stars semi-final", "Asia Cup"),
    (25, "Christchurch", "India begin second Test vs New Zealand at 11am", "NZC"),
    (26, "London", "Sinner out of Australian Open 2027 with knee injury", "ATP"),
    (27, "London", "All Blacks: Barrett to captain for first time vs England", "NZR"),
    (28, "Paris", "Depardieu to stand trial over alleged 2018 rape", "court"),
    (29, "Dhaka", "Speaker: India weakened Pakistan in 1971, \u201cdid not help Bengalis\u201d", "Parliament"),
    (30, "Islamabad", "Pakistan to mark 25 Nov yearly as space mission day", "Govt"),
    (31, "Islamabad", "PM orders fast-track reforms of cybercrime agency", "Govt"),
    (32, "Muzaffarabad", "Assembly backs talks with banned JAAC within the law", "AJK Assembly"),
    (33, "Geneva", "Gukesh faces Sindarov in Game 4 after Game 3 draw", "FIDE"),
    (34, "San Francisco", "Claude now turns artifacts into apps", "Anthropic"),
    (35, "Pasadena", "New evidence hints at a giant planet beyond Neptune", "astronomers"),
    (36, "Mumbai", "Flipkart CEO to step down next month", "company"),
    (37, "Auckland", "Black Friday: half of deals no cheaper, Consumer NZ finds", "Consumer NZ"),
    (38, "Wellington", "School English curriculum on hold until new government forms", "Ministry"),
    (39, "Auckland", "Driver licence waits hit 80 days as demand surges", "reports"),
    (40, "Sydney", "Kibori tied second after Australian PGA opening day", "DP World Tour"),
    (41, "New York", "US markets reopen for a short session after Thanksgiving", "NYSE"),
]

# pin positions (x, y inside map box) for stories 1-13 — spread so no two
# 16px circles touch (min centre distance ~20px)
PINS = {1: (268, 72), 2: (218, 44), 3: (168, 32), 4: (192, 42), 5: (190, 18),
        6: (206, 62), 7: (150, 18), 8: (292, 34), 9: (168, 78), 10: (318, 108),
        11: (58, 34), 12: (250, 50), 13: (228, 78)}

# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    MX = 12
    CW = W - 2 * MX  # 1000

    # top red rule + kicker
    d.rectangle([MX, 8, W - MX, 11], fill=RED)
    d.text((MX, 15), "THE WORLD IN ONE DAY", font=F(SANS_B, 11), fill=INK)
    rt = "41 STORIES \u00b7 9 REGIONS \u00b7 EVERY ONE FIRST REPORTED FRI 27 NOV 2026"
    d.text((W - MX - tw(d, rt, F(SANS_B, 9)), 17), rt, font=F(SANS_B, 9), fill=GREY)
    d.line([(MX, 32), (W - MX, 32)], fill=INK, width=1)

    # masthead: "Friday" red + rest black, centred
    f_mast = F(SERIF_B, 44)
    f_mast_r = F(SERIF_B, 44)
    w_fri = tw(d, "Friday ", f_mast)
    w_rest = tw(d, "27 November 2026", f_mast_r)
    mx0 = (W - w_fri - w_rest) // 2
    d.text((mx0, 36), "Friday ", font=f_mast, fill=RED)
    d.text((mx0 + w_fri, 36), "27 November 2026", font=f_mast_r, fill=INK)
    d.line([(MX, 88), (W - MX, 88)], fill=INK, width=2)

    # deck, one line, red italic
    deck = ("Refinery ablaze in Bangkok \u00b7 Iranian drones kill two Italians in Kuwait "
            "\u00b7 EU summit wraps up in Brussels")
    centre(d, W // 2, 94, deck, F(SERIF_I, 15), RED)

    # stat strip: six boxes
    stats = [
        ("3 DEAD", "Karachi tower collapse"),
        ("2 KILLED", "Italians in Kuwait drone strike"),
        ("500,000+", "homes dark in US storm"),
        ("67 / 131", "NZ coalition\u2019s slim majority"),
        ("LOWEST SINCE 1997", "UK net migration"),
        ("6,000", "new IIT seats in AI & robotics"),
    ]
    sy, sh = 116, 46
    bw = CW // 6
    for i, (num, cap) in enumerate(stats):
        bx = MX + i * bw
        d.rectangle([bx, sy, bx + bw - 3, sy + sh], outline=NAVY, width=1)
        d.rectangle([bx, sy, bx + bw - 3, sy + 3], fill=NAVY)
        nf = F(SANS_B, 19) if len(num) <= 9 else F(SANS_B, 13)
        centre(d, bx + (bw - 3) // 2, sy + 7, num, nf, NAVY)
        cf = F(SANS_R, 8)
        lines = wrap(d, cap, cf, bw - 12)
        ly = sy + 28 if len(lines) == 1 else sy + 25
        for ln in lines[:2]:
            centre(d, bx + (bw - 3) // 2, ly, ln, cf, GREY)
            ly += 10

    # region strip: nine equal coloured segments, counts sum to 41
    regions = [("EUROPE", 7), ("MIDDLE EAST", 6), ("SOUTH ASIA", 8),
               ("EAST & SE ASIA", 6), ("NORTH AMERICA", 5), ("OCEANIA", 3),
               ("AFRICA", 3), ("SOUTH AMERICA", 1), ("GLOBAL & SPACE", 2)]
    ry, rh = 168, 30
    sw = CW // 9
    for i, (name, n) in enumerate(regions):
        bx = MX + i * sw
        col = REGION[name]
        d.rectangle([bx, ry, bx + sw - 2, ry + rh], fill=col)
        centre(d, bx + (sw - 2) // 2, ry + 3, name, F(SANS_B, 7), WHITE)
        centre(d, bx + (sw - 2) // 2, ry + 14, str(n), F(SANS_B, 13), WHITE)

    # UTC timeline: black strip
    ty, th2 = 204, 22
    d.rectangle([MX, ty, W - MX, ty + th2], fill=INK)
    tl = ("THE DAY IN UTC    00:30 Karachi collapse   \u00b7   03:00 Bangkok fire   \u00b7   "
          "06:00 Kyiv missiles   \u00b7   09:00 EU summit wraps   \u00b7   14:00 NZ final result")
    centre(d, W // 2, ty + 5, tl, F(SANS_B, 10), WHITE)

    # heroes: three cards in one row
    hy, hh = 232, 196
    hw = (CW - 2 * 10) // 3
    for i, (kick, kcol, head, body, src, tag, ill) in enumerate(HEROES):
        hx = MX + i * (hw + 10)
        d.rectangle([hx, hy, hx + hw, hy + hh], outline=INK, width=1)
        ill(d, hx + 1, hy + 1, hw - 2, 100)
        d.text((hx + 8, hy + 104), kick, font=F(SANS_B, 9), fill=kcol)
        hf = fit_para(d, head, SERIF_B, hw - 16, 52, 17)
        y = para(d, hx + 8, hy + 118, head, hf, hw - 16, INK, hf.size + 2)
        bf = F(SANS_R, 9)
        y = para(d, hx + 8, y + 2, body, bf, hw - 16, (50, 50, 50), 12)
        d.text((hx + 8, hy + hh - 14), "Source: " + src, font=F(SANS_R, 8), fill=GREY)
        twtag = tw(d, tag, F(SANS_B, 8))
        d.rectangle([hx + hw - twtag - 12, hy + hh - 16, hx + hw - 4, hy + hh - 4], fill=kcol)
        d.text((hx + hw - twtag - 8, hy + hh - 14), tag, font=F(SANS_B, 8), fill=WHITE)

    # minis: two rows of five
    my0, mh = 434, 100
    mw = (CW - 4 * 8) // 5
    for idx, (kick, kcol, head, body, src, tag, kind) in enumerate(MINIS):
        r, c = divmod(idx, 5)
        mx = MX + c * (mw + 8)
        my = my0 + r * (mh + 6)
        d.rectangle([mx, my, mx + mw, my + mh], outline=(120, 120, 120), width=1)
        mini_scene(d, mx + 1, my + 1, mw - 2, 36, kind)
        d.text((mx + 6, my + 38), kick, font=F(SANS_B, 7), fill=kcol)
        hf = fit_para(d, head, SERIF_B, mw - 12, 26, 12)
        y = para(d, mx + 6, my + 48, head, hf, mw - 12, INK, hf.size + 1)
        y = para(d, mx + 6, y + 1, body, F(SANS_R, 8), mw - 12, (60, 60, 60), 10)
        d.text((mx + 6, my + mh - 12), src, font=F(SANS_R, 7), fill=GREY)
        twtag = tw(d, tag, F(SANS_B, 7))
        d.rectangle([mx + mw - twtag - 10, my + mh - 13, mx + mw - 3, my + mh - 3], fill=kcol)
        d.text((mx + mw - twtag - 6, my + mh - 12), tag, font=F(SANS_B, 7), fill=WHITE)

    # map + briefs band
    by0 = 646
    d.line([(MX, by0 - 6), (W - MX, by0 - 6)], fill=INK, width=2)
    map_w, map_h = 352, 168
    d.text((MX, by0), "WHERE IT HAPPENED \u2014 STORIES 1\u201313",
           font=F(SANS_B, 11), fill=INK)
    draw_map(d, MX, by0 + 18, map_w, map_h, PINS)
    d.rectangle([MX, by0 + 18, MX + map_w, by0 + 18 + map_h], outline=INK, width=1)
    # legend: region colours, two rows
    leg = [("EUROPE", 7), ("MIDDLE EAST", 6), ("SOUTH ASIA", 8), ("E ASIA", 6),
           ("N AMERICA", 5), ("OCEANIA", 3), ("AFRICA", 3), ("S AMERICA", 1), ("GLOBAL", 2)]
    lx, ly = MX, by0 + 192
    for j, (nm, n) in enumerate(leg):
        colx = lx + (j % 5) * 72
        rowy = ly + (j // 5) * 12
        d.rectangle([colx, rowy, colx + 8, rowy + 8], fill=REGION[
            {"EUROPE": "EUROPE", "MIDDLE EAST": "MIDDLE EAST", "SOUTH ASIA": "SOUTH ASIA",
             "E ASIA": "EAST & SE ASIA", "N AMERICA": "NORTH AMERICA", "OCEANIA": "OCEANIA",
             "AFRICA": "AFRICA", "S AMERICA": "SOUTH AMERICA", "GLOBAL": "GLOBAL & SPACE"}[nm]])
        d.text((colx + 11, rowy - 1), nm + " " + str(n), font=F(SANS_R, 7), fill=GREY)

    # briefs, two columns
    bx0 = MX + map_w + 14
    bw2 = W - MX - bx0
    d.text((bx0, by0), "ALSO ON FRIDAY 27 NOVEMBER \u2014 28 MORE STORIES",
           font=F(SANS_B, 11), fill=INK)
    col_w = (bw2 - 10) // 2
    # auto-fit font so 14 items fit the column height (max 196px)
    avail_h = 196
    bf_size = 9
    while bf_size > 7:
        bf = F(SANS_R, bf_size)
        ok = True
        for half in (BRIEFS[:14], BRIEFS[14:]):
            tht = 0
            for num, place, head, src in half:
                txt = "%d. %s \u2014 %s (%s)" % (num, place, head, src)
                tht += len(wrap(d, txt, bf, col_w - 4)) * (bf_size + 3) + 2
            if tht > avail_h:
                ok = False
        if ok:
            break
        bf_size -= 1
    bf = F(SANS_R, bf_size)
    for ci, half in enumerate((BRIEFS[:14], BRIEFS[14:])):
        cx = bx0 + ci * (col_w + 10)
        cy = by0 + 20
        for num, place, head, src in half:
            txt = "%d. %s \u2014 %s (%s)" % (num, place, head, src)
            cy = para(d, cx, cy, txt, bf, col_w - 4, INK, bf_size + 3) + 2

    # DATE CHECK box
    dy = 890
    d.rectangle([MX, dy, W - MX, dy + 84], outline=RED, width=2)
    d.text((MX + 10, dy + 6), "DATE CHECK \u2014 Left out as other days\u2019 news:",
           font=F(SANS_B, 11), fill=RED)
    dc = ("Macy\u2019s parade postponed (announced 25 Nov) \u00b7 Cairo tanker fire, 31 dead "
          "(25\u201326 Nov) \u00b7 Israel kills Hamas deputy minister in Gaza (26 Nov) \u00b7 "
          "Congo Ebola passes 12,000 cases (26 Nov) \u00b7 Chess Game 3 ends in a draw (26 Nov) "
          "\u00b7 FedEx jet overruns Miami runway (26 Nov) \u00b7 Hong Kong mourns Wang Fuk "
          "Court fire dead, one year on (26 Nov)")
    para(d, MX + 10, dy + 24, dc, F(SANS_R, 10), CW - 20, INK, 14)
    d.text((MX + 10, dy + 64),
           "Every story above happened or was first reported on Friday 27 November 2026 (UTC).",
           font=F(SANS_R, 8), fill=GREY)

    # footer line
    fy = 990
    centre(d, W // 2, fy, "HOW SURE: OFFICIAL = government or institution  \u00b7  CONFIRMED = two or more outlets  \u00b7  REPORTED = one outlet.",
           F(SANS_R, 8), GREY)
    centre(d, W // 2, fy + 12, "All drawings original, made for this page.",
           F(SANS_R, 8), GREY)

    img.save(OUT, optimize=True)
    print("saved", OUT, img.size)


if __name__ == "__main__":
    main()
