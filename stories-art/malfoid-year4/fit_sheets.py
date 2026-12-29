"""Fit the drawn sheets (originals/sheet-<name>.jpg) to a 672 x 1152 sheet (the webcomic's shape, at 1.5 times its size),
as sheets/<name>-front.png, for story_art.py. Pettigrew is the front view of the webcomic's sheet. A picture wider than
the sheet (2:3) is cropped at both sides; a narrower one is padded with its own paper colour."""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 672, 1152
NAMES = ['draconia-14', 'harry-14', 'hermione-14', 'ron-14', 'draconia-gown', 'hermione-gown', 'parvati-gown', 'cho-gown', 'ginny-gown',
         'cedric', 'cho', 'moody', 'voldemort-risen']
sources = {n: os.path.join(HERE, 'originals', f'sheet-{n}.jpg') for n in NAMES}
sources['pettigrew'] = os.path.join(HERE, '../../../malfoid-webcomic/bible/refs/pettigrew-front.png')
for name, source in sources.items():
    im = Image.open(source).convert('RGB')
    if name == 'pettigrew':
        im = im.crop((0, 0, 460, im.height))
    im = im.resize((round(im.width * H / im.height), H), Image.LANCZOS)
    edge = sorted(im.getpixel((0, y)) for y in range(0, H, 8))[len(range(0, H, 8)) // 2]
    out = Image.new('RGB', (W, H), edge)
    out.paste(im, ((W - im.width) // 2, 0))
    out.save(os.path.join(HERE, 'sheets', name + '-front.png'))
    print(name, im.width)
