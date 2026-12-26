#!/usr/bin/env python3
"""Wordless Standoff — entry writer.

The picture is the duel of shadows: a small round robot vacuum and
one lone striped sock face off on a living-room rug, while their
giant cowboy-hatted shadows duel across the wall above them.

Deterministic and offline: standard library only, no network, no
input. Copies the bundled square illustration (vacuum.png, next to
this file) to /output/entry.png when /output exists, otherwise to
./output/entry.png relative to this file.
"""

import shutil
from pathlib import Path

MAX_BYTES = 1024 * 1024  # gate: entry image must stay under 1 MiB


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "vacuum.png"
    if not source.is_file():
        raise FileNotFoundError(f"missing bundled image: {source}")
    size = source.stat().st_size
    if size >= MAX_BYTES:
        raise ValueError(f"bundled image too large: {size} bytes")
    output_dir = Path("/output") if Path("/output").is_dir() else here / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
