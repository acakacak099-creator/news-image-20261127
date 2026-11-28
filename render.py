#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page (1024x1024 PNG).

Build-time only: run `python3 render.py` in this directory to (re)write
entry.png. The submitted program (main.py) only copies entry.png; it needs
no third-party library. Every story below was reported on Friday
27 November 2026 (see STATE.md for the sources); nothing here is invented.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 36                      # page margin
CW = W - 2 * M              # content width: 952

PAPER = (248, 244, 233)
INK = (20, 20, 20)
RED = (166, 30, 34)
NAVY = (30, 58, 95)
SEA = (46, 111, 142)
SEA_DARK = (28, 78, 104)
SKY = (207, 227, 238)
SAND = (232, 221, 192)
GREY = (90, 90, 86)
TINT = (238, 231, 214)
WHITE = (255, 255, 255)
SUN = (232, 164, 60)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def text_block(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x, y, w, fill=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=fill, width=width)


def centered(draw, cx, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + int(fnt.size * 1.25)


# ---------------------------------------------------------------- icons

def icon_tanker(draw, x, y, s):
    """Oil tanker on waves, inside a s x s box at (x, y)."""
    draw.rectangle([x, y, x + s, y + s], fill=SKY)
    # sun
    cx, cy, r = x + s * 0.78, y + s * 0.22, s * 0.10
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SUN)
    # sea
    draw.rectangle([x, y + s * 0.62, x + s, y + s], fill=SEA)
    for i, wy in enumerate((0.70, 0.82, 0.93)):
        draw.arc([x + s * 0.05 + i * s * 0.08, y + s * wy,
                  x + s * 0.45 + i * s * 0.08, y + s * wy + s * 0.10],
                 200, 340, fill=WHITE, width=3)
    # hull
    hx, hy = x + s * 0.10, y + s * 0.52
    draw.polygon([(hx, hy), (hx + s * 0.78, hy), (hx + s * 0.70, hy + s * 0.14),
                  (hx + s * 0.08, hy + s * 0.14)], fill=(32, 32, 36))
    # deck + bridge
    draw.rectangle([hx + s * 0.06, hy - s * 0.10, hx + s * 0.60, hy], fill=RED)
    draw.rectangle([hx + s * 0.62, hy - s * 0.20, hx + s * 0.74, hy], fill=WHITE)
    draw.rectangle([hx + s * 0.62, hy - s * 0.20, hx + s * 0.74, hy - s * 0.15],
                   fill=NAVY)
    # containers
    for i in range(3):
        draw.rectangle([hx + s * (0.10 + i * 0.14), hy - s * 0.20,
                        hx + s * (0.22 + i * 0.14), hy - s * 0.10],
                       fill=(SUN if i % 2 else (240, 240, 235)))


def icon_bolt(draw, x, y, s):
    """Lightning bolt over a pylon, inside a s x s box."""
    cx = x + s / 2
    draw.line([(cx, y + s * 0.12), (cx, y + s * 0.88)], fill=INK, width=4)
    draw.line([(x + s * 0.18, y + s * 0.30), (x + s * 0.82, y + s * 0.30)],
              fill=INK, width=4)
    draw.line([(x + s * 0.30, y + s * 0.52), (x + s * 0.70, y + s * 0.52)],
              fill=INK, width=3)
    draw.polygon([(cx + s * 0.10, y + s * 0.10), (cx - s * 0.14, y + s * 0.52),
                  (cx - s * 0.01, y + s * 0.52), (cx - s * 0.10, y + s * 0.90),
                  (cx + s * 0.16, y + s * 0.46), (cx + s * 0.02, y + s * 0.46)],
                 fill=(232, 164, 60), outline=INK)


def icon_scales(draw, x, y, s):
    """Scales of justice, inside a s x s box."""
    cx = x + s / 2
    draw.line([(cx, y + s * 0.10), (cx, y + s * 0.86)], fill=INK, width=4)
    draw.line([(x + s * 0.14, y + s * 0.26), (x + s * 0.86, y + s * 0.26)],
              fill=INK, width=4)
    for px in (0.20, 0.80):
        px = x + s * px
        draw.line([(px, y + s * 0.26), (px - s * 0.12, y + s * 0.58)], fill=INK,
                  width=3)
        draw.line([(px, y + s * 0.26), (px + s * 0.12, y + s * 0.58)], fill=INK,
                  width=3)
        draw.arc([px - s * 0.12, y + s * 0.50, px + s * 0.12, y + s * 0.72],
                 0, 180, fill=INK, width=3)
    draw.ellipse([cx - s * 0.05, y + s * 0.06, cx + s * 0.05, y + s * 0.16],
                 fill=RED)
    draw.line([(x + s * 0.28, y + s * 0.88), (x + s * 0.72, y + s * 0.88)],
              fill=INK, width=4)


