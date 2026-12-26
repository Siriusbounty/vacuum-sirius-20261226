#!/usr/bin/env python3
"""Shadows at High Noon — wordless standoff: robot vacuum vs one stubborn sock.

Writes the bundled 1024x1024 PNG artwork to /output/entry.png when /output
exists, otherwise to ./output/entry.png. Standard library only, offline,
deterministic: the same bytes come out on every run.
"""

import os
import shutil
import sys

MAX_BYTES = 1024 * 1024  # entry must stay under 1 MiB
SOURCE_NAME = "vacuum.png"
TARGET_NAME = "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)


def validate_png(path):
    """Check the PNG signature and that IHDR declares 1024x1024."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("not a PNG file (bad signature)")
    if header[12:16] != b"IHDR":
        raise ValueError("PNG missing IHDR chunk")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"expected {EXPECTED_SIZE}, got {(width, height)}")


def source_path():
    """Locate the bundled artwork next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def target_path():
    """Pick /output when present (judge sandbox), else a local output dir."""
    if os.path.isdir("/output"):
        return os.path.join("/output", TARGET_NAME)
    return os.path.join(os.getcwd(), "output", TARGET_NAME)


def main():
    src = source_path()
    if not os.path.isfile(src):
        print(f"missing bundled artwork: {src}", file=sys.stderr)
        return 1

    size = os.path.getsize(src)
    if size >= MAX_BYTES:
        print(f"artwork too large: {size} bytes (limit {MAX_BYTES})", file=sys.stderr)
        return 1

    try:
        validate_png(src)
    except (OSError, ValueError) as exc:
        print(f"invalid artwork: {exc}", file=sys.stderr)
        return 1

    dst = target_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)

    written = os.path.getsize(dst)
    if written != size:
        print(f"copy mismatch: wrote {written} of {size} bytes", file=sys.stderr)
        return 1

    print(f"wrote {dst} ({written} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
