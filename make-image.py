#!/usr/bin/env python3
"""Render the news-image-20261204 entry: one image summing up Friday
4 December 2026. PIL only, no AI generation, exact text.

Stories (all verified 4 Dec 2026, sources in the footer):
  1. Bitcoin crashes to its lowest since August 2024 (lead).
  2. Kyiv marks a day of mourning after three days of strikes.
  3. US Senate grills Nvidia chief Jensen Huang for 3 hours.
  4. US jobs report due today; Fed decides on rates 9 Dec.
Output: entry.png, 960x960, well under the 1 MiB cap.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 960, 960
CREAM = (247, 241, 227)
PANEL = (255, 252, 244)
NAVY = (30, 42, 68)
RED = (176, 58, 46)
GOLD = (201, 162, 39)
DARK = (38, 38, 38)
MUTED = (110, 104, 92)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def bold(n):
    return ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", n)


def reg(n):
    return ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", n)


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, font, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# ---- masthead: navy band, date big ----
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((36, 26), "FRIDAY", font=bold(30), fill=GOLD)
d.text((36, 62), "4 DECEMBER 2026", font=bold(58), fill=WHITE)
d.text((700, 30), "THE WORLD", font=bold(26), fill=WHITE)
d.text((700, 62), "IN ONE IMAGE", font=bold(26), fill=WHITE)
d.rectangle([0, 148, W, 154], fill=RED)

# ---- lead story: Bitcoin ----
d.rectangle([28, 176, 932, 540], fill=PANEL, outline=NAVY, width=2)
d.rectangle([28, 176, 40, 540], fill=RED)
d.text((60, 194), "MARKETS  —  CRYPTO CRASH", font=bold(24), fill=RED)
y = 226
y = text_block(d, 60, y, wrap(d, "BITCOIN CRASHES TO LOWEST", bold(46), 840),
               bold(46), NAVY, 52)
y = text_block(d, 60, y, wrap(d, "SINCE AUGUST 2024", bold(46), 840),
               bold(46), NAVY, 52)
d.text((60, y + 6), "Down 9% in a day to about $53,700",
       font=bold(28), fill=DARK)

# falling chart, 60..700 x, 380..478 y
cx0, cx1, cy0, cy1 = 60, 700, 380, 478
d.rectangle([cx0, cy0, cx1, cy1], outline=MUTED, width=1)
d.line([(cx0, cy0 + 30), (cx1, cy0 + 30)], fill=(220, 220, 210), width=1)
pts = [(60, 390), (120, 398), (180, 392), (240, 414), (300, 406),
       (360, 442), (420, 472), (480, 458), (540, 442), (600, 452),
       (660, 440), (700, 434)]
d.line(pts, fill=RED, width=5, joint="curve")
d.ellipse([694, 428, 706, 440], fill=RED)
d.text((710, 392), "$59,500", font=reg(20), fill=MUTED)
d.text((710, 452), "$51,300", font=reg(20), fill=MUTED)
d.text((60, 484), "24 HOURS", font=bold(18), fill=MUTED)
# gold BTC coin, B centred on the coin
d.ellipse([800, 390, 896, 486], fill=GOLD, outline=NAVY, width=3)
d.text((848, 438), "B", font=bold(52), fill=NAVY, anchor="mm")
d.text((768, 494), "BITCOIN", font=bold(20), fill=NAVY)
# facts line across the bottom of the lead panel
d.text((60, 512), "$200bn wiped off crypto  •  $2.6bn liquidations  •  Fear & Greed 13",
       font=bold(21), fill=NAVY)

# ---- row 2: Kyiv (left) and Nvidia (right) ----
# Kyiv panel
d.rectangle([28, 560, 466, 786], fill=PANEL, outline=NAVY, width=2)
d.text((52, 578), "WAR IN UKRAINE", font=bold(22), fill=RED)
y = 608
y = text_block(d, 52, y, wrap(d, "KYIV MARKS A DAY", bold(32), 390),
               bold(32), NAVY, 38)
y = text_block(d, 52, y, wrap(d, "OF MOURNING", bold(32), 390),
               bold(32), NAVY, 38)
y = text_block(d, 52, y + 8, wrap(d, "13 killed in two days of strikes; Germany sends more air defences.",
                                reg(24), 390), reg(24), DARK, 30)
# small damaged-building icon, top right of panel
d.rectangle([400, 578, 442, 640], fill=NAVY)
d.polygon([(400, 578), (421, 556), (442, 578)], fill=RED)
d.rectangle([410, 596, 420, 606], fill=CREAM)
d.rectangle([426, 596, 436, 606], fill=CREAM)
d.rectangle([410, 616, 420, 626], fill=CREAM)
d.rectangle([426, 616, 436, 626], fill=CREAM)

# Nvidia panel
d.rectangle([494, 560, 932, 786], fill=PANEL, outline=NAVY, width=2)
d.text((518, 578), "TECH  —  WASHINGTON", font=bold(22), fill=RED)
y = 608
y = text_block(d, 518, y, wrap(d, "SENATE GRILLS", bold(32), 390),
               bold(32), NAVY, 38)
y = text_block(d, 518, y, wrap(d, "NVIDIA CHIEF", bold(32), 390),
               bold(32), NAVY, 38)
y = text_block(d, 518, y + 8, wrap(d, "Huang grilled for 3 hours over AI chips smuggled to China.",
                                reg(24), 390), reg(24), DARK, 30)
# small chip icon, top right of panel
d.rectangle([866, 580, 912, 626], fill=NAVY)
for px in (874, 889, 904):
    d.rectangle([px, 570, px + 4, 580], fill=NAVY)
    d.rectangle([px, 626, px + 4, 636], fill=NAVY)
d.rectangle([880, 594, 898, 612], fill=GOLD)

# ---- also today strip ----
d.rectangle([28, 806, 932, 886], fill=NAVY)
d.text((52, 822), "ALSO TODAY", font=bold(24), fill=GOLD)
d.text((52, 852), "US jobs report due 8:30am ET  •  Fed decides on rates Dec 9",
       font=reg(24), fill=WHITE)

# ---- footer: sources ----
d.text((28, 908), "Sources: CoinDesk, BACOOR, AFP / Malay Mail, USA Today, Reuters — 4 Dec 2026",
       font=reg(20), fill=MUTED)
d.text((28, 932), "4 December 2026 in one image",
       font=bold(20), fill=NAVY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
