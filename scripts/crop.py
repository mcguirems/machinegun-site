"""Cut figures (photos, diagrams, ads) out of scanned pages for the site.

Reads a JSON list of crops and writes web-sized JPEGs into site/public.
Boxes are fractions of the page (x0, y0, x1, y1) so they don't depend on scan size.

Usage: python3 crop.py <pages dir> <crops.json> <out dir>
crops.json: [{"page": 14, "box": [0.1, 0.5, 0.9, 0.95], "name": "green-monster-frames", "width": 1200}]
"""
import json, sys, pathlib
from PIL import Image

pages, spec, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
for c in json.loads(spec.read_text()):
    im = Image.open(pages / f"p{c['page']:02d}.jpg").convert("RGB")
    W, H = im.size
    x0, y0, x1, y1 = c["box"]
    crop = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    w = min(c.get("width", 1200), crop.width)
    crop = crop.resize((w, round(crop.height * w / crop.width)), Image.LANCZOS)
    crop.save(out / f"{c['name']}.jpg", quality=80, optimize=True, progressive=True)
    print(c["name"], crop.size)
