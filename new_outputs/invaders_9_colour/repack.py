"""Rebuild the iStock sheet at one pixel per art pixel.

The source is a rasterised vector: each invader has its own art-pixel size
(16 px wide, 15.6-18 px tall) and phase, so no single unit/offset fits the
sheet. For each invader: take its bounding box, pick the row/column counts
whose cell boundaries best match the colour edges inside the box, sample the
median of the inner half of each cell, and paste the result at pitch 10 on a
navy page. Run from the repo root: python3 new_outputs/invaders_9_colour/repack.py
"""
import numpy as np
from PIL import Image

SRC = "art/istockphoto-927374536-612x612.jpg"
OUT = "new_outputs/invaders_9_colour/repacked.png"
BG = np.array([17, 43, 60])

rgb = np.asarray(Image.open(SRC).convert("RGB")).astype(int)
fg = np.abs(rgb - BG).sum(2) > 80


def best_count(edges, lo, hi):
    """Cell count whose boundaries lie closest to the observed edges."""
    span = hi - lo
    best = None
    for n in range(4, 11):
        u = span / n
        err = np.mean([min((e - lo) % u, u - (e - lo) % u) for e in edges]) if edges else 0
        if best is None or err < best[0] - 0.3:
            best = (err, n)
    return best[1]


page = np.tile(BG, (32, 32, 1)).astype(np.uint8)
for r, y0 in enumerate((24, 242, 460)):
    for c, x0 in enumerate((24, 242, 460)):
        sub = fg[y0 - 10:y0 + 140, x0 - 10:x0 + 140]
        ys, xs = np.nonzero(sub)
        top, bot = ys.min() + y0 - 10, ys.max() + y0 - 9
        lef, rig = xs.min() + x0 - 10, xs.max() + x0 - 9
        box = fg[top:bot, lef:rig]
        ey = [i + top for i in np.nonzero((box[1:] != box[:-1]).any(1))[0] + 1]
        ex = [i + lef for i in np.nonzero((box[:, 1:] != box[:, :-1]).any(0))[0] + 1]
        m, n = best_count(ey, top, bot), best_count(ex, lef, rig)
        uy, ux = (bot - top) / m, (rig - lef) / n
        print(f"r{r} c{c}: {n}x{m} art px, unit {ux:.2f}x{uy:.2f}")
        oy, ox = 1 + 10 * r + (8 - m) // 2, 1 + 10 * c + (8 - n) // 2
        for j in range(m):
            for i in range(n):
                a0, a1 = int(top + (j + .25) * uy), int(top + (j + .75) * uy) + 1
                b0, b1 = int(lef + (i + .25) * ux), int(lef + (i + .75) * ux) + 1
                page[oy + j, ox + i] = np.median(rgb[a0:a1, b0:b1].reshape(-1, 3), 0)
Image.fromarray(page).save(OUT)
