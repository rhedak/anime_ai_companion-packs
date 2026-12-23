"""The story pages' own pictures: the landing banner and the trailer covers. Needs Pillow and the macOS fonts of the thumbnail scripts.

    python3 stories-art/malfoid-pages/pictures.py

A new trailer needs its thumbnail.py and a line in TRAILERS.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
MEDIA = ROOT / "site/malfoid/media"
# The page's name of a cover: the folder of the trailer's thumbnail.py and the words in the file it writes.
TRAILERS = {"year1": ("malfoid-year1", "one"), "year2": ("malfoid-year2", "two"), "year3-4": ("malfoid-year4", "three-four")}

# The banner is the Year Four share picture's crop, without its lettering.
ball = Image.open(ROOT / "stories-src/malfoid-year4/scenes/ball-with-her.webp").convert("RGB").resize((1200, 900), Image.LANCZOS)
ball.crop((0, 190, 1200, 820)).save(MEDIA / "banner.jpg", quality=88)

with tempfile.TemporaryDirectory() as out:
    for name, (story, word) in TRAILERS.items():
        subprocess.run([sys.executable, str(ROOT / f"stories-art/{story}/trailer/thumbnail.py"), out], check=True)
        tall = Image.open(Path(out) / f"malfoid-year-{word}-thumbnail-tall.jpg")
        tall.resize((540, 960), Image.LANCZOS).save(MEDIA / f"trailer-{name}.jpg", quality=85)
