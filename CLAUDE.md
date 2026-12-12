# 8x8 sprites — rules

Claude's job here: help make 8x8 pixel sprites, either by extracting them
from existing sprite sheets (`pokemap.py`) or by drawing new ones in the same
format. Pipeline details, sheet layouts and gotchas are in
`.claude/CLAUDE.md`; this file holds the sprite rules themselves.

## Format (every sprite, extracted or drawn)

- Exactly 8x8. `pixels` = 8 strings of 8 chars.
- `.` = transparent. Any other char = base-36 index (`0-9a-z`) into the
  sprite's own `palette`.
- `palette` = `#rrggbb` hex, only the colours the sprite uses, ordered by
  their position in the sheet palette (most frequent colour on the sheet
  first). No unused entries, no alpha.
- One JSON object per sprite: `{id, name, palette, pixels}` (+ optional
  extras such as `native_size`). `name: null` when the subject is unknown —
  never guess.
- Each set also gets `sheet_palette` (every colour of the set), `source`
  and `format` at the top of its `pokemon_8x8.json`.
- Renders: `png/NNN_slug.png` (8x8 RGBA, transparent background),
  `png_x16/` (x16, nearest neighbour), `sheet.png` contact sheet.
  Filenames: 3-digit id + lower-case slug (`♀`→`_f`, `♂`→`_m`, drop `'`,
  `. `→`_`).

## Extracting from a sheet

1. One sample per art pixel: median colour of the inner half of the cell.
   Never resize/blur (LANCZOS etc.) the source.
2. Snap colours to a shared palette by greedy merging, most frequent first
   (`MERGE_DIST` = 28; raise per sheet for lossy sources: 50 for the JPEG
   `alt151`, 70 for the tiny `paldea` JPEG).
3. Background = median colour of the image; cells within `BG_DIST` of it
   become transparent. Opaque-tile sheets keep every pixel (`transparent=False`).
4. Prefer the lossless original of a sheet over a webp/JPEG copy.
5. Sprites larger than 8x8: crop to their bounding box, record
   `native_size`, then trim (`"trim": true` in `extract8.py`): delete, per
   axis, the columns/rows that best repeat a neighbour, keeping left-right
   symmetry. The user chose this over nearest-sampling, which deletes the same
   number of lines blindly (and, on a square canvas, rows that already fit).
   `alt151` (pokemap.py) still uses the older centre + nearest-sample fit.
6. Missing or unidentifiable sprites: leave them out or number them; say so in
   the notes rather than inventing data.
7. After any change, compare `sheet.png` with the source image by eye, and
   count sprites against the source.
8. Cutting (`extract8.py`): exact 8x8 tiles → strict `tile` cuts, which keep
   placement and split sprites that touch; regular layouts with overhanging
   sprites → `grid` (each connected piece goes to the cell holding its
   centre); free-form → `blobs`. Prefer grid/tile over blobs: blobs split
   sprites made of separate parts and merge neighbours that touch.
9. Background: alpha only for transparent images (the colour under
   transparent pixels is meaningless); otherwise list every background colour
   (checkerboards, panels, borders) and lower `bg_dist` (~30) when pale sprite
   colours sit close to a white page. Use `fill_enclosed` to keep
   background-coloured areas enclosed by a sprite (white bodies inside an
   outline, black pupils on a black sheet); in tile mode it floods per tile.
   Use `despeckle` (~90) on lossy sources to fold 1–2-pixel fringe colours
   into an adjacent similar colour. Check the result on a contrasting
   `sheet_bg`: white-on-white or black-on-black hides mistakes.
10. Non-sprite elements (buttons, titles, signatures, watermarks) are removed
    with `mask_out`/`skip`, never left in the data.

## Drawing a new sprite

Keep it consistent with the extracted sets:

- Silhouette first: the subject must read at 1x. Typical coverage is 20–35
  filled pixels of 64; the subject fills most of the 8x8 box and sits
  centred, feet/base on the bottom rows.
- 2–5 colours (median 3–4 in the sets); a dark outline or dark accent
  colour counts as one. Use the target set's `sheet_palette` when adding to
  an existing set — no new colours without asking.
- One pixel per feature: eyes, cheeks, tail tips are single pixels; avoid
  isolated stray pixels that are not a feature.
- Transparent background (`.`); no anti-aliasing, no semi-transparent
  pixels.
- Show the result as the `pixels` grid plus an x16 PNG, and let the user
  judge before writing it into a set.

## Working rules

- Regenerate with `python3 pokemap.py`; outputs are committed and pushed
  to `main`.
- Names follow National Pokédex order.
- When a source doesn't fit the 8x8 model, ask the user before forcing it.
- Every sheet folder gets a `description.md` describing what the sheet
  depicts (title, Source, Content, Layout, Style and palette, Caveats; see
  `new_outputs/4apd_cute_items/description.md`). A Stop hook
  (`.claude/hooks/check_descriptions.sh`, wired in `.claude/settings.json`)
  blocks finishing a turn while any sheet folder lacks one.
