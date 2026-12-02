#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown entry.

The kitten picture shipped with this repository (kitten.png, an
AI-generated image made for this competition) is written to the
grader's output directory as entry.png.

The sandbox gives the program no network, so the picture is bundled
in the repository itself and this program simply delivers it.
"""

import os
import shutil
import struct
from pathlib import Path

# Gate caps from the competition rules: a whole PNG or JPEG, at most
# 1 MiB and 1024 by 1024 pixels.
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_dimensions(path: Path) -> tuple[int, int]:
    """Read width and height from a PNG's IHDR chunk (stdlib only)."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "kitten.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    size = target.stat().st_size
    width, height = png_dimensions(target)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png too large: {size} bytes")
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit(f"entry.png too big: {width}x{height}")
    print(f"wrote {target} ({size} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
