"""Shrink the images in a built site so it uploads and loads faster.

Usage: python3 shrink-images.py <built site folder>

Works only on the build output, never on site/public, so the full-size originals
stay as they are. JPEGs wider or taller than 1600px are scaled down and re-saved at
quality 82; smaller JPEGs are re-saved only if that makes them noticeably smaller.
PNGs are scaled down if they are larger than 1600px but keep their transparency.
"""
import sys
from pathlib import Path

from PIL import Image

LONG = 1600
QUALITY = 82


def shrink(path):
    before = path.stat().st_size
    with Image.open(path) as im:
        im.load()
        w, h = im.size
        scale = min(1, LONG / max(w, h))
        if scale < 1:
            im = im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)
        tmp = path.with_suffix(path.suffix + '.tmp')
        if path.suffix.lower() in ('.jpg', '.jpeg'):
            im.convert('RGB').save(tmp, 'JPEG', quality=QUALITY, optimize=True, progressive=True)
        elif scale < 1:
            im.save(tmp, 'PNG', optimize=True)
        else:
            return 0
    after = tmp.stat().st_size
    if scale < 1 or after < before * 0.9:
        tmp.replace(path)
        return before - after
    tmp.unlink()
    return 0


if __name__ == '__main__':
    root = Path(sys.argv[1])
    files = [p for p in root.rglob('*') if p.suffix.lower() in ('.jpg', '.jpeg', '.png')]
    saved = sum(shrink(p) for p in files)
    print(f'Images: {len(files)} checked, {saved / 1e6:.1f} MB saved')
