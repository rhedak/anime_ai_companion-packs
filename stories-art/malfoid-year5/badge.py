"""Draconia's prefect badge: paste the same little silver badge onto each of her sprites. It always starts from Year
Four's sprites, so her face and figure stay exactly theirs and running it again changes nothing. python3 badge.py"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, '../../stories-src/malfoid-year4/sprites/draconia')
OUT = os.path.join(HERE, '../../stories-src/malfoid-year5/sprites/draconia')
AT, SIZE, SCALE = (299, 399), (19, 22), 8   # centre and size on the 560 x 960 sprite

w, h = SIZE[0] * SCALE, SIZE[1] * SCALE
big = Image.new('RGBA', (w, h), (0, 0, 0, 0))
d = ImageDraw.Draw(big)
shield = [(0.04, 0.04), (0.96, 0.04), (0.96, 0.58), (0.5, 0.98), (0.04, 0.58)]
d.polygon([(x * w, y * h) for x, y in shield], fill=(205, 212, 220, 255), outline=(45, 52, 66, 255), width=SCALE)
d.line([(0.14 * w, 0.14 * h), (0.14 * w, 0.54 * h)], fill=(245, 248, 252, 255), width=SCALE)   # the light on its edge
font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', int(h * 0.7))
d.text((w / 2, h * 0.43), 'P', font=font, fill=(30, 62, 48, 255), anchor='mm')
badge = big.resize(SIZE, Image.LANCZOS)

for name in sorted(os.listdir(SOURCE)):
    im = Image.open(os.path.join(SOURCE, name)).convert('RGBA')
    im.alpha_composite(badge, (AT[0] - SIZE[0] // 2, AT[1] - SIZE[1] // 2))
    im.save(os.path.join(OUT, name), quality=95, alpha_quality=100, method=6)
    print(name)
