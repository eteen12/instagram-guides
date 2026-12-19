"""Generates a San Francisco themed classic Winamp skin (SanFrancisco.wsz)."""
import math
import os
import random
import zipfile

from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "skin")
os.makedirs(OUT, exist_ok=True)
random.seed(7)

# ---------- palette ----------
ORANGE = (192, 54, 44)      # International Orange
ORANGE_L = (236, 104, 66)
ORANGE_D = (118, 30, 26)
NAVY = (14, 20, 38)
NAVY2 = (26, 36, 62)
NAVY3 = (42, 56, 90)
FOG = (222, 226, 234)
FOG_D = (140, 150, 168)
LCD = (10, 14, 28)
AMBER = (255, 184, 104)
AMBER_DIM = (52, 34, 30)
SUN = (255, 214, 140)

# ---------- 3x5 pixel font ----------
FONT = {
    "A": ["010", "101", "111", "101", "101"], "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"], "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"], "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"], "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"], "J": ["001", "001", "001", "101", "010"],
    "K": ["101", "101", "110", "101", "101"], "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"], "N": ["110", "101", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"], "P": ["110", "101", "110", "100", "100"],
    "Q": ["010", "101", "101", "110", "011"], "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"], "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "111"], "V": ["101", "101", "101", "101", "010"],
    "W": ["101", "101", "111", "111", "101"], "X": ["101", "101", "010", "101", "101"],
    "Y": ["101", "101", "010", "010", "010"], "Z": ["111", "001", "010", "100", "111"],
    "0": ["111", "101", "101", "101", "111"], "1": ["010", "110", "010", "010", "111"],
    "2": ["110", "001", "010", "100", "111"], "3": ["110", "001", "010", "001", "110"],
    "4": ["101", "101", "111", "001", "001"], "5": ["111", "100", "110", "001", "110"],
    "6": ["011", "100", "111", "101", "111"], "7": ["111", "001", "010", "010", "010"],
    "8": ["111", "101", "111", "101", "111"], "9": ["111", "101", "111", "001", "110"],
    " ": ["000"] * 5, ".": ["000", "000", "000", "000", "010"], ":": ["000", "010", "000", "010", "000"],
    "-": ["000", "000", "111", "000", "000"], "+": ["000", "010", "111", "010", "000"],
    "(": ["010", "100", "100", "100", "010"], ")": ["010", "001", "001", "001", "010"],
    "'": ["010", "010", "000", "000", "000"], "\"": ["101", "101", "000", "000", "000"],
    "!": ["010", "010", "010", "000", "010"], "_": ["000", "000", "000", "000", "111"],
    "\\": ["100", "100", "010", "001", "001"], "/": ["001", "001", "010", "100", "100"],
    "[": ["110", "100", "100", "100", "110"], "]": ["011", "001", "001", "001", "011"],
    "^": ["010", "101", "000", "000", "000"], "&": ["010", "101", "010", "101", "011"],
    "%": ["101", "001", "010", "100", "101"], ",": ["000", "000", "000", "010", "100"],
    "=": ["000", "111", "000", "111", "000"], "$": ["011", "110", "010", "011", "110"],
    "#": ["101", "111", "101", "111", "101"], "@": ["111", "101", "111", "100", "011"],
    "?": ["110", "001", "010", "000", "010"], "*": ["000", "101", "010", "101", "000"],
    "Å": ["010", "010", "101", "111", "101"], "Ö": ["101", "010", "101", "101", "010"],
    "Ä": ["101", "010", "101", "111", "101"], "…": ["000", "000", "000", "000", "101"],
}


def text(img, x, y, s, color, spacing=1):
    px = img.load()
    for ch in s.upper():
        g = FONT.get(ch, FONT["?"])
        for r, row in enumerate(g):
            for c, bit in enumerate(row):
                if bit == "1":
                    xx, yy = x + c, y + r
                    if 0 <= xx < img.width and 0 <= yy < img.height:
                        px[xx, yy] = color
        x += 3 + spacing
    return x


def text_w(s, spacing=1):
    return len(s) * (3 + spacing) - spacing


def text_c(img, cx, y, s, color):
    text(img, cx - text_w(s) // 2, y, s, color)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def grad(stops, t):
    t = max(0.0, min(1.0, t))
    for i in range(len(stops) - 1):
        t0, c0 = stops[i]
        t1, c1 = stops[i + 1]
        if t <= t1:
            return lerp(c0, c1, (t - t0) / (t1 - t0) if t1 > t0 else 0)
    return stops[-1][1]


def blend_rect(img, box, color, alpha):
    x0, y0, x1, y1 = box
    px = img.load()
    for y in range(y0, y1):
        for x in range(x0, x1):
            px[x, y] = lerp(px[x, y], color, alpha)


def panel(img, box, alpha=0.82, border=ORANGE):
    """Dark 'fog glass' display panel with an orange frame."""
    x0, y0, x1, y1 = box
    blend_rect(img, box, LCD, alpha)
    d = ImageDraw.Draw(img)
    d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=border)
    d.line([x0 + 1, y1, x1, y1], fill=ORANGE_D)
    d.line([x1, y0 + 1, x1, y1], fill=ORANGE_D)


