#!/usr/bin/env python3
"""Build the news-image entry for make.fun competition "news-image-20261206".

Deterministic, no network access. Draws a newspaper front page summarising
verified world news from Sunday, 6 December 2026, as a 1024x1024 PNG.
Run: python3 build_image.py  (writes entry.png next to this script)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 242, 231)   # off-white newsprint
INK = (26, 26, 26)        # near-black
RED = (176, 30, 36)       # restrained red accent
OCEAN = (205, 222, 231)   # globe sea
LAND = (122, 154, 122)    # globe land
GREY = (90, 90, 90)
RULE = (60, 60, 60)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_globe(draw, cx, cy, r):
    """Stylised globe: ocean disc, meridian/parallels, abstract landmasses."""
    # Ocean disc
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=OCEAN, outline=INK, width=3)
    # Latitude lines (ellipses, flattened)
    for frac, h in ((0.55, 0.30), (0.82, 0.18)):
        w = r * frac
        hh = r * h
        draw.ellipse([cx - w, cy - hh, cx + w, cy + hh], outline=(120, 140, 150), width=1)
    # Longitude lines (vertical ellipses)
    for frac in (0.45, 0.75):
        ww = r * frac
        draw.ellipse([cx - ww, cy - r, cx + ww, cy + r], outline=(120, 140, 150), width=1)
    # Equator
    draw.line([cx - r, cy, cx + r, cy], fill=(120, 140, 150), width=1)
    # Abstract landmasses (rough blobs, no real coastlines claimed)
    # North America (upper left)
    draw.ellipse([cx - r * 0.92, cy - r * 0.72, cx - r * 0.30, cy - r * 0.30], fill=LAND)
    draw.ellipse([cx - r * 0.52, cy - r * 0.38, cx - r * 0.18, cy + r * 0.22], fill=LAND)
    # South America (lower left)
    draw.ellipse([cx - r * 0.46, cy + r * 0.28, cx - r * 0.20, cy + r * 0.82], fill=LAND)
    # Africa / Europe (upper right)
    draw.ellipse([cx + r * 0.02, cy - r * 0.58, cx + r * 0.50, cy + r * 0.02], fill=LAND)
    draw.ellipse([cx + r * 0.28, cy - r * 0.02, cx + r * 0.58, cy + r * 0.52], fill=LAND)
    # Asia (far right)
    draw.ellipse([cx + r * 0.52, cy - r * 0.68, cx + r * 0.92, cy - r * 0.12], fill=LAND)
    # Australia (lower right)
    draw.ellipse([cx + r * 0.55, cy + r * 0.45, cx + r * 0.85, cy + r * 0.70], fill=LAND)
    # Red dots marking story regions
    for dx, dy in ((-0.62, -0.30), (0.72, -0.35), (0.45, 0.10), (-0.30, 0.55),
                   (0.15, -0.45), (-0.55, 0.05)):
        x, y = cx + r * dx, cy + r * dy
        draw.ellipse([x - 5, y - 5, x + 5, y + 5], fill=RED, outline=PAPER, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=2)

    # ---- Masthead ----
    f_mast = font(SERIF_B, 58)
    mast = "THE WORLD IN ONE DAY"
    mw = d.textlength(mast, font=f_mast)
    d.text(((W - mw) / 2, 30), mast, font=f_mast, fill=INK)
    d.line([40, 108, W - 40, 108], fill=INK, width=3)
    d.line([40, 113, W - 40, 113], fill=INK, width=1)

    # ---- Dateline (prominent, red) ----
    f_date = font(SANS_B, 27)
    date = "SUNDAY, 6 DECEMBER 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 124), date, font=f_date, fill=RED)
    f_sub = font(SERIF, 17)
    sub = "One day. One planet. Every story that mattered."
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 158), sub, font=f_sub, fill=GREY)
    d.line([40, 190, W - 40, 190], fill=RULE, width=1)

    # ---- Hero globe ----
    draw_globe(d, W // 2, 305, 105)
    f_cap = font(SANS, 15)
    cap = "The world on Sunday, 6 December 2026 \u2014 eight stories from five continents."
    cw = d.textlength(cap, font=f_cap)
    d.text(((W - cw) / 2, 424), cap, font=f_cap, fill=GREY)
    d.line([40, 452, W - 40, 452], fill=INK, width=2)

    # ---- Story panels: 2 columns x 4 rows ----
    stories = [
        ("USA \u00b7 FORT HOOD", "Firing squad executes Fort Hood gunman",
         "Former Army Maj. Nidal Hasan is executed at Fort Hood \u2014 the first US military firing-squad execution since 1961."),
        ("CHINA", "Expressway tunnel fire kills 26",
         "A fire in an expressway tunnel in eastern China kills 26 people."),
        ("PAKISTAN", "Gunmen storm gold mine camp; 8 killed",
         "Gunmen storm a Barrick gold mine camp in Balochistan; eight killed, including Australian and South African nationals."),
        ("CHINA \u00b7 SPACE", "China tested satellite missile interception",
         "Reuters reports a late-October Chinese test of satellite-based missile interception."),
        ("USA \u00b7 TECH", "TSMC breaks ground on fifth Arizona fab",
         "TSMC breaks ground on a fifth Arizona fab with Trump attending; Nvidia delays its 10-Q filing over internal-control lapses."),
        ("MARKETS", "Bitcoin falls below $42,000",
         "Bitcoin drops below $42,000 for the first time in three years, as US stocks prepare to begin 23-hour trading."),
        ("UKRAINE", "UK spy chief: 600,000 Russian troops killed",
         "The UK spy chief says over 600,000 Russian troops have been killed in Ukraine; Russia is accused of sabotage and cyberattacks."),
        ("MIDDLE EAST", "Coalition responds as Houthis threaten Riyadh",
         "A Saudi-led coalition responds as Houthis threaten Riyadh; the US probes whether friendly fire downed an F-16 near Iran."),
    ]

    f_kick = font(SANS_B, 14)
    f_head = font(SERIF_B, 20)
    f_sum = font(SANS, 13)

    margin, gap = 40, 16
    col_w = (W - 2 * margin - gap) // 2
    row_h, row_gap = 118, 10
    top = 468
    for i, (kicker, headline, summary) in enumerate(stories):
        col, row = i % 2, i // 2
        x = margin + col * (col_w + gap)
        y = top + row * (row_h + row_gap)
        # Panel frame + red kicker bar
        d.rectangle([x, y, x + col_w, y + row_h], outline=RULE, width=1)
        d.rectangle([x, y, x + 5, y + row_h], fill=RED)
        tx = x + 16
        tw = col_w - 28
        d.text((tx, y + 9), kicker, font=f_kick, fill=RED)
        head_lines = wrap(d, headline, f_head, tw)
        assert len(head_lines) <= 2, (headline, head_lines)
        hy = y + 30
        for line in head_lines:
            d.text((tx, hy), line, font=f_head, fill=INK)
            hy += 24
        sum_lines = wrap(d, summary, f_sum, tw)
        assert len(sum_lines) <= 2, (summary, sum_lines)
        sy = y + 30 + 2 * 24
        for line in sum_lines:
            d.text((tx, sy), line, font=f_sum, fill=INK)
            sy += 17

    # ---- Footer strip: ninth story ----
    fy = top + 4 * row_h + 3 * row_gap + 8
    f_foot = font(SANS_B, 15)
    foot = "ALSO TODAY \u2014 Trump warns firms not building in the US could face 300% tariffs."
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, fy), foot, font=f_foot, fill=INK)

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT}: {img.size[0]}x{img.size[1]}, {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
