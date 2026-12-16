#!/usr/bin/env python3
"""Leaves whose text block is narrower than the book's: a sign that the scanner cropped the text (letters lost at
the start or end of lines) even where the image has white margins round it.

  text_widths.py PAGES_DIR [--leaves 31-503] [--slack 12]

Why: in *Across America and Asia* (Cornell Kirtas scan, 2026-12-16) five leaves had their text block cut on one side
and then padded with white, so a check of the margins found nothing; the draft marked 〓 on two of them and guessed
the lost letters silently on the other three. A cut page's ink is narrower than the book's usual measure. Chapter
openings, short last pages and plates are listed too (read past them); every other leaf listed is looked at whole.
Prints one line per leaf: leaf, ink width, median width, left and right white.
"""
import argparse, glob, os, statistics, sys
from PIL import Image


def ink_box(path, dark=110, min_dots=3):
    """(left, right) x of the columns holding ink in the middle 70% of the page height, or None."""
    im = Image.open(path).convert("L")
    w, h = im.size
    band = im.crop((0, int(h * .15), w, int(h * .85)))
    px = band.load()
    W, H = band.size
    cols = [x for x in range(W) if sum(1 for y in range(0, H, 3) if px[x, y] < dark) > min_dots]
    if len(cols) < 2:
        return None
    return cols[0], cols[-1], W


def narrow(pages_dir, lo=0, hi=10 ** 6, slack=12):
    """[(leaf, width, median, left, right)] for leaves whose ink is narrower than the median less `slack` px."""
    rows = []
    for f in sorted(glob.glob(os.path.join(pages_dir, "p[0-9][0-9][0-9][0-9].jpg"))):
        n = int(os.path.basename(f)[1:5])
        if not lo <= n <= hi:
            continue
        box = ink_box(f)
        if box:
            rows.append((os.path.basename(f)[:5], box[1] - box[0], box[0], box[2] - 1 - box[1]))
    if not rows:
        return []
    med = statistics.median(r[1] for r in rows)
    return [(leaf, wd, med, l, r) for leaf, wd, l, r in rows if wd < med - slack]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pages_dir")
    ap.add_argument("--leaves", default="", help="range of leaf numbers, e.g. 31-503 (the text pages)")
    ap.add_argument("--slack", type=int, default=12)
    a = ap.parse_args()
    lo, hi = (0, 10 ** 6)
    if a.leaves:
        lo, hi = (int(x) for x in a.leaves.split("-"))
    out = narrow(a.pages_dir, lo, hi, a.slack)
    for leaf, wd, med, l, r in out:
        print(f"{leaf}\twidth {wd} (median {med:.0f})\tleft {l}\tright {r}")
    print(f"{len(out)} leaves narrower than the median by more than {a.slack} px", file=sys.stderr)


if __name__ == "__main__":
    main()
