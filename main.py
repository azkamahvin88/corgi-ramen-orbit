#!/usr/bin/env python3
"""One Noodle in Orbit.

Writes the entry picture (1024x1024 JPEG, under 1 MiB) to
/output/entry.png, or to $OUTPUT_PATH when set.

The frame: a blissful corgi astronaut floats diagonally in zero
gravity before one huge round window over Earth, eyes squeezed shut,
tongue out, slurping a single very long ramen noodle that loops
around its helmet like a playful orbit before reaching its mouth.
One paw grips wooden chopsticks, the other reaches for a large red
instant-ramen cup while egg, shrimp, narutomaki and green onions
drift out of it in a slow spiral. Giant corgi face, noodle cup and
Earth all read at thumbnail size.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "art.jpg"
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
