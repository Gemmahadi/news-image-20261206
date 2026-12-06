#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news summary (1024x1024 PNG).

Fresh build for news-image-20261206. Deterministic: fixed palette, fixed
geometry, fixed wording, no timestamps, no randomness, no network.
Run with:  PYTHONHASHSEED=0 python3 render.py  ->  entry.png
"""
import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

# --- palette ---
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
INK = (22, 22, 22)
MUTED = (90, 86, 76)
NAVY = (18, 35, 61)
NAVY2 = (30, 54, 92)
SLATE = (30, 42, 56)
GOLD = (212, 168, 60)
GOLD_SOFT = (240, 214, 140)
RED = (163, 22, 33)
RED_BG = (245, 222, 224)
TEAL = (23, 107, 99)
TEAL_BG = (214, 235, 231)
ORANGE = (196, 88, 24)
ORANGE_BG = (250, 228, 210)
BLUE = (29, 78, 137)
BLUE_BG = (216, 230, 244)
GREEN = (31, 122, 63)
GREEN_BG = (214, 236, 220)
PURPLE = (94, 58, 140)
PURPLE_BG = (231, 220, 245)
RULE = (180, 172, 152)
HAIR = (206, 199, 182)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


def serif_b(s):
    return font("DejaVuSerif-Bold.ttf", s)


def sans(s):
    return font("DejaVuSans.ttf", s)


def sans_b(s):
    return font("DejaVuSans-Bold.ttf", s)


def wrap(d, text, f, max_w, max_lines=3):
    """Greedy word wrap; drops overflow words and ends with an ellipsis."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    if len(lines) == max_lines and (len(lines) < 1 or
                                    " ".join(lines) != text):
        # Only mark truncation when words were actually dropped.
        joined = " ".join(lines)
        if len(joined) < len(text):
            while lines and d.textlength(lines[-1] + " ...", font=f) > max_w:
                lines[-1] = lines[-1].rsplit(" ", 1)[0]
            lines[-1] = lines[-1] + " ..."
    return lines


def draw_lines(d, lines, x, y, f, fill, leading):
    for line in lines:
        d.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


def chip(d, x, y, label, fg, bg):
    """Small rounded tag; returns its width."""
    f = sans_b(13)
    w = int(d.textlength(label, font=f)) + 18
    d.rounded_rectangle([x, y, x + w, y + 24], radius=4, fill=bg)
    d.text((x + 9, y + 4), label, font=f, fill=fg)
    return w


# --- pictograms (flat geometric marks, drawn inside a square) ---

def icon_dawn(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=NAVY2)
    cx, cy, r = x + s // 2, y + s - 14, s // 4
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=GOLD)
    for i in range(5):
        ang = 200 + i * 20
        import math
        x1 = cx + int((r + 4) * math.cos(math.radians(ang)))
        y1 = cy + int((r + 4) * math.sin(math.radians(ang)))
        x2 = cx + int((r + 12) * math.cos(math.radians(ang)))
        y2 = cy + int((r + 12) * math.sin(math.radians(ang)))
        d.line([x1, y1, x2, y2], fill=GOLD_SOFT, width=3)
    d.rectangle([x, y + s - 8, x + s, y + s - 4], fill=GOLD)
    d.rectangle([x, y + s - 3, x + s, y + s], fill=(255, 255, 255))


