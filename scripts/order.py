"""Put Vision OCR lines into reading order.

Splits the page into horizontal bands at lines that span most of the width
(headlines, standfirsts), then reads each band column by column. Columns are
found from gaps in the left edges of the lines. Low-confidence lines get a
[?] marker so the cleanup pass knows to check the page image.

Usage: python3 order.py <json dir> <out dir>
"""
import json, sys, pathlib

WIDE = 0.55       # a line wider than this (fraction of page) is a band break
COL_GAP = 0.06    # left edges further apart than this start a new column
LOW_CONF = 0.5

def columns(lines):
    # Column starts are left edges shared by many lines; stray indented
    # words are ignored when finding them and join the column to their left.
    bins = {}
    for l in lines:
        k = round(l["x"] * 100)
        bins[k] = bins.get(k, 0) + 1
    need = max(3, len(lines) // 12)
    peaks = sorted(k for k, n in bins.items() if n + bins.get(k - 1, 0) + bins.get(k + 1, 0) >= need)
    starts = []
    for k in peaks:
        if not starts or k - starts[-1] > COL_GAP * 100:
            starts.append(k)
    starts = [s / 100 for s in starts] or [min(l["x"] for l in lines)]
    def col(l):
        i = 0
        for k, s in enumerate(starts):
            if l["x"] >= s - 0.015:
                i = k
        return i
    out = {}
    for l in lines:
        out.setdefault(col(l), []).append(l)
    return [join_rows(out[k]) for k in sorted(out)]

def join_rows(lines):
    # Merge pieces of one printed line (justified text splits into several boxes).
    lines = sorted(lines, key=lambda l: l["y"])
    rows = []
    for l in lines:
        if rows and abs(l["y"] - rows[-1][0]["y"]) < 0.5 * max(l["h"], rows[-1][0]["h"]):
            rows[-1].append(l)
        else:
            rows.append([l])
    merged = []
    for r in rows:
        r.sort(key=lambda l: l["x"])
        merged.append({"text": " ".join(p["text"] for p in r), "conf": min(p["conf"] for p in r),
                       "x": r[0]["x"], "y": r[0]["y"], "w": r[-1]["x"] + r[-1]["w"] - r[0]["x"], "h": r[0]["h"]})
    return merged

def order(lines):
    lines = sorted(lines, key=lambda l: l["y"])
    bands, cur = [], []
    for l in lines:
        if l["w"] > WIDE:
            if cur:
                bands.append(cur)
                cur = []
            bands.append([l])
        else:
            cur.append(l)
    if cur:
        bands.append(cur)
    result = []
    for band in bands:
        if len(band) == 1:
            result.append([band[0]])
        else:
            result.extend(columns(band))
    return result

def fmt(l):
    t = l["text"]
    return f"{t} [?]" if l["conf"] < LOW_CONF else t

src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
dst.mkdir(exist_ok=True)
for f in sorted(src.glob("p*.json")):
    blocks = order(json.loads(f.read_text()))
    text = "\n\n".join("\n".join(fmt(l) for l in b) for b in blocks)
    (dst / (f.stem + ".txt")).write_text(text)
print("done")
