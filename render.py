#!/usr/bin/env python3
"""Render 'Mimi' — a cute ginger tabby cat sitting in warm afternoon sun.

Deterministic PIL illustration, 1024x1024, saved as entry.png next to this file.
Only PIL + stdlib are used.
"""
import math
import os
import random
from PIL import Image, ImageDraw, ImageFilter

SIZE = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette ---------------------------------------------------------------
SKY_TOP = (255, 214, 150)
SKY_BOTTOM = (255, 178, 120)
WALL = (250, 226, 190)
FLOOR = (214, 164, 110)
RUG = (232, 148, 132)
RUG_EDGE = (196, 110, 96)
GINGER = (232, 138, 62)
GINGER_DARK = (196, 104, 44)
GINGER_LIGHT = (248, 178, 110)
CREAM = (255, 240, 220)
STRIPE = (176, 88, 32)
PINK = (244, 150, 158)
NOSE = (226, 92, 110)
EYE_GREEN = (96, 140, 84)
EYE_DARK = (44, 34, 26)
WHISKER = (255, 250, 240)

rng = random.Random(20261206)


def ellipse(d, box, fill=None, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def draw_background(d, img):
    # vertical warm gradient sky
    for y in range(SIZE):
        t = y / SIZE
        r = int(SKY_TOP[0] + (SKY_BOTTOM[0] - SKY_TOP[0]) * t)
        g = int(SKY_TOP[1] + (SKY_BOTTOM[1] - SKY_TOP[1]) * t)
        b = int(SKY_TOP[2] + (SKY_BOTTOM[2] - SKY_TOP[2]) * t)
        d.line([(0, y), (SIZE, y)], fill=(r, g, b))
    # sun glow, top right (additive: transparent overlay, never darkens)
    glow = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([640, -140, 1160, 380], fill=(255, 226, 150, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    # soft sun disc
    d.ellipse([800, 30, 980, 210], fill=(255, 244, 200))
    d.ellipse([820, 50, 960, 190], fill=(255, 250, 225))
    # floor
    d.rectangle([0, 760, SIZE, SIZE], fill=FLOOR)
    d.rectangle([0, 760, SIZE, 772], fill=(190, 140, 92))
    # round woven rug
    ellipse(d, [180, 800, 844, 1000], fill=RUG)
    ellipse(d, [210, 822, 814, 978], outline=RUG_EDGE, width=6)
    ellipse(d, [250, 846, 774, 954], outline=(244, 178, 160), width=4)
    # window light beams
    beam = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon([(120, 0), (300, 0), (560, 1024), (300, 1024)], fill=(255, 240, 190, 46))
    bd.polygon([(420, 0), (540, 0), (760, 1024), (560, 1024)], fill=(255, 240, 190, 34))
    img.paste(Image.alpha_composite(img.convert("RGBA"), beam).convert("RGB"), (0, 0))
    # drifting dust motes in the light
    for _ in range(46):
        x = rng.randint(60, 900)
        y = rng.randint(60, 760)
        r = rng.randint(2, 5)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 246, 214))


def draw_butterfly(d, cx, cy, scale):
    # simple two-wing butterfly, soft orange, with a dark body
    w = 26 * scale
    h = 20 * scale
    for sgn in (-1, 1):
        pts = [(cx, cy),
               (cx + sgn * w, cy - h),
               (cx + sgn * w * 0.9, cy + h * 0.7)]
        d.polygon(pts, fill=(255, 170, 90), outline=(214, 110, 50))
    d.line([(cx, cy - 8 * scale), (cx, cy + 8 * scale)], fill=EYE_DARK, width=3)
    d.line([(cx, cy - 8 * scale), (cx - 5 * scale, cy - 16 * scale)], fill=EYE_DARK, width=2)
    d.line([(cx, cy - 8 * scale), (cx + 5 * scale, cy - 16 * scale)], fill=EYE_DARK, width=2)


def draw_cat(d):
    # tail curled up beside the body: smooth thick curve of overlapping discs
    tail_cx, tail_cy, tail_r = 660, 800, 150
    for i in range(41):
        ang = math.radians(200 + i * 3.4)  # sweep from low-left up to the right
        x = tail_cx + tail_r * math.cos(ang)
        y = tail_cy + tail_r * math.sin(ang) * 0.9
        r = 24 - i * 0.18
        d.ellipse([x - r, y - r, x + r, y + r], fill=GINGER)
    # darker tail tip
    tip_x = tail_cx + tail_r * math.cos(math.radians(200 + 40 * 3.4))
    tip_y = tail_cy + tail_r * math.sin(math.radians(200 + 40 * 3.4)) * 0.9
    d.ellipse([tip_x - 18, tip_y - 18, tip_x + 18, tip_y + 18], fill=GINGER_DARK)
    # body: plump sitting loaf
    ellipse(d, [330, 560, 694, 930], fill=GINGER)
    ellipse(d, [380, 600, 644, 900], fill=GINGER_LIGHT)
    # back stripes
    for y in range(600, 760, 42):
        d.arc([360, y - 40, 664, y + 90], start=200, end=340,
              fill=STRIPE, width=14)
    # chest patch
    ellipse(d, [430, 640, 594, 880], fill=CREAM)
    # front paws tucked together
    ellipse(d, [420, 850, 500, 930], fill=GINGER_LIGHT)
    ellipse(d, [524, 850, 604, 930], fill=GINGER_LIGHT)
    d.line([(462, 862), (462, 920)], fill=STRIPE, width=4)
    d.line([(562, 862), (562, 920)], fill=STRIPE, width=4)
    # pink toe beans peeking
    for px in (448, 470, 554, 576):
        d.ellipse([px - 7, 900, px + 7, 916], fill=PINK)
    # ears
    d.polygon([(392, 420), (420, 268), (500, 380)], fill=GINGER)
    d.polygon([(632, 420), (604, 268), (524, 380)], fill=GINGER)
    d.polygon([(412, 392), (428, 306), (478, 366)], fill=PINK)
    d.polygon([(612, 392), (596, 306), (546, 366)], fill=PINK)
    # head
    ellipse(d, [368, 330, 656, 600], fill=GINGER)
    ellipse(d, [396, 356, 628, 580], fill=GINGER_LIGHT)
    # forehead stripes
    for x0 in (452, 492, 532):
        d.line([(x0, 352), (x0 + 8, 408)], fill=STRIPE, width=10)
    # cheek stripes
    d.line([(388, 470), (432, 482)], fill=STRIPE, width=8)
    d.line([(636, 470), (592, 482)], fill=STRIPE, width=8)
    # eyes: big, round, green, looking slightly up at the butterfly
    for ex in (452, 572):
        ellipse(d, [ex - 42, 428, ex + 42, 512], fill=(255, 255, 255))
        ellipse(d, [ex - 26, 440, ex + 26, 500], fill=EYE_GREEN)
        ellipse(d, [ex - 13, 450, ex + 13, 490], fill=EYE_DARK)
        d.ellipse([ex - 18, 446, ex - 4, 462], fill=(255, 255, 255))
        d.arc([ex - 46, 424, ex + 46, 516], start=180, end=360, fill=EYE_DARK, width=4)
    # blush
    d.ellipse([392, 512, 440, 540], fill=(250, 170, 160))
    d.ellipse([584, 512, 632, 540], fill=(250, 170, 160))
    # nose + mouth
    d.polygon([(500, 520), (524, 520), (512, 538)], fill=NOSE)
    d.arc([478, 536, 512, 566], start=0, end=180, fill=EYE_DARK, width=4)
    d.arc([512, 536, 546, 566], start=0, end=180, fill=EYE_DARK, width=4)
    # whiskers
    for wy, tilt in ((500, -14), (520, 0), (540, 14)):
        d.line([(380, wy), (470, wy + tilt)], fill=WHISKER, width=3)
        d.line([(644, wy), (554, wy + tilt)], fill=WHISKER, width=3)
    # little bell collar
    d.arc([420, 560, 604, 660], start=20, end=160, fill=(214, 60, 60), width=14)
    d.ellipse([496, 620, 528, 652], fill=(255, 210, 90), outline=(200, 150, 40), width=3)
    d.line([(512, 636), (512, 644)], fill=EYE_DARK, width=3)


def draw_foreground(d):
    # a small yarn ball at the cat's side
    ellipse(d, [700, 880, 800, 980], fill=(216, 90, 120))
    d.arc([700, 880, 800, 980], start=20, end=160, fill=(170, 50, 80), width=4)
    d.arc([706, 896, 794, 964], start=200, end=340, fill=(170, 50, 80), width=4)
    d.line([(700, 930), (660, 950)], fill=(170, 50, 80), width=4)
    # name tag in the corner, with a tiny drawn heart (default font has no glyph)
    d.rounded_rectangle([36, 936, 250, 992], radius=18, fill=(255, 250, 240))
    d.text((52, 950), "Mimi", fill=(196, 104, 44))
    hx, hy = 150, 962
    d.ellipse([hx - 12, hy - 6, hx, hy + 6], fill=NOSE)
    d.ellipse([hx, hy - 6, hx + 12, hy + 6], fill=NOSE)
    d.polygon([(hx - 11, hy + 2), (hx + 11, hy + 2), (hx, hy + 16)], fill=NOSE)


def main():
    img = Image.new("RGB", (SIZE, SIZE), SKY_TOP)
    d = ImageDraw.Draw(img, "RGBA")
    draw_background(d, img)
    d = ImageDraw.Draw(img, "RGBA")
    draw_butterfly(d, 780, 300, 1.0)
    draw_butterfly(d, 210, 220, 0.7)
    draw_cat(d)
    draw_foreground(d)
    # gentle vignette to warm the edges
    vig = Image.new("L", (SIZE, SIZE), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse([-180, -180, SIZE + 180, SIZE + 180], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(140))
    warm = Image.new("RGB", (SIZE, SIZE), (255, 190, 120))
    img = Image.composite(img, Image.blend(img, warm, 0.18), vig)
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