def icon_storm(draw, x, y, s):
    """Storm cloud with rain and lightning, inside a s x s box."""
    draw.ellipse([x + s * 0.14, y + s * 0.14, x + s * 0.52, y + s * 0.52],
                 fill=NAVY)
    draw.ellipse([x + s * 0.36, y + s * 0.08, x + s * 0.74, y + s * 0.46],
                 fill=NAVY)
    draw.ellipse([x + s * 0.58, y + s * 0.20, x + s * 0.86, y + s * 0.52],
                 fill=NAVY)
    draw.rectangle([x + s * 0.14, y + s * 0.40, x + s * 0.86, y + s * 0.54],
                   fill=NAVY)
    for i, rx in enumerate((0.22, 0.42, 0.62, 0.80)):
        draw.line([(x + s * rx, y + s * 0.62), (x + s * (rx - 0.05),
                  y + s * 0.78)], fill=SEA, width=4)
    draw.polygon([(x + s * 0.56, y + s * 0.56), (x + s * 0.44, y + s * 0.80),
                  (x + s * 0.52, y + s * 0.80), (x + s * 0.44, y + s * 0.96),
                  (x + s * 0.62, y + s * 0.72), (x + s * 0.54, y + s * 0.72)],
                 fill=SUN, outline=INK)


def icon_ballot(draw, x, y, s):
    """Ballot box with a ballot and check mark, inside a s x s box."""
    draw.rectangle([x + s * 0.14, y + s * 0.48, x + s * 0.86, y + s * 0.90],
                   fill=NAVY)
    draw.rectangle([x + s * 0.08, y + s * 0.40, x + s * 0.92, y + s * 0.50],
                   fill=RED)
    draw.rectangle([x + s * 0.44, y + s * 0.40, x + s * 0.56, y + s * 0.50],
                   fill=INK)
    draw.polygon([(x + s * 0.34, y + s * 0.36), (x + s * 0.44, y + s * 0.10),
                  (x + s * 0.68, y + s * 0.16), (x + s * 0.58, y + s * 0.42)],
                 fill=WHITE, outline=INK)
    draw.line([(x + s * 0.42, y + s * 0.62), (x + s * 0.52, y + s * 0.74),
               (x + s * 0.74, y + s * 0.52)], fill=SUN, width=6)


def icon_gavel(draw, x, y, s):
    """Judge's gavel, inside a s x s box."""
    draw.rectangle([x + s * 0.30, y + s * 0.58, x + s * 0.42, y + s * 0.92],
                   fill=(120, 72, 32))
    draw.rounded_rectangle([x + s * 0.12, y + s * 0.14, x + s * 0.88,
                            y + s * 0.34], radius=8, fill=(90, 52, 24))
    draw.rounded_rectangle([x + s * 0.06, y + s * 0.10, x + s * 0.20,
                            y + s * 0.38], radius=6, fill=(120, 72, 32))
    draw.rounded_rectangle([x + s * 0.80, y + s * 0.10, x + s * 0.94,
                            y + s * 0.38], radius=6, fill=(120, 72, 32))
    draw.ellipse([x + s * 0.30, y + s * 0.86, x + s * 0.70, y + s * 0.96],
                 fill=NAVY)


# ---------------------------------------------------------------- page

