"""Turn phone photos of magazine pages into flat page images like the scans.

Finds the paper against the table (light, low-saturation pixels), maps its four
corners to a rectangle, then evens out the colour so the paper reads white.

Usage: python3 flatten.py <out dir> <height> <photo> [<photo> ...]
Each output is named after the photo (MGmag8_0034.jpeg -> p34.jpg; anything
without a page number keeps its name). Width follows the page's own proportions.
"""
import pathlib, re, sys
import numpy as np
from PIL import Image, ImageOps

def corners(im, by_table=False):
    small = im.copy(); small.thumbnail((700, 700))
    hsv = np.asarray(small.convert('HSV')).astype(float) / 255
    if by_table:
        # Full-bleed colour pages: the page is whatever isn't the orange-brown wooden table.
        h, s, v = hsv[..., 0] * 360, hsv[..., 1], hsv[..., 2]
        paper = ~((h > 10) & (h < 45) & (s > .3) & (v > .25) & (v < .9))
    else:
        paper = (hsv[..., 2] > .5) & (hsv[..., 1] < .28)
    # Drop stray bright bits on the table: keep rows/columns that are mostly paper.
    rows = paper.mean(axis=1) > .3; cols = paper.mean(axis=0) > .3
    paper &= rows[:, None] & cols[None, :]
    ys, xs = np.nonzero(paper)
    s, d = xs + ys, xs - ys
    pts = [(xs[s.argmin()], ys[s.argmin()]), (xs[d.argmax()], ys[d.argmax()]),
           (xs[s.argmax()], ys[s.argmax()]), (xs[d.argmin()], ys[d.argmin()])]  # TL, TR, BR, BL
    k = im.width / small.width
    return [(x * k, y * k) for x, y in pts]

def flatten(path, out_dir, height):
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    def measure(c):
        tl, tr, br, bl = c
        w = (np.hypot(tr[0] - tl[0], tr[1] - tl[1]) + np.hypot(br[0] - bl[0], br[1] - bl[1])) / 2
        h = (np.hypot(bl[0] - tl[0], bl[1] - tl[1]) + np.hypot(br[0] - tr[0], br[1] - tr[1])) / 2
        return w, h
    c = corners(im); w_px, h_px = measure(c)
    # Magazine pages are about 0.65 wide-to-tall; anything far off means the paper wasn't found.
    if not .58 < w_px / h_px < .76:
        c = corners(im, by_table=True); w_px, h_px = measure(c)
    tl, tr, br, bl = c
    width = round(height * w_px / h_px)
    # QUAD takes the source corners in the order TL, BL, BR, TR.
    flat = im.transform((width, height), Image.QUAD, (*tl, *bl, *br, *tr), Image.BICUBIC)
    # Colour: scale each channel so the brightest common tone (the paper) becomes neutral near-white.
    a = np.asarray(flat).astype(float)
    ref = np.percentile(a.reshape(-1, 3), 92, axis=0)
    a = np.clip(a * (240 / ref), 0, 255)
    # Gentle black point so ink is solid.
    lo = np.percentile(a, 1)
    a = np.clip((a - lo) * 255 / (255 - lo), 0, 255)
    m = re.search(r'_(\d{4})(?:[-_.]|$)', path.name)
    name = f'p{int(m.group(1)):02d}.jpg' if m and '-' not in path.stem else re.sub(r'\.\w+$', '.jpg', path.name)
    Image.fromarray(a.astype('uint8')).save(out_dir / name, quality=88, optimize=True, progressive=True)
    print(name, (width, height))

if __name__ == '__main__':
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for p in sys.argv[3:]:
        flatten(pathlib.Path(p), out, int(sys.argv[2]))
