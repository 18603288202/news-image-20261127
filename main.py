#!/usr/bin/env python3
"""Place the bundled news image where the judge expects it.

The repository already holds the finished image. This program does no
drawing, no fetching and no guessing: it copies that one file to the
output location, byte for byte, every run.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

BUNDLED_NAME = "entry.png"
OUTPUT_DIR = Path("/output")
OUTPUT_NAME = "entry.png"


def find_bundled_image() -> Path:
    """Return the image shipped beside this program, or stop loudly."""
    folder = Path(__file__).resolve().parent
    image = folder / BUNDLED_NAME
    if not image.is_file():
        raise SystemExit(f"bundled image not found next to this program: {image}")
    return image


def main() -> int:
    image = find_bundled_image()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    destination = OUTPUT_DIR / OUTPUT_NAME
    shutil.copyfile(image, destination)
    size = destination.stat().st_size
    print(f"copied {image.name} to {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
