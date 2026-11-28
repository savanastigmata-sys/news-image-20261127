#!/usr/bin/env python3
"""Render entry.png for news-image-20261127.

One-page newspaper summary of world news on Friday 27 November 2026.
All artwork is original vector-style drawing (PIL primitives); no photos,
no copied text. News summaries are paraphrased from Reuters, BBC,
France 24, Anadolu Agency, United Nations and AP reporting of 27 Nov 2026.
Unconfirmed claims are labelled as reported / as claimed.

Deterministic: fixed palette, fixed fonts, fixed layout, no timestamps,
no randomness. PNG written with Pillow defaults.
"""
import math
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (18, 40, 75)
NAVY2 = (28, 58, 105)
GOLD = (201, 162, 39)
INK = (24, 24, 24)
MUTED = (92, 92, 88)
RED = (178, 34, 34)
TEAL = (14, 110, 110)
CARD = (255, 255, 255)
LINE = (200, 192, 175)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap_text(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, max_w, leading):
    for ln in wrap_text(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def tag(draw, x, y, text, bg):
    f = SANS_B(17)
    tw = draw.textlength(text, font=f)
    draw.rounded_rectangle([x, y, x + tw + 18, y + 28], radius=4, fill=bg)
    draw.text((x + 9, y + 5), text, font=f, fill=(255, 255, 255))
    return tw + 18


def star(draw, cx, cy, r, color):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)


# ---------------- header ----------------
d.rectangle([0, 0, W, 148], fill=NAVY)
d.rectangle([0, 148, W, 154], fill=GOLD)
d.text((28, 26), "THE WORLD IN ONE DAY", font=SERIF_B(40), fill=(255, 255, 255))
d.text((28, 84), "Six stories that defined the day",
       font=SANS(21), fill=(200, 212, 232))
d.text((630, 16), "FRIDAY", font=SANS_B(28), fill=GOLD)
d.text((630, 50), "27 NOVEMBER 2026", font=SANS_B(32), fill=(255, 255, 255))
d.text((630, 96), "World news, one picture", font=SANS(18), fill=(200, 212, 232))

# ---------------- lead: EU deadlock ----------------
y0 = 172
d.rounded_rectangle([24, y0, 1000, y0 + 236], radius=10, fill=CARD, outline=LINE, width=2)
# EU stars icon
cx, cy = 118, y0 + 118
d.ellipse([cx - 82, cy - 82, cx + 82, cy + 82], fill=NAVY2)
for k in range(12):
    ang = -math.pi / 2 + k * math.pi / 6
    star(d, cx + 66 * math.cos(ang), cy + 66 * math.sin(ang), 9, GOLD)
d.text((cx - 30, cy - 14), "€45bn", font=SANS_B(22), fill=(255, 255, 255))
tag(d, 224, y0 + 18, "EUROPE  •  BRUSSELS", RED)
d.text((224, y0 + 56), "EU SUMMIT COLLAPSES", font=SANS_B(34), fill=INK)
d.text((224, y0 + 96), "OVER UKRAINE CASH", font=SANS_B(34), fill=INK)
para(d, 224, y0 + 146,
     "After 14 hours of talks, EU leaders fail to agree on the 2028–34 budget "
     "(€1.58 trillion) or a new €45bn loan for Ukraine. Hungary, Slovakia and "
     "the Czech Republic hold out. Leaders try again on 17–18 December.",
     SANS(21), INK, 740, 28)

# ---------------- row 2: two panels ----------------
y1 = 424
PW = 476
# --- Hormuz ---
x = 24
d.rounded_rectangle([x, y1, x + PW, y1 + 276], radius=10, fill=CARD, outline=LINE, width=2)
d.text((x + 20, y1 + 14), "TANKER BLAST IN HORMUZ", font=SANS_B(24), fill=INK)
# tanker icon: sea + ship + blast (zone y1+52..y1+140)
d.rectangle([x + 20, y1 + 116, x + PW - 20, y1 + 140], fill=(30, 90, 140))
d.polygon([(x + 60, y1 + 116), (x + 120, y1 + 82), (x + 360, y1 + 82),
           (x + 420, y1 + 116)], fill=(60, 60, 66))
