"""Run after `story_art.py art.json cut`: clear the paper the mask kept between arm and body on the pale or gowned
sheets, where the built-in settings leave it speckled. A patch of near-white of at least 6 pixels, between a quarter and
three quarters of the sheet's height, becomes transparent, with its pale fringe.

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
