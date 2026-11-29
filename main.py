#!/usr/bin/env python3
"""News in one image: Sunday 29 November 2026.

Draws a newspaper front page summing up five verified stories from
29 November 2026, using only the Python standard library plus Pillow,
with no network access and no downloaded images. Every shape, line
and letter is drawn in code, so two runs produce identical bytes.

Run:  python3 main.py
Out:  /output/entry.png  (1024 x 1024, under 1 MiB)
"""

import os
import sys

W, H = 1024, 1024

PAPER = (246, 241, 231)
INK = (25, 25, 25)
RED = (166, 27, 27)
NAVY = (31, 58, 95)
TEAL = (15, 118, 110)
GOLD = (180, 83, 9)
GREY = (120, 112, 100)
LIGHT = (255, 255, 255)
SKY = (214, 228, 240)
PANEL = (233, 226, 210)

FONT_PATHS = {
    ("serif", True): [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    ],
    ("serif", False): [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    ],
    ("sans", True): [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ],
    ("sans", False): [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ],
}


def load_font(ImageFont, serif, bold, size):
    for path in FONT_PATHS[(("serif" if serif else "sans"), bold)]:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def wrap_text(draw, text, font, max_width):
    """Split text into lines that fit max_width, word by word."""
    lines = []
    for chunk in text.split("\n"):
        words = chunk.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if draw.textlength(trial, font=font) <= max_width:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def draw_para(draw, x, y, text, font, fill, max_width, leading):
    lines = wrap_text(draw, text, font, max_width)
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def rule(draw, x, y, w, weight, fill=INK):
    draw.rectangle([x, y, x + w, y + weight - 1], fill=fill)


def kicker(draw, x, y, label, fill):
    font = load_font_cached("sans", True, 16)
    draw.text((x, y), label, font=font, fill=fill)
    return y + 22


_fonts = {}


def load_font_cached(serif, bold, size):
    key = (serif, bold, size)
    if key not in _fonts:
        from PIL import ImageFont

        _fonts[key] = load_font(ImageFont, serif, bold, size)
    return _fonts[key]


def draw_quake_panel(draw, x, y, w, h):
    """Seismograph trace on a dark panel with a big magnitude."""
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    draw.rectangle([x, y, x + w, y + h], outline=GOLD, width=2)
    mid = y + h - 78
    pts = []
    step = 14
    n = w // step
    for i in range(n + 1):
        px = x + i * step
        if i < n // 3 or i > 2 * n // 3:
            py = mid + (6 if i % 2 else -6)
        else:
            amp = (28, -36, 18, -26, 32, -22, 14, -12, 8, -6)
            py = mid + amp[i % len(amp)]
        pts.append((px, py))
    draw.line(pts, fill=(255, 255, 255), width=3)
    draw.line([(x, mid), (x + w, mid)], fill=(150, 170, 200), width=1)
    big = load_font_cached("sans", True, 64)
    draw.text((x + 18, y + 12), "M 5.0", font=big, fill=(255, 255, 255))
    small = load_font_cached("sans", False, 17)
    draw.text((x + 18, y + h - 30), "off Manhattan Beach, 9:30 AM",
              font=small, fill=(200, 215, 235))


