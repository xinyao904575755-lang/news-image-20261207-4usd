#!/usr/bin/env python3
"""Write the pre-rendered front page to the output directory.

The newspaper image (entry.png) is rendered at build time by render.py
and committed in this repository next to this script. This program only
copies that file to the place the harness expects it. It uses nothing but
the Python standard library, needs no network, and needs no fonts.

The output directory is taken from MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR,
then OUTPUT_PATH, and finally defaults to /output.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576


def pick_output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR", "OUTPUT_PATH"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def png_dimensions(path):
    """Return (width, height) from a PNG's IHDR chunk, or None."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if header[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    out_dir = pick_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    target.chmod(0o644)

    size = target.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB cap" % size)
    dims = png_dimensions(target)
    if dims is None:
        raise SystemExit("entry.png is not a readable PNG file")
    if dims != (1024, 1024):
        raise SystemExit("entry.png is %dx%d, expected 1024x1024" % dims)
    print("wrote %s (%d bytes, %dx%d PNG)" % (target, size, dims[0], dims[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