SKY = [(0.0, (34, 28, 74)), (0.45, (120, 58, 112)), (0.75, (226, 106, 96)), (1.0, (255, 170, 96))]


def sky(img, y0, y1):
    d = ImageDraw.Draw(img)
    for y in range(y0, y1):
        d.line([0, y, img.width, y], fill=grad(SKY, (y - y0) / max(1, y1 - y0 - 1)))


def stars(img, y0, y1, n):
    px = img.load()
    for _ in range(n):
        x, y = random.randrange(img.width), random.randrange(y0, y1)
        px[x, y] = lerp(px[x, y], FOG, 0.55)


def water(img, y0, y1):
    d = ImageDraw.Draw(img)
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0 - 1)
        d.line([0, y, img.width, y], fill=lerp((40, 40, 84), NAVY, t))
    px = img.load()
    for _ in range(int(img.width * (y1 - y0) / 18)):
        x, y = random.randrange(img.width - 6), random.randrange(y0, y1)
        ln = random.randint(2, 6)
        c = random.choice([ORANGE_L, (240, 140, 110), FOG_D])
        for i in range(ln):
            px[x + i, y] = lerp(px[x + i, y], c, 0.45 * (1 - (y - y0) / (y1 - y0)) + 0.1)


def fog(img, y, h, alpha=0.35):
    px = img.load()
    for yy in range(max(0, y - h), min(img.height, y + h)):
        for x in range(img.width):
            wob = math.sin(x / 11.0 + yy / 3.0) * 0.5 + 0.5
            a = alpha * (1 - abs(yy - y) / h) * (0.6 + 0.4 * wob)
            px[x, yy] = lerp(px[x, yy], FOG, a)


def tower(img, cx, top, bottom, w=7):
    """Golden Gate tower: two legs with cross braces."""
    d = ImageDraw.Draw(img)
    lx, rx = cx - w // 2, cx + w // 2
    d.rectangle([lx, top, lx + 1, bottom], fill=ORANGE)
    d.rectangle([rx - 1, top, rx, bottom], fill=ORANGE)
    d.line([lx, top, lx, bottom], fill=ORANGE_L)
    for yy in range(top, bottom, 9):
        d.rectangle([lx, yy, rx, yy + 1], fill=ORANGE)
        d.line([lx, yy, rx, yy], fill=ORANGE_L)
    d.rectangle([lx - 1, top - 1, rx + 1, top], fill=ORANGE_D)


def cable(img, p0, p1, sag, color=ORANGE):
    px = img.load()
    steps = 400
    for i in range(steps + 1):
        t = i / steps
        x = p0[0] + (p1[0] - p0[0]) * t
        y = p0[1] + (p1[1] - p0[1]) * t + sag * 4 * t * (1 - t)
        xi, yi = int(round(x)), int(round(y))
        if 0 <= xi < img.width and 0 <= yi < img.height:
            px[xi, yi] = color


def skyline(img, base, x0, scale=1.0, color=(30, 22, 52)):
    """SF skyline silhouette: Transamerica pyramid, Salesforce tower, Coit tower, blocks."""
    d = ImageDraw.Draw(img)
    s = scale
    blocks = [(0, 10), (6, 16), (11, 12), (17, 22), (24, 14), (31, 26), (38, 18), (44, 12),
              (60, 20), (66, 30), (73, 16), (80, 24), (88, 12), (94, 18)]
    for bx, bh in blocks:
        d.rectangle([x0 + int(bx * s), base - int(bh * s), x0 + int((bx + 6) * s), base], fill=color)
        for wy in range(base - int(bh * s) + 2, base - 1, 3):
            for wx in range(x0 + int(bx * s) + 1, x0 + int((bx + 6) * s), 2):
                if random.random() < 0.25:
                    d.point([wx, wy], fill=AMBER)
    # Transamerica pyramid
    px0 = x0 + int(50 * s)
    d.polygon([(px0, base), (px0 + int(10 * s), base), (px0 + int(5 * s), base - int(44 * s))], fill=color)
    d.line([px0 + int(5 * s), base - int(44 * s), px0 + int(5 * s), base - int(48 * s)], fill=color)
    # Salesforce tower (rounded top)
    sx = x0 + int(102 * s)
    d.rectangle([sx, base - int(40 * s), sx + int(8 * s), base], fill=color)
    d.ellipse([sx, base - int(46 * s), sx + int(8 * s), base - int(34 * s)], fill=color)
    d.point([sx + int(4 * s), base - int(44 * s)], fill=AMBER)
    # Coit tower on a hill
    cx = x0 + int(124 * s)
    d.ellipse([cx - int(12 * s), base - int(8 * s), cx + int(12 * s), base + int(8 * s)], fill=color)
    d.rectangle([cx - int(2 * s), base - int(22 * s), cx + int(2 * s), base], fill=color)


