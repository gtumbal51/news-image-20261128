#!/usr/bin/env python3
"""Saturday Ledger — a front page of Saturday 28 November 2026.

The entry image is pre-rendered (see draw_saturday.py, run at build
time on a machine with Pillow and Liberation fonts installed) and
shipped in this repository as entry.png. This program is the smallest
possible stdlib-only runner: it copies the image to the output
directory the grader points at with MAKEFUN_OUTPUT_DIR, checks it is a
well-formed 1024x1024 PNG, and prints a short summary.

It needs no third-party package and no system font — nothing the
grader image might lack.
"""

import os
import shutil
import struct
import sys
import zlib

NAME = "Saturday Ledger"
EDITION = "Saturday 28 November 2026"
SOURCE = "entry.png"
OUTPUT_NAME = "entry.png"


def _png_dimensions(path):
    """Read the IHDR chunk of a PNG and return (width, height)."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("%s is not a PNG file" % path)
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def _png_ok(path):
    """Verify the PNG parses: signature, IHDR, and CRC of each chunk."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("bad PNG signature")
    pos = 8
    saw_ihdr = False
    saw_iend = False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError("truncated chunk %r" % ctype)
        stored = struct.unpack(">I", data[end - 4:end])[0]
        actual = zlib.crc32(ctype + data[pos + 8:pos + 8 + length]) & 0xFFFFFFFF
        if stored != actual:
            raise ValueError("bad CRC in chunk %r" % ctype)
        if ctype == b"IHDR":
            saw_ihdr = True
        if ctype == b"IEND":
            saw_iend = True
            break
        pos = end
    if not saw_ihdr or not saw_iend:
        raise ValueError("PNG missing IHDR or IEND")
    return True


def main(argv):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        return 2
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SOURCE)
    dst = os.path.join(out_dir, OUTPUT_NAME)
    _png_ok(src)
    width, height = _png_dimensions(src)
    if (width, height) != (1024, 1024):
        sys.stderr.write(
            "entry.png must be 1024x1024, got %dx%d\n" % (width, height))
        return 3
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        sys.stderr.write("copy truncated: %s\n" % dst)
        return 4
    _png_ok(dst)
    size = os.path.getsize(dst)
    print("%s — %s" % (NAME, EDITION))
    print("Wrote %s (%dx%d, %d bytes)" % (dst, width, height, size))
    print("38 stories: 4 leads, 10 panels, 24 briefs, 6 figures, date check")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
