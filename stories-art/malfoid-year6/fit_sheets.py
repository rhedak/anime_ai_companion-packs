"""Fit the drawn sheets (originals/sheet-<name>.jpg) to a 672 x 1152 sheet for story_art.py.
Narcissa uses the webcomic's existing front sheet."""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, 'sheets'), exist_ok=True)
W, H = 672, 1152
sources = {
    'narcissa': os.path.join(HERE, '../../../malfoid-webcomic/bible/refs/narcissa-front.png'),
}
slughorn = os.path.join(HERE, 'originals', 'sheet-slughorn.jpg')
if os.path.exists(slughorn):
    sources['slughorn'] = slughorn

for name, source in sources.items():
    im = Image.open(source).convert('RGB')
    im = im.resize((round(im.width * H / im.height), H), Image.LANCZOS)
    edge = sorted(im.getpixel((0, y)) for y in range(0, H, 8))[len(range(0, H, 8)) // 2]
    out = Image.new('RGB', (W, H), edge)
    out.paste(im, ((W - im.width) // 2, 0))
    out.save(os.path.join(HERE, 'sheets', name + '-front.png'))
    print(name, im.width)