def save(img, name):
    img.convert("RGB").save(os.path.join(OUT, name))


def bevel_button(img, box, pressed, label_fn=None):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img)
    face = ORANGE if pressed else NAVY2
    d.rectangle([x0, y0, x1 - 1, y1 - 1], fill=face)
    hi, lo = (ORANGE_D, ORANGE_L) if pressed else (NAVY3, NAVY)
    d.line([x0, y0, x1 - 1, y0], fill=hi)
    d.line([x0, y0, x0, y1 - 1], fill=hi)
    d.line([x0, y1 - 1, x1 - 1, y1 - 1], fill=lo)
    d.line([x1 - 1, y0, x1 - 1, y1 - 1], fill=lo)
    if label_fn:
        label_fn(d, x0, y0, x1, y1, NAVY if pressed else FOG)


# ================= main.bmp =================
def make_main():
    img = Image.new("RGB", (275, 116))
    sky(img, 0, 88)
    stars(img, 0, 40, 30)
    # setting sun behind the bridge
    d = ImageDraw.Draw(img)
    d.ellipse([196, 66, 236, 106], fill=SUN)
    # Marin headlands (left) and skyline (right)
    d.polygon([(0, 88), (0, 58), (14, 52), (34, 60), (60, 70), (90, 80), (110, 88)], fill=(58, 30, 70))
    skyline(img, 88, 150, 0.95, (46, 26, 66))
    water(img, 86, 116)
    fog(img, 84, 7, 0.45)
    # bridge: towers + main cables (deck = position bar)
    cable(img, (10, 22), (190, 18), 52)
    cable(img, (190, 18), (275, 66), 6)
    cable(img, (0, 40), (10, 22), 2)
    for x in range(14, 186, 6):  # suspender cables
        t = (x - 10) / 180
        y = 22 + (18 - 22) * t + 52 * 4 * t * (1 - t)
        d.line([x, int(y), x, 72], fill=lerp(ORANGE_D, (200, 90, 100), 0.4))
    tower(img, 10, 22, 100)
    tower(img, 190, 18, 100)
    # display panels
    panel(img, (20, 22, 105, 62))
    panel(img, (108, 23, 268, 36))
    panel(img, (108, 40, 184, 52))
    panel(img, (209, 39, 268, 54), alpha=0.6)
    # labels
    text(img, 128, 46, "KBPS", FOG_D)
    text(img, 168, 46, "KHZ", FOG_D)
    # little "SF" monogram where the about box sits (253,91)
    d.rectangle([252, 91, 266, 105], outline=ORANGE)
    text(img, 254, 96, "SF", FOG)
    # strip behind sliders for legibility
    blend_rect(img, (105, 55, 268, 71), NAVY, 0.55)
    blend_rect(img, (14, 86, 270, 107), NAVY, 0.35)
    save(img, "main.bmp")


