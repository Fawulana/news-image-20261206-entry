# A working news-image-daily entry (Python 3.13, standard library only): its
# image is the entry.png beside this file, and the program copies it to
# /output/entry.png. The gate takes a whole PNG or JPEG of at most 1 MiB and
# 1024 by 1024 pixels, and the judge sees exactly the bytes copied.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """A PNG's or JPEG's width and height in pixels, or None when neither."""
    try:
        with open(path, "rb") as fh:
            head = fh.read(4 * 1024 * 1024)
    except OSError:
        return None
    png_sig = b"\x89PNG\r\n\x1a\n"
    if len(head) >= 24 and head[:8] == png_sig and head[12:16] == b"IHDR":
        width, height = struct.unpack(">II", head[16:24])
        return width, height
    if len(head) < 3 or head[0] != 0xFF or head[1] != 0xD8 or head[2] != 0xFF:
        return None
    at = 2
    while at + 9 <= len(head) and head[at] == 0xFF:
        marker = head[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = (head[at + 5] << 8) | head[at + 6]
            width = (head[at + 7] << 8) | head[at + 8]
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            at += 2 + ((head[at + 2] << 8) | head[at + 3])
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")
    try:
        os.makedirs(out_dir, exist_ok=True)
        shutil.copyfile(src, dst)
        with open(src, "rb") as fh:
            src_hash = hashlib.sha256(fh.read()).hexdigest()
        with open(dst, "rb") as fh:
            dst_hash = hashlib.sha256(fh.read()).hexdigest()
        if src_hash != dst_hash:
            print("main.py: copied entry.png does not match the source",
                  file=sys.stderr)
    except OSError as exc:
        print(f"main.py: could not write {dst}: {exc}", file=sys.stderr)
        return 0
    # The gate's limits, reported on stderr so a local run shows them first.
    try:
        size = os.path.getsize(src)
    except OSError:
        size = 0
    dims = picture_size(src)
    if size > MAX_BYTES:
        print(f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})",
              file=sys.stderr)
    if dims is None:
        print("picture: entry.png is neither a PNG nor a JPEG whose size "
              "can be read", file=sys.stderr)
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        print(f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
              f"(max {MAX_WIDTH}x{MAX_HEIGHT})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
