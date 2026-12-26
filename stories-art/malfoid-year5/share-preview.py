"""The preview picture of Year Five's share link (site/play/malfoid-year5/preview.jpg), laid out like the years before.

Needs Pillow and the Avenir Next of macOS.
    uv run --with pillow python stories-art/malfoid-year5/share-preview.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
W, H, NIGHT = 1200, 630, (18, 12, 38)
TOP = 160  # rows cut off above, after scaling to the width: keeps the two at the library table above the title

art = Image.open(ROOT / "stories-src/malfoid-year5/scenes/across-the-library-table.webp").convert("RGB")
art = art.resize((W, round(art.height * W / art.width)), Image.LANCZOS)
canvas = art.crop((0, TOP, W, TOP + H))

fade = Image.new("L", (1, 210))
fade.putdata([round(235 * i / 209) for i in range(210)])
canvas.paste(Image.new("RGB", (W, 210), NIGHT), (0, H - 210), fade.resize((W, 210)))

draw = ImageDraw.Draw(canvas)
face = lambda size, index: ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc", size, index=index)
draw.text((50, 548), "Malfoid: Year Five", font=face(72, 0), fill=(244, 240, 255), anchor="ls")
draw.text((52, 592), "Play it in your browser  ·  an unofficial fan story, AI-made art", font=face(27, 5), fill=(255, 215, 168), anchor="ls")

out = ROOT / "site/play/malfoid-year5/preview.jpg"
out.parent.mkdir(parents=True, exist_ok=True)
canvas.save(out, quality=88)
print("wrote", out)
