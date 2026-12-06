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


def validate_png(path):
    """Check a PNG before it is used; exit with a clear error if bad.

    Verifies the file exists, stays under the 1 MiB cap, carries a real
    PNG signature and IHDR chunk, is exactly 1024x1024, and that every
    chunk parses cleanly to a terminating IEND with matching CRCs — so a
    truncated or corrupted file is rejected instead of being shipped.
    Returns (size, (width, height)) on success.
    """
    import zlib

    if not path.is_file():
        raise SystemExit("missing source image: %s" % path)
    size = path.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB cap" % size)
    dims = png_dimensions(path)
    if dims is None:
        raise SystemExit("entry.png is not a readable PNG file")
    if dims != (1024, 1024):
        raise SystemExit("entry.png is %dx%d, expected 1024x1024" % dims)
    with open(path, "rb") as handle:
        data = handle.read()
    pos = 8
    saw_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            raise SystemExit("entry.png is truncated mid-chunk")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise SystemExit("entry.png is truncated inside %s chunk" % ctype.decode("latin-1"))
        crc_stored = struct.unpack(">I", data[end - 4:end])[0]
        crc_actual = zlib.crc32(ctype)
        crc_actual = zlib.crc32(data[pos + 8:end - 4], crc_actual)
        if crc_actual != crc_stored:
            raise SystemExit("entry.png has a bad CRC in %s chunk" % ctype.decode("latin-1"))
        pos = end
        if ctype == b"IEND":
            saw_iend = True
            break
    if not saw_iend:
        raise SystemExit("entry.png has no terminating IEND chunk")
    if pos != len(data):
        raise SystemExit("entry.png has trailing bytes after IEND")
    return size, dims


def main():
    size, dims = validate_png(SOURCE)
    out_dir = pick_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    target.chmod(0o644)

    if target.stat().st_size != size:
        raise SystemExit("copied entry.png changed size mid-copy")
    print("wrote %s (%d bytes, %dx%d PNG)" % (target, size, dims[0], dims[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
