#!/usr/bin/env python3
"""news-image-20261203 entry program.

Copies the pre-rendered broadsheet (entry.png, built from index.html in
this repository) to /output/entry.png, validating the PNG signature,
dimensions and size first, then prints the sha256 of the written file.

Standard library only. No network access. Deterministic: both runs write
the same bytes.
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(data):
    """Return (width, height) from a PNG header, or raise ValueError."""
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file: bad signature")
    if len(data) < 24:
        raise ValueError("not a PNG file: too short for IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if width <= 0 or height <= 0:
        raise ValueError("invalid PNG dimensions: %d x %d" % (width, height))
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()

    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png too large: %d bytes (max %d)"
                         % (len(data), MAX_BYTES))

    width, height = read_png_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise SystemExit("entry.png too large: %dx%d (max %dx%d)"
                         % (width, height, MAX_DIMENSION, MAX_DIMENSION))

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as f:
        f.write(data)

    # Verify the write: re-read the output and confirm it matches byte for
    # byte, so a partial or failed write can never pass silently.
    with open(dst, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("verification failed: /output/entry.png differs "
                         "from entry.png after writing")

    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%dx%d, %d bytes, verified)" % (dst, width, height,
                                                    len(data)))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
