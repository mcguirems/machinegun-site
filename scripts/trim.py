"""Trim the white margin off scanned ad and cover images.

Usage: python3 trim.py <backup dir> <image> [<image> ...]

Each image is copied to the backup dir first (only if no backup exists yet), then
cropped to the area inside its pale paper margin and saved over the original.
A row or column counts as margin while fewer than 3% of its pixels are darker than
the paper, so stray specks and scan shadows at the very edge don't stop the trim.
"""
import shutil
import sys
from pathlib import Path

from PIL import Image

PAPER = 225      # brighter than this (on all channels) counts as paper
INK_SHARE = 0.03  # a line with more ink than this is part of the picture


def bounds(lines, size):
    first = next((i for i, v in enumerate(lines) if v > INK_SHARE * size), 0)
    last = next((i for i, v in reversed(list(enumerate(lines))) if v > INK_SHARE * size), len(lines) - 1)
    return first, last + 1


def trim(path, backup_dir):
    img = Image.open(path).convert('RGB')
    w, h = img.size
    # 1 where a pixel is darker than paper on any channel
    ink = img.point(lambda v: 255 if v < PAPER else 0).convert('L').point(lambda v: 1 if v else 0)
    px = ink.load()
    rows = [sum(px[x, y] for x in range(w)) for y in range(h)]
    cols = [sum(px[x, y] for y in range(h)) for x in range(w)]
    top, bottom = bounds(rows, w)
    left, right = bounds(cols, h)
    if (left, top, right, bottom) == (0, 0, w, h):
        return f'{path.name}: no margin'
    backup = backup_dir / path.name
    if not backup.exists():
        backup_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, backup)
    img.crop((left, top, right, bottom)).save(path, quality=90)
    return f'{path.name}: {w}x{h} -> {right - left}x{bottom - top}'


if __name__ == '__main__':
    backup_dir = Path(sys.argv[1])
    for p in sys.argv[2:]:
        print(trim(Path(p), backup_dir))
