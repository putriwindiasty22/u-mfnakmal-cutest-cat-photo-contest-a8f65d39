#!/usr/bin/env python3
"""Mimi — Cutest Cat Photo Contest entry (render step).

Draws an original cute cat portrait entirely in code (Pillow only, no
network, no external files) and writes ``entry.png`` next to this script
(the repo root).

This file is NOT the graded entrypoint: the grader's pinned python:3.13
image has no Pillow, so ``main.py`` (stdlib-only) just delivers the
pre-rendered ``entry.png`` that this script produces. Run this script
locally, where Pillow is available, whenever the picture changes.

The picture: Mimi, a ginger tabby, sitting in a patch of warm afternoon
sun, mid-blink, with a butterfly about to land on her nose. Warm colours,
big expressive eyes, whiskers, soft background — charm first.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFilter

SIZE = 1024


# --- palette (warm, soft) -------------------------------------------------
SKY_TOP = (255, 214, 165)      # warm peach
SKY_MID = (255, 233, 196)      # cream
SKY_BOT = (255, 248, 225)      # pale cream
SUN = (255, 196, 110)
FLOOR = (244, 214, 178)
FUR = (232, 145, 70)           # ginger
FUR_DARK = (205, 118, 48)      # darker ginger stripes
FUR_LIGHT = (250, 198, 138)    # muzzle / chest cream
EAR_PINK = (244, 150, 160)
NOSE_PINK = (232, 110, 125)
EYE_GREEN = (88, 140, 84)
EYE_DARK = (42, 66, 38)
MOUTH = (150, 90, 70)
WHISKER = (120, 95, 80)
BLUSH = (245, 150, 130)
BUTTERFLY = (126, 160, 220)
INK = (74, 52, 40)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vertical_gradient(size, top, mid, bottom):
    img = Image.new("RGB", (size, size))
    px = img.load()
    half = size // 2
    for y in range(size):
        if y < half:
            c = lerp(top, mid, y / half)
        else:
            c = lerp(mid, bottom, (y - half) / (size - half))
        for x in range(size):
            px[x, y] = c
    return img


def soft_circle(draw, cx, cy, r, fill):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)


def draw_background(img):
    d = ImageDraw.Draw(img, "RGBA")
    # sun glow, top right
    glow = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r, alpha in ((330, 26), (260, 34), (190, 44), (120, 56)):
        gd.ellipse([812 - r, 150 - r, 812 + r, 150 + r],
                   fill=SUN + (alpha,))
    glow = glow.filter(ImageFilter.GaussianBlur(40))
    img.paste(glow, (0, 0), glow)
    d = ImageDraw.Draw(img, "RGBA")

    # soft sunbeams
    for x0, x1 in ((60, 210), (300, 400), (640, 730), (880, 1000)):
        d.polygon([(x0, 0), (x1, 0), (x1 - 160, SIZE), (x0 - 160, SIZE)],
                  fill=(255, 255, 255, 14))

    # floor
    d.rectangle([0, 800, SIZE, SIZE], fill=FLOOR)
    d.ellipse([-80, 780, SIZE + 80, 830], fill=(238, 203, 164))

    # polka dots on the wall, very faint
    for (x, y, r) in ((120, 240, 14), (905, 330, 11), (80, 560, 12),
                      (950, 620, 14), (230, 120, 10), (700, 90, 12)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 46))

    # little hearts floating in the sunbeam
    for (x, y, s, a) in ((150, 180, 13, 60), (880, 480, 11, 55),
                         (120, 430, 9, 50)):
        heart(d, x, y, s, (235, 120, 120, a))

    # tiny daisies on the sunny floor, to ground the scene
    for (x, y) in ((140, 940), (884, 956)):
        daisy(d, x, y, 16)


def daisy(d, cx, cy, r):
    """A small white daisy with a yellow centre."""
    for k in range(5):
        ang = math.radians(k * 72 - 90)
        px = cx + int(math.cos(ang) * r * 0.75)
        py = cy + int(math.sin(ang) * r * 0.75)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=(255, 255, 255, 235))
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(250, 205, 80, 240))


def heart(d, cx, cy, s, fill):
    """Small heart centred at (cx, cy), size s."""
    d.ellipse([cx - s, cy - s, cx, cy + s * 0.4], fill=fill)
    d.ellipse([cx, cy - s, cx + s, cy + s * 0.4], fill=fill)
    d.polygon([(cx - s, cy), (cx + s, cy), (cx, cy + s * 1.3)], fill=fill)


def draw_butterfly(d, cx, cy, s, flap=0.9):
    """A small blue butterfly, wings half open, hovering by the nose."""
    # body
    d.ellipse([cx - 3, cy - 14, cx + 3, cy + 14], fill=INK)
    # antennae
    d.line([(cx - 2, cy - 12), (cx - 12, cy - 28)], fill=INK, width=2)
    d.line([(cx + 2, cy - 12), (cx + 12, cy - 28)], fill=INK, width=2)
    d.ellipse([cx - 14, cy - 30, cx - 10, cy - 26], fill=INK)
    d.ellipse([cx + 10, cy - 30, cx + 14, cy - 26], fill=INK)
    # wings (two-tone, with a white spot)
    for sign in (-1, 1):
        x0 = cx + sign * 4
        x1 = cx + sign * int(46 * s)
        y0 = cy - int(26 * s)
        y1 = cy + int(18 * s)
        wing = [x0, y0, x1, y0 + 8, x1 - 4, y1, x0, y1 - 6]
        d.polygon(wing, fill=BUTTERFLY)
        d.polygon([x0, y0 + 6, x1 - 6, y0 + 10, x1 - 10, y1 - 2, x0, y1 - 8],
                  fill=(170, 196, 235))
        sx0, sx1 = sorted((x0 + sign * 14, x0 + sign * 26))
        d.ellipse([sx0, y0 + 4, sx1, y0 + 16],
                  fill=(255, 255, 255))


def draw_cat(img):
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = 512, 520          # face centre
    r = 300                    # face radius

    # --- tail curling in from the right ----------------------------------
    tail_pts = [(818, 892), (880, 860), (918, 800), (928, 730), (906, 668)]
    d.line(tail_pts, fill=FUR, width=48, joint="curve")
    # tail tip (lighter)
    d.ellipse([884, 640, 930, 686], fill=FUR_LIGHT)
    # stripes across the tail
    for (x0, y0, x1, y1) in ((866, 828, 906, 862), (890, 770, 932, 798),
                             (896, 704, 938, 734)):
        d.line([(x0, y0), (x1, y1)], fill=FUR_DARK, width=7)

    # --- body / chest ------------------------------------------------------
    d.ellipse([300, 700, 724, 1010], fill=FUR)
    d.ellipse([400, 690, 624, 1010], fill=FUR_LIGHT)  # cream chest

    # --- ears --------------------------------------------------------------
    for sign in (-1, 1):
        ex = cx + sign * 200
        d.polygon([(ex - 118, cy - 190), (ex + 118, cy - 190),
                   (ex + sign * 30, cy - 380)], fill=FUR)
        d.polygon([(ex - 66, cy - 210), (ex + 66, cy - 210),
                   (ex + sign * 18, cy - 330)], fill=EAR_PINK)

    # --- head --------------------------------------------------------------
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=FUR)

    # forehead tabby stripes
    for i, (w, h, dy) in enumerate(((46, 90, -238), (30, 76, -246),
                                    (46, 90, -238))):
        x = cx + (i - 1) * 84
        d.rounded_rectangle([x - w // 2, cy + dy, x + w // 2, cy + dy + h],
                            radius=16, fill=FUR_DARK)
    # cheek stripes
    for sign in (-1, 1):
        for j, (dx, dy, ang) in enumerate(((238, -40, 30), (246, 30, 55),
                                           (228, 96, 80))):
            x = cx + sign * dx
            y = cy + dy
            d.line([(x, y), (x + sign * 34, y + 18)], fill=FUR_DARK, width=10)

    # muzzle
    d.ellipse([cx - 150, cy + 90, cx + 150, cy + 250], fill=FUR_LIGHT)
    d.ellipse([cx - 96, cy + 120, cx + 96, cy + 236], fill=(252, 214, 168))

    # --- eyes: big, round, mid-blink of delight ---------------------------
    for sign in (-1, 1):
        ex = cx + sign * 128
        ey = cy - 52
        # white
        d.ellipse([ex - 66, ey - 76, ex + 66, ey + 76], fill=(255, 255, 255))
        # iris
        d.ellipse([ex - 52, ey - 60, ex + 52, ey + 60], fill=EYE_GREEN)
        # pupil (vertical slit, wide with joy)
        d.ellipse([ex - 20, ey - 52, ex + 20, ey + 52], fill=EYE_DARK)
        # sparkle highlights
        d.ellipse([ex - 40, ey - 52, ex - 8, ey - 20], fill=(255, 255, 255))
        d.ellipse([ex + 18, ey + 22, ex + 34, ey + 38], fill=(255, 255, 255))
        # upper lash line
        d.arc([ex - 66, ey - 76, ex + 66, ey + 76], start=200, end=340,
              fill=INK, width=7)

    # blush
    for sign in (-1, 1):
        bx = cx + sign * 208
        d.ellipse([bx - 42, cy + 96, bx + 42, cy + 136], fill=BLUSH + (110,))

    # --- nose + mouth -------------------------------------------------------
    d.polygon([(cx - 34, cy + 118), (cx + 34, cy + 118), (cx, cy + 152)],
              fill=NOSE_PINK)
    d.arc([cx - 52, cy + 148, cx, cy + 208], start=10, end=170,
          fill=MOUTH, width=6)
    d.arc([cx, cy + 148, cx + 52, cy + 208], start=10, end=170,
          fill=MOUTH, width=6)
    # tiny tongue peeking out, mid-blep
    d.rounded_rectangle([cx - 16, cy + 196, cx + 16, cy + 232], radius=14,
                        fill=(240, 140, 150))

    # --- whiskers -----------------------------------------------------------
    for sign in (-1, 1):
        for dy, tilt in ((-40, -26), (0, 0), (40, 26)):
            x0 = cx + sign * 150
            y0 = cy + 150 + dy
            x1 = cx + sign * 268
            y1 = y0 + tilt
            d.line([(x0, y0), (x1, y1)], fill=WHISKER + (200,), width=4)

    # --- front paws ---------------------------------------------------------
    for sign in (-1, 1):
        px = cx + sign * 130
        d.ellipse([px - 74, 880, px + 74, 986], fill=FUR)
        d.ellipse([px - 58, 892, px + 58, 962], fill=FUR_LIGHT)
        for k in range(2):
            lx = px - 20 + k * 40
            d.line([(lx, 930), (lx, 960)], fill=FUR_DARK, width=4)

    # butterfly hovering just off her muzzle, about to land on her nose
    draw_butterfly(d, 330, 695, 0.85)


def draw_caption(img):
    """A small warm caption, part of the picture's charm."""
    d = ImageDraw.Draw(img, "RGBA")
    try:
        from PIL import ImageFont
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
        small = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
    except Exception:
        font = ImageFont.load_default()
        small = font
    text = "Mimi, my cat"
    sub = "sunbathing, butterfly-watching"
    for f, t, y in ((font, text, 26), (small, sub, 66)):
        w = d.textlength(t, font=f)
        d.text(((SIZE - w) / 2, y), t, font=f, fill=(150, 95, 55, 235))


def main():
    img = vertical_gradient(SIZE, SKY_TOP, SKY_MID, SKY_BOT)
    draw_background(img)
    draw_cat(img)
    draw_caption(img)

    # gentle warm vignette
    vignette = Image.new("L", (SIZE, SIZE), 0)
    vd = ImageDraw.Draw(vignette)
    vd.ellipse([-160, -160, SIZE + 160, SIZE + 160], fill=255)
    vignette = vignette.filter(ImageFilter.GaussianBlur(120))
    warm = Image.new("RGB", (SIZE, SIZE), (255, 226, 180))
    img = Image.composite(img, warm, vignette)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
