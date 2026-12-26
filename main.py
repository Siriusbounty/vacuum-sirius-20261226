#!/usr/bin/env python3
"""Shadows at High Noon — wordless standoff entry for make.fun.

A giant shadow duel plays out on a sunlit wall: the robot vacuum's
shadow squares off against a lone sock's shadow like two gunslingers
at high noon, while the real vacuum and sock sit tiny on the carpet
below. The artwork ships beside this script as vacuum.png; running
the script validates it and copies it to the entry output location.

Deterministic and offline: Python standard library only, no network,
no randomness, no timestamps in the output bytes.
"""

import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024  # entry image must stay under 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def check_png_header(path: Path) -> str | None:
    """Return an error message unless path is a 1024x1024 PNG, else None."""
    with path.open("rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        return "artwork is not a PNG (bad signature)"
    if header[12:16] != b"IHDR":
        return "artwork PNG is missing its IHDR chunk"
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return f"artwork is {width}x{height}, expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
    return None


def output_path() -> Path:
    """Return /output/entry.png when /output exists, else ./output/entry.png."""
    if Path("/output").is_dir():
        return Path("/output/entry.png")
    return Path.cwd() / "output" / "entry.png"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "vacuum.png"
    if not source.is_file():
        print(f"error: missing artwork next to script: {source}", file=sys.stderr)
        return 1

    size = source.stat().st_size
    if size >= MAX_BYTES:
        print(f"error: artwork is {size} bytes, must be under {MAX_BYTES}", file=sys.stderr)
        return 1

    problem = check_png_header(source)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