d.rectangle([x + 290, y1 + 58, x + 322, y1 + 82], fill=(60, 60, 66))
d.rectangle([x + 150, y1 + 96, x + 250, y1 + 106], fill=(178, 34, 34))
for ang in range(0, 360, 45):
    a = math.radians(ang)
    d.line([(x + 395, y1 + 66), (x + 395 + 22 * math.cos(a), y1 + 66 + 22 * math.sin(a))],
           fill=(232, 140, 30), width=5)
star(d, x + 395, y1 + 66, 14, (255, 200, 60))
tag(d, x + 20, y1 + 152, "MIDDLE EAST  •  IRAN SAYS", RED)
para(d, x + 20, y1 + 190,
     "Iran's Revolutionary Guard says a tanker hit a sea mine and exploded; "
     "a second tanker turned back. Unconfirmed — no vessel named. Oil near "
     "$96.60 a barrel.",
     SANS(17), INK, PW - 40, 21)

# --- US Air Force breach ---
x = 524
d.rounded_rectangle([x, y1, x + PW, y1 + 276], radius=10, fill=CARD, outline=LINE, width=2)
d.text((x + 20, y1 + 14), "US AIR FORCE CLOUD BREACH", font=SANS_B(24), fill=INK)
# shield icon (zone y1+52..y1+140)
sx, sy = x + 238, y1 + 96
d.polygon([(sx - 52, sy - 44), (sx + 52, sy - 44), (sx + 52, sy + 4),
           (sx, sy + 48), (sx - 52, sy + 4)], fill=NAVY2)
d.polygon([(sx - 38, sy - 32), (sx + 38, sy - 32), (sx + 38, sy + 2),
           (sx, sy + 36), (sx - 38, sy + 2)], fill=(255, 255, 255))
d.text((sx - 7, sy - 20), "!", font=SANS_B(36), fill=RED)
tag(d, x + 20, y1 + 152, "NORTH AMERICA  •  REPORTED", TEAL)
para(d, x + 20, y1 + 190,
     "Reports say the US Air Force's Cloud One computing platform is at the "
     "centre of a suspected cybersecurity breach investigation. Details "
     "remain unconfirmed.",
     SANS(17), INK, PW - 40, 21)

# ---------------- row 3: three panels ----------------
y2 = 712
PW3 = 312
panels = [
    ("UNITED NATIONS", TEAL, "UN WARNS OF 16",
     "HUNGER HOTSPOTS",
     "The UN names 16 places where food insecurity is expected to worsen in "
     "the coming months."),
    ("SPAIN  •  ELECTION", RED, "SPAIN VOTES",
     "ON SUNDAY",
     "Snap election on 29 Nov over housing costs and immigration; far-right "
     "Vox eyes power."),
    ("NEW ZEALAND", NAVY2, "NZ COALITION LOSES",
     "ITS MAJORITY",
     "Official results of the 7 Nov election leave the governing coalition "
     "short of a majority."),
]
for i, (tg, tcol, t1, t2, body) in enumerate(panels):
    x = 24 + i * (PW3 + 20)
    d.rounded_rectangle([x, y2, x + PW3, y2 + 220], radius=10, fill=CARD, outline=LINE, width=2)
    # number badge
    d.ellipse([x + 18, y2 + 16, x + 58, y2 + 56], fill=tcol)
    d.text((x + 30, y2 + 24), str(i + 3), font=SANS_B(24), fill=(255, 255, 255))
    d.text((x + 70, y2 + 22), tg, font=SANS_B(16), fill=MUTED)
    d.text((x + 18, y2 + 66), t1, font=SANS_B(23), fill=INK)
    d.text((x + 18, y2 + 94), t2, font=SANS_B(23), fill=INK)
    para(d, x + 18, y2 + 130, body, SANS(17), INK, PW3 - 36, 22)

# ---------------- footer ----------------
d.rectangle([0, 944, W, H], fill=NAVY)
d.text((28, 950), "ALSO:  Thanksgiving storms knock out power across the US  •  Trump urges Putin to end",
       font=SANS(18), fill=(255, 255, 255))
d.text((28, 972), "'military aggression' in Europe  •  Oil prices rise on Middle East supply fears",
       font=SANS(18), fill=(255, 255, 255))
d.text((28, 998), "Sources: Reuters, BBC, France 24, Anadolu Agency, United Nations, AP — summaries paraphrased; unconfirmed claims labelled as reported.",
       font=SANS(13), fill=(170, 182, 205))

img.save("entry.png", format="PNG")
print("saved entry.png", img.size)
