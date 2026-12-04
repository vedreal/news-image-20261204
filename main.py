#!/usr/bin/env python3
"""news-image-20261204 entry: copy the rendered entry.png to the output
directory. The image (960x960 PNG, drawn by make-image.py in this repo)
sums up Friday 4 December 2026: Bitcoin's crash to its lowest since
August 2024, Kyiv's day of mourning, the Senate grilling of Nvidia's
chief, and the US jobs report due that day. Deterministic: the same
bytes are copied on every run, and no network is used.
"""
import os
import shutil
import struct
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1048576
MAX_SIDE = 1024


def check_png(path):
    """Refuse to copy a picture past the gate's limits, naming the reason
    on stderr (the gate checks the whole file besides, so this is only
    a local early warning, not a promise)."""
    size = os.path.getsize(path)
    problems = []
    if size > MAX_BYTES:
        problems.append("entry.png is %d bytes (max %d)" % (size, MAX_BYTES))
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        problems.append("entry.png is not a PNG")
    else:
        w, h = struct.unpack(">II", head[16:24])
        if w > MAX_SIDE or h > MAX_SIDE:
            problems.append("entry.png is %dx%d pixels (max %dx%d)"
                            % (w, h, MAX_SIDE, MAX_SIDE))
    return problems


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    problems = check_png(SRC)
    for p in problems:
        print("main.py: " + p, file=sys.stderr)
    if problems:
        sys.exit(1)
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
