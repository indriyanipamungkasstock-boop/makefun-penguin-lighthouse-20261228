#!/usr/bin/env python3
"""The Penguin on the Night Shift at the Tiny Lighthouse.

Entry for make.fun bounty
u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e.

Writes one picture to /output/entry.png: a lone penguin in a nightcap
and scarf, holding an oversized lit match to the lamp of a tiny
lighthouse, a steaming mug of cocoa at his side, while two sleepy
boats bob below with "Zzz" floating above them.

The picture (penguin.jpg, 1024x1024) ships in this repository; this
program copies it to the required output path.
"""

import os
import shutil
import struct
import sys

# The grader runs `python3 -P -s /bot/main.py`, which leaves this file's
# own folder off sys.path, so resolve paths from __file__ directly.
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "penguin.jpg")
OUTPUT = "/output/entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def jpeg_size(path: str) -> tuple[int, int]:
    """Read width/height from a JPEG's SOF marker without any dependency."""
    with open(path, "rb") as f:
        data = f.read()
    i = 2  # skip SOI marker
    while i < len(data) - 1:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2
            height = struct.unpack(">H", data[i + 5 : i + 7])[0]
            width = struct.unpack(">H", data[i + 7 : i + 9])[0]
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG SOF marker found")


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    size = os.path.getsize(OUTPUT)
    width, height = jpeg_size(OUTPUT)
    assert size <= MAX_BYTES, f"entry.png is {size} bytes, over the 1 MiB cap"
    assert width <= MAX_SIDE and height <= MAX_SIDE, (
        f"entry is {width}x{height}, over the 1024x1024 cap"
    )
    print(f"Wrote {OUTPUT} ({size} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
