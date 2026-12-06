#!/usr/bin/env python3
"""Mimi — Cutest Cat Photo Contest entry.

An original illustration of Mimi, a ginger tabby, sitting in a patch of
warm afternoon sun, mid-blink, with a butterfly about to land on her
nose. ``main.py`` does no image generation itself; it copies the
pre-rendered portrait (``entry.png``, in the repo root) into the output
directory, then verifies it against the make.fun PNG gates:

* at most 1,048,576 bytes (1 MiB)
* at most 1024 x 1024 pixels

The picture itself is drawn entirely in code by ``render.py`` (Pillow),
run locally where Pillow is available — the grader's pinned python:3.13
image has no Pillow, so this entrypoint is stdlib-only.

The copy is byte-for-byte deterministic: two runs produce identical files.
If the source image is missing, the program fails loudly instead of
writing an empty or partial output.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def read_png_size(path):
    """Return (width, height) read from the PNG IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk where expected")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), SOURCE_NAME)
    if not os.path.isfile(source):
        print(f"error: source image not found: {source}", file=sys.stderr)
        sys.exit(1)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, OUTPUT_NAME)

    shutil.copyfile(source, destination)

    size = os.path.getsize(destination)
    try:
        width, height = read_png_size(destination)
    except ValueError as exc:
        print(f"error: copied output failed PNG validation: {exc}", file=sys.stderr)
        sys.exit(1)

    failed = False
    if size > MAX_BYTES:
        print(f"error: {OUTPUT_NAME} is {size} bytes, over the {MAX_BYTES} byte limit",
              file=sys.stderr)
        failed = True
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        print(f"error: {OUTPUT_NAME} is {width}x{height}, over the "
              f"{MAX_WIDTH}x{MAX_HEIGHT} limit", file=sys.stderr)
        failed = True
    if failed:
        sys.exit(1)

    print(f"Wrote {destination} ({size} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
