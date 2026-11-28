#!/usr/bin/env python3
"""news-image-20261127: broadsheet front page of Friday 27 November 2026.

v2 full-day refresh: same 36-story v5 formula; mid 14 and ALSO 33-36
swapped for verified daytime headlines (Iraq, Canary Islands, Russian
flotilla, OpenAI v Apple, Puig/Artessence). Draws 36 verified stories
(4 numeral-led leads, 12 mid stories, 20 ALSO items), a numbers strip,
a UTC timeline, a world map with numbered pins and a DATE CHECK footer.
Deterministic: no randomness, no timestamps, no network.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 242, 231)
INK = (20, 20, 20)
GREY = (90, 86, 76)
RED = (179, 32, 44)
GOLD = (166, 124, 0)
NAVY = (28, 47, 87)
PANEL = (255, 253, 246)
SEA = (223, 232, 238)
LAND = (221, 213, 189)
LAND_EDGE = (140, 134, 118)

FD = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

F_MAST = font("DejaVuSerif-Bold.ttf", 30)
F_DATE = font("DejaVuSans-Bold.ttf", 40)
F_SUB = font("DejaVuSans-Bold.ttf", 13)
F_NUM_BIG = font("DejaVuSerif-Bold.ttf", 54)
F_NUM_MED = font("DejaVuSans-Bold.ttf", 21)
F_NUM_LBL = font("DejaVuSans.ttf", 9)
F_TL_T = font("DejaVuSans-Bold.ttf", 11)
F_TL_X = font("DejaVuSans.ttf", 10)
F_LEAD_H = font("DejaVuSans-Bold.ttf", 14)
F_LEAD_D = font("DejaVuSans.ttf", 11)
F_TAG = font("DejaVuSans-Bold.ttf", 8)
F_SRC = font("DejaVuSans.ttf", 8)
F_SEC = font("DejaVuSans-Bold.ttf", 12)
F_MID_H = font("DejaVuSans-Bold.ttf", 11)
F_MID_N = font("DejaVuSans-Bold.ttf", 13)
F_ALSO = font("DejaVuSans.ttf", 10)
F_ALSO_N = font("DejaVuSans-Bold.ttf", 10)
F_MAP_LBL = font("DejaVuSans-Bold.ttf", 10)
F_PIN = font("DejaVuSans-Bold.ttf", 8)
F_FOOT_H = font("DejaVuSans-Bold.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 9)

MX = 28  # side margin
CW = W - 2 * MX  # 968 content width


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, fnt, x, y, lh, fill=INK):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


# ---------------------------------------------------------------- data
LEADS = [
    # (numeral, headline, deck, tag, source, illustration kind)
    ("65", "NEW ZEALAND COALITION FALLS ONE SEAT SHORT",
     "Final count gives Luxon's centre-right bloc 65 of 130 seats — one short of a majority. He now needs the centrist Opportunity Party to stay in power.",
     "CONFIRMED", "Reuters · BBC", "ballot"),
    ("96.8%", "KOREA EXPORTS SET FOR FASTEST GROWTH IN 50 YEARS",
     "November exports seen up 96.8% on the year in a Reuters poll, as AI demand sends memory-chip sales soaring. First 20 days: chips up 294.4%.",
     "REPORTED", "Reuters", "bars"),
    ("$353bn", "JAPAN EYES A $353 BILLION DEFENCE BUILD-UP",
     "Tokyo weighs ¥56.3 trillion of defence spending over five years from fiscal 2027 — below what its own defence officials sought, Asahi reports.",
     "REPORTED", "Asahi · Reuters", "shield"),
    ("6", "SEOUL SENDS SIX NORTH KOREANS HOME",
     "Six fishermen are repatriated by sea after their boat drifted off the east coast earlier this month. A seventh crew member chose to stay in the South.",
     "CONFIRMED", "Reuters", "boat"),
]

MIDS = [
    # (num, headline, tag, source)
    (5, "Iran warns on Gulf presence as Seoul expands naval role", "REPORTED", "Reuters"),
    (6, "China tests new Taiwan landing tactics in coastal drills", "REPORTED", "Reuters"),
    (7, "Australia sanctions two over antisemitic attacks blamed on Iran", "OFFICIAL", "Reuters"),
    (8, "Huntingdon train attacker guilty of 14 attempted murders", "CONFIRMED", "BBC"),
    (9, "Black Friday: necessities join gifts as AI and costs steer spending", "ONGOING", "AP"),
    (10, "Markets steady after bruising month; dollar set for 3rd monthly gain", "CONFIRMED", "Reuters"),
    (11, "Tokyo core inflation hits 16-month high; BOJ hike eyed", "OFFICIAL", "Reuters"),
    (12, "Hasina's planned return puts Bangladesh on edge", "REPORTED", "BBC"),
    (13, "Ukraine minister: 'no intention' of spreading war to Libya", "OFFICIAL", "Arab News"),
    (14, "Trump backs Iraq PM's crackdown on $100bn oil smuggling", "CONFIRMED", "Reuters"),
    (15, "JERA in talks with Anthropic, Meta on data centres", "REPORTED", "Nikkei"),
    (16, "NHS warns of 'horrible spike' in flu admissions", "OFFICIAL", "BBC"),
]

ALSO = [
    (17, "Met Police 'ruined my life', says man wrongly convicted over Lamu attack"),
    (18, "German boat dealer suspected of supplying Channel smuggling gangs"),
    (19, "Sandpapergate probe widened to include the 2017-18 Ashes"),
    (20, "Duterte impeachment trial, day 46, resumes in Manila"),
    (21, "Duterte ICC trial opens Monday; families await justice"),
    (22, "Iowa blast: EPA test results due today"),
    (23, "Macron hits back at Le Pen 'arrogance'"),
    (24, "Scores of Labour MPs oppose Rosebank oilfield"),
    (25, "Rogue trader networks scam customers at scale, BBC finds"),
    (26, "Huw Edwards gives first interviews since conviction"),
    (27, "Gary Speed remembered, 15 years on"),
    (28, "Pant plays NZ club match under false name"),
    (29, "Pro-monarchist Iran activists disrupt Paris event"),
    (30, "Asia's big AI bet on Nvidia — what happens now?"),
    (31, "Iran calls Kuwait drone attack 'suspicious'"),
    (32, "Inside Ukraine's power crisis"),
    (33, "8 migrants dead as boat rescued off Canary Islands"),
    (34, "Russian flotilla bound for Libya turns back after warship sunk"),
    (35, "OpenAI countersues Apple over trade secrets"),
    (36, "Puig buys 75% of perfume group Artessence in $1.9bn deal"),
]

NUMBERS = [
    ("65", "SEATS SHORT IN NZ"),
    ("96.8%", "KOREA EXPORTS"),
    ("$353BN", "JAPAN DEFENCE"),
    ("6", "SENT HOME"),
    ("14", "GUILTY COUNTS"),
    ("$100BN", "IRAQ OIL SMUGGLED"),
]

TIMELINE = [
    ("00:20", "NHS warns of flu spike"),
    ("00:43", "Ashes probe widens"),
    ("04:44", "Six North Koreans sent home"),
    ("05:12", "Iran warns on Gulf presence"),
    ("19:22", "Puig's $1.9bn perfume deal"),
]

# (label, lon, lat, dx, dy) — dx/dy offset the number label from the pin dot
PINS = [
    ("1", 174.8, -41.2, -20, -4),    # Wellington (label nudged left: dot sits near the map's right edge)
    ("2·4", 127.0, 37.5, -30, -16),  # Seoul (stories 2 and 4)
    ("3", 139.7, 35.7, 12, -16),    # Tokyo
    ("5", 57.0, 24.0, 10, -4),      # Gulf of Oman
    ("6", 119.5, 26.0, -30, 14),    # Fujian
    ("7", 149.0, -35.3, 10, -4),    # Canberra
    ("8", 0.0, 51.5, 10, -4),       # London
    ("9", -74.0, 40.7, 10, -4),     # New York
    ("12", 90.4, 23.8, -28, -12),   # Dhaka
    ("20", 121.0, 14.6, 12, 14),    # Manila
    ("14", 44.4, 33.3, 10, -14),    # Baghdad
    ("33", -15.6, 28.3, -34, -4),   # Canary Islands
]

FOOTER_EXCL = (
    "NOT TODAY: COP31 collapse Sun 22 Nov · Nvidia +31% Mon 23 Nov · "
    "NATO AWACS Mon 23 Nov · Iran shadow-bank sanctions Tue 24 Nov · "
    "Cairo fire Wed 25 Nov · Shenzhou-24 Wed 25 Nov · Thanksgiving storm "
    "Thu 26 Nov · AFP cyberattack Thu 26 Nov · Myanmar rejects ICJ Thu 26 Nov · "
    "ECB picks Hernández de Cos Thu 26 Nov · EU loan talks fail Thu 26 Nov · "
    "Kuwait attack Thu 26 Nov · Musk SpaceX gift Wed 25 Nov · "
    "S&P: Nvidia on watch Wed 25 Nov · SpaceX 1m satellites Wed 25 Nov · "
    "Trump–Putin 'pull back' Thu 26 Nov"
)

# Simplified continent outlines (lon, lat)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 62),
     (-55, 47), (-70, 42), (-80, 32), (-90, 21), (-97, 16), (-105, 20),
     (-115, 30), (-125, 40), (-125, 49), (-145, 60), (-168, 66)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -38), (-65, -45), (-70, -52), (-73, -40), (-72, -20), (-80, -5),
     (-80, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (32, 70), (40, 68),
     (44, 66), (40, 60), (35, 55), (30, 50), (28, 45), (23, 40), (19, 42),
     (12, 44), (8, 44), (3, 42), (0, 39), (-2, 37), (-9, 37), (-10, 36)],
    [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (51, 11),
     (48, 0), (40, -10), (36, -18), (32, -26), (26, -34), (19, -35),
     (15, -27), (12, -18), (9, -1), (9, 4), (-8, 5), (-16, 12), (-17, 15),
     (-16, 20), (-10, 30), (-6, 35)],
    [(32, 70), (40, 68), (50, 69), (60, 70), (70, 72), (80, 73), (90, 75),
     (100, 77), (110, 76), (120, 73), (130, 72), (140, 72), (150, 70),
     (158, 66), (162, 60), (158, 52), (142, 50), (140, 45), (135, 43),
     (130, 38), (127, 35), (122, 32), (120, 28), (115, 23), (108, 20),
     (105, 10), (100, 8), (97, 10), (94, 16), (92, 21), (88, 22), (86, 20),
     (80, 15), (77, 8), (74, 20), (70, 24), (66, 25), (61, 25), (57, 26),
     (52, 27), (48, 29), (44, 29), (40, 31), (36, 36), (33, 36), (30, 36),
     (28, 38), (27, 40), (30, 45), (28, 50), (30, 55), (32, 60), (32, 70)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (136, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (136, -12), (132, -12),
     (126, -14), (122, -17), (118, -20), (113, -22)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (1, 51), (-5, 50)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (140, 39),
     (141, 41), (142, 44), (144, 44), (141, 40), (139, 37), (136, 35),
     (133, 34), (130, 31)],
    [(167, -45), (170, -42), (173, -40), (176, -38), (178, -38), (175, -40),
     (172, -43), (168, -46), (167, -45)],
]


def draw_illustration(draw, kind, x, y, w, h):
    """Small flat illustration inside a lead panel."""
    draw.rectangle([x, y, x + w, y + h], outline=GOLD, width=1)
    cx, cy = x + w // 2, y + h // 2
    if kind == "ballot":
        # ballot box with a tick
        draw.rectangle([x + 18, y + 16, x + w - 18, y + h - 10], fill=NAVY)
        draw.rectangle([x + 30, y + 8, x + w - 30, y + 16], fill=NAVY)
        draw.line([x + 34, y + 32, x + 44, y + 42, x + 64, y + 20],
                  fill=(255, 255, 255), width=4)
    elif kind == "bars":
        vals = [14, 24, 18, 34, 46]
        bw = (w - 24) // 5
        for i, v in enumerate(vals):
            bx = x + 12 + i * bw
            draw.rectangle([bx, y + h - 8 - v, bx + bw - 4, y + h - 8],
                           fill=RED if i == 4 else NAVY)
        draw.line([x + 10, y + 8, x + w - 10, y + h - 12], fill=GOLD, width=2)
    elif kind == "shield":
        pts = [(cx, y + 6), (x + w - 12, y + 14), (x + w - 12, y + 26),
               (cx, y + h - 8), (x + 12, y + 26), (x + 12, y + 14)]
        draw.polygon(pts, outline=NAVY, width=3)
        draw.text((cx - 8, cy - 8), "¥", font=font("DejaVuSans-Bold.ttf", 16),
                  fill=NAVY)
    elif kind == "boat":
        # hull + waves + six dots for six people
        draw.polygon([(x + 14, y + 22), (x + w - 14, y + 22),
                      (x + w - 24, y + 34), (x + 24, y + 34)], fill=NAVY)
        draw.line([x + w // 2, y + 6, x + w // 2, y + 22], fill=INK, width=2)
        draw.polygon([(x + w // 2, y + 6), (x + w // 2 + 16, y + 16),
                      (x + w // 2, y + 16)], fill=RED)
        for i in range(6):
            px = x + 22 + i * 11
            draw.ellipse([px, y + 26, px + 5, y + 31], fill=(255, 255, 255))
        for wy in (y + h - 10, y + h - 5):
            draw.arc([x + 8, wy - 3, x + w - 8, wy + 3], 0, 180, fill=GOLD, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.rectangle([MX, 10, W - MX, 12], fill=GOLD)
    mast = "THE WORLD IN ONE PAGE"
    d.text(((W - d.textlength(mast, font=F_MAST)) / 2, 16), mast,
           font=F_MAST, fill=INK)
    date = "FRIDAY 27 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=F_DATE)) / 2, 50), date,
           font=F_DATE, fill=INK)
    sub = "36 STORIES  ·  6 REGIONS  ·  15 FIELDS  —  ALL FIRST REPORTED TODAY"
    d.text(((W - d.textlength(sub, font=F_SUB)) / 2, 98), sub,
           font=F_SUB, fill=RED)
    d.rectangle([MX, 122, W - MX, 125], fill=GOLD)

    # ---- numbers strip ----
    y0 = 130
    cell_w = CW / 6
    for i, (num, lbl) in enumerate(NUMBERS):
        cx = MX + i * cell_w
        d.text((cx + (cell_w - d.textlength(num, font=F_NUM_MED)) / 2, y0 + 2),
               num, font=F_NUM_MED, fill=NAVY)
        d.text((cx + (cell_w - d.textlength(lbl, font=F_NUM_LBL)) / 2, y0 + 27),
               lbl, font=F_NUM_LBL, fill=GREY)
        if i:
            d.line([cx, y0 + 4, cx, y0 + 36], fill=(200, 192, 172), width=1)
    d.rectangle([MX, 170, W - MX, 171], fill=INK)

    # ---- timeline ----
    y0 = 176
    d.text((MX, y0), "THE DAY IN UTC", font=F_SEC, fill=RED)
    tx = MX + 130
    slot_w = (W - MX - tx) / 5
    for i, (tm, txt) in enumerate(TIMELINE):
        sx = tx + i * slot_w
        d.text((sx, y0), tm, font=F_TL_T, fill=RED)
        lines = wrap(d, txt, F_TL_X, slot_w - 8)
        draw_lines(d, lines[:2], F_TL_X, sx, y0 + 14, 12)
    d.rectangle([MX, 208, W - MX, 209], fill=INK)

    # ---- leads 2x2 ----
    lead_y = 216
    lead_w = (CW - 8) // 2
    lead_h = 128
    for i, (num, head, deck, tag, src, kind) in enumerate(LEADS):
        lx = MX + (i % 2) * (lead_w + 8)
        ly = lead_y + (i // 2) * (lead_h + 8)
        d.rectangle([lx, ly, lx + lead_w, ly + lead_h], fill=PANEL,
                    outline=(190, 182, 164), width=1)
        d.rectangle([lx, ly, lx + lead_w, ly + 3], fill=RED)
        # numeral + illustration (left column); auto-fit numeral to 100px
        nw = 108
        nsize = 54
        while nsize > 20 and d.textlength(num, font=font(
                "DejaVuSerif-Bold.ttf", nsize)) > 94:
            nsize -= 2
        d.text((lx + 12, ly + 8), num,
               font=font("DejaVuSerif-Bold.ttf", nsize), fill=NAVY)
        draw_illustration(d, kind, lx + 10, ly + 74, 92, 50)
        # headline / deck / tag (right column)
        tx = lx + nw + 8
        tw = lead_w - nw - 18
        hl = wrap(d, head, F_LEAD_H, tw)
        y = draw_lines(d, hl[:3], F_LEAD_H, tx, ly + 10, 17)
        dl = wrap(d, deck, F_LEAD_D, tw)
        y = draw_lines(d, dl[:3], F_LEAD_D, tx, y + 4, 13, fill=(40, 40, 40))
        d.text((tx, ly + lead_h - 16), tag, font=F_TAG, fill=RED)
        tw_src = d.textlength(tag, font=F_TAG)
        d.text((tx + tw_src + 6, ly + lead_h - 16), "· " + src,
               font=F_SRC, fill=GREY)

    # ---- mid stories ----
    my = lead_y + 2 * lead_h + 8 + 10  # 502
    d.text((MX, my), "MORE TODAY", font=F_SEC, fill=RED)
    d.rectangle([MX + 110, my + 8, W - MX, my + 9], fill=GOLD)
    mid_y = my + 20
    mid_w = (CW - 24) // 2
    row_h = 32
    for i, (num, head, tag, src) in enumerate(MIDS):
        col = i % 2
        row = i // 2
        x = MX + col * (mid_w + 24)
        y = mid_y + row * row_h
        d.text((x, y), str(num), font=F_MID_N, fill=RED)
        hx = x + 24
        hw = mid_w - 24
        hl = wrap(d, head, F_MID_H, hw)
        draw_lines(d, hl[:1], F_MID_H, hx, y + 1, 13)
        d.text((hx, y + 17), tag, font=F_TAG, fill=RED)
        tw = d.textlength(tag, font=F_TAG)
        d.text((hx + tw + 5, y + 17), "· " + src, font=F_SRC, fill=GREY)

    # ---- ALSO list ----
    ay = mid_y + 6 * row_h + 6  # ~718
    d.text((MX, ay), "ALSO ON FRIDAY", font=F_SEC, fill=RED)
    d.rectangle([MX + 140, ay + 8, W - MX, ay + 9], fill=GOLD)
    also_y = ay + 20
    also_w = (CW - 24) // 2
    arow = 13
    for i, (num, head) in enumerate(ALSO):
        col = i % 2
        row = i // 2
        x = MX + col * (also_w + 24)
        y = also_y + row * arow
        d.text((x, y), str(num), font=F_ALSO_N, fill=RED)
        d.text((x + 24, y), head, font=F_ALSO, fill=INK)

    # ---- map ----
    map_y = also_y + 10 * arow + 8  # ~886
    d.text((MX, map_y), "WHERE IT HAPPENED", font=F_MAP_LBL, fill=RED)
    map_top = map_y + 16
    map_bot = 964
    map_h = map_bot - map_top
    d.rectangle([MX, map_top, W - MX, map_bot], fill=SEA,
                outline=(190, 182, 164), width=1)

    def proj(lon, lat):
        x = MX + (lon + 180) / 360 * CW
        y = map_top + (72 - lat) / (72 - (-52)) * map_h
        return x, y

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    for label, lon, lat, dx, dy in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                  outline=(255, 255, 255), width=1)
        lx, ly = px + dx, py + dy
        # leader line when the label is offset from the dot
        if abs(dx) > 8 or abs(dy) > 8:
            d.line([px, py, lx + (4 if dx > 0 else -4), ly + 4], fill=RED, width=1)
        # white halo so crowded labels stay readable
        lw = d.textlength(label, font=F_PIN)
        d.rectangle([lx - 1, ly - 1, lx + lw + 1, ly + 10], fill=(255, 255, 255))
        d.text((lx, ly), label, font=F_PIN, fill=RED)

    # ---- DATE CHECK footer ----
    fy = 970
    d.text((MX, fy), "DATE CHECK — 00:00–23:59 UTC, FRIDAY 27 NOVEMBER 2026",
           font=F_FOOT_H, fill=RED)
    fl = wrap(d, FOOTER_EXCL, F_FOOT, CW)
    draw_lines(d, fl, F_FOOT, MX, fy + 15, 11, fill=GREY)

    img.save(OUT, "PNG")
    print("saved", OUT)


if __name__ == "__main__":
    main()
