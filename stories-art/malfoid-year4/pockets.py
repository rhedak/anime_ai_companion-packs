"""Run after `story_art.py art.json cut`: clear the paper the mask kept between arm and body on the pale or gowned
sheets, where the built-in settings leave it speckled. A patch of near-white of at least 6 pixels, between a quarter and
three quarters of the sheet's height, becomes transparent, with its pale fringe.

A second pass does the same for the paper left in and around the hair on every sheet, from the top down to the chest
and away from the middle column, where eyes, teeth, glasses and the collar are. On dark hair it then peels the pale
fringe off the outline; white-blond hair only loses pure paper.

    pockets.py <work folder>"""
import sys
from collections import deque

import numpy as np
from PIL import Image

work = sys.argv[1]
for name in ['voldemort-risen', 'draconia-gown', 'parvati-gown']:
    a = np.array(Image.open(f'{work}/cut-{name}.png').convert('RGBA'))
    src = np.array(Image.open(f'sheets/{name}-front.png').convert('RGB')).astype(int)
    h, w = src.shape[:2]
    paper = (src.min(axis=2) >= 244) & (a[..., 3] > 0)
    paper[:h // 4] = paper[h * 3 // 4:] = False
    done, clear = np.zeros((h, w), bool), np.zeros((h, w), bool)
    for y, x in zip(*np.nonzero(paper)):
        if done[y, x]:
            continue
        done[y, x] = True
        comp, q = [(y, x)], deque([(y, x)])
        while q:
            cy, cx = q.popleft()
            for yy, xx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                if paper[yy, xx] and not done[yy, xx]:
                    done[yy, xx] = True
                    comp.append((yy, xx))
                    q.append((yy, xx))
        if len(comp) >= 6:
            for p in comp:
                clear[p] = True
    for _ in range(2):  # the pale pixels around a cleared patch
        near = clear.copy()
        near[1:] |= clear[:-1]; near[:-1] |= clear[1:]; near[:, 1:] |= clear[:, :-1]; near[:, :-1] |= clear[:, 1:]
        clear |= near & (src.min(axis=2) >= 232) & (src.max(axis=2) - src.min(axis=2) < 14)
    a[clear, 3] = 0
    Image.fromarray(a, 'RGBA').save(f'{work}/cut-{name}.png')
    print(name, int(clear.sum()))


PALE = {'draconia-14', 'draconia-gown'}  # white-blond: only pure paper, no fringe
HAIR = ['harry-14', 'ron-14', 'hermione-14', 'cho', 'cedric', 'moody', 'pettigrew', 'parvati-gown', 'hermione-gown',
        *sorted(PALE)]


def beside(m):
    out = m.copy()
    out[1:] |= m[:-1]; out[:-1] |= m[1:]; out[:, 1:] |= m[:, :-1]; out[:, :-1] |= m[:, 1:]
    return out


for name in HAIR:
    a = np.array(Image.open(f'{work}/cut-{name}.png').convert('RGBA'))
    src = np.array(Image.open(f'sheets/{name}-front.png').convert('RGB')).astype(int)
    h, w = src.shape[:2]
    low, spread = src.min(axis=2), src.max(axis=2) - src.min(axis=2)
    rows = np.nonzero((a[..., 3] > 128).any(axis=1))[0]
    top, tall = rows[0], rows[-1] - rows[0]
    yy, xx = np.mgrid[0:h, 0:w]
    head = np.nonzero((a[top:top + tall // 10, :, 3] > 128).any(axis=0))[0]  # their head need not be mid-sheet
    where = (yy < top + tall * 0.45) & ((np.abs(xx - (head[0] + head[-1]) // 2) > 72) | (yy < top + tall * 0.04))
    if name in PALE:
        # their hair is as white as the paper, inside a drawn outline: clear only what is reachable from outside it,
        # and the larger patches of pure paper by the shoulders, well below the highlights on the crown
        reach = where & (low >= 246) & (spread < 10) & (a[..., 3] > 0)
        clear = np.zeros((h, w), bool)
        while True:
            more = reach & ~clear & beside(clear | (a[..., 3] < 20))
            if not more.any():
                break
            clear |= more
        gaps = where & (yy > top + tall * 0.24) & (low >= 253) & (a[..., 3] > 0)
        seen = np.zeros((h, w), bool)
        for y, x in zip(*np.nonzero(gaps)):
            if seen[y, x]:
                continue
            seen[y, x] = True
            comp = [(y, x)]
            for cy, cx in comp:
                for yy_, xx_ in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                    if gaps[yy_, xx_] and not seen[yy_, xx_]:
                        seen[yy_, xx_] = True
                        comp.append((yy_, xx_))
            if len(comp) >= 30:
                for p in comp:
                    clear[p] = True
    else:  # the paper, then the pale rim between the outline and what is already transparent
        clear = where & (low >= 232) & (spread < 18) & (a[..., 3] > 0)
        for _ in range(3):
            clear |= where & beside(clear | (a[..., 3] < 20)) & (low >= 185) & (spread < 30) & (a[..., 3] > 0)
    a[clear, 3] = 0
    Image.fromarray(a, 'RGBA').save(f'{work}/cut-{name}.png')
    print('hair', name, int(clear.sum()))
