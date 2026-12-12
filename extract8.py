"""Generic 8x8 sprite extractor for sheets of non-Pokémon characters.

Each sheet has a config file `new_outputs/<key>/config.json`; running

    python3 extract8.py                 # every config under new_outputs/
    python3 extract8.py <key> [...]     # only these sheets
    python3 extract8.py --measure <image>   # guess art-pixel size and phase

writes, next to the config:

    sprites_8x8.json    {source, format, sheet_palette, sprites: [{id, name,
                        palette, pixels[, native_size]}]}
    png/NNN.png         8x8 RGBA      png_x16/NNN.png   x16 nearest
    sheet.png           contact sheet to compare with the source
    art_pixels.png      the sheet resampled to one pixel per art pixel, with
                        background shown in magenta (debug aid)

Method (same rules as pokemap.py):
1. Resample the image to one sample per art pixel: median colour of the inner
   half of each cell. `unit` = image px per art px (float ok), `offset` =
   (x, y) image position of the top-left of art pixel (0, 0).
2. Background = transparent alpha, or within `bg_dist` of any `bg` colour
   (default: none if the image has transparency, else the most common
   colour of the resampled sheet).
3. Cut sprites, in art pixels:
   - grid:  {"cols", "rows", "origin": [x, y], "pitch": [px, py], "join"};
            add "tile": [w, h] when sprites sit in exact tiles (cut strict
            rectangles; [8, 8] tiles keep their placement). Empty cells dropped.
   - blobs: connected opaque regions, parts closer than `join` art px merged;
            sorted in reading order (rows grouped by `row_tol`).
   `skip`: 1-based positions (after cutting) to drop, e.g. UI buttons.
   Grid mode assigns each connected piece (gaps < `join` merged) to the cell
   holding its centre, so sprites overhanging their cell stay whole.
4. Fit to 8x8: content is cropped and centred, except in exact 8x8 tiles,
   where it keeps its place.
   Content larger than 8x8 is centred on a square canvas and nearest-sampled
   to 8x8, with `native_size` recorded.
5. Palette: greedy merge (`merge`, default 28), max 36 colours per sprite.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from pokemap import DIGITS, MERGE_DIST, build_palette, contact_sheet, hexcol

ROOT = Path("new_outputs")


def load(path):
    im = Image.open(path).convert("RGBA")
    a = np.asarray(im).astype(float)
    return a[..., :3], a[..., 3]


def resample(rgb, alpha, unit, offset=(0, 0)):
    """One median sample per art pixel -> (h x w x 3 colours, h x w alpha)."""
    ux, uy = (unit, unit) if np.isscalar(unit) else unit
    ox, oy = offset
    H, W = rgb.shape[:2]
    nw, nh = int((W - ox) // ux), int((H - oy) // uy)
    out = np.zeros((nh, nw, 3))
    al = np.zeros((nh, nw))
    rx, ry = ux / 4, uy / 4         # inner half of the cell, at least 1 px
    for r in range(nh):
        y = oy + (r + .5) * uy
        y0 = int(np.floor(y - ry))
        y1 = max(y0 + 1, int(y + ry) + (1 if uy > 1 else 0))
        for c in range(nw):
            x = ox + (c + .5) * ux
            x0 = int(np.floor(x - rx))
            x1 = max(x0 + 1, int(x + rx) + (1 if ux > 1 else 0))
            out[r, c] = np.median(rgb[y0:y1, x0:x1].reshape(-1, 3), axis=0)
            al[r, c] = np.median(alpha[y0:y1, x0:x1])
    return out, al


def measure(path):
    """Guess the art-pixel size and phase from colour edges along rows/cols."""
    rgb, _ = load(path)
    res = {}
    for axis, name in ((1, "x"), (0, "y")):
        d = np.abs(np.diff(rgb, axis=axis)).sum(-1) > 60
        prof = d.sum(1 - axis).astype(float)        # edge count per position
        pos = np.arange(len(prof)) + 1
        # Every divisor of the true unit also aligns with all edges, so take
        # the largest period that scores close to the best.
        cands = []
        for u in np.arange(2, 40, .02):
            z = (prof * np.exp(2j * np.pi * pos / u)).sum()
            cands.append((abs(z) / prof.sum(), u, (np.angle(z) / (2 * np.pi) * u) % u))
        top = max(c[0] for c in cands)
        if top < .6:
            res[name] = dict(unit=1, phase=0, score=None)
            continue
        score, u, ph = max((c for c in cands if c[0] >= .85 * top), key=lambda c: c[1])
        res[name] = dict(unit=round(float(u), 2), phase=round(float(ph), 2),
                         score=round(float(score), 2))
    return res


def components(mask, join):
    """Opaque regions as (ys, xs) pixel arrays; join merges gaps."""
    grown = mask.copy()
    for _ in range(join):                      # 8-neighbour dilation
        p = np.pad(grown, 1)
        grown = np.max([p[dy:dy + mask.shape[0], dx:dx + mask.shape[1]]
                        for dy in range(3) for dx in range(3)], axis=0)
    seen = np.zeros_like(grown)
    H, W = mask.shape
    boxes = []
    for y, x in zip(*np.nonzero(grown)):
        if seen[y, x]:
            continue
        stack, pts = [(y, x)], []
        seen[y, x] = True
        while stack:
            cy, cx = stack.pop()
            pts.append((cy, cx))
            for ny in (cy - 1, cy, cy + 1):
                for nx in (cx - 1, cx, cx + 1):
                    if 0 <= ny < H and 0 <= nx < W and grown[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((ny, nx))
        ys, xs = np.array(pts).T
        sub = np.zeros_like(mask)
        sub[ys, xs] = True
        sub &= mask
        if not sub.any():
            continue
        boxes.append(np.nonzero(sub))
    return boxes


def bbox(ys, xs):
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def reading_order(boxes, row_tol):
    boxes = sorted(boxes, key=lambda b: (b[1] + b[3]) / 2)
    rows, out = [], []
    for b in boxes:
        cy = (b[1] + b[3]) / 2
        if rows and abs(cy - rows[-1][0]) <= row_tol:
            rows[-1][1].append(b)
        else:
            rows.append([cy, [b]])
    for _, r in rows:
        out += sorted(r, key=lambda b: b[0])
    return out


def fit8(col, m, centre):
    """Return 8x8 colours, 8x8 mask, native [w, h] (None if it already fits)."""
    h, w = m.shape
    if not m.any():
        return None
    ys, xs = np.nonzero(m)
    if h <= 8 and w <= 8 and not centre:
        cc, cm = np.zeros((8, 8, 3)), np.zeros((8, 8), bool)
        cc[:h, :w], cm[:h, :w] = col, m
        return cc, cm, None
    col, m = col[ys.min():ys.max() + 1, xs.min():xs.max() + 1], \
        m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = m.shape
    n = max(h, w, 8)
    cc, cm = np.zeros((n, n, 3)), np.zeros((n, n), bool)
    oy, ox = (n - h) // 2, (n - w) // 2
    cc[oy:oy + h, ox:ox + w], cm[oy:oy + h, ox:ox + w] = col, m
    pick = ((np.arange(8) + .5) * n / 8).astype(int)
    native = [int(w), int(h)] if n > 8 else None
    return cc[pick][:, pick], cm[pick][:, pick], native


def run(key):
    out = ROOT / key
    cfg = json.loads((out / "config.json").read_text())
    rgb, alpha = load(cfg["source"])
    s, al = resample(rgb, alpha, cfg["unit"], cfg.get("offset", (0, 0)))
    bgs = cfg.get("bg")
    if bgs is None and (al < 128).any():
        bgs = []                 # transparent image: alpha alone is background
    elif bgs is None:
        uniq, cnt = np.unique(np.round(s).reshape(-1, 3), axis=0, return_counts=True)
        bgs = [uniq[cnt.argmax()].tolist()]
    bg_dist = cfg.get("bg_dist", 40)
    opaque = al >= 128
    for b in bgs:
        opaque &= np.abs(s - np.array(b, float)).sum(-1) > bg_dist

    dbg = np.where(opaque[..., None], s, [255, 0, 255]).astype(np.uint8)
    Image.fromarray(dbg).resize((dbg.shape[1] * 4, dbg.shape[0] * 4),
                                Image.Resampling.NEAREST).save(out / "art_pixels.png")

    m = opaque.copy()
    for x0, y0, x1, y1 in cfg.get("mask_out", []):   # art-px boxes to ignore
        m[y0:y1, x0:x1] = False
    skip = set(cfg.get("skip", []))
    pieces = []                                      # (8x8 colours, mask, native)
    if "grid" in cfg:
        # Each connected piece goes to the cell holding its centre, so sprites
        # that stick out of their cell stay whole and neighbours never leak in.
        g = cfg["grid"]
        (gx, gy), (px, py) = g["origin"], g["pitch"]
        cells = {}
        if g.get("tile"):        # exact tiles: cut strict rectangles instead
            tw, th = g["tile"]
            for r in range(g["rows"]):
                for c in range(g["cols"]):
                    x, y = gx + c * px, gy + r * py
                    ys, xs = np.nonzero(m[y:y + th, x:x + tw])
                    if len(ys):
                        cells[(r, c)] = [(ys + y, xs + x)]
        for ys, xs in ([] if g.get("tile") else components(m, g.get("join", 0))):
            c = int(((xs.min() + xs.max()) / 2 + .5 - gx) // px)
            r = int(((ys.min() + ys.max()) / 2 + .5 - gy) // py)
            if 0 <= c < g["cols"] and 0 <= r < g["rows"]:
                cells.setdefault((r, c), []).append((ys, xs))
        for r in range(g["rows"]):
            for c in range(g["cols"]):
                n = r * g["cols"] + c + 1
                if n in skip or (r, c) not in cells:
                    continue
                ys = np.concatenate([p[0] for p in cells[(r, c)]])
                xs = np.concatenate([p[1] for p in cells[(r, c)]])
                x0, y0, x1, y1 = bbox(ys, xs)
                cx0, cy0 = gx + c * px, gy + r * py
                keep = (g.get("tile") == [8, 8] and g.get("keep_position", True))
                if keep:                 # exact 8x8 tile: keep its placement
                    x0, y0, x1, y1 = cx0, cy0, cx0 + 8, cy0 + 8
                cm = np.zeros((y1 - y0, x1 - x0), bool)
                cm[ys - y0, xs - x0] = True
                pieces.append(fit8(s[y0:y1, x0:x1], cm, not keep))
    else:
        b = cfg.get("blobs", {})
        boxes = reading_order([bbox(*p) for p in components(m, b.get("join", 1))],
                              b.get("row_tol", 4))
        boxes = [x for x in boxes if (x[2] - x[0]) * (x[3] - x[1]) >= b.get("min_area", 4)]
        for i, (x0, y0, x1, y1) in enumerate(boxes, 1):
            if i not in skip:
                pieces.append(fit8(s[y0:y1, x0:x1], m[y0:y1, x0:x1], True))
    pieces = [p for p in pieces if p is not None]
    grids = np.array([p[0] for p in pieces])
    masks = np.array([p[1] for p in pieces])
    natives = [p[2] for p in pieces]

    palette = build_palette(grids[masks], cfg.get("merge", MERGE_DIST))
    idx = np.abs(grids[..., None, :] - palette).sum(-1).argmin(-1)
    rgba_pal = np.concatenate([palette, np.full((len(palette), 1), 255)], axis=1)
    names = cfg.get("names") or [None] * len(grids)
    for d in ("png", "png_x16"):
        (out / d).mkdir(exist_ok=True)
        for f in (out / d).glob("*.png"):
            f.unlink()

    records, tiles = [], []
    for i in range(len(grids)):
        used = sorted(set(idx[i][masks[i]].tolist()))
        assert len(used) <= len(DIGITS), f"{key} #{i + 1}: too many colours"
        local = {g: n for n, g in enumerate(used)}
        rows = ["".join(DIGITS[local[idx[i, r, c]]] if masks[i, r, c] else "."
                        for c in range(8)) for r in range(8)]
        rec = {"id": i + 1, "name": names[i] if i < len(names) else None,
               "palette": [hexcol(palette[g]) for g in used], "pixels": rows}
        if natives[i]:
            rec["native_size"] = natives[i]
        records.append(rec)
        rgba = np.zeros((8, 8, 4), np.uint8)
        rgba[masks[i]] = rgba_pal[idx[i][masks[i]]]
        img = Image.fromarray(rgba, "RGBA")
        img.save(out / "png" / ("%03d.png" % (i + 1)))
        img.resize((128, 128), Image.Resampling.NEAREST).save(out / "png_x16" / ("%03d.png" % (i + 1)))
        tiles.append(img)

    with open(out / "sprites_8x8.json", "w", encoding="utf-8") as f:
        json.dump({"source": cfg["source"],
                   "format": "pixels: 8 rows of 8 chars; '.' = transparent, "
                             "otherwise a base-36 index into this sprite's palette",
                   "sheet_palette": [hexcol(p) for p in palette],
                   "sprites": records}, f, ensure_ascii=False, indent=1)
    sheet_bg = cfg.get("sheet_bg", bgs[0] if bgs else [170, 170, 190])
    contact_sheet(tiles, cfg.get("sheet_cols", 10), sheet_bg).save(out / "sheet.png")
    big = sum(1 for n in natives if n)
    print(f"{key}: {len(records)} sprites, {len(palette)} colours"
          + (f", {big} larger than 8x8 (forced)" if big else ""))


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--measure"]:
        for p in args[1:]:
            print(p, measure(p))
    else:
        keys = args or sorted(p.parent.name for p in ROOT.glob("*/config.json"))
        for k in keys:
            run(k)
