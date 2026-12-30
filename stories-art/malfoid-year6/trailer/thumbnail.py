"""The trailer's cover pictures: one tall (TikTok, Shorts, Reels) and one wide (YouTube, X), from the library scene with Harry and
Draconia (nothing from the end of the year).

Needs Pillow and the Avenir Next of macOS.
    python3 stories-art/malfoid-year6/trailer/thumbnail.py [folder to write to, default ~/Downloads]
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ART = Path(__file__).resolve().parent.parent / "originals/scene-shared-margin.jpg"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Downloads"
WHITE, GOLD, NIGHT = (255, 255, 255), (255, 215, 168), (18, 12, 38)


def font(size, heavy=True):
    return ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc", size, index=8 if heavy else 2)


def cover(im, w, h, x=0.5):
    """The picture filling w x h, cut off evenly top and bottom and around the share x across."""
    scale = max(w / im.width, h / im.height)
    big = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    left = min(max(round(big.width * x - w / 2), 0), big.width - w)
    top = (big.height - h) // 2
    return big.crop((left, top, left + w, top + h))


def ramp(w, h, start, end, across=False):
    """A mask that goes from opacity start to end, downwards or across."""
    n = w if across else h
    line = Image.new("L", (n, 1))
    line.putdata([round(start + (end - start) * i / max(n - 1, 1)) for i in range(n)])
    return line.resize((w, h)) if across else line.rotate(-90, expand=True).resize((w, h))


def shade(canvas, box, start, end, across=False):
    w, h = box[2] - box[0], box[3] - box[1]
    canvas.paste(Image.new("RGB", (w, h), NIGHT), box[:2], ramp(w, h, start, end, across))


def words(canvas, lines, xy, anchor):
    """Lines of (text, font, colour, gap below), each with a dark outline and a soft shadow."""
    x, y = xy
    shadow = Image.new("L", canvas.size, 0)
    places = []
    for text, face, colour, gap in lines:
        places.append(((x, y), text, face, colour))
        ImageDraw.Draw(shadow).text((x, y + 6), text, font=face, fill=210, anchor=anchor, stroke_width=face.size // 9, stroke_fill=210)
        y += face.size + gap
    canvas.paste(Image.new("RGB", canvas.size, NIGHT), (0, 0), shadow.filter(ImageFilter.GaussianBlur(12)))
    draw = ImageDraw.Draw(canvas)
    for place, text, face, colour in places:
        draw.text(place, text, font=face, fill=colour, anchor=anchor, stroke_width=max(face.size // 16, 2), stroke_fill=NIGHT)


def badge(canvas, text, face, centre=None, left=None, middle=0):
    """The hook: dark lettering on a gold plate, so it is read before the small print."""
    draw = ImageDraw.Draw(canvas)
    wide_ = draw.textlength(text, font=face)
    pad, high = face.size * 0.55, face.size * 1.65
    x = left if left is not None else centre - wide_ / 2 - pad
    draw.rounded_rectangle((x, middle - high / 2, x + wide_ + 2 * pad, middle + high / 2), radius=high / 2, fill=GOLD, outline=NIGHT, width=4)
    draw.text((x + pad, middle), text, font=face, fill=NIGHT, anchor="lm")


def tall(art):
    # TikTok's cover and grid show only the middle 3:4 (y 240 to 1680), so every word stays between 290 and 1640.
    w, h = 1080, 1920
    canvas = ImageEnhance.Brightness(cover(art, w, h).filter(ImageFilter.GaussianBlur(40))).enhance(0.4)
    front = cover(art, w, 1120, x=0.5)
    soft = Image.new("L", front.size, 255)
    soft.paste(ramp(w, 140, 0, 255), (0, 0))
    soft.paste(ramp(w, 130, 255, 0), (0, front.height - 130))
    canvas.paste(front, (0, 300), soft)
    shade(canvas, (0, 1160, w, h), 0, 242)
    words(canvas, [("WHAT IF MALFOY", font(100), WHITE, 4), ("WERE A GIRL?", font(100), WHITE, 0)], (w // 2, 390), "ms")
    words(canvas, [("Malfoid: Year Six", font(88), GOLD, 0)], (w // 2, 1390), "ms")
    badge(canvas, "An Interactive Visual Novel", font(54), centre=w // 2, middle=1478)
    words(canvas, [("Play it free in your browser", font(46, False), WHITE, 14),
                   ("Unofficial fan story · made with AI", font(30, False), (215, 208, 240), 0)], (w // 2, 1578), "ms")
    return canvas


def wide(art):
    w, h = 1280, 720
    canvas = ImageEnhance.Brightness(cover(art, w, h).filter(ImageFilter.GaussianBlur(30))).enhance(0.45)
    front = art.resize((960, 720), Image.LANCZOS)
    soft = Image.new("L", front.size, 255)
    soft.paste(ramp(300, h, 0, 255, across=True), (0, 0))
    canvas.paste(front, (w - front.width + 120, 0), soft)  # moved right, so the words clear the faces
    shade(canvas, (0, 0, 700, h), 215, 0, across=True)
    words(canvas, [("WHAT IF", font(78), WHITE, 4), ("MALFOY WERE", font(78), WHITE, 4), ("A GIRL?", font(78), WHITE, 0)], (48, 170), "ls")
    words(canvas, [("Malfoid: Year Six", font(56), GOLD, 0)], (48, 470), "ls")
    badge(canvas, "An Interactive Visual Novel", font(32), left=48, middle=533)
    words(canvas, [("Play it free in your browser", font(30, False), WHITE, 0)], (48, 622), "ls")
    words(canvas, [("Unofficial fan story · made with AI", font(22, False), (215, 208, 240), 0)], (48, 682), "ls")
    return canvas


art = Image.open(ART).convert("RGB")
for name, picture in (("tall", tall(art)), ("wide", wide(art))):
    path = OUT / f"malfoid-year-six-thumbnail-{name}.jpg"
    picture.save(path, quality=93, subsampling=0)
    print("wrote", path)
