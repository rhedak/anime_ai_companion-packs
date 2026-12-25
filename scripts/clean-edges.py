#!/usr/bin/env python3
"""Takes what is left of the white or magenta background out of finished sprites, without cutting into them.

    python3 scripts/clean-edges.py                               look only: what would change, for every sprite that needs it
    python3 scripts/clean-edges.py --sheet review.png            the same, and a before/after picture of the most changed spots
    python3 scripts/clean-edges.py stories-src/malfoid-year3 --write        clean these files in place (--write needs a path)
    python3 scripts/clean-edges.py packs-src/risa-tennis --out /tmp/cleaned  write the cleaned files somewhere else

Give it files or folders; with none it takes stories-src/ and packs-src/. It picks the background from the path (see `key_for`);
--key says it yourself. Nothing is written without --write or --out. Needs numpy, scipy and Pillow.

How it stays off the drawing
  White. An edge pixel is a mix of the figure and the paper: colour = a * figure + (1 - a) * paper. Trimming such a pixel cuts the
  outline and keeping it leaves a pale dash, so neither is done: the figure's own colour is read from the outline just inside, and the
  pixel gets that colour at the opacity `a` that gives the same picture on paper as before. Only pixels reached from the outside, going
  uphill to the outline and at most REACH pixels deep, can change. White parts of the figure (socks, collars, white hair) look like
  paper, so anything pale and thick, or pale among other pale things, is left as it is: a doubtful pixel stays.
  Magenta. The shape of those cut-outs is right and only the colour is stained, sometimes far into the hair. The stain is taken out of
  the colour and the opacity is kept, except where a pixel is mostly background.
  Passes. A further pass still finds paper the one before left, so a picture gets passes until one changes nothing that can be seen,
  all in memory, and is written once. On white, a further pass may only touch what still looks like bare paper (PAPER): a full one would
  go on to eat into white hair and fingertips, and never come to an end. So do not clean a picture in a second run.
"""
import argparse
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parent.parent
WHITE, MAGENTA = (255, 255, 255), (255, 0, 255)
PASSES = 12      # a stop in case the passes do not end (white sprites need up to 5, magenta ones 2)
PAPER = 18       # on white, after the first pass, only pixels this close to the paper (colour distance) may change
REACH = 3        # how deep into the outline a white fringe can go, in pixels
CLEAR = 8        # opacity (of 255) up to which a pixel counts as background
SOLID = 242      # opacity from which it counts as figure
FIT = 24.0       # how far a pixel may be from the mix that explains it (colour distance)
LIGHT = 150      # closer to the paper than this is a light colour, which could be mistaken for paper
BAND = 28        # how deep a magenta stain is followed, fading out over the second half
STILL_MAGENTA = ("risa-tennis", "risa-green-coat")  # packs whose stills were cut from magenta and kept a stain
ENOUGH = 40      # fewer changed pixels than this are not worth saving a picture again for
BOX = np.ones((3, 3), bool)
AROUND = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def key_for(path):
    """The background this file was cut from, or None when there is nothing to clean (the packs' PROCESS.md says which is which)."""
    p = Path(path).resolve().as_posix()
    if "/stories-src/" in p:
        return "white" if "/sprites/" in p else None
    m = re.search(r"/packs-src/([^/]+)/([^/]+)\.webp$", p)
    if not m:
        return None
    pack, name = m.groups()
    if name.startswith("activity-"):
        return None if pack == "franzi-casual" else "magenta"  # hers was filmed on green
    return "magenta" if pack in STILL_MAGENTA else None


# --- small helpers ----------------------------------------------------------------------------------------------------

def grow(m, n=1):
    return ndi.binary_dilation(m, BOX, iterations=n)


def shrink(m, n=1):
    return ndi.binary_erosion(m, BOX, iterations=n, border_value=1)


def patches(m, pad=0):
    """Each connected patch as (window, patch inside that window); the window has `pad` pixels to spare on every side."""
    lab, _ = ndi.label(m, BOX)
    for i, s in enumerate(ndi.find_objects(lab), 1):
        w = tuple(slice(max(0, q.start - pad), q.stop + pad) for q in s)
        yield w, lab[w] == i


def nearest(m):
    """For every pixel, the (rows, columns) of the closest pixel in m."""
    return tuple(ndi.distance_transform_edt(~m, return_distances=False, return_indices=True))


def around(y, x, r):
    return slice(max(0, y - r), y + r + 1), slice(max(0, x - r), x + r + 1)


