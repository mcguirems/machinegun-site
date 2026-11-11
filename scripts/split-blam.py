"""Split the Issue 1 inside front cover (BLAM / THAKA comic) into intro layers.

Usage: python3 split-blam.py <cover.jpg> <out dir> [--force]

Writes, for the comic-panel intro:
  page-clean.jpg   the whole page with the sound words removed (filled in). This is the
                   file to touch up by hand: once it exists it is never overwritten,
                   unless --force is given. The intro cuts the four panels out of it
                   along their slanted gutters, so a hand edit shows up on reload.
  word-P-N.png     each sound word cut out, transparent around it
  layers.json      each panel's outline and each word's box, in % of the page

Words are found by colour (the red and salmon lettering), grown a little to take in
their black outlines, then cut out; the hole left behind is filled by smoothing in
the surrounding colours, which is rough but only shows for a moment before the word
lands on top of it.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

src, out = Path(sys.argv[1]), Path(sys.argv[2])
force = '--force' in sys.argv[3:]
out.mkdir(parents=True, exist_ok=True)
im = Image.open(src).convert('RGB')
W, H = im.size
a = np.asarray(im).astype(np.int16)
R, G, B = a[..., 0], a[..., 1], a[..., 2]

# The white gutters run on a slight diagonal, lower at the right (measured on this
# scan). Each is (top edge, bottom edge), each edge as (y at the left, y at the right).
GUTTERS = [((333, 351), (342, 361)), ((720, 735), (730, 745)), ((1102, 1116), (1111, 1124))]
# Each panel's outline, clockwise from top left: from one gutter's bottom edge to the
# next gutter's top edge (the page edge for the first and last).
edges = [(0, 0)] + [g for gut in GUTTERS for g in gut] + [(H, H)]
PANELS = [[(0, edges[2 * i][0]), (W, edges[2 * i][1]), (W, edges[2 * i + 1][1]), (0, edges[2 * i + 1][0])]
          for i in range(len(GUTTERS) + 1)]
# Sound words, left to right and top to bottom within each panel: (x0, y0, x1, y1).
WORDS = [
    [(0, 0, 250, 88), (0, 70, 250, 168), (0, 148, 250, 285), (485, 185, 740, 336), (712, 178, 1000, 334)],
    [(0, 348, 250, 438), (0, 422, 250, 522), (0, 500, 250, 672), (485, 570, 740, 720), (712, 565, 1000, 720)],
    [(0, 736, 266, 838), (262, 736, 615, 838), (40, 826, 430, 975), (610, 950, 1000, 1050), (670, 1020, 1000, 1104)],
    [(30, 1120, 340, 1235), (330, 1126, 660, 1235), (40, 1222, 440, 1350), (650, 1335, 1000, 1442), (680, 1410, 1000, 1465)],
]

# Lettering colour: red fill or salmon/pink outline.
red = (R - G > 45) & (R > 140) & (R - B > 35)
mask_img = Image.fromarray((red * 255).astype(np.uint8))
grown = np.asarray(mask_img.filter(ImageFilter.MaxFilter(13))) > 0   # take in the black outline
hole = np.asarray(mask_img.filter(ImageFilter.MaxFilter(19))) > 0    # a little wider for the fill

# Only treat lettering inside a word box as lettering (red elsewhere stays art).
inbox = np.zeros((H, W), bool)
for words in WORDS:
    for x0, y0, x1, y1 in words:
        inbox[y0:y1, x0:x1] = True
grown &= inbox
hole &= inbox

# Fill the holes by smoothing in the surrounding colours (simple diffusion).
f = a.astype(np.float32)
known = ~hole
f[hole] = f[known].mean(axis=0)
for _ in range(500):
    up = np.roll(f, 1, 0); dn = np.roll(f, -1, 0); lf = np.roll(f, 1, 1); rt = np.roll(f, -1, 1)
    avg = (up + dn + lf + rt) / 4
    f[hole] = avg[hole]
filled = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))
# A little grain over the filled areas so they don't look airbrushed.
noise = (np.random.default_rng(1).normal(0, 9, (H, W, 1)) * hole[..., None]).astype(np.float32)
filled = Image.fromarray(np.clip(np.asarray(filled).astype(np.float32) + noise, 0, 255).astype(np.uint8))

# The word cut-outs keep only the lettering and its dark outline: light pixels near
# a word (the blue halftone around it) are left out, so the words sit cleanly on
# other art too.
near = (np.asarray(mask_img.filter(ImageFilter.MaxFilter(9))) > 0) & inbox
dark = (R + G + B) < 300
light = (np.minimum(np.minimum(R, G), B) > 195) & (R >= B)   # the BLAMs' pale halo
keep = (red | (near & (dark | light))) & inbox
alpha = Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7))
rgba = im.copy(); rgba.putalpha(alpha)

clean = out / 'page-clean.jpg'
if force or not clean.exists():
    filled.save(clean, quality=92)
else:
    print('kept', clean, '(hand edits; --force to replace)')

pct = lambda v, of: round(v / of * 100, 2)
layers = []
for p, outline in enumerate(PANELS, 1):
    entry = {'clip': [[pct(x, W), pct(y, H)] for x, y in outline], 'words': []}
    for n, (x0, y0, x1, y1) in enumerate(WORDS[p - 1], 1):
        rgba.crop((x0, y0, x1, y1)).save(out / f'word-{p}-{n}.png', optimize=True)
        entry['words'].append({
            'src': f'word-{p}-{n}.png',
            'left': pct(x0, W), 'top': pct(y0, H), 'width': pct(x1 - x0, W), 'height': pct(y1 - y0, H),
        })
    # How steeply the panel's gutter slopes (the steeper edge, as the page edges are
    # flat), for sliding it in along that line.
    entry['slope'] = round(max(outline[1][1] - outline[0][1], outline[2][1] - outline[3][1]) / W, 4)
    layers.append(entry)
(out / 'layers.json').write_text(json.dumps({'w': W, 'h': H, 'panels': layers}, indent=1))
print('panels', len(layers), 'slopes', [e['slope'] for e in layers])
