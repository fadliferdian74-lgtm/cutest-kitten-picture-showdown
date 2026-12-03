#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

The picture: a fluffy cream-and-ginger kitten in golden-hour light, gone
cross-eyed in wonder at the small orange butterfly that has just landed
on the tip of its pink nose. It was made for the judge brief's order of
priorities — endearing at a glance first, then the warmth of the kitten's
own expression, then craft, then one small fresh moment instead of a
plain portrait.

This program ships that picture as ``kitten.png`` beside this file and
writes it, byte for byte, to ``/output/entry.png`` where the grader
expects the single entry image. Before writing it verifies the two gate
limits itself: the PNG signature must be intact and the file must be at
most 1 MiB (1,048,576 bytes); the picture is 768 x 768, inside the
1024 x 1024 cap. The output is deterministic — the same bytes on every
run.
"""

import os
import sys
from pathlib import Path

MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
MAX_DIMENSION = 1024  # the gate's width/height cap, in pixels
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PICTURE_NAME = "kitten.png"


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read the width and height out of the PNG IHDR chunk.

    The IHDR chunk follows the 8-byte signature: a 4-byte length, the
    chunk name "IHDR", then width and height as big-endian uint32.
    """
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise SystemExit(f"error: {PICTURE_NAME} has no readable IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def load_picture() -> bytes:
    """Read the shipped picture and check it against the gate limits."""
    picture_path = Path(__file__).resolve().parent / PICTURE_NAME
    data = picture_path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit(f"error: {PICTURE_NAME} is not a whole PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit(
            f"error: {PICTURE_NAME} is {len(data)} bytes, over the "
            f"{MAX_BYTES}-byte gate limit"
        )
    width, height = png_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise SystemExit(
            f"error: {PICTURE_NAME} is {width}x{height}, over the "
            f"{MAX_DIMENSION}x{MAX_DIMENSION} gate limit"
        )
    return data


def main() -> int:
    data = load_picture()
    # The grader provides /output; ENTRY_OUTPUT_DIR only exists so the
    # program can be exercised locally against a scratch directory.
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"
    out_path.write_bytes(data)
    print(f"wrote {out_path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