# ================= titlebar.bmp =================
def title_bar(img, x, y, selected, label="SAN FRANCISCO", shade=False, buttons="omsc"):
    d = ImageDraw.Draw(img)
    base = NAVY2 if selected else NAVY
    d.rectangle([x, y, x + 274, y + 13], fill=base)
    stripe = ORANGE if selected else ORANGE_D
    for yy in (y + 4, y + 6, y + 8):
        d.line([x + 14, yy, x + 236, yy], fill=lerp(base, stripe, 0.8))
    d.line([x, y, x + 274, y], fill=NAVY3 if selected else NAVY2)
    d.line([x, y + 13, x + 274, y + 13], fill=ORANGE_D)
    if not shade:
        w = text_w(label) + 8
        cx = x + 125
        d.rectangle([cx - w // 2, y + 2, cx + w // 2, y + 11], fill=base)
        text(img, cx - text_w(label) // 2, y + 4, label, FOG if selected else FOG_D)
        # tiny bridge towers either side of the title
        for tx in (cx - w // 2 - 1, cx + w // 2 + 1):
            d.line([tx, y + 2, tx, y + 11], fill=stripe)
    else:
        d.rectangle([x + 2, y + 2, x + 120, y + 11], fill=base)
        text(img, x + 6, y + 4, "SF", stripe)
    # resting-state window buttons are part of the title bar art
    for key, bx, g in (("o", 6, "o"), ("m", 244, "_"), ("s", 254, "^" if shade else "="), ("c", 264, "x")):
        if key in buttons:
            small_btn(img, x + bx, y + 3, g, False, dim=not selected)


def small_btn(img, x, y, glyph, pressed, dim=False):
    d = ImageDraw.Draw(img)
    d.rectangle([x, y, x + 8, y + 8], fill=ORANGE if pressed else NAVY3,
                outline=ORANGE_D if (pressed or dim) else ORANGE)
    c = NAVY if pressed else (FOG_D if dim else FOG)
    if glyph == "x":
        d.line([x + 2, y + 2, x + 6, y + 6], fill=c)
        d.line([x + 6, y + 2, x + 2, y + 6], fill=c)
    elif glyph == "_":
        d.line([x + 2, y + 6, x + 6, y + 6], fill=c)
    elif glyph == "o":
        d.rectangle([x + 3, y + 3, x + 5, y + 5], fill=c)
    elif glyph == "=":
        d.line([x + 2, y + 3, x + 6, y + 3], fill=c)
        d.line([x + 2, y + 5, x + 6, y + 5], fill=c)
    elif glyph == "^":
        d.line([x + 2, y + 2, x + 6, y + 2], fill=c)
        d.rectangle([x + 2, y + 4, x + 6, y + 6], outline=c)


def make_titlebar():
    img = Image.new("RGB", (344, 87), NAVY)
    title_bar(img, 27, 0, True)
    title_bar(img, 27, 15, False)
    title_bar(img, 27, 29, True, shade=True)
    title_bar(img, 27, 42, False, shade=True)
    title_bar(img, 27, 57, True, "I LEFT MY HEART")
    title_bar(img, 27, 72, False, "I LEFT MY HEART")
    small_btn(img, 0, 0, "o", False); small_btn(img, 0, 9, "o", True)
    small_btn(img, 9, 0, "_", False); small_btn(img, 9, 9, "_", True)
    small_btn(img, 18, 0, "x", False); small_btn(img, 18, 9, "x", True)
    small_btn(img, 0, 18, "=", False); small_btn(img, 9, 18, "=", True)
    small_btn(img, 0, 27, "^", False); small_btn(img, 9, 27, "^", True)
    d = ImageDraw.Draw(img)
    # clutter bar
    for bx, col in ((304, ORANGE), (312, ORANGE_D)):
        d.rectangle([bx, 0, bx + 7, 42], fill=NAVY2)
        d.line([bx, 0, bx, 42], fill=col)
        for i, yy in enumerate((3, 11, 18, 25, 33)):
            d.rectangle([bx + 3, yy, bx + 5, yy + 3], fill=col)
    for i, (bx, by, h) in enumerate(((304, 47, 8), (312, 55, 7), (320, 62, 7), (328, 69, 8), (336, 77, 7))):
        d.rectangle([bx, by, bx + 7, by + h - 1], fill=NAVY2)
        d.rectangle([bx + 3, by + 2, bx + 5, by + 4], fill=ORANGE_L)
    # shade-mode position bar
    d.rectangle([0, 36, 16, 42], fill=LCD)
    d.line([0, 39, 16, 39], fill=ORANGE_D)
    for bx in (17, 20, 23):
        d.rectangle([bx, 36, bx + 2, 42], fill=ORANGE_L)
    save(img, "titlebar.bmp")


# ================= cbuttons.bmp =================
def make_cbuttons():
    img = Image.new("RGB", (136, 36), NAVY)

    def glyph(kind):
        def f(d, x0, y0, x1, y1, c):
            cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
            if kind == "play":
                d.polygon([(cx - 3, cy - 4), (cx - 3, cy + 4), (cx + 4, cy)], fill=c)
            elif kind == "pause":
                d.rectangle([cx - 4, cy - 4, cx - 2, cy + 4], fill=c)
                d.rectangle([cx + 1, cy - 4, cx + 3, cy + 4], fill=c)
            elif kind == "stop":
                d.rectangle([cx - 4, cy - 4, cx + 3, cy + 3], fill=c)
            elif kind == "prev":
                d.rectangle([cx - 5, cy - 4, cx - 4, cy + 4], fill=c)
                d.polygon([(cx + 3, cy - 4), (cx + 3, cy + 4), (cx - 3, cy)], fill=c)
            elif kind == "next":
                d.polygon([(cx - 4, cy - 4), (cx - 4, cy + 4), (cx + 2, cy)], fill=c)
                d.rectangle([cx + 3, cy - 4, cx + 4, cy + 4], fill=c)
            elif kind == "eject":
                d.polygon([(cx - 5, cy + 1), (cx + 4, cy + 1), (cx, cy - 4)], fill=c)
                d.rectangle([cx - 5, cy + 3, cx + 4, cy + 4], fill=c)
        return f

    for i, k in enumerate(["prev", "play", "pause", "stop", "next"]):
        x = i * 23
        w = 23 if k != "next" else 22
        bevel_button(img, (x, 0, x + w, 18), False, glyph(k))
        bevel_button(img, (x, 18, x + w, 36), True, glyph(k))
    bevel_button(img, (114, 0, 136, 16), False, glyph("eject"))
    bevel_button(img, (114, 16, 136, 32), True, glyph("eject"))
    save(img, "cbuttons.bmp")


# ================= numbers.bmp (7-segment) =================
SEG = {"a": [(2, 0), (6, 0)], "g": [(2, 6), (6, 6)], "d": [(2, 12), (6, 12)],
       "f": [(1, 1), (1, 5)], "b": [(7, 1), (7, 5)], "e": [(1, 7), (1, 11)], "c": [(7, 7), (7, 11)]}
DIGITS = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd",
          "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg"}


def make_numbers():
    for name, width in (("numbers.bmp", 99), ("nums_ex.bmp", 108)):
        img = Image.new("RGB", (width, 13), LCD)
        d = ImageDraw.Draw(img)
        cells = list("0123456789") + ([" ", "-"] if width == 108 else [" "])
        for i, ch in enumerate(cells):
            ox = i * 9
            lit = DIGITS.get(ch, "g" if ch == "-" else "")
            for seg, ((xa, ya), (xb, yb)) in SEG.items():
                if seg in lit:
                    d.line([ox + xa, ya, ox + xb, yb], fill=AMBER)
                elif ch != "-" and ch != " " or (ch == " " and False):
                    d.line([ox + xa, ya, ox + xb, yb], fill=AMBER_DIM)
        save(img, name)


# ================= text.bmp =================
def make_text():
    img = Image.new("RGB", (155, 18), LCD)
    rows = ["abcdefghijklmnopqrstuvwxyz\"@  ", "0123456789….:()-'!_+\\/[]^&%,=$#", "ÅÖÄ?*"]
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            text(img, c * 5 + 1, r * 6, ch, AMBER)
    save(img, "text.bmp")


# ================= posbar.bmp (the bridge deck + a cable car) =================
def cable_car(img, x, y, bright):
    d = ImageDraw.Draw(img)
    body = (204, 40, 40) if not bright else (236, 70, 60)
    cream = (240, 226, 190)
    d.rectangle([x + 1, y + 1, x + 27, y + 8], fill=cream)
    d.rectangle([x + 1, y + 6, x + 27, y + 8], fill=body)
    d.rectangle([x + 3, y + 0, x + 25, y + 1], fill=body)
    for wx in range(x + 4, x + 25, 5):
        d.rectangle([wx, y + 3, wx + 2, y + 4], fill=(70, 110, 140))
    d.point([x + 14, y], fill=ORANGE_L)
    d.rectangle([x, y + 9, x + 28, y + 9], fill=NAVY)
    d.point([x + 6, y + 9], fill=FOG_D)
    d.point([x + 22, y + 9], fill=FOG_D)


def make_posbar():
    img = Image.new("RGB", (307, 10), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 247, 9], fill=ORANGE_D)
    d.line([0, 0, 247, 0], fill=ORANGE_L)
    d.line([0, 1, 247, 1], fill=ORANGE)
    d.line([0, 8, 247, 8], fill=ORANGE)
    d.line([0, 9, 247, 9], fill=(70, 18, 16))
    for x in range(0, 248, 8):  # truss
        d.line([x, 2, x + 4, 7], fill=ORANGE)
        d.line([x + 4, 2, x + 8, 7], fill=ORANGE)
    cable_car(img, 248, 0, False)
    cable_car(img, 278, 0, True)
    save(img, "posbar.bmp")


# ================= volume.bmp / balance.bmp =================
def slider_frames(img, x0, width, frac_fn, center=False):
    d = ImageDraw.Draw(img)
    for i in range(28):
        y = i * 15
        d.rectangle([x0, y, x0 + width - 1, y + 12], fill=NAVY)
        d.rectangle([x0 + 1, y + 5, x0 + width - 2, y + 7], fill=LCD, outline=NAVY3)
        f = frac_fn(i)
        col = grad([(0, FOG_D), (0.6, ORANGE_L), (1, ORANGE)], f)
        if center:
            mid = x0 + width // 2
            half = int((width // 2 - 2) * f)
            if half:
                d.rectangle([mid - half, y + 5, mid + half, y + 7], fill=col)
        else:
            w = int((width - 3) * f)
            if w:
                d.rectangle([x0 + 1, y + 5, x0 + 1 + w, y + 7], fill=col)


def knob(img, x, y, pressed):
    d = ImageDraw.Draw(img)
    d.rectangle([x, y, x + 13, y + 10], fill=ORANGE_L if pressed else ORANGE, outline=ORANGE_D)
    d.line([x + 1, y + 1, x + 12, y + 1], fill=(255, 150, 110))
    for xx in (x + 4, x + 6, x + 8):
        d.line([xx, y + 3, xx, y + 7], fill=ORANGE_D)


def make_volume_balance():
    vol = Image.new("RGB", (68, 433), NAVY)
    slider_frames(vol, 0, 68, lambda i: i / 27)
    knob(vol, 15, 422, False)
    knob(vol, 0, 422, True)
    save(vol, "volume.bmp")
    bal = Image.new("RGB", (68, 433), NAVY)
    slider_frames(bal, 9, 38, lambda i: i / 27, center=True)
    knob(bal, 15, 422, False)
    knob(bal, 0, 422, True)
    save(bal, "balance.bmp")


# ================= shufrep.bmp =================
def toggle(img, box, label, on, pressed):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img)
    d.rectangle([x0, y0, x1 - 1, y1 - 1], fill=NAVY3 if pressed else NAVY2, outline=ORANGE if on else NAVY3)
    led = ORANGE_L if on else (60, 40, 50)
    d.rectangle([x0 + 2, y0 + (y1 - y0) // 2 - 1, x0 + 3, y0 + (y1 - y0) // 2], fill=led)
    tx = x0 + 5 + ((x1 - x0 - 5) - text_w(label)) // 2
    text(img, tx, y0 + (y1 - y0 - 5) // 2, label, FOG if on else FOG_D)


def make_shufrep():
    img = Image.new("RGB", (92, 85), NAVY)
    for j, (on, pr) in enumerate(((False, False), (False, True), (True, False), (True, True))):
        toggle(img, (0, j * 15, 28, j * 15 + 15), "REP", on, pr)
        toggle(img, (28, j * 15, 75, j * 15 + 15), "SHUFFLE", on, pr)
    for (x, lbl) in ((0, "EQ"), (23, "PL")):
        toggle(img, (x, 61, x + 23, 73), lbl, False, False)
        toggle(img, (x, 73, x + 23, 85), lbl, True, False)
        toggle(img, (x + 46, 61, x + 69, 73), lbl, False, True)
        toggle(img, (x + 46, 73, x + 69, 85), lbl, True, True)
    save(img, "shufrep.bmp")


# ================= monoster.bmp / playpaus.bmp =================
def make_monoster():
    img = Image.new("RGB", (58, 24), LCD)
    text_c(img, 14, 3, "STEREO", ORANGE_L)
    text_c(img, 14, 15, "STEREO", (60, 44, 50))
    text_c(img, 42, 3, "MONO", ORANGE_L)
    text_c(img, 42, 15, "MONO", (60, 44, 50))
    save(img, "monoster.bmp")


def make_playpaus():
    img = Image.new("RGB", (42, 9), LCD)
    d = ImageDraw.Draw(img)
    d.polygon([(2, 1), (2, 7), (7, 4)], fill=ORANGE_L)
    d.rectangle([10, 1, 11, 7], fill=AMBER)
    d.rectangle([14, 1, 15, 7], fill=AMBER)
    d.rectangle([20, 2, 25, 7], fill=FOG_D)
    d.rectangle([36, 0, 38, 8], fill=(60, 30, 30))
    d.rectangle([39, 0, 41, 8], fill=ORANGE_L)
    save(img, "playpaus.bmp")


# ================= eqmain.bmp =================
EQ_STOPS = [(0, (120, 170, 220)), (0.5, AMBER), (1, ORANGE)]


def make_eqmain():
    img = Image.new("RGB", (275, 315), NAVY)
    bg = Image.new("RGB", (275, 116))
    sky(bg, 0, 116)
    stars(bg, 14, 50, 25)
    d = ImageDraw.Draw(bg)
    skyline(bg, 116, 70, 1.15, (40, 24, 60))
    fog(bg, 112, 8, 0.5)
    panel(bg, (10, 16, 268, 34), alpha=0.6)
    panel(bg, (10, 35, 268, 110), alpha=0.72)
    for lbl, yy in (("+20", 38), ("0", 68), ("-20", 98)):
        text(bg, 62 - text_w(lbl), yy, lbl, FOG_D)
    text_c(bg, 28, 104, "PRE", FOG_D)
    for i, lbl in enumerate(["70", "180", "320", "600", "1K", "3K", "6K", "12K", "14K", "16K"]):
        text_c(bg, 85 + i * 18, 104, lbl, FOG_D)
    img.paste(bg, (0, 0))
    title = Image.new("RGB", (275, 14))
    for y0, sel in ((134, True), (149, False)):
        title_bar(title, 0, 0, sel, "EQUALIZER", buttons="sc")
        img.paste(title, (0, y0))
    small_btn(img, 0, 116, "x", False)
    small_btn(img, 0, 125, "x", True)
    small_btn(img, 254, 152, "^", True)
    for x, lbl, on, pr, w in ((10, "ON", False, False, 26), (128, "ON", False, True, 26),
                              (69, "ON", True, False, 26), (187, "ON", True, True, 26),
                              (36, "AUTO", False, False, 32), (154, "AUTO", False, True, 32),
                              (95, "AUTO", True, False, 32), (213, "AUTO", True, True, 32)):
        toggle(img, (x, 119, x + w, 131), lbl, on, pr)
    d = ImageDraw.Draw(img)
    # slider frames: 14 per row, 2 rows, 15px pitch
    for idx in range(28):
        x = 13 + (idx % 14) * 15
        y = 164 + (idx // 14) * 65
        d.rectangle([x, y, x + 13, y + 62], fill=NAVY)
        d.rectangle([x + 5, y + 1, x + 8, y + 61], fill=LCD, outline=NAVY3)
        f = idx / 27
        h = int(59 * f)
        for yy in range(y + 61 - h, y + 61):
            d.line([x + 6, yy, x + 7, yy], fill=grad(EQ_STOPS, (y + 61 - yy) / 59))
    for yy, pr in ((164, False), (176, True)):
        d.rectangle([0, yy, 10, yy + 10], fill=ORANGE_L if pr else ORANGE, outline=ORANGE_D)
        d.line([2, yy + 5, 8, yy + 5], fill=ORANGE_D)
    bevel_button(img, (224, 164, 268, 176), False, lambda d2, a, b, c, e, col: text(img, a + 8, b + 4, "PRESETS", col))
    bevel_button(img, (224, 176, 268, 188), True, lambda d2, a, b, c, e, col: text(img, a + 8, b + 4, "PRESETS", col))
    d.rectangle([0, 294, 112, 312], fill=LCD, outline=NAVY3)
    d.line([1, 303, 111, 303], fill=NAVY3)
    for yy in range(19):
        d.point([115, 294 + yy], fill=grad(EQ_STOPS, 1 - yy / 18))
    d.line([0, 314, 112, 314], fill=FOG_D)
    save(img, "eqmain.bmp")


# ================= pledit.bmp =================
def make_pledit():
    img = Image.new("RGB", (280, 186), NAVY)
    d = ImageDraw.Draw(img)

    def top(y, sel):
        base = NAVY2 if sel else NAVY
        stripe = ORANGE if sel else ORANGE_D
        for x0, w in ((0, 25), (26, 100), (127, 25), (153, 25)):
            d.rectangle([x0, y, x0 + w - 1, y + 19], fill=base)
            for yy in (y + 8, y + 10, y + 12):
                d.line([x0, yy, x0 + w - 1, yy], fill=lerp(base, stripe, 0.8))
            d.line([x0, y + 19, x0 + w - 1, y + 19], fill=ORANGE_D)
        d.line([0, y, 0, y + 19], fill=stripe)
        d.line([177, y, 177, y + 19], fill=stripe)
        # title
        d.rectangle([30, y + 4, 121, y + 15], fill=base)
        text_c(img, 76, y + 8, "PLAYLIST", FOG if sel else FOG_D)
        # close / collapse buttons inside right corner
        small_btn(img, 158, y + 3, "^", False, dim=not sel)
        small_btn(img, 167, y + 3, "x", False, dim=not sel)
    top(0, True)
    top(21, False)
    # side tiles
    d.rectangle([0, 42, 11, 70], fill=NAVY2)
    d.line([0, 42, 0, 70], fill=ORANGE)
    d.line([11, 42, 11, 70], fill=ORANGE_D)
    d.rectangle([31, 42, 50, 70], fill=NAVY2)
    d.line([50, 42, 50, 70], fill=ORANGE)
    d.rectangle([36, 42, 43, 70], fill=LCD)  # scroll groove
    d.line([31, 42, 31, 70], fill=ORANGE_D)
    # scroll handles
    for x, c in ((52, ORANGE), (61, ORANGE_L)):
        d.rectangle([x, 53, x + 7, 70], fill=c, outline=ORANGE_D)
        for yy in (59, 61, 63):
            d.line([x + 2, yy, x + 5, yy], fill=ORANGE_D)
    # little window buttons
    small_btn(img, 52, 42, "x", True)
    small_btn(img, 62, 42, "^", True)
    small_btn(img, 150, 42, "^", True)

    # bottom pieces: sky strip with skyline peeking
    def bottom(x0, w):
        strip = Image.new("RGB", (w, 38))
        sky(strip, 0, 38)
        skyline(strip, 38, -20 + (x0 % 40), 0.45, (40, 24, 60))
        blend_rect(strip, (0, 0, w, 38), NAVY, 0.45)
        dd = ImageDraw.Draw(strip)
        dd.line([0, 0, w, 0], fill=ORANGE)
        img.paste(strip, (x0, 72 if w != 25 else 0))
    bottom(0, 125)
    bottom(126, 150)
    # bottom tile and visualizer background live at y=0
    tile = Image.new("RGB", (25, 38))
    sky(tile, 0, 38)
    blend_rect(tile, (0, 0, 25, 38), NAVY, 0.45)
    ImageDraw.Draw(tile).line([0, 0, 25, 0], fill=ORANGE)
    img.paste(tile, (179, 0))
    vis = Image.new("RGB", (75, 38))
    sky(vis, 0, 38)
    blend_rect(vis, (0, 0, 75, 38), NAVY, 0.45)
    ImageDraw.Draw(vis).line([0, 0, 75, 0], fill=ORANGE)
    panel(vis, (2, 10, 74, 30), alpha=0.85)
    img.paste(vis, (205, 0))
    d = ImageDraw.Draw(img)
    # left/right borders of the bottom corners
    d.line([0, 72, 0, 109], fill=ORANGE)
    d.line([275, 72, 275, 109], fill=ORANGE)
    # menu buttons drawn into bottom-left (add, rem, sel, misc) and bottom-right (list)
    for bx, lbl in ((11, "ADD"), (40, "REM"), (69, "SEL"), (98, "MSC")):
        bevel_button(img, (bx, 72 + 10, bx + 25, 72 + 28), False,
                     lambda d2, a, b, c, e, col, l=lbl: text_c(img, (a + c) // 2, b + 7, l, col))
    lx = 126 + 150 - 44
    bevel_button(img, (lx, 82, lx + 22, 100), False,
                 lambda d2, a, b, c, e, col: text_c(img, (a + c) // 2, b + 7, "LST", col))
    # mini time + info area in bottom-right
    d.rectangle([126 + 7, 72 + 10, 126 + 92, 72 + 18], fill=LCD, outline=NAVY3)
    d.rectangle([126 + 7, 72 + 21, 126 + 92, 72 + 30], fill=LCD, outline=NAVY3)

    # popup menu buttons (22x18 each, normal + selected)
    menus = {
        0: ["URL", "DIR", "FIL"], 54: ["ALL", "CRP", "SEL", "MSC"],
        104: ["INV", "NON", "ALL"], 154: ["SRT", "INF", "OPT"], 204: ["NEW", "SAV", "LOD"],
    }
    for x, labels in menus.items():
        for j, lbl in enumerate(labels):
            y = 111 + j * 19
            for xx, sel in ((x, False), (x + 23, True)):
                bevel_button(img, (xx, y, xx + 22, y + 18), sel,
                             lambda d2, a, b, c, e, col, l=lbl: text_c(img, (a + c) // 2, b + 7, l, col))
        bar_x = x + 48 if x else 48
        if x == 54:
            bar_x = 100
        elif x == 104:
            bar_x = 150
        elif x == 154:
            bar_x = 200
        elif x == 204:
            bar_x = 250
        d.rectangle([bar_x, 111, bar_x + 2, 111 + 19 * len(labels) - 2], fill=ORANGE)
    # shade mode pieces
    for x, y, w in ((72, 42, 25), (72, 57, 25), (99, 42, 50), (99, 57, 50)):
        d.rectangle([x, y, x + w - 1, y + 13], fill=NAVY2)
        d.line([x, y + 13, x + w - 1, y + 13], fill=ORANGE_D)
        d.line([x, y, x + w - 1, y], fill=ORANGE if y == 42 else ORANGE_D)
    save(img, "pledit.bmp")


def make_txt():
    with open(os.path.join(OUT, "pledit.txt"), "w", newline="\r\n") as f:
        f.write("[Text]\nNormal=#C8CDD8\nCurrent=#FFB868\nNormalBG=#0A0E1C\nSelectedBG=#76201A\nFont=Arial\n")
    # 24 colors: bg, dots, 16 spectrum bars (top->bottom), 5 oscilloscope, peak
    bars = [grad([(0, (255, 90, 60)), (0.5, AMBER), (1, (120, 170, 220))], i / 15) for i in range(16)]
    cols = [LCD, (40, 50, 80)] + bars + [AMBER, ORANGE_L, ORANGE, ORANGE_D, FOG_D, FOG]
    with open(os.path.join(OUT, "viscolor.txt"), "w", newline="\r\n") as f:
        for c in cols:
            f.write(f"{c[0]},{c[1]},{c[2]},\n")
    with open(os.path.join(OUT, "readme.txt"), "w", newline="\r\n") as f:
        f.write("San Francisco - a classic Winamp skin.\nGolden Gate deck position bar, cable car seek thumb, fog and sunset.\n")


if __name__ == "__main__":
    make_main(); make_titlebar(); make_cbuttons(); make_numbers(); make_text()
    make_posbar(); make_volume_balance(); make_shufrep(); make_monoster(); make_playpaus()
    make_eqmain(); make_pledit(); make_txt()
    wsz = os.path.join(os.path.dirname(OUT), "SanFrancisco.wsz")
    with zipfile.ZipFile(wsz, "w", zipfile.ZIP_DEFLATED) as z:
        for fn in sorted(os.listdir(OUT)):
            z.write(os.path.join(OUT, fn), fn)
    print("wrote", wsz)