def draw_ballot_box(draw, x, y, w, h):
    """A ballot box with a paper slip going in."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.rectangle([x, y, x + w, y + h], outline=GREY, width=1)
    bx, by, bw, bh = x + w // 2 - 55, y + 30, 110, 42
    draw.rectangle([bx, by, bx + bw, by + bh], fill=RED)
    draw.rectangle([bx, by, bx + bw, by + bh], outline=INK, width=2)
    draw.rectangle([bx + 32, by + 5, bx + bw - 32, by + 9], fill=INK)
    draw.polygon([(bx + 38, by - 24), (bx + 78, by - 24),
                  (bx + 84, by + 2), (bx + 32, by + 2)], fill=LIGHT,
                 outline=INK)
    draw.line([(bx + 44, by - 12), (bx + 52, by - 2), (bx + 68, by - 18)],
              fill=TEAL, width=3)
    small = load_font_cached("sans", True, 13)
    draw.text((x + 10, y + h - 18), "POLLS 9 AM - 8 PM", font=small,
              fill=NAVY)


def draw_tally_bars(draw, x, y, w, h):
    """Three rising bars: the ruling party's gains, without numbers."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.rectangle([x, y, x + w, y + h], outline=GREY, width=1)
    base = y + h - 22
    widths = [46, 46, 46]
    heights = [22, 34, 48]
    cols = [TEAL, NAVY, RED]
    labels = ["BEFORE", "NOW", "TAIPEI"]
    for i in range(3):
        bx = x + w // 2 - 90 + i * 66
        draw.rectangle([bx, base - heights[i], bx + widths[i], base],
                       fill=cols[i])
    draw.line([(x + 16, base), (x + w - 16, base)], fill=INK, width=2)
    small = load_font_cached("sans", True, 13)
    for i in range(3):
        draw.text((x + w // 2 - 90 + i * 66 - 2, base + 4), labels[i],
                  font=small, fill=INK)


def draw_intercept(draw, x, y, w, h):
    """Two arcs meeting in a burst: a missile intercepted in the sky."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 28, 44))
    draw.rectangle([x, y, x + w, y + h], outline=GOLD, width=2)
    cx, cy = x + w // 2, y + 40
    for r in range(10, 36, 12):
        draw.arc([cx - r, cy - r, cx + r, cy + r], 0, 360,
                 fill=(240, 200, 90), width=2)
    draw.line([(x + 18, y + h - 8), (cx - 6, cy + 6)], fill=RED, width=3)
    draw.line([(x + w - 18, y + h - 8), (cx + 6, cy + 6)], fill=LIGHT,
              width=3)
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 220, 120))
    small = load_font_cached("sans", False, 14)
    draw.text((x + 12, y + 6), "Intercepted over Riyadh",
              font=small, fill=(220, 225, 240))


def draw_balloon(draw, x, y, w, h):
    """A parade balloon over a tiny Manhattan skyline."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.rectangle([x, y, x + w, y + h], outline=GREY, width=1)
    cx = x + w // 2
    draw.ellipse([cx - 40, y + 4, cx + 40, y + 50], fill=GOLD)
    draw.ellipse([cx - 40, y + 4, cx + 40, y + 50], outline=INK, width=2)
    draw.ellipse([cx - 14, y + 16, cx - 2, y + 28], fill=(255, 255, 255))
    draw.ellipse([cx + 2, y + 16, cx + 14, y + 28], fill=(255, 255, 255))
    draw.arc([cx - 14, y + 28, cx + 14, y + 46], 10, 170, fill=INK, width=2)
    draw.line([(cx, y + 50), (cx, y + 60)], fill=INK, width=2)
    base = y + h - 6
    for i, bh in enumerate([12, 20, 16, 24, 14]):
        bx = x + w // 2 - 100 + i * 44
        draw.rectangle([bx, base - bh, bx + 34, base], fill=NAVY)


def draw_card(draw, x, y, w, h, tag, tag_fill, headline, body, art):
    draw.rectangle([x, y, x + w, y + h], fill=LIGHT)
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    tx = x + 16
    ty = y + 12
    ty = kicker(draw, tx, ty, tag, tag_fill)
    head_font = load_font_cached("serif", True, 26)
    ty = draw_para(draw, tx, ty, headline, head_font, INK, w - 32, 31)
    ty += 4
    body_font = load_font_cached("sans", False, 18)
    draw_para(draw, tx, ty, body, body_font, (60, 60, 60), w - 32, 23)
    art(draw, tx, y + h - 92, w - 32, 80)


def build_image():
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    mx = 36
    cw = W - 2 * mx

    # Masthead.
    y = 22
    kick = load_font_cached("sans", True, 19)
    label = "THE WORLD IN ONE PAGE"
    lw = draw.textlength(label, font=kick)
    draw.text(((W - lw) / 2, y), label, font=kick, fill=RED)
    y += 28
    title_font = load_font_cached("serif", True, 56)
    title = "Sunday 29 November 2026"
    tw = draw.textlength(title, font=title_font)
    draw.text(((W - tw) / 2, y), title, font=title_font, fill=INK)
    y += 70
    sub_font = load_font_cached("sans", False, 21)
    sub = "Five stories that defined the day, from Los Angeles to Madrid"
    sw = draw.textlength(sub, font=sub_font)
    draw.text(((W - sw) / 2, y), sub, font=sub_font, fill=(70, 70, 70))
    y += 32
    rule(draw, mx, y, cw, 5, RED)
    y += 10
    rule(draw, mx, y, cw, 2, INK)
    y += 14

    # Lead story: Los Angeles earthquake.
    lead_h = 230
    draw.rectangle([mx, y, mx + cw, y + lead_h], fill=LIGHT)
    draw.rectangle([mx, y, mx + cw, y + lead_h], outline=INK, width=2)
    lx = mx + 18
    ly = y + 12
    ly = kicker(draw, lx, ly, "LEAD  |  UNITED STATES", RED)
    head_font = load_font_cached("serif", True, 38)
    ly = draw_para(draw, lx, ly, "Quake rattles Los Angeles",
                   head_font, INK, 560, 46)
    ly += 4
    body_font = load_font_cached("sans", False, 19)
    ly = draw_para(
        draw, lx, ly,
        "A magnitude 5.0 tremor struck off Manhattan Beach in the "
        "morning and was felt across the city, followed by dozens of "
        "aftershocks. A Delta flight aborted its landing at LAX; "
        "windows shattered at the airport. No major damage reported.",
        body_font, (60, 60, 60), 560, 25)
    draw_quake_panel(draw, mx + 600, y + 14, cw - 618, lead_h - 28)
    y += lead_h + 12

    # Middle row: Spain and Taiwan.
    row_h = 260
    half = (cw - 14) // 2
    draw_card(draw, mx, y, half, row_h, "EUROPE  |  SPAIN", NAVY,
              "Spain votes in a snap election",
              "PM Sanchez sought another term as voters chose a new "
              "parliament. Housing costs dominated; rivals may need "
              "far-right Vox to govern.",
              draw_ballot_box)
    draw_card(draw, mx + half + 14, y, half, row_h,
              "ASIA  |  TAIWAN", TEAL,
              "Taiwan picks its local leaders",
              "The opposition held Taipei; the ruling DPP doubled "
              "the cities and counties it controls. Beijing said "
              "reunification \"cannot be stopped\".",
              draw_tally_bars)
    y += row_h + 12

    # Bottom row: Saudi-Houthi and Macy's parade.
    draw_card(draw, mx, y, half, row_h, "MIDDLE EAST", RED,
              "Missiles over Riyadh intercepted",
              "Saudi defences intercepted a cruise missile aimed "
              "at Riyadh. The Houthis claimed strikes on the "
              "airport and energy sites.",
              draw_intercept)
    draw_card(draw, mx + half + 14, y, half, row_h,
              "UNITED STATES  |  NEW YORK", GOLD,
              "Macy's 100th parade, two days late",
              "A Thanksgiving storm forced the first postponement "
              "in the parade's 100-year history. The balloons "
              "finally floated down Manhattan on Saturday.",
              draw_balloon)
    y += row_h + 12

    # Footer: sources. Shrink the font if the line would overflow.
    foot_size = 15
    foot_font = load_font_cached("sans", False, foot_size)
    foot = ("Sources: USGS, Reuters, Associated Press, CNN, Al Jazeera — "
            "as reported on 29 November 2026. Drawn in code; no photographs.")
    fw = draw.textlength(foot, font=foot_font)
    while fw > W - 40 and foot_size > 11:
        foot_size -= 1
        foot_font = load_font_cached("sans", False, foot_size)
        fw = draw.textlength(foot, font=foot_font)
    draw.text(((W - fw) / 2, y + 2), foot, font=foot_font, fill=GREY)
    return img


def fallback_png(path):
    """Stdlib-only fallback: flat colour blocks, no text, valid PNG."""
    import struct
    import zlib

    w, h = W, H
    rows = bytearray()
    for yy in range(h):
        rows.append(0)
        if yy < 120:
            col = (166, 27, 27)
        elif yy < 420:
            col = (246, 241, 231)
        elif yy < 700:
            col = (31, 58, 95)
        else:
            col = (233, 226, 210)
        rows.extend(bytes(col) * w)
    raw = bytes(rows)
    comp = zlib.compress(raw, 6)

    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        return out

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    try:
        from PIL import Image  # noqa: F401
    except ImportError:
        fallback_png(out_path)
        print("Pillow unavailable; wrote fallback PNG to", out_path)
        return 0
    img = build_image()
    img.save(out_path, "PNG")
    print("Wrote", out_path, img.size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
