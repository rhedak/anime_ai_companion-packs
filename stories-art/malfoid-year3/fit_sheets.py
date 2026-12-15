"""Fit the drawn sheets (originals/sheet-<name>.jpg, 9:16) to the webcomic's sheet size (448 x 768, white),
as sheets/<name>-front.png, so story_art.py treats them like the Year One sheets."""
import glob, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
for src in [os.path.join(HERE,'originals','sheet-lupin-adult.jpg'), os.path.join(HERE,'originals','sheet-sirius-adult.jpg')]:
    name = os.path.basename(src)[len('sheet-'):-len('.jpg')]
    im = Image.open(src).convert('RGB')
    im = im.resize((round(im.width * 768 / im.height), 768), Image.LANCZOS)
    edge = sorted(im.getpixel((0, y)) for y in range(0, 768, 8))[len(range(0, 768, 8)) // 2]
    out = Image.new('RGB', (448, 768), edge)  # the drawing's own paper colour, so the cut-out sees one background
    out.paste(im, ((448 - im.width) // 2, 0))
    out.save(os.path.join(HERE, 'sheets', name + '-front.png'))
    print(name)
