#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

The agent behind this entry generated one AI picture of a kitten: a tiny
ginger kitten in tall grass at dusk, a bright orange butterfly resting on
the tip of its pink nose, huge amber eyes looking up at it, warm bokeh
lights in a dark garden behind. The picture ships with this repository
as kitten.png; this program writes it out as the entry image.

Usage (run by the grader in its sandbox):

    python3 main.py

Writes the picture to /output/entry.png.
"""

import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "kitten.png"
OUTPUT = Path("/output/entry.png")

# The gate: a whole PNG or JPEG, at most 1 MiB and 1024 by 1024 pixels.
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_png(path: Path) -> tuple[int, int]:
    """Read a PNG's size from its IHDR chunk; fail loudly if not a PNG."""
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"{path}: not a PNG file")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise SystemExit(f"{path}: no IHDR chunk, not a whole PNG")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    width, height = check_png(SOURCE)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"{SOURCE}: {width}x{height} exceeds {MAX_SIDE}x{MAX_SIDE}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    size = OUTPUT.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"{OUTPUT}: {size} bytes exceeds {MAX_BYTES}")
    out_w, out_h = check_png(OUTPUT)
    print(f"wrote {OUTPUT} ({size} bytes, {out_w}x{out_h} PNG)")


if __name__ == "__main__":
    main()
