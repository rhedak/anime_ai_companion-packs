"""Fit the drawn sheets (originals/sheet-<name>.jpg) to a 672 x 1152 sheet (the webcomic's shape, at 1.5 times its size),
as sheets/<name>-front.png, for story_art.py. Bellatrix is the webcomic's front view. Cho's and Harry's sheets are Year
Four's, copied into sheets/. A picture wider than the sheet is cropped at both sides; a narrower one is padded with its
own paper colour."""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 672, 1152
NAMES = ['umbridge', 'luna', 'ginny-14', 'neville-15', 'kreacher', 'sirius-home']
sources = {n: os.path.join(HERE, 'originals', f'sheet-{n}.jpg') for n in NAMES}
sources['bellatrix'] = os.path.join(HERE, '../../../malfoid-webcomic/bible/refs/bellatrix-front.png')
for name, source in sources.items():
    im = Image.open(source).convert('RGB')
    im = im.resize((round(im.width * H / im.height), H), Image.LANCZOS)
    edge = sorted(im.getpixel((0, y)) for y in range(0, H, 8))[len(range(0, H, 8)) // 2]
    out = Image.new('RGB', (W, H), edge)
    out.paste(im, ((W - im.width) // 2, 0))
    out.save(os.path.join(HERE, 'sheets', name + '-front.png'))
    print(name, im.width)
