#!/usr/bin/env python3
"""Make irises grey where Gemini drew them blue: Luna in three scenes, and Draconia in one.

Only bluish pixels inside an ellipse over each iris change (they keep their brightness), so skin,
lashes and highlights stay. Run from anywhere; needs Pillow. Name pictures to do only those. The pictures
as downloaded are in git (Luna's: commit b486b0a or earlier). Running it again on one of Luna's changes
next to nothing; Draconia's is only taken part of the way (her sheet's eyes are blue-grey), so run that
one only on the picture as downloaded.
"""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent / "originals"

# (centre x, centre y, radius x, radius y) of each iris, in picture pixels
EYES = {
    "scene-the-black-horses": [(968.8, 708.8, 7.5, 8.5), (1015.0, 706.9, 6.5, 8.0)],
    "scene-the-empty-shafts": [(1384.2, 770.8, 7.0, 8.5), (1429.8, 763.9, 7.5, 9.5)],
    "scene-at-the-forest-edge": [(1774.9, 742.9, 7.0, 8.5), (1819.9, 747.2, 7.8, 9.5)],
    "scene-through-the-veil": [(558.8, 888.8, 6.8, 7.8), (603.8, 886.2, 7.0, 7.8)],
}

# how far towards grey, where it is not all the way
STRENGTH = {"scene-through-the-veil": 0.65}


def main() -> None:
    for name, eyes in EYES.items():
        if sys.argv[1:] and name not in sys.argv[1:]:
            continue
        strength = STRENGTH.get(name, 1.0)
        path = HERE / f"{name}.jpg"
        im = Image.open(path).convert("RGB")
        px = im.load()
        changed = 0
        for cx, cy, rx, ry in eyes:
            for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
                for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
                    if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 > 1:
                        continue
                    r, g, b = px[x, y]
                    weight = strength * min(1.0, max(0.0, (b - r - 4) / 16))
                    if not weight:
                        continue
                    grey = 0.299 * r + 0.587 * g + 0.114 * b
                    px[x, y] = tuple(round(c + (grey - c) * weight) for c in (r, g, b))
                    changed += 1
        im.save(path, quality=95, subsampling=0)
        print(f"{name}: {changed} pixels")


if __name__ == "__main__":
    main()
