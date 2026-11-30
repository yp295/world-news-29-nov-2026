#!/usr/bin/env python3
"""World news of Sunday 29 November 2026, summed up in one image.

Entry for the make.fun bounty "news-image-20261129".

The image itself lives next to this file as news.png (1024x1024,
under 1 MiB, drawn in vector style with Pillow from 43 verified
stories of 29 November 2026). This program only copies it,
byte-for-byte, to the output the grader reads.

It runs with no network, standard library only, and is fully
deterministic: two runs write identical bytes.

Usage (outside the grader's container):
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

Inside the grader's container the output directory is /output.
"""

import hashlib
import os
import shutil
import sys

SOURCE_NAME = "news.png"
TARGET_NAME = "entry.png"

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def fail(message):
    print(f"main.py: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)

    if not os.path.isfile(source):
        fail(f"{SOURCE_NAME} not found next to main.py")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, TARGET_NAME)

    with open(source, "rb") as fh:
        source_bytes = fh.read()

    if len(source_bytes) > MAX_BYTES:
        fail(f"{SOURCE_NAME} is {len(source_bytes)} bytes, "
             f"over the {MAX_BYTES} byte limit")

    # The PNG header carries the dimensions: bytes 16-24 are width
    # and height as big-endian uint32 (after the 8-byte signature and
    # the 8-byte IHDR length/type). Refuse anything oversized.
    if len(source_bytes) < 24 or source_bytes[:8] != b"\x89PNG\r\n\x1a\n":
        fail(f"{SOURCE_NAME} is not a PNG file")
    width = int.from_bytes(source_bytes[16:20], "big")
    height = int.from_bytes(source_bytes[20:24], "big")
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        fail(f"{SOURCE_NAME} is {width}x{height}, over "
             f"{MAX_WIDTH}x{MAX_HEIGHT}")

    shutil.copyfile(source, target)

    # Verify the copy is byte-for-byte identical to the source.
    with open(target, "rb") as fh:
        target_bytes = fh.read()

    if source_bytes != target_bytes:
        fail("copy mismatch: output differs from news.png")

    digest = hashlib.sha256(target_bytes).hexdigest()
    print(f"wrote {target} ({len(target_bytes)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
