#!/usr/bin/env python3
"""Draw entry.png for make.fun news-image-20261127.

One image summing up Friday 27 November 2026: a dark banner with the date
plus a 2x2 grid of flat-vector news panels, each with a caption bar.
Deterministic: no time, no randomness, no network.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, size, max_w):
    """Largest font size <= size that makes text fit max_w."""
    while size > 8:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(path, 8)


def center(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def cloud(draw, x, y, s, color):
    """A flat storm cloud made of overlapping ellipses."""
    draw.ellipse([x, y, x + 150 * s, y + 70 * s], fill=color)
    draw.ellipse([x + 60 * s, y - 28 * s, x + 210 * s, y + 50 * s], fill=color)
    draw.ellipse([x + 140 * s, y - 8 * s, x + 300 * s, y + 62 * s], fill=color)
    draw.rectangle([x + 10 * s, y + 30 * s, x + 290 * s, y + 70 * s], fill=color)


def rain(draw, x0, y0, x1, y1, color, step=26):
    for x in range(x0, x1, step):
        draw.line([(x, y0), (x - 12, y0 + 34)], fill=color, width=4)
        draw.line([(x + 13, y0 + 40), (x + 1, y0 + 74)], fill=color, width=4)


def balloon(draw, cx, cy, r):
    """A round parade balloon, tethered low."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#E63946", outline="#8E1F2A", width=4)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], fill="#F4A261", outline="#8E1F2A", width=2)
    draw.ellipse([cx - r // 4, cy - r, cx + r // 4, cy + r], fill="#E63946")
    # basket + tethers
    draw.line([(cx - r // 2, cy + r - 6), (cx - 14, cy + r + 46)], fill="#5A4632", width=4)
    draw.line([(cx + r // 2, cy + r - 6), (cx + 14, cy + r + 46)], fill="#5A4632", width=4)
    draw.rectangle([cx - 18, cy + r + 44, cx + 18, cy + r + 72], fill="#8D6B4A",
                   outline="#5A4632", width=3)


def plane(draw, x, y, s, color):
    """Small airplane silhouette, nose to the right."""
    pts = [(x, y), (x + 90 * s, y - 14 * s), (x + 150 * s, y - 4 * s),
           (x + 150 * s, y + 4 * s), (x + 90 * s, y + 12 * s), (x, y + 10 * s)]
    draw.polygon(pts, fill=color)
    draw.polygon([(x + 40 * s, y - 6 * s), (x + 70 * s, y - 34 * s),
                  (x + 92 * s, y - 30 * s), (x + 70 * s, y - 4 * s)], fill=color)
    draw.polygon([(x + 40 * s, y + 6 * s), (x + 66 * s, y + 30 * s),
                  (x + 88 * s, y + 26 * s), (x + 68 * s, y + 4 * s)], fill=color)
    draw.polygon([(x + 118 * s, y - 2 * s), (x + 138 * s, y - 26 * s),
                  (x + 150 * s, y - 22 * s), (x + 138 * s, y + 2 * s)], fill=color)


def pylon(draw, cx, base_y, h, color):
    """Electricity pylon silhouette."""
    top = base_y - h
    draw.line([(cx - 70, base_y), (cx - 14, top + 18)], fill=color, width=8)
    draw.line([(cx + 70, base_y), (cx + 14, top + 18)], fill=color, width=8)
    draw.line([(cx - 14, top + 18), (cx, top)], fill=color, width=8)
    draw.line([(cx + 14, top + 18), (cx, top)], fill=color, width=8)
    # cross arms
    draw.line([(cx - 96, top + 46), (cx + 96, top + 46)], fill=color, width=8)
    draw.line([(cx - 66, top + 86), (cx + 66, top + 86)], fill=color, width=8)
    # lattice rungs
    for i in range(5):
        yy = base_y - 26 - i * 42
        half = 62 - i * 9
        draw.line([(cx - half, yy), (cx + half, yy)], fill=color, width=5)
    # hanging wires (kept short so they stay inside the panel)
    draw.line([(cx - 96, top + 46), (cx - 128, top + 72)], fill=color, width=4)
    draw.line([(cx + 96, top + 46), (cx + 110, top + 72)], fill=color, width=4)


def bolt(draw, x, y, s, color):
    pts = [(x + 30 * s, y), (x - 6 * s, y + 78 * s), (x + 22 * s, y + 78 * s),
           (x - 8 * s, y + 150 * s), (x + 58 * s, y + 58 * s),
           (x + 28 * s, y + 58 * s), (x + 62 * s, y)]
    draw.polygon(pts, fill=color)


def skyline(draw, x0, base_y, color, heights):
    x = x0
    for w, h in heights:
        draw.rectangle([x, base_y - h, x + w, base_y], fill=color)
        x += w + 10


def smoke(draw, x, y, s, color):
    """Rising smoke: small stacked puffs, staying above y - 150*s."""
    for i, r in enumerate([20, 24, 28, 30]):
        cy = y - i * 38 * s
        draw.ellipse([x - r * s, cy - r * s, x + r * s, cy + r * s], fill=color)


def shopping_bag(draw, x, y, w, h, body, handle):
    pts = [(x, y), (x + w, y), (x + w - 12, y + h), (x + 12, y + h)]
    draw.polygon(pts, fill=body)
    draw.arc([x + w // 2 - 26, y - 26, x + w // 2 + 26, y + 26],
             start=180, end=360, fill=handle, width=6)


def price_tag(draw, x, y, s, color):
    pts = [(x, y), (x + 66 * s, y), (x + 92 * s, y + 26 * s),
           (x + 66 * s, y + 52 * s), (x, y + 52 * s)]
    draw.polygon(pts, fill=color)
    draw.ellipse([x + 14 * s, y + 18 * s, x + 30 * s, y + 34 * s], fill="#FFFFFF")


def crowd(draw, x0, base_y, color, n=6):
    x = x0
    for i in range(n):
        r = 20 if i % 2 == 0 else 16
        draw.ellipse([x - r, base_y - 92, x + r, base_y - 92 + 2 * r], fill=color)
        draw.pieslice([x - 34, base_y - 58, x + 34, base_y + 30],
                      start=180, end=360, fill=color)
        x += 74


def panel_frame(draw, x, y, w, h, scene_bg):
    draw.rectangle([x, y, x + w, y + h], fill=scene_bg, outline="#0F2440", width=4)
    return x, y, w, h


def caption_bar(draw, x, y, w, h, title, detail):
    draw.rectangle([x, y, x + w, y + h], fill="#0F2440")
    inner = w - 28
    tf = fit_font(draw, title, BOLD, 30, inner)
    df = fit_font(draw, detail, REG, 21, inner)
    draw.text((x + 14, y + 10), title, font=tf, fill="#FFFFFF")
    draw.text((x + 14, y + 10 + tf.size + 6), detail, font=df, fill="#FFD166")


def main():
    img = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(img)

    # ---- Banner ----
    d.rectangle([0, 0, W, 112], fill="#0F2440")
    d.rectangle([0, 112, W, 118], fill="#FFD166")
    title_f = fit_font(d, "FRIDAY 27 NOVEMBER 2026", BOLD, 56, W - 40)
    center(d, W // 2, 12, "FRIDAY 27 NOVEMBER 2026", title_f, "#FFFFFF")
    sub_f = fit_font(d, "T H E   W O R L D   I N   O N E   I M A G E", BOLD, 24, W - 40)
    center(d, W // 2, 12 + title_f.size + 8, "T H E   W O R L D   I N   O N E   I M A G E",
           sub_f, "#FFD166")

    # ---- Grid 2x2 ----
    m, gap = 16, 12
    pw = (W - 2 * m - gap) // 2          # 490
    ph = (H - 118 - m - gap) // 2        # 444
    cap_h = 92
    scene_h = ph - cap_h

    panels = [
        (m, 118 + m),
        (m + pw + gap, 118 + m),
        (m, 118 + m + ph + gap),
        (m + pw + gap, 118 + m + ph + gap),
    ]

    # Panel 1 — Thanksgiving storm
    x, y = panels[0]
    panel_frame(d, x, y, pw, ph, "#5B7A99")
    d.rectangle([x, y, x + pw, y + 150], fill="#3E5C76")
    cloud(d, x + 30, y + 30, 1.0, "#2B3A4A")
    cloud(d, x + 220, y + 60, 0.85, "#22303F")
    rain(d, x + 10, y + 150, x + pw - 10, y + scene_h - 90, "#D6E4F0")
    # ground first so the balloon basket sits on top of it
    d.rectangle([x, y + scene_h - 46, x + pw, y + scene_h], fill="#2E4A3A")
    balloon(d, x + 150, y + 225, 62)
    plane(d, x + 300, y + 150, 0.9, "#1D2A38")
    caption_bar(d, x, y + scene_h, pw, cap_h,
                "THANKSGIVING STORM", "PARADE DISRUPTED, FLIGHTS DELAYED")

    # Panel 2 — Ukraine grid
    x, y = panels[1]
    panel_frame(d, x, y, pw, ph, "#1E2A3A")
    cloud(d, x + 40, y + 20, 0.9, "#141E2B")
    cloud(d, x + 240, y + 48, 0.8, "#141E2B")
    bolt(d, x + 330, y + 60, 0.9, "#FFD166")
    bolt(d, x + 90, y + 110, 0.55, "#FFE08A")
    pylon(d, x + pw // 2 - 40, y + scene_h - 8, 250, "#0B1220")
    pylon(d, x + pw - 130, y + scene_h - 8, 170, "#0B1220")
    # city lights at the base
    for i, lx in enumerate(range(x + 16, x + pw - 16, 34)):
        d.rectangle([lx, y + scene_h - 26 - (i % 3) * 8, lx + 14,
                     y + scene_h - 8], fill="#FFD166" if i % 2 else "#F4A261")
    caption_bar(d, x, y + scene_h, pw, cap_h,
                "UKRAINE GRID UNDER THREAT", "EU SPLIT ON €45BN AID")

    # Panel 3 — Gaza
    x, y = panels[2]
    panel_frame(d, x, y, pw, ph, "#C9B8A3")
    d.rectangle([x, y, x + pw, y + 120], fill="#B7A68E")
    skyline(d, x + 18, y + scene_h - 30, "#8C7B66",
            [(64, 170), (52, 210), (76, 150), (58, 195), (70, 165)])
    skyline(d, x + 240, y + scene_h - 30, "#6E5F4C",
            [(58, 230), (66, 180), (54, 205)])
    smoke(d, x + 110, y + 165, 0.9, "#7A756E")
    smoke(d, x + 330, y + 150, 0.8, "#8A8580")
    d.rectangle([x, y + scene_h - 30, x + pw, y + scene_h], fill="#5C5145")
    caption_bar(d, x, y + scene_h, pw, cap_h,
                "GAZA", "7 KILLED IN STRIKES")

    # Panel 4 — Black Friday
    x, y = panels[3]
    panel_frame(d, x, y, pw, ph, "#F4A261")
    d.rectangle([x, y, x + pw, y + 130], fill="#E76F51")
    d.ellipse([x + 330, y + 24, x + 420, y + 114], fill="#FFD166")
    shopping_bag(d, x + 60, y + 150, 130, 150, "#2A9D8F", "#0F2440")
    shopping_bag(d, x + 210, y + 180, 110, 130, "#E63946", "#0F2440")
    shopping_bag(d, x + 340, y + 165, 100, 120, "#264653", "#FFD166")
    price_tag(d, x + 150, y + 60, 1.0, "#FFD166")
    d.text((x + 262, y + 74), "%", font=font(BOLD, 30), fill="#0F2440")
    crowd(d, x + 30, y + scene_h - 4, "#264653", n=6)
    caption_bar(d, x, y + scene_h, pw, cap_h,
                "BLACK FRIDAY", "DEEPER DISCOUNTS, CROWDS RETURN")

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