def explain(seen, figure, paper):
    """How much of `figure` over `paper` gives the colour `seen`, and how far off that mix is."""
    v = figure - paper
    a = ((seen - paper) * v).sum(-1) / np.maximum((v * v).sum(-1), 1)
    return a, np.linalg.norm(seen - (paper + a[..., None] * v), axis=-1)


def join(colour, alpha):
    return np.dstack([np.clip(colour + .5, 0, 255), np.clip(alpha * 255 + .5, 0, 255)]).astype(np.uint8)


# --- white ------------------------------------------------------------------------------------------------------------

def clean_white(rgba):
    paper = np.array(WHITE, np.float32)
    colour, a8 = rgba[..., :3].astype(np.float32), rgba[..., 3]
    alpha = a8.astype(np.float32) / 255
    h, w = alpha.shape
    unit = h * w / (560 * 960)  # patch sizes below are for a story sprite
    seen = colour * alpha[..., None] + paper * (1 - alpha[..., None])  # the picture as it was on paper
    far = np.linalg.norm(seen - paper, axis=2)                         # 0 is paper, 441 is black
    outside, solid = a8 <= CLEAR, a8 >= SOLID

    # 1. Small holes an earlier cut made in pale skin or cloth: closed, with the picture as it was on paper. A real gap has an outline.
    holes = np.zeros((h, w), bool)
    for win, m in patches(~solid, 2):
        if m.sum() > 24 * unit or not (a8[win][m] < 128).any():
            continue
        ring = grow(m) & ~m
        r = far[win][ring]
        if solid[win][ring].mean() > .9 and np.median(r) < 90 and np.percentile(r, 85) < 150:
            holes[win] |= m
    if holes.any():
        src = nearest(solid | (holes & (alpha > .35)))
        colour[holes] = seen[src][holes]
        alpha[holes] = 1
        seen[holes] = colour[holes]
        far[holes] = np.linalg.norm(seen[holes] - paper, axis=1)
        outside, solid = outside & ~holes, solid | holes
    new_colour, new_alpha = colour.copy(), alpha.copy()

    # 2. What is pale: parts of the figure, or paper left between strands. Paper is a small patch near the outside with a dark rim.
    pale = (alpha > .5) & (far < 45)
    thick = grow(shrink(pale & solid)) & pale
    pale_figure = (thick & solid).sum() > .07 * (alpha > .5).sum()  # white hair: no patch of white is taken for paper
    kept_gap = np.zeros((h, w), bool)  # small openings in a light part (a silver cane): not an outside to clean from
    for win, m in patches(outside, 4):
        if m.sum() <= 60 * unit:
            r = far[win][grow(m, 3) & ~m & solid[win]]
            if len(r) and np.median(r) < (200 if m.sum() <= 12 * unit else 170):
                kept_gap[win] |= m
    near = grow(outside & ~kept_gap, 5)
    pocket = np.zeros((h, w), bool)
    if not pale_figure:
        for win, m in patches(pale, 10):
            n, d = m.sum(), np.median(far[win][m])
            if not (near[win] & m).any() or not ((n <= 150 * unit and d <= 12) or (n <= 70 * unit and d <= 26)):
                continue
            first = grow(m)
            rim = far[win][grow(first) & ~first & (alpha[win] > .5)]
            beside = shrink(solid[win] & ~(pale[win] & ~thick[win])) & (ndi.distance_transform_edt(~m) <= 10) & ~m
            light = (far[win][beside] < LIGHT).sum() / max(1, beside.sum())
            if (len(rim) == 0 or np.percentile(rim, 30) >= 130) and light < .25:
                pocket[win] |= m
    lab, n = ndi.label(alpha > .1, BOX)  # pale crumbs that float beside the figure, or hang on it by a faint thread
    if n:
        figure = np.bincount(lab[lab > 0]).argmax()
        for win, m in patches((alpha > .03) & (lab != figure)):
            if m.sum() <= 150 * unit and (near[win] & m).any() and np.percentile(np.linalg.norm(colour[win][m] - paper, axis=1), 30) < 90:
                pocket[win] |= m
    new_alpha[pocket] = 0
    keep = thick & ~pocket
    keep |= grow(keep) & (alpha > .3) & (far < 60) & ~pocket
    keep |= holes
    source = (outside & ~kept_gap) | pocket
    depth = ndi.distance_transform_edt(~source)
    # the shaded tip of a collar, a lock beside white hair: light, and joined to a white part a few pixels on
    keep |= ndi.binary_dilation(keep, BOX, iterations=6, mask=(far < 190) & (alpha > .9) & (depth > 1.5) & ~pocket)

    # 3. The fringe: from the outside inwards, only uphill (away from the paper colour), so it stops at the outline.
    hill = np.where(outside | pocket, 0, far)
    high = np.pad(hill, 1)
    front, fringe = source, np.zeros((h, w), bool)
    for _ in range(REACH):
        edge, step = np.pad(front, 1), np.zeros((h, w), bool)
        for dy, dx in AROUND:
            win = slice(1 + dy, h + 1 + dy), slice(1 + dx, w + 1 + dx)
            step |= edge[win] & (hill >= high[win] - 4)
        front = step & ~outside & ~pocket & ~fringe & ~keep
        fringe |= front

    # One-pixel slits of paper between two strands, where they open into the fringe.
    slit = np.zeros((h, w), bool)
    if not pale_figure:
        for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
            for n in (1, 2):
                p = np.pad(hill, n)
                one = p[n + dy * n:n + dy * n + h, n + dx * n:n + dx * n + w]
                two = p[n - dy * n:n - dy * n + h, n - dx * n:n - dx * n + w]
                slit |= hill < .62 * np.minimum(one, two)
        slit &= (hill > 0) & (hill < 230) & (seen.max(2) - seen.min(2) < 40) & grow(outside & ~kept_gap, 8) & ~keep
        slit = ndi.binary_propagation(grow(source | fringe) & slit, BOX, mask=slit)
        for win, m in patches(slit, 2):
            if hill[win][m].min() >= 60 or m.sum() > 40 * unit or (grow(m, 2) & keep[win]).any():
                slit[win] &= ~m
        slit &= ~fringe

    # Each fringe pixel takes the colour of the outline above it, if that is solid, further in, and explains the pixel.
    py, px = np.nonzero(fringe)
    y, x = py, px
    for _ in range(REACH):
        by, bx, best = y, x, hill[y, x]
        for dy, dx in AROUND:
            yy, xx = np.clip(y + dy, 0, h - 1), np.clip(x + dx, 0, w - 1)
            up = hill[yy, xx] > best
            by, bx, best = np.where(up, yy, by), np.where(up, xx, bx), np.where(up, hill[yy, xx], best)
        y, x = by, bx
    figure = solid & ~pocket
    body = grow(shrink(figure)) & figure
    a, off = explain(seen[py, px], colour[y, x], paper)
    on_body = body[y, x]
    ok = on_body & (depth[y, x] > depth[py, px] + .4) & (off < FIT) & (a < .97) & (a <= alpha[py, px] + .02)
    new_alpha[py[ok], px[ok]] = np.clip(a[ok], 0, 1)
    new_colour[py[ok], px[ok]] = colour[y[ok], x[ok]]

    # 4. Strands too thin to have a clean pixel of their own: the colour comes from the hair nearby. Not beside light things.
    pool, inner = shrink(figure, 3) & (far > 40), shrink(figure)

    def beside_light(yy, xx):
        if pale_figure and hill[yy, xx] < LIGHT:
            return True  # as likely a strand of her white hair
        win = around(yy, xx, 10)
        return (far[win][inner[win]] < LIGHT).sum() > .35 * inner[win].sum()

    sy, sx = np.nonzero(slit)
    for yy, xx in zip(np.r_[py[~on_body], sy], np.r_[px[~on_body], sx]):
        if beside_light(yy, xx):
            continue
        win = around(yy, xx, 14)
        if pool[win].sum() < 12:
            win = around(yy, xx, 28)
        if pool[win].sum() < 12:
            continue
        c = colour[win][pool[win]]
        c = c[::len(c) // 400 + 1] if len(c) > 400 else c
        a, off = explain(seen[yy, xx][None], c, paper)
        if off.min() > FIT:
            continue
        good = np.nonzero(off <= off.min() + 6)[0]
        pick = good[np.argsort(a[good])[len(good) // 2]]
        if a[pick] < .97 and a[pick] <= alpha[yy, xx] + .02:
            new_alpha[yy, xx] = max(a[pick], 0)
            new_colour[yy, xx] = c[pick]

    # 5. Pale crumbs on a dark outline that nothing above explained: the nearest solid colour, as strong as they are dark.
    if pool.any():
        src = nearest(pool)
        crumbs = (fringe | slit) & (np.abs(new_alpha - alpha) <= .004) & (hill > 0) & (hill < 120) & ~keep
        for yy, xx in zip(*np.nonzero(crumbs)):
            c = colour[src[0][yy, xx], src[1][yy, xx]]
            strong = np.linalg.norm(c - paper)
            if strong >= LIGHT and not beside_light(yy, xx):
                new_alpha[yy, xx] = min(alpha[yy, xx], hill[yy, xx] / strong)
                new_colour[yy, xx] = c
    new_alpha[outside] = 0
    return join(new_colour, new_alpha)


# --- magenta ----------------------------------------------------------------------------------------------------------

def red_hair(rgba):
    """Red hair is the hard case, as magenta on it is only a bluer red. Returns how blue her red is away from every edge (blue over
    green, as a share of red over green), or None when the figure has no large red part."""
    c = rgba[..., :3].astype(np.float32)
    rg, bg = c[..., 0] - c[..., 1], c[..., 2] - c[..., 1]
    solid = rgba[..., 3] >= SOLID
    red = solid & (rg > 45) & (bg < .62 * rg) & (bg > -.15 * rg) & (c[..., 1] < 120)
    deep = red & (ndi.distance_transform_edt(rgba[..., 3] > CLEAR) > 10)
    if red.sum() <= .03 * solid.sum() or deep.sum() <= 500:
        return None
    return float(np.clip(np.percentile((bg / np.maximum(rg, 1))[deep], 55), 0, .35))


def clean_magenta(rgba, hair="measure", specks=True):
    """`hair` is what red_hair() says; an activity passes one value for all its pictures, so the colour does not flicker.
    `specks` clears pale specks from the hair; off for swimming, where they are drops of water."""
    hair = red_hair(rgba) if hair == "measure" else hair
    colour, alpha = rgba[..., :3].astype(np.float32), rgba[..., 3].astype(np.float32) / 255
    r, g, b = colour[..., 0], colour[..., 1], colour[..., 2]
    unit = alpha.size / (940 * 1070)
    outside, solid = rgba[..., 3] <= CLEAR, rgba[..., 3] >= SOLID
    dist = ndi.distance_transform_edt(~outside)
    rg, bg = r - g, b - g
    red = solid & (rg > 45) & (bg < .62 * rg) & (bg > -.15 * rg) & (g < 120)

    # The share of magenta in each pixel: against her own red in the hair, against grey elsewhere (skin has none by this measure).
    share = (np.minimum(r, b) - g) / 255 - .02
    reddish = np.zeros_like(outside)
    if hair is not None:
        reddish = (rg > 25) & (g < 135) & (bg <= rg * 1.02)
        share = np.where(reddish, (bg - hair * rg) / (255 * (1 - hair)), share)
    share = np.clip(share, 0, 1) * ~outside * np.clip((BAND - dist) / (BAND * .5), 0, 1)
    share[share < .012] = 0
    rest = np.maximum(1 - share, .25)
    new = np.clip(np.dstack([(r - share * 255) / rest, g / rest, (b - share * 255) / rest]), 0, 255)
    new_alpha = alpha.copy()

    # A strong stain leaves little to work with: lean on the closest clean colour of the same thing, and fade what is mostly background.
    clean = solid & (share < .04) & (dist > 1.5)
    if clean.any():
        close = colour[nearest(clean)]
        if hair is not None and (clean & red).any():
            close = np.where(reddish[..., None], colour[nearest(clean & red)], close)
        lean = np.clip((share - .14) / .16, 0, 1)[..., None]
        new = new * (1 - lean) + close * lean
        heavy = (share > .33) & (dist < 14)
        new[heavy] = close[heavy]
        new_alpha[heavy] *= np.clip((.8 - share[heavy]) / .47, 0, 1)

    # Pale specks in the hair near its edge, where the cut-out had turned pink into grey.
    if hair is not None and specks:
        is_hair = (alpha > .5) & (new[..., 0] - new[..., 1] > 45) & (new[..., 1] < 120)
        source = is_hair & (dist > 1.5) & (share < .1)
        speck = ((alpha > .3) & (new.min(2) > 85) & (new[..., 2] <= new[..., 0] + 6)
                 & ((new.max(2) - new.min(2) < 60) | (np.minimum(r, b) - g > 25)) & ~((r > 190) & (g > 140) & (r - b > 25)))
        if source.any():
            src = nearest(source)
            for win, m in patches(speck, 2):
                ring = grow(m) & ~m & (alpha[win] > .3)
                if m.sum() <= 140 * unit and not shrink(m).any() and dist[win][m].min() <= 8 and ring.any() and is_hair[win][ring].mean() >= .65:
                    new[win][m] = new[src[0][win][m], src[1][win][m]]
    return join(new, new_alpha)


# --- files ------------------------------------------------------------------------------------------------------------

def load(path):
    return np.asarray(Image.open(path).convert("RGBA"))


def save(rgba, path, lossless, quality):
    """Lossless files stay lossless. In a lossy one the colour runs on a little under the transparent part, or it would bleed into the edge."""
    if lossless:
        Image.fromarray(rgba).save(path, "WEBP", lossless=True, quality=80, method=4)
        return
    clear = rgba[..., 3] == 0
    if clear.any() and not clear.all():
        d, src = ndi.distance_transform_edt(clear, return_indices=True)
        run = clear & (d <= 8)
        rgba = rgba.copy()
        rgba[..., :3][run] = rgba[..., :3][tuple(src)][run]
    Image.fromarray(rgba).save(path, "WEBP", quality=quality, alpha_quality=100, method=4, exact=True)


def is_lossless(path):
    with open(path, "rb") as f:
        head = f.read(16)
    return head[8:16] == b"WEBPVP8L"


def repeat(clean, rgba, may_change=None):
    """`clean` applied until a pass changes nothing that can be seen. `may_change(picture)` limits where the passes after the first act."""
    rgba = clean(rgba)
    for _ in range(PASSES - 1):
        after = clean(rgba)
        if may_change:
            after = np.where(may_change(rgba)[..., None], after, rgba)
        if not (changed(rgba, after) > 24).any():
            break
        rgba = after
    return rgba


def bare_paper(rgba):
    """Where the picture on white is all but white."""
    a = rgba[..., 3:] / 255
    return np.linalg.norm((rgba[..., :3] - np.array(WHITE, float)) * a, axis=2) < PAPER


def base_of(path):
    """neutral.webp for neutral-blink.webp and neutral-talk2.webp: the picture they share everything but the face with."""
    m = re.fullmatch(r"(?!activity-)(.+)-(?:blink|talk\d+)", path.stem)
    base = path.with_name(m.group(1) + path.suffix) if m else None
    return base if base and base.exists() else None


class Cleaner:
    def __init__(self, key):
        self.key, self.hair, self.last = key, {}, (None, None, None)

    def key_of(self, path):
        return key_for(path) if self.key == "auto" else self.key

    def hair_of(self, path):
        """One hair colour for a whole activity (from up to nine of its pictures), and for a still with its blink and talk pictures."""
        m = re.fullmatch(r"(activity-.+?)(?:-talk)?-\d+", path.stem)
        group = path.with_name(m.group(1)) if m else base_of(path) or path
        if group not in self.hair:
            files = sorted(p for p in path.parent.glob(m.group(1) + "-*" + path.suffix) if "-talk-" not in p.name) if m else [group]
            found = [v for v in (red_hair(load(p)) for p in (files or [path])[::len(files) // 9 + 1]) if v is not None]
            self.hair[group] = float(np.median(found)) if found else None
        return self.hair[group]

    def one(self, path, rgba):
        if self.key_of(path) == "white":
            return repeat(clean_white, rgba, bare_paper)
        hair, specks = self.hair_of(path), "swimming" not in path.stem
        return repeat(lambda p: clean_magenta(p, hair, specks), rgba)

    def __call__(self, path):
        """The picture before and after. A blink or talk picture takes every pixel it shares with its base from the cleaned base, so the
        two still differ only in the face (the archive stores them as patches, and she would shimmer otherwise)."""
        before = load(path)
        after = self.one(path, before)
        base = base_of(path)
        if base:
            if self.last[0] != base:
                b = load(base)
                self.last = (base, b, self.one(base, b))
            if self.last[1].shape == before.shape:
                same = (self.last[1] == before).all(axis=2)
                after = np.where(same[..., None], self.last[2], after)
        return before, after


def changed(before, after):
    a, b = before.astype(int), after.astype(int)
    on = lambda p: p[..., :3] * (p[..., 3:] / 255)  # what it looks like on black
    return np.abs(on(a) - on(b)).max(axis=2) + np.abs(a[..., 3] - b[..., 3])


def review(spots, out, size=90, scale=4, columns=6):
    """Before and after, side by side, of the most changed spot of each picture, on dark blue."""
    seen, tiles = [], []
    for _, path, y, x, before, after in sorted(spots, key=lambda s: -s[0]):
        # the same spot in the next expression, frame or year says nothing new
        if any(who == path.parent.name and abs(y - v) < size / 2 and abs(x - u) < size / 2 for who, v, u in seen):
            continue
        seen.append((path.parent.name, y, x))
        for word, p in (("before", before), ("after", after)):
            t = Image.new("RGBA", (size, size), (20, 20, 60, 255))
            t.alpha_composite(Image.fromarray(p))
            t = t.convert("RGB").resize((size * scale, size * scale), Image.NEAREST)
            ImageDraw.Draw(t).text((4, 4), f"{path.parent.name}/{path.stem} {word}", fill=(255, 255, 0))
            tiles.append(t)
        if len(tiles) >= columns * 8:
            break
    if tiles:
        s = size * scale
        sheet = Image.new("RGB", (s * columns, s * -(-len(tiles) // columns)))
        for i, t in enumerate(tiles):
            sheet.paste(t, (i % columns * s, i // columns * s))
        sheet.save(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*", type=Path, help="files or folders (default: stories-src and packs-src, to look only)")
    ap.add_argument("--key", choices=("auto", "white", "magenta"), default="auto", help="the background they were cut from")
    where = ap.add_mutually_exclusive_group()
    where.add_argument("--write", action="store_true", help="replace the files")
    where.add_argument("--out", type=Path, help="write the cleaned files into this folder, with the same folders inside")
    ap.add_argument("--sheet", type=Path, help="a before/after picture of the most changed spots")
    ap.add_argument("--quality", type=int, help="for files that are lossy already (default: 90 for activity frames, 95 otherwise)")
    args = ap.parse_args()
    if args.write and not args.paths:
        ap.error("--write needs the files or folders to clean: cleaning a picture again takes more off it")

    files, inside = [], {}  # inside: each file's place under --out
    for p in args.paths or [ROOT / "stories-src", ROOT / "packs-src"]:
        if not p.exists():
            sys.exit(f"no such file or folder: {p}")
        for f in sorted(p.rglob("*.webp")) if p.is_dir() else [p]:
            full = f.resolve()
            files.append(full)
            inside[full] = full.relative_to(ROOT) if full.is_relative_to(ROOT) else f.relative_to(p) if p.is_dir() else Path(f.name)
    clean = Cleaner(args.key)
    files = [f for f in dict.fromkeys(files) if clean.key_of(f)]
    files.sort(key=lambda f: (f.parent, (base_of(f) or f).stem, f.stem))
    if not files:
        sys.exit("nothing to clean here (give --key white or --key magenta for files outside stories-src and packs-src)")
    if args.out and len({inside[f] for f in files}) < len(files):
        sys.exit("two of these files would get the same place under --out: clean their folders one at a time")

    spots, total, done = [], {}, []
    for f, previous in zip(files, [None, *files]):
        if previous and previous.parent != f.parent:
            flush(done)  # only when a folder is finished: its pictures are read against each other
        before, after = clean(f)
        diff = changed(before, after)
        n = int((diff > 24).sum())
        t = total.setdefault((f.parent, clean.key_of(f)), [0, 0])
        t[0], t[1] = t[0] + 1, t[1] + n
        if args.sheet and n >= ENOUGH:
            size = 90
            heat = ndi.uniform_filter(np.minimum(diff, 255).astype(np.float32), 41)
            y, x = np.unravel_index(heat.argmax(), heat.shape)
            y, x = (int(np.clip(v - size // 2, 0, max(0, m - size))) for v, m in zip((y, x), heat.shape))
            spots.append((float(heat.max()), f, y, x, before[y:y + size, x:x + size].copy(), after[y:y + size, x:x + size].copy()))
        if n < ENOUGH or not (args.write or args.out):
            continue
        target = f
        if args.out:
            target = args.out / inside[f]
            target.parent.mkdir(parents=True, exist_ok=True)
        quality = args.quality or (90 if f.stem.startswith("activity-") else 95)
        done.append((after, target, is_lossless(f), quality))
    flush(done)
    for (folder, key), (n, px) in total.items():
        name = folder.relative_to(ROOT) if folder.is_relative_to(ROOT) else folder
        print(f"{str(name):58s} {key:8s} {n:4d} pictures  {px / n:7.0f} pixels changed in each")
    if args.sheet:
        review(spots, args.sheet)
        print("look at", args.sheet)
    if not (args.write or args.out):
        print("nothing written (--write replaces the files, --out <folder> writes them elsewhere)")


def flush(done):
    for picture in done:
        save(*picture)
    done.clear()


if __name__ == "__main__":
    main()
