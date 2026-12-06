#!/usr/bin/env python3
"""Entry point for the Cutest Cat Photo Contest.

Copies the illustration shipped in this repository (entry.png) to
/output/entry.png and verifies the output is a valid PNG.

Standard library only — the grading sandbox has no third-party packages.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Return (width, height) of a PNG by parsing its IHDR chunk."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file (bad signature)")
    if header[12:16] != b"IHDR":
        raise ValueError("not a PNG file (missing IHDR chunk)")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print(f"error: {SOURCE} not found", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    if sha256_file(SOURCE) != sha256_file(OUTPUT):
        print("error: output differs from entry.png after copy", file=sys.stderr)
        return 1
    width, height = read_png_size(OUTPUT)
    size = os.path.getsize(OUTPUT)
    if (width, height) != (1024, 1024):
        print(f"error: output is {width}x{height}, expected 1024x1024",
              file=sys.stderr)
        return 1
    if size > 1_048_576:
        print(f"error: output is {size} bytes, over the 1 MiB limit",
              file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT}: valid PNG {width}x{height}, {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
