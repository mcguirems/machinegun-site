"""Redraw the comic intro's sound words (BLAM, THAKA) as clean, flat lettering.

Usage: python3 clean-blam-words.py <cover.jpg> <out dir>

Reads the Issue 1 inside front cover scan and writes into <out dir>/words/:
  P-N.png     word N of panel P: flat red letters, a crisp black outline, and on the
              BLAMs a cream outer edge, as in the print, at 3x the scan's size
  words.json  each word's box on the scan (including the outline), in scan pixels

The letter shapes come from the scan: the red areas are picked out, the halftone dots
merged, the specks inside letters filled, and the edges smoothed. Where words touch,
each pixel goes to the word whose (rising) centre line it is nearest, so overlapping
words don't pick up each other's letters.
"""
import json
import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

src, out = Path(sys.argv[1]), Path(sys.argv[2]) / 'words'
out.mkdir(parents=True, exist_ok=True)
im = Image.open(src).convert('RGB')
W, H = im.size
a = np.asarray(im).astype(np.int16)
R, G, B = a[..., 0], a[..., 1], a[..., 2]

# Sound words, left to right and top to bottom within each panel: (x0, y0, x1, y1).
WORDS = [
    [(0, 0, 250, 88), (0, 70, 250, 168), (0, 148, 250, 285), (485, 185, 740, 336), (712, 178, 1000, 334)],
    [(0, 348, 250, 438), (0, 422, 250, 522), (0, 500, 250, 672), (485, 570, 740, 720), (712, 565, 1000, 720)],
    [(0, 736, 266, 838), (262, 736, 615, 838), (40, 826, 430, 975), (610, 950, 1000, 1050), (670, 1020, 1000, 1104)],
    [(30, 1120, 340, 1235), (330, 1126, 660, 1235), (40, 1222, 440, 1350), (650, 1335, 1000, 1442), (680, 1410, 1000, 1465)],
]
BLAM = {0, 1}            # panels whose words are BLAMs (cream edge)
UP = 3                   # drawn at 3x the scan
PAD = 10                 # room round each word for the outline, in scan pixels

# Letter colour: red or orange, not the dark outline. Dots merged, specks dropped.
letter = (R - B > 40) & (R - G > 25) & (R + G + B > 170)
inbox = np.zeros((H, W), bool)
for words in WORDS:
    for x0, y0, x1, y1 in words:
        inbox[y0:y1, x0:x1] = True
m = Image.fromarray(((letter & inbox) * 255).astype(np.uint8))
m = m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
mask = np.asarray(m) > 0


def components(bits):
    """Connected pieces of a boolean image, as lists of (y, x)."""
    seen = np.zeros_like(bits)
    pieces = []
    for y, x in zip(*np.nonzero(bits)):
        if seen[y, x]:
            continue
        seen[y, x] = True
        q, piece = deque([(y, x)]), []
        while q:
            cy, cx = q.popleft()
            piece.append((cy, cx))
            for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                if 0 <= ny < bits.shape[0] and 0 <= nx < bits.shape[1] and bits[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    q.append((ny, nx))
        pieces.append(piece)
    return pieces


# Give each letter pixel to a word. Where boxes overlap (the stacked words touch in the
# print, so their letters run together) a pixel goes to the word whose centre line it
# is nearest; the lettering rises to the right, so the centre lines do too.
RISE = -0.15
boxes = [(p, k, b) for p, words in enumerate(WORDS) for k, b in enumerate(words)]
yy, xx = np.mgrid[0:H, 0:W]
best = np.full((H, W), np.inf, np.float32)
who = np.full((H, W), -1, np.int16)
for i, (p, k, (x0, y0, x1, y1)) in enumerate(boxes):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    sl = (slice(y0, y1), slice(x0, x1))
    score = np.abs(yy[sl] - (cy + RISE * (xx[sl] - cx))) / (y1 - y0)
    better = score < best[sl]
    best[sl][better] = score[better]
    who[sl][better] = i
owned = {}
for i, (p, k, _) in enumerate(boxes):
    bits = mask & (who == i)
    # Drop slivers of neighbouring words left at the edges.
    for piece in components(bits):
        if len(piece) < 40:
            ys, xs = zip(*piece)
            bits[ys, xs] = False
    owned[(p, k)] = bits


def smooth(img, r):
    """Blur, then a soft threshold: a smooth, anti-aliased edge (0..1)."""
    f = np.asarray(img.filter(ImageFilter.GaussianBlur(r))).astype(np.float32)
    return np.clip((f - 128) / 36 + .5, 0, 1)


def grow(m01, px):
    img = Image.fromarray((m01 * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(px | 1))
    return smooth(img, 1.5)


boxes_out = {}
for (p, k), bits in owned.items():
    x0, y0, x1, y1 = WORDS[p][k]
    x0, y0, x1, y1 = x0 - PAD, y0 - PAD, x1 + PAD, y1 + PAD
    crop = np.zeros((y1 - y0, x1 - x0), bool)
    sy0, sx0 = max(y0, 0), max(x0, 0)
    sy1, sx1 = min(y1, H), min(x1, W)
    crop[sy0 - y0:sy1 - y0, sx0 - x0:sx1 - x0] = bits[sy0:sy1, sx0:sx1]
    # Fill the small holes (ink specks), keep the real ones (the counters of A, B).
    for piece in components(~crop):
        ys, xs = zip(*piece)
        if len(piece) < 60 and min(ys) > 0 and min(xs) > 0 and max(ys) < crop.shape[0] - 1 and max(xs) < crop.shape[1] - 1:
            crop[ys, xs] = True
    big = Image.fromarray((crop * 255).astype(np.uint8)).resize((crop.shape[1] * UP, crop.shape[0] * UP), Image.BILINEAR)
    fill = smooth(big, 3.2)
    line = max(7, round((y1 - y0) * UP / 24))
    outline = grow(fill, line)
    edge = grow(outline, line + 4) if p in BLAM else outline
    rgba = np.zeros(fill.shape + (4,), np.float32)
    for layer, rgb in ((edge, (250, 238, 205)), (outline, (22, 14, 8)), (fill, (214, 44, 30) if p in BLAM else (238, 62, 28))):
        for i in range(3):
            rgba[..., i] = rgba[..., i] * (1 - layer) + rgb[i] * layer
        rgba[..., 3] = np.maximum(rgba[..., 3], layer)
    rgba[..., 3] *= 255
    Image.fromarray(rgba.astype(np.uint8), 'RGBA').save(out / f'{p + 1}-{k + 1}.png', optimize=True)
    boxes_out[f'{p + 1}-{k + 1}'] = [x0, y0, x1, y1]

(out / 'words.json').write_text(json.dumps(boxes_out, indent=1))
print('words', len(boxes_out))