def icon_mine(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=ORANGE_BG)
    d.polygon([(x + 6, y + s - 8), (x + s // 2 - 4, y + 12),
               (x + s - 14, y + s - 8)], fill=(120, 74, 40))
    d.polygon([(x + s // 2 + 2, y + s - 8), (x + s - 4, y + 22),
               (x + s - 4, y + s - 8)], fill=(90, 54, 30))
    d.line([x + 8, y + 14, x + s - 10, y + s - 16], fill=INK, width=4)
    d.line([x + 8, y + s - 16, x + s - 10, y + 14], fill=INK, width=4)


def icon_fire(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=RED_BG)
    d.arc([x + 8, y + 16, x + s - 8, y + s - 6], 180, 360, fill=INK, width=4)
    d.line([x + 8, y + s - 6, x + s - 8, y + s - 6], fill=INK, width=4)
    d.polygon([(x + s // 2, y + 12), (x + s // 2 + 12, y + s // 2 + 6),
               (x + s // 2 + 4, y + s - 10), (x + s // 2 - 6, y + s - 10),
               (x + s // 2 - 12, y + s // 2 + 2)], fill=RED)
    d.polygon([(x + s // 2, y + 30), (x + s // 2 + 6, y + s - 14),
               (x + s // 2 - 6, y + s - 14)], fill=GOLD)


def icon_storm(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=BLUE_BG)
    d.ellipse([x + 8, y + 10, x + 30, y + 28], fill=SLATE)
    d.ellipse([x + 20, y + 6, x + 44, y + 28], fill=SLATE)
    d.ellipse([x + 34, y + 12, x + s - 8, y + 28], fill=SLATE)
    for i, dx in enumerate((14, 26, 38)):
        d.line([x + dx, y + 34, x + dx - 3, y + 46], fill=BLUE, width=3)
    d.polygon([(x + 10, y + s - 6), (x + 22, y + s - 22),
               (x + 34, y + s - 6)], fill=(250, 250, 250))
    d.polygon([(x + 34, y + s - 6), (x + 46, y + s - 22),
               (x + 58, y + s - 6)], fill=(230, 230, 230))


def icon_dome(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=TEAL_BG)
    d.pieslice([x + 12, y + 8, x + s - 12, y + 34], 180, 360, fill=TEAL)
    d.rectangle([x + 10, y + 30, x + s - 10, y + 34], fill=TEAL)
    for cx in (x + 16, x + s // 2, x + s - 16):
        d.rectangle([cx - 3, y + 34, cx + 3, y + s - 10], fill=TEAL)
    d.rectangle([x + 8, y + s - 10, x + s - 8, y + s - 6], fill=TEAL)


def icon_vote(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=GREEN_BG)
    d.rectangle([x + 10, y + 22, x + s - 10, y + s - 8], fill=(255, 255, 255),
                outline=GREEN, width=3)
    d.rectangle([x + s // 2 - 12, y + 16, x + s // 2 + 12, y + 22], fill=GREEN)
    d.line([x + 18, y + 40, x + 28, y + 50, x + 48, y + 28], fill=GREEN, width=5)


# --- content ---

HERO = {
    "tag": "UNITED STATES",
    "headline": "FORT HOOD EXECUTED",
    "sub": "U.S. Army carries out its first military execution since 1961",
    "body": ("Former Maj. Nidal Hasan, who killed 13 people in the 2009 Fort "
             "Hood shooting, is put to death by firing squad in Texas after "
             "the courts reject his last-minute appeals."),
}

ROW2 = [
    {
        "tag": "PAKISTAN", "fg": ORANGE, "bg": ORANGE_BG,
        "headline": "Mine attack kills 8, hostages taken",
        "body": ("Militants storm the Reko Diq copper-and-gold mine in "
                 "Balochistan. An Australian and two South Africans are "
                 "among the dead; all seven gunmen are killed."),
        "icon": icon_mine,
    },
    {
        "tag": "CHINA", "fg": RED, "bg": RED_BG,
        "headline": "Tunnel fire kills 26 in Fujian",
        "body": ("A truck catches fire inside an expressway tunnel in "
                 "Fuding, trapping vehicles in the blaze. Chinese state "
                 "media confirm 26 dead."),
        "icon": icon_fire,
    },
]

ROW3 = [
    {
        "tag": "GAZA", "fg": BLUE, "bg": BLUE_BG,
        "headline": "Storms flood 22,000 tents",
        "body": ("Storms flood camps for displaced families; aid groups "
                 "warn of cold."),
        "icon": icon_storm,
    },
    {
        "tag": "ISRAEL", "fg": TEAL, "bg": TEAL_BG,
        "headline": "Deadline day for a government",
        "body": ("Eisenkot's deadline to form a government is today; "
                 "fate undecided."),
        "icon": icon_dome,
    },
    {
        "tag": "THE GAMBIA", "fg": GREEN, "bg": GREEN_BG,
        "headline": "Barrow seeks a third term",
        "body": ("Polls close in the presidential vote. Counting begins "
                 "with no result yet."),
        "icon": icon_vote,
    },
]

ALSO = [
    ("MI6 chief: AI weapons pose \u201ccatastrophic risks\u201d; 600,000 Russian troops killed in Ukraine."),
    ("Ex-Trump adviser John Bolton sentenced to six months in prison."),
    ("Trump names UN ambassador Mike Waltz as press secretary."),
    ("Three die in Channel crossings in two days, incl. an 11-year-old girl."),
    ("At least 30 killed in village attacks in central Nigeria."),
    ("Death toll rises to 62 in unrest in Indonesia\u2019s Papua region."),
]


def panel(d, x, y, w, h, item, body_lines=3):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD,
                        outline=HAIR, width=1)
    ix, iy, s = x + 14, y + 14, 52
    item["icon"](d, ix, iy, s)
    tx = ix + s + 12
    chip(d, tx, y + 16, item["tag"], item["fg"], item["bg"])
    hy = y + 52
    d.line([x + 14, hy + 28, x + w - 14, hy + 28], fill=HAIR, width=1)
    hl = wrap(d, item["headline"], serif_b(24), w - 28, 2)
    yy = draw_lines(d, hl, x + 14, hy + 40, serif_b(24), INK, 28)
    body = wrap(d, item["body"], sans(15), w - 28, body_lines)
    draw_lines(d, body, x + 14, yy + 6, sans(15), MUTED, 20)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((28, 14), "THE WORLD", font=serif_b(52), fill=(255, 255, 255))
    date = "SUNDAY, 6 DECEMBER 2026"
    dw = d.textlength(date, font=sans_b(20))
    d.text((W - 28 - dw, 30), date, font=sans_b(20), fill=GOLD_SOFT)
    d.rectangle([0, 96, W, 100], fill=GOLD)
    sub = "One day, in one picture \u2014 the stories that defined Sunday"
    sw = d.textlength(sub, font=sans(17))
    d.text(((W - sw) / 2, 108), sub, font=sans(17), fill=MUTED)

    # --- hero ---
    hx, hy, hw, hh = 28, 136, 968, 248
    d.rounded_rectangle([hx, hy, hx + hw, hy + hh], radius=8, fill=SLATE)
    # dawn motif on the right
    gx, gy, gs = hx + hw - 216, hy + 26, 190
    icon_dawn(d, gx, gy, gs)
    d.rectangle([gx, gy + gs, gx + gs, hy + hh - 26], fill=NAVY2)
    chip(d, hx + 24, hy + 22, HERO["tag"], GOLD, (52, 42, 18))
    d.text((hx + 24, hy + 56), HERO["headline"], font=serif_b(46),
           fill=(255, 255, 255))
    d.text((hx + 24, hy + 112), HERO["sub"], font=sans_b(19), fill=GOLD_SOFT)
    body = wrap(d, HERO["body"], sans(17), hw - 280, 3)
    draw_lines(d, body, hx + 24, hy + 146, sans(17), (214, 220, 228), 23)

    # --- row 2: two panels ---
    y2, h2 = 396, 216
    panel(d, 28, y2, 478, h2, ROW2[0])
    panel(d, 518, y2, 478, h2, ROW2[1])

    # --- row 3: three panels ---
    y3, h3 = 624, 200
    panel(d, 28, y3, 316, h3, ROW3[0], body_lines=2)
    panel(d, 354, y3, 316, h3, ROW3[1], body_lines=2)
    panel(d, 680, y3, 316, h3, ROW3[2], body_lines=2)

    # --- also today ---
    ay, ah = 836, 140
    d.rounded_rectangle([28, ay, 996, ay + ah], radius=6, fill=NAVY,
                        outline=NAVY)
    d.text((44, ay + 10), "ALSO TODAY", font=sans_b(15), fill=GOLD_SOFT)
    col_w = 452
    for i, text in enumerate(ALSO):
        cx = 44 + (i % 2) * 478
        cy = ay + 36 + (i // 2) * 32
        d.text((cx, cy), "\u2022", font=sans_b(14), fill=GOLD_SOFT)
        lines = wrap(d, text, sans(13), col_w - 16, 2)
        draw_lines(d, lines, cx + 14, cy, sans(13), (232, 236, 240), 16)

    # --- footer ---
    foot = "Sources: AP, Xinhua, Al Jazeera, Reuters  \u00b7  Stories first reported 6 December 2026"
    fw = d.textlength(foot, font=sans(12))
    d.text(((W - fw) / 2, 986), foot, font=sans(12), fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    data = open(OUT, "rb").read()
    print(f"wrote {OUT} ({len(data)} bytes, "
          f"sha256 {hashlib.sha256(data).hexdigest()[:16]}...)")


if __name__ == "__main__":
    main()
