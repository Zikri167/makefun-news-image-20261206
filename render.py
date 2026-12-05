#!/usr/bin/env python3
"""Render the Sunday front page (1024x1024) with Pillow.

Draws a broadsheet-style newspaper front page summarising world news
for Sunday 6 December 2026. All artwork is vector shapes drawn in code;
no external assets are used.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 227)
CARD = (255, 253, 246)
INK = (26, 23, 18)
MUTED = (107, 98, 87)
RED = (166, 58, 46)
BLUE = (36, 80, 122)
BORDER = (201, 191, 168)
SKY = (222, 233, 240)
SAND = (238, 220, 180)
SEA = (120, 170, 205)
GREEN = (96, 140, 92)
GOLD = (212, 160, 52)
FLAME = (224, 110, 40)
DARK = (52, 48, 44)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, fill, leading, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- scenes
def tile(w, h, bg):
    img = Image.new("RGB", (w, h), bg)
    return img, ImageDraw.Draw(img)


def scene_mine(w, h):
    img, d = tile(w, h, SKY)
    # rising sun, sized to the band height
    sr = max(14, h // 3)
    d.ellipse([w - 120 - sr, 4, w - 120 + sr, 4 + 2 * sr], fill=(246, 196, 90))
    # mountain ranges, peaks as fractions of the band height
    d.polygon([(0, h), (90, int(h * 0.30)), (190, h)], fill=(150, 128, 105))
    d.polygon([(110, h), (250, int(h * 0.10)), (400, h)], fill=(122, 102, 82))
    d.polygon([(320, h), (470, int(h * 0.36)), (w, h)], fill=(165, 142, 112))
    # snow caps
    py = int(h * 0.10)
    d.polygon([(250, py), (232, py + 16), (250, py + 11), (268, py + 17)], fill=(250, 250, 248))
    # ground + camp
    d.rectangle([0, h - 34, w, h], fill=SAND)
    for cx in (60, 120, 180):
        d.polygon([(cx, h - 34), (cx + 22, h - 62), (cx + 44, h - 34)], fill=(240, 236, 224))
        d.polygon([(cx + 22, h - 62), (cx + 44, h - 34), (cx + 30, h - 34)], fill=(205, 196, 175))
    # haul trucks
    for tx in (300, 390):
        d.rectangle([tx, h - 52, tx + 52, h - 34], fill=(196, 96, 44))
        d.rectangle([tx + 40, h - 62, tx + 52, h - 52], fill=(160, 74, 34))
        d.ellipse([tx + 6, h - 38, tx + 20, h - 26], fill=DARK)
        d.ellipse([tx + 32, h - 38, tx + 46, h - 26], fill=DARK)
    # flag pole on the camp ground line
    pole_top = max(6, h - 62)
    d.line([(500, h - 34), (500, pole_top)], fill=DARK, width=3)
    d.polygon([(500, pole_top), (526, pole_top + 7), (500, pole_top + 14)], fill=GREEN)
    return img


def scene_jet_boat(w, h):
    img, d = tile(w, h, SKY)
    d.rectangle([0, h - 26, w, h], fill=SEA)
    for wx in range(6, w, 34):
        d.arc([wx, h - 22, wx + 22, h - 8], 0, 180, fill=(210, 232, 245), width=2)
    # jet
    jx, jy = 46, 14
    d.polygon([(jx, jy + 10), (jx + 58, jy), (jx + 70, jy + 8), (jx + 58, jy + 16), (jx + 8, jy + 16)], fill=(90, 100, 112))
    d.polygon([(jx + 26, jy + 8), (jx + 14, jy + 26), (jx + 34, jy + 14)], fill=(70, 80, 94))
    d.polygon([(jx + 4, jy + 10), (jx - 6, jy - 2), (jx + 12, jy + 4)], fill=(70, 80, 94))
    d.ellipse([jx + 46, jy + 3, jx + 60, jy + 10], fill=(170, 205, 230))
    # parachute
    px = w - 96
    d.arc([px, 6, px + 44, 34], 180, 360, fill=RED, width=3)
    d.line([(px + 4, 20), (px + 22, 34)], fill=DARK, width=2)
    d.line([(px + 40, 20), (px + 22, 34)], fill=DARK, width=2)
    d.ellipse([px + 18, 34, px + 27, 43], fill=DARK)
    # drone boat
    bx = w - 140
    d.polygon([(bx, h - 30), (bx + 84, h - 30), (bx + 70, h - 16), (bx + 10, h - 16)], fill=(240, 240, 238))
    d.rectangle([bx + 28, h - 42, bx + 56, h - 30], fill=(90, 100, 112))
    d.line([(bx + 42, h - 42), (bx + 42, h - 54)], fill=DARK, width=2)
    d.ellipse([bx + 39, h - 58, bx + 45, h - 52], fill=RED)
    return img


def scene_water_cannon(w, h):
    img, d = tile(w, h, SKY)
    d.rectangle([0, h - 24, w, h], fill=SEA)
    # ship left (firing)
    sx = 18
    d.polygon([(sx, h - 28), (sx + 96, h - 28), (sx + 82, h - 14), (sx + 8, h - 14)], fill=(240, 240, 238))
    d.rectangle([sx + 30, h - 44, sx + 62, h - 28], fill=(120, 130, 142))
    d.rectangle([sx + 58, h - 50, sx + 72, h - 44], fill=RED)
    # water arc
    for i in range(9):
        t = i / 8
        ax = sx + 72 + t * (w - sx - 150)
        ay = (h - 48) - 34 * (1 - (2 * t - 1) ** 2)
        d.ellipse([ax - 3, ay - 3, ax + 3, ay + 3], fill=(200, 230, 250))
    # ship right (target)
    tx = w - 110
    d.polygon([(tx, h - 28), (tx + 96, h - 28), (tx + 84, h - 14), (tx + 10, h - 14)], fill=(235, 230, 220))
    d.rectangle([tx + 32, h - 42, tx + 60, h - 28], fill=(70, 110, 160))
    d.polygon([(tx + 20, h - 28), (tx + 46, h - 56), (tx + 72, h - 28)], fill=None)
    d.line([(tx + 46, h - 42), (tx + 46, h - 56)], fill=DARK, width=2)
    return img


def scene_marble_drum(w, h):
    img, d = tile(w, h, (246, 238, 220))
    # drum
    dx = w // 2 - 34
    d.rectangle([dx, 22, dx + 68, h - 12], fill=(150, 158, 168))
    d.ellipse([dx, 14, dx + 68, 30], fill=(180, 188, 198))
    d.rectangle([dx + 8, 34, dx + 60, 66], fill=(250, 250, 248))
    d.ellipse([dx + 26, 40, dx + 42, 56], fill=(120, 90, 60))
    d.rectangle([dx + 22, 56, dx + 46, 64], fill=BLUE)
    # marbles dropping in
    for mx, my, col in [(dx + 30, 2, RED), (dx + 44, 8, GOLD)]:
        d.ellipse([mx, my, mx + 11, my + 11], fill=col)
    # queue of voters (simple figures)
    for fx in (18, 48, w - 60, w - 30):
        d.ellipse([fx, h - 40, fx + 12, h - 28], fill=(120, 90, 60))
        d.line([(fx + 6, h - 28), (fx + 6, h - 10)], fill=DARK, width=3)
    return img


def scene_tents(w, h):
    img, d = tile(w, h, (240, 228, 200))
    d.rectangle([0, h - 18, w, h], fill=SAND)
    for cx, s in [(26, 1.0), (110, 0.8), (w - 120, 0.9)]:
        tw, th = int(72 * s), int(40 * s)
        d.polygon([(cx, h - 18), (cx + tw // 2, h - 18 - th), (cx + tw, h - 18)], fill=(238, 234, 222))
        d.polygon([(cx + tw // 2, h - 18 - th), (cx + tw, h - 18), (cx + tw // 2 + 8, h - 18)], fill=(205, 196, 175))
        d.polygon([(cx + tw // 2 - 8, h - 18), (cx + tw // 2, h - 30), (cx + tw // 2 + 8, h - 18)], fill=DARK)
    # peace flag
    fx = w // 2
    d.line([(fx, h - 18), (fx, 8)], fill=DARK, width=3)
    d.rectangle([fx, 8, fx + 34, 24], fill=(90, 150, 200))
    d.ellipse([fx + 12, 11, fx + 22, 21], fill=(250, 250, 248))
    return img


def scene_tunnel(w, h):
    img, d = tile(w, h, (200, 200, 205))
    # hill
    d.polygon([(0, h), (0, 26), (60, 8), (w - 60, 8), (w, 26), (w, h)], fill=(140, 140, 148))
    # tunnel mouth
    tx0, tx1 = w // 2 - 58, w // 2 + 58
    d.pieslice([tx0, 14, tx1, 14 + 2 * (h - 20)], 180, 360, fill=DARK)
    d.rectangle([tx0, h - 24, tx1, h - 4], fill=DARK)
    # flames
    for fx, fs in [(tx0 + 26, 16), (w // 2 - 6, 22), (tx1 - 38, 14)]:
        d.polygon([(fx, h - 6), (fx + fs // 2, h - 6 - fs), (fx + fs, h - 6)], fill=FLAME)
        d.polygon([(fx + 3, h - 6), (fx + fs // 2, h - 12 - fs // 2), (fx + fs - 3, h - 6)], fill=(250, 200, 80))
    # smoke
    for sx, sy, sr in [(tx0 + 18, 10, 8), (w // 2, 4, 10), (tx1 - 24, 10, 7)]:
        d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2], fill=(110, 110, 115))
    return img


def scene_chip(w, h):
    img, d = tile(w, h, (232, 238, 244))
    cx, cy = w // 2, h // 2
    s = max(14, min(26, h // 2 - 8))
    d.rectangle([cx - s, cy - s, cx + s, cy + s], fill=(40, 70, 110))
    d.rectangle([cx - s + 8, cy - s + 8, cx + s - 8, cy + s - 8], fill=(70, 120, 170))
    d.rectangle([cx - 10, cy - 10, cx + 10, cy + 10], fill=(150, 200, 235))
    for i in range(-2, 3):
        off = i * 11
        d.line([(cx + off, cy - s), (cx + off, cy - s - 10)], fill=GOLD, width=3)
        d.line([(cx + off, cy + s), (cx + off, cy + s + 10)], fill=GOLD, width=3)
        d.line([(cx - s, cy + off), (cx - s - 10, cy + off)], fill=GOLD, width=3)
        d.line([(cx + s, cy + off), (cx + s + 10, cy + off)], fill=GOLD, width=3)
    # warning triangle
    tx = w - 52
    d.polygon([(tx, h - 12), (tx + 18, h - 40), (tx + 36, h - 12)], fill=(250, 200, 60))
    d.text((tx + 14, h - 32), "!", font=font(SANS_B, 18), fill=DARK)
    return img


def scene_africa(w, h):
    img, d = tile(w, h, (240, 232, 210))
    # stylised continent blob, scaled to the band height
    cx, cy = w // 2 - 14, h // 2
    ry = max(12, h // 2 - 4)
    pts = [(cx - 34, cy - int(ry * 0.68)), (cx - 6, cy - ry), (cx + 26, cy - int(ry * 0.74)),
           (cx + 38, cy - int(ry * 0.16)), (cx + 26, cy + int(ry * 0.32)),
           (cx + 14, cy + int(ry * 0.89)), (cx - 2, cy + ry), (cx - 14, cy + int(ry * 0.47)),
           (cx - 32, cy + int(ry * 0.21)), (cx - 40, cy - int(ry * 0.26))]
    d.polygon(pts, fill=(170, 190, 140))
    d.polygon([(cx + 40, cy + 18), (cx + 50, cy + 22), (cx + 46, cy + 36), (cx + 38, cy + 30)], fill=(170, 190, 140))
    # conflict marker in the east
    mx, my = cx + 18, cy - 2
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], outline=RED, width=3)
    d.ellipse([mx - 2, my - 2, mx + 2, my + 2], fill=RED)
    # refugee arrow south-east
    d.line([(mx + 8, my + 6), (mx + 34, my + 22)], fill=RED, width=3)
    d.polygon([(mx + 34, my + 22), (mx + 24, my + 22), (mx + 30, my + 13)], fill=RED)
    return img


def scene_heat(w, h):
    img, d = tile(w, h, (250, 226, 190))
    sr = max(10, h // 3)
    scy = 3 + sr
    d.ellipse([w // 2 - sr, scy - sr, w // 2 + sr, scy + sr], fill=(246, 160, 60))
    ir = int(sr * 0.65)
    d.ellipse([w // 2 - ir, scy - ir, w // 2 + ir, scy + ir], fill=(250, 196, 90))
    # sea waves
    d.rectangle([0, h - 26, w, h], fill=SEA)
    for wx in range(4, w, 30):
        d.arc([wx, h - 24, wx + 24, h - 10], 0, 180, fill=(220, 240, 252), width=2)
    # heat shimmer lines
    for sx in (w // 2 - 44, w // 2 - 14, w // 2 + 16, w // 2 + 44):
        d.arc([sx - 8, h - 48, sx + 8, h - 28], 90, 270, fill=FLAME, width=2)
        d.arc([sx - 8, h - 62, sx + 8, h - 42], 270, 90, fill=FLAME, width=2)
    return img


def scene_coin(w, h):
    img, d = tile(w, h, (238, 240, 226))
    cx, cy = w // 2, h // 2
    big = max(12, min(24, h // 2 - 4))
    small = int(big * 0.78)
    for ox, oy, r in [(-38, 4, small), (0, -4, big), (38, 4, small)]:
        d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r], fill=GOLD, outline=(170, 125, 35), width=3)
        d.text((cx + ox - 7, cy + oy - 13), "$", font=font(SERIF_B, 24), fill=(120, 85, 20))
    # upward steps
    for i, sx in enumerate((cx - 70, cx - 30, cx + 10)):
        d.rectangle([sx, h - 14 - i * 8, sx + 34, h - 10 - i * 8], fill=GREEN)
    return img


SCENES = {
    "mine": scene_mine,
    "jet": scene_jet_boat,
    "cannon": scene_water_cannon,
    "drum": scene_marble_drum,
    "tents": scene_tents,
    "tunnel": scene_tunnel,
    "chip": scene_chip,
    "africa": scene_africa,
    "heat": scene_heat,
    "coin": scene_coin,
}


# ---------------------------------------------------------------- cards
def card(draw, img, x, y, w, h, kicker, kicker_col, headline, body, source,
         scene_key, scene_h, head_size, body_size=14, body_lines=7):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER, width=1)
    pad = 11
    inner_w = w - 2 * pad
    cy = y + 7
    if scene_key:
        sw, sh = inner_w, scene_h
        art = SCENES[scene_key](sw, sh)
        img.paste(art, (x + pad, cy))
        draw.rectangle([x + pad, cy, x + pad + sw, cy + sh], outline=BORDER, width=1)
        cy += sh + 5
    kf = font(SANS_B, 11)
    draw.text((x + pad, cy), kicker, font=kf, fill=kicker_col)
    cy += 15
    hf = font(SERIF_B, head_size)
    cy = draw_wrapped(draw, headline, hf, x + pad, cy, inner_w, INK, head_size + 2)
    cy += 2
    bf = font(SANS, body_size)
    cy = draw_wrapped(draw, body, bf, x + pad, cy, inner_w, INK, body_size + 2,
                      max_lines=body_lines)
    sf = font(SANS_B, 12)
    if draw.textlength(source, font=sf) <= inner_w:
        draw.text((x + pad, y + h - 19), source, font=sf, fill=MUTED)
    else:
        # long source names stack on two lines so nothing runs off the card
        name_part, _, date_part = source.partition(" — ")
        draw.text((x + pad, y + h - 33), name_part, font=sf, fill=MUTED)
        draw.text((x + pad, y + h - 19), date_part, font=sf, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead, kept compact so the story grid gets the vertical room
    name = "THE SUNDAY WORLD"
    nf = font(SERIF_B, 42)
    nw = d.textlength(name, font=nf)
    d.text(((W - nw) / 2, 8), name, font=nf, fill=INK)
    dateline = "Sunday, 6 December 2026  ·  World news front page  ·  All times UTC"
    df = font(SERIF_I, 15)
    dw = d.textlength(dateline, font=df)
    d.text(((W - dw) / 2, 56), dateline, font=df, fill=MUTED)
    d.line([(24, 80), (W - 24, 80)], fill=INK, width=3)
    d.line([(24, 87), (W - 24, 87)], fill=INK, width=1)

    # ---- row A: the lead beside one tall Hormuz card, both fully illustrated
    card(d, img, 24, 96, 596, 292,
         "PAKISTAN · BALOCHISTAN", RED,
         "Mine siege ends: 1,000 freed, eight dead",
         "Pakistan's SSG special forces have ended the hostage siege at Barrick's "
         "Reko Diq copper-gold mine in Chagai, evacuating more than 1,000 staff "
         "safely. Seven attackers were killed; three foreign workers and five "
         "Pakistani workers were murdered, and one soldier died in the first "
         "exchange of fire. The attack began on the night of 4-5 December; the "
         "final toll was confirmed this weekend.",
         "ISPR via The News / Reuters — 6 December 2026",
         "mine", 92, 30, body_lines=6)

    card(d, img, 632, 96, 368, 292,
         "STRAIT OF HORMUZ", BLUE,
         "F-16 down near Hormuz; pilot saved by drone boat",
         "A US F-16 crashed near the Strait of Hormuz on Friday 4 December. The "
         "pilot ejected off Oman and was rescued by a Saronic Corsair drone boat, "
         "in good condition (CENTCOM). The cause is still under investigation this "
         "Sunday: US officials suspect an Iranian surface-to-air missile; Iran "
         "claims friendly fire from another US F-16.",
         "CNN / Reuters — 6 December 2026",
         "jet", 66, 21, body_lines=7)

    # ---- row B: four cards across, copy kept tight enough to sit clear of
    # the source line at the foot of each card
    bw = 237
    card(d, img, 24, 394, bw, 248,
         "SOUTH CHINA SEA", BLUE,
         "Water cannon fired at Philippine vessel",
         "China's Coast Guard says it used water cannon and route control "
         "against a Philippine vessel near the ship Tan Suo Er Hao. Manila "
         "says it worked nine days without permission in its zone.",
         "Reuters — 6 December 2026",
         "cannon", 60, 19, body_lines=6)

    card(d, img, 271, 394, bw, 248,
         "GAMBIA · ELECTION", RED,
         "Barrow seeks third term as Gambia waits",
         "Voting is complete; the result is expected Sunday night. Barrow "
         "faces six challengers, including ex-Vice-President Darboe. "
         "1.14 million voters cast marbles into drums at 1,773 stations.",
         "Reuters / AP — 6 December 2026",
         "drum", 60, 19, body_lines=6)

    card(d, img, 518, 394, bw, 248,
         "GAZA", RED,
         "Gaza force could enter in 30-60 days",
         "Board of Peace head Nickolay Mladenov says a stabilization force "
         "must enter Gaza within 30-60 days. About 500 personnel would go "
         "first to Rafah; Palestinian police training begins in Egypt.",
         "AP — 6 December 2026",
         "tents", 60, 19, body_lines=6)

    card(d, img, 765, 394, 235, 248,
         "CHINA · FUJIAN", RED,
         "Tunnel fire kills 26 in Fujian",
         "A semi-trailer caught fire at 23:50 Friday in Fujian's Jikeng "
         "Tunnel. Twenty-six died (22 at the scene, 4 in hospital); 10 "
         "were hurt. Both drivers are among five detained.",
         "CCTV/Xinhua via Reuters — 6 December 2026",
         "tunnel", 60, 19, body_lines=6)

    # ---- row C: four cards across, same tight measure as row B
    cw = 237
    card(d, img, 24, 648, cw, 248,
         "UNITED STATES · TECH", BLUE,
         "Nvidia chief admits chips reached China",
         "Jensen Huang told a Senate panel on 3 December that Nvidia-chip "
         "computers were smuggled to China. Nvidia delayed its 10-Q over "
         "weak controls; a House panel follows on 10 December.",
         "AP — 6 December 2026",
         "chip", 60, 19, body_lines=6)

    card(d, img, 271, 648, cw, 248,
         "DR CONGO", RED,
         "Congo fighting rages after peace deal",
         "Fighting in eastern Congo continues a year after the peace deal. "
         "Rwanda-backed rebels seized Luvungi in South Kivu and move toward "
         "Uvira; at least 6,000 refugees crossed into Burundi.",
         "AP — 6 December 2026",
         "africa", 60, 19, body_lines=6)

    card(d, img, 518, 648, cw, 248,
         "CLIMATE · PACIFIC", BLUE,
         "Strongest El Niño on record peaks now",
         "The WMO says the 2026-27 El Niño is the strongest since 1950, "
         "peaking in December-January. Pacific temperatures may average "
         "3.7°C above normal, with near-100% odds of lasting until March 2027.",
         "WMO / UN News — 6 December 2026",
         "heat", 60, 19, body_lines=6)

    card(d, img, 765, 648, 235, 248,
         "WORLD BANK", BLUE,
         "World Bank targets $100bn for poorest",
         "The World Bank targets a $100 billion package for the next "
         "three-year funding round for the poorest nations, matching the "
         "previous record despite pressure on donor budgets.",
         "Reuters — 6 December 2026",
         "coin", 60, 19, body_lines=6)

    # ---- background strip, below the taller story rows
    by = 902
    d.rectangle([24, by, W - 24, by + 54], fill=(240, 233, 216), outline=BORDER, width=1)
    d.rectangle([24, by, 30, by + 54], fill=RED)
    d.text((44, by + 8), "BACKGROUND — THIS WEEK", font=font(SANS_B, 13), fill=RED)
    d.text((44, by + 29),
           "Warren Buffett, the legendary Berkshire Hathaway investor, died on 1 December aged 96.",
           font=font(SANS, 15), fill=INK)
    src = "Berkshire Hathaway / Reuters"
    sw = d.textlength(src, font=font(SANS_B, 12))
    d.text((W - 24 - 14 - sw, by + 31), src, font=font(SANS_B, 12), fill=MUTED)

    # footer
    foot = "All stories reported for Sunday 6 December 2026 (UTC). Sources named on each card."
    ff = font(SANS, 12)
    fw = d.textlength(foot, font=ff)
    d.line([(24, 966), (W - 24, 966)], fill=BORDER, width=1)
    d.text(((W - fw) / 2, 974), foot, font=ff, fill=MUTED)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