def draw_panel(draw, x, y, w, h, kicker, headline, deck, icon, tint=TINT):
    """One story panel: icon strip on top, then kicker, headline, deck.

    Content is kept inside the border: headline at most 2 lines, deck at
    most 2 lines, anything longer is cut rather than spilling over.
    """
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    strip = 48
    draw.rectangle([x + 2, y + 2, x + w - 2, y + strip], fill=tint)
    icon(draw, x + (w - 40) // 2, y + 4, 40)
    ty = y + strip + 8
    pad = 12
    draw.text((x + pad, ty), kicker, font=font(FONTB, 15), fill=RED)
    ty += 21
    ty = text_block(draw, x + pad, ty, headline, font(FONTB, 23),
                    w - 2 * pad, leading=26)
    lines = wrap(draw, deck, font(FONT, 17), w - 2 * pad)[:2]
    for line in lines:
        if ty + 20 > y + h - 6:
            break
        draw.text((x + pad, ty), line, font=font(FONT, 17), fill=INK)
        ty += 20


def draw_numbers(draw, x, y, w, h):
    """'The day in numbers' panel."""
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    draw.rectangle([x + 2, y + 2, x + w - 2, y + 58], fill=NAVY)
    centered(draw, x + w / 2, y + 14, "THE DAY IN NUMBERS", font(FONTB, 17),
             fill=WHITE)
    rows = [
        ("$97", "Brent crude a barrel"),
        ("17", "tankers struck in Nov."),
        ("800,000+", "without power, US"),
        ("123", "deaths, Shakahola"),
    ]
    ry = y + 70
    for num, label in rows:
        draw.text((x + 12, ry), num, font=font(FONTB, 20), fill=RED)
        draw.text((x + 138, ry + 3), label, font=font(FONT, 15), fill=INK)
        ry += 32


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- masthead
    centered(draw, W / 2, 26, "THE WORLD IN ONE PAGE", font(FONTB, 56))
    rule(draw, M, 100, CW, width=3)
    rule(draw, M, 106, CW, width=1)
    centered(draw, W / 2, 114, "FRIDAY, 27 NOVEMBER 2026",
             font(FONTB, 32), fill=RED)
    centered(draw, W / 2, 150, "THE DAY'S WORLD NEWS — IN ONE IMAGE",
             font(FONT, 19), fill=GREY)

    # ---- lead story: Hormuz
    lx, ly, lw, lh = M, 186, CW, 268
    draw.rectangle([lx, ly, lx + lw, ly + lh], outline=INK, width=2)
    tx = lx + 16
    draw.text((tx, ly + 12), "MIDDLE EAST  ·  THE LEAD STORY",
              font=font(FONTB, 19), fill=RED)
    ty = text_block(draw, tx, ly + 42,
                    "HORMUZ SHUT AS TANKER ATTACKS MOUNT",
                    font(FONTB, 40), 540, leading=46)
    text_block(draw, tx, ty + 8,
               "Iran keeps the strait closed and strikes tankers as the US "
               "disables blockade-runners. Brent crude nears $97 a barrel.",
               font(FONT, 23), 540, leading=28)
    # illustration, right of the lead text
    ix, iy, iw, ih = lx + 580, ly + 12, lw - 596, lh - 24
    icon_tanker(draw, ix, iy, min(iw, ih))
    draw.rectangle([ix, iy + ih - 34, ix + iw, iy + ih], fill=RED)
    centered(draw, ix + iw / 2, iy + ih - 28, "STRAIT CLOSED — BRENT $97",
             font(FONTB, 17), fill=WHITE)

    # ---- section divider
    draw.text((M, 470), "MORE OF THE DAY", font=font(FONTB, 18), fill=NAVY)
    rule(draw, M + 170, 480, CW - 170, width=1)

    # ---- grid: 3 columns x 2 rows
    gap = 16
    colw = (CW - 2 * gap) // 3
    rowh = 196
    gx, gy = M, 492
    panels = [
        ("UKRAINE", "KYIV WARNS OF NEW GRID STRIKE",
         "Zelenskyy warns of a mass attack; Kyiv offers a ceasefire.",
         icon_bolt),
        ("CANADA", "TOP COURT UPHOLDS QUEBEC BAN",
         "Bill 21 stands for teachers, police and judges at work.",
         icon_scales),
        ("UNITED STATES", "STORM CUTS POWER TO 800,000",
         "Thanksgiving winds and floods hit the East Coast.", icon_storm),
        ("ELECTIONS", "TAIWAN VOTES; SPAIN POLLS SUNDAY",
         "Taiwan picks mayors as warplanes circle; Spain debates.",
         icon_ballot),
        ("KENYA", "CULT LEADER CONVICTED",
         "Mackenzie guilty; 123 Shakahola deaths.",
         icon_gavel),
    ]
    for i, (kicker, headline, deck, icon) in enumerate(panels):
        px = gx + (i % 3) * (colw + gap)
        py = gy + (i // 3) * (rowh + gap)
        draw_panel(draw, px, py, colw, rowh, kicker, headline, deck, icon)
    draw_numbers(draw, gx + 2 * (colw + gap), gy + rowh + gap, colw, rowh)

    # ---- footer
    rule(draw, M, 918, CW, width=2)
    text_block(draw, M, 930,
               "ALSO: UN warns hunger will worsen in 16 countries · EU summit "
               "ends with no deal on a €45bn Ukraine loan · Antarctic sea ice "
               "hits a record low · Duterte's ICC trial opens Monday",
               font(FONT, 17), CW, leading=22)
    centered(draw, W / 2, 992,
             "Drawn from reports of Friday 27 November 2026",
             font(FONT, 14), fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)
    return img


if __name__ == "__main__":
    build()
    print("wrote entry.png")
