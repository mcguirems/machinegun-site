"""Lay out the comic-panel intro on Mike's redrawn art (sound words removed, slanted
transparent gutters).

Usage: python3 layout-blam.py <art.png> <out dir>

Writes into <out dir> (the intro's img/blam/ folder, which already holds the word
cut-outs from split-blam.py):
  art.jpg      the art, gutters filled white
  layout.json  each panel's outline, the gutters' slope, and each word's box and tilt,
               in % of the art

The gutters are found from the art's transparency. Each panel's words keep their
arrangement from the print, laid along the panel and turned to the new slant: the
first panel's hang from its bottom gutter, the rest sit centred; the first and last
panels are thinner, so their words are smaller. A word that would run off the art is nudged back inside.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

src, out = Path(sys.argv[1]), Path(sys.argv[2])
im = Image.open(src).convert('RGBA')
W, H = im.size
alpha = np.asarray(im)[..., 3]

# Gutters: transparent runs down the left and right edges, matched up in order.
def runs(x):
    w = np.where(alpha[:, x] < 128)[0]
    found, start = [], None
    for i, y in enumerate(w):
        start = y if start is None else start
        if i == len(w) - 1 or w[i + 1] != y + 1:
            if y - start >= 5:
                found.append((int(start), int(y) + 1))
            start = None
    return found

left, right = runs(0), runs(W - 1)
assert len(left) == len(right) == 3, (left, right)
# Each gutter as (top edge, bottom edge), each edge as (y at the left, y at the right).
gutters = [((l[0], r[0]), (l[1], r[1])) for l, r in zip(left, right)]
slope = sum((r[0] - l[0]) / (W - 1) for l, r in zip(left, right)) / 3
theta = math.atan(slope)
d = (math.cos(theta), math.sin(theta))     # along the panels
n = (-math.sin(theta), math.cos(theta))    # across them, downwards

edges = [(0, 0)] + [e for g in gutters for e in g] + [(H, H)]
bands = [(edges[2 * i], edges[2 * i + 1]) for i in range(4)]   # (top edge, bottom edge)

# The print's words, per panel: (x0, y0, x1, y1) on the 1000 x 1465 scan, and each
# panel's top and height there (as in split-blam.py).
WORDS = [
    [(0, 0, 250, 88), (0, 70, 250, 168), (0, 148, 250, 285), (485, 185, 740, 336), (712, 178, 1000, 334)],
    [(0, 348, 250, 438), (0, 422, 250, 522), (0, 500, 250, 672), (485, 570, 740, 720), (712, 565, 1000, 720)],
    [(0, 736, 266, 838), (262, 736, 615, 838), (40, 826, 430, 975), (610, 950, 1000, 1050), (670, 1020, 1000, 1104)],
    [(30, 1120, 340, 1235), (330, 1126, 660, 1235), (40, 1222, 440, 1350), (650, 1335, 1000, 1442), (680, 1410, 1000, 1465)],
]
PRINT = [(0, 335), (345, 377), (731, 374), (1116, 349)]
# The first and last panels are thinner in the new art, so their words are smaller.
SIZE = [.78, 1, 1, .55]

pct = lambda v, of: round(v / of * 100, 2)
panels = []
for p, ((top, bottom), words) in enumerate(zip(bands, WORDS)):
    ptop, ph = PRINT[p]
    scale = W / 1000 * SIZE[p]
    # Where the panel's word layout hangs from, at the left edge of the art.
    if p == 0:
        oy, across0 = bottom[0], -ph          # hang from the bottom gutter
    elif p == 3:
        oy, across0 = (top[0] + bottom[0]) / 2, -ph / 2   # centred in the sliver
    else:
        oy, across0 = (top[0] + bottom[0]) / 2, -ph / 2
    # The words are laid out flat, then the whole set is turned to the slant about the
    # anchor point, so words that overlap in the print still line up exactly.
    entry = {
        'clip': [[pct(x, W), pct(y, H)] for x, y in [(0, top[0]), (W, top[1]), (W, bottom[1]), (0, bottom[0])]],
        'origin': pct(oy, H),
        'words': [],
    }
    for k, (x0, y0, x1, y1) in enumerate(words, 1):
        w, h = (x1 - x0) * scale, (y1 - y0) * scale
        # Left-hand words shrink towards the left edge, right-hand words towards the right.
        top_ = oy + (y0 - ptop + across0) * scale
        left = x0 * scale if x0 < 450 else W - (1000 - x0) * scale
        # Turning the set swings words above the anchor out to the left: bring them back in.
        if x0 < 450:
            left += max(0, oy - top_) * abs(math.sin(theta)) + 6
        entry['words'].append({
            'src': f'word-{p + 1}-{k}.png',
            'left': pct(left, W), 'top': pct(top_, H), 'width': pct(w, W), 'height': pct(h, H),
        })
    panels.append(entry)

flat = Image.new('RGB', (W, H), 'white')
flat.paste(im, mask=im.getchannel('A'))
flat.save(out / 'art.jpg', quality=90)
(out / 'layout.json').write_text(json.dumps(
    {'w': W, 'h': H, 'slope': round(slope, 4), 'tilt': round(math.degrees(theta), 2), 'panels': panels}, indent=1))
print('gutters', gutters, 'slope', round(slope, 4), 'tilt', round(math.degrees(theta), 2))
