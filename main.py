#!/usr/bin/env python3
"""One Image: The Penguin on the Night Shift at the Tiny Lighthouse.

Validates the bundled entry.png (PNG, 1024x1024, at most 1 MiB) and
copies it, byte for byte, to $MAKEFUN_OUTPUT_DIR/entry.png
(falling back to /output/entry.png). Standard library only.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
EXPECTED_SIZE = (1024, 1024)


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from the IHDR chunk of a PNG byte string."""
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def validate(source: Path) -> bytes:
    """Return the image bytes after checking format, size and dimensions."""
    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    size = png_dimensions(data)
    if size != EXPECTED_SIZE:
        raise ValueError(f"entry.png is {size[0]}x{size[1]}, expected 1024x1024")
    return data


def output_path() -> Path:
    """Destination: $MAKEFUN_OUTPUT_DIR/entry.png, else /output/entry.png."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.png"


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"missing {source}", file=sys.stderr)
        return 1
    try:
        data = validate(source)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.resolve() != source.resolve():
        shutil.copyfile(source, dest)

    written = dest.read_bytes()
    if written != data:
        print("output is not byte-identical to entry.png", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
