# 8x8_mapper

Turns sprite-sheet images of Pokémon pixel art into 8x8 data: one JSON object
per Pokémon plus PNG renders.

## Run

```
python3 pokemap.py          # Pokémon sheets -> outputs/
python3 extract8.py [key]   # other sheets  -> new_outputs/<key>/
python3 extract8.py --measure art/<image>   # guess art-pixel size + phase
```

Pokémon sheet layouts live in the `SHEETS` dict in `pokemap.py`; every other
sheet has its own `new_outputs/<key>/config.json` (options documented at the
top of `extract8.py`). `test.ipynb` is the
original exploratory notebook (LANCZOS resize — superseded by `pokemap.py`).

## Layout

- `art/` — source images. Git-ignored (`art/.gitignore`), so they exist only
  locally; re-download if missing.
- `outputs/<sheet>/pokemon_8x8.json` — `{id, name, palette, pixels}` per
  Pokémon. `pixels` = 8 strings of 8 chars, `.` transparent, otherwise a
  base-36 index into that Pokémon's own `palette`. `sheet_palette` lists all
  colours of the sheet. `alt151` entries also carry `native_size`.
- `outputs/<sheet>/png/NNN_name.png` (8x8 RGBA), `png_x16/` (128x128 nearest),
  `sheet.png` (contact sheet — compare it with the source image after changes).

- `new_outputs/<key>/` — one folder per non-Pokémon sheet: `config.json`,
  `sprites_8x8.json` (`{source, format, sheet_palette, sprites}`, all
  `name: null`), `png/NNN.png`, `png_x16/`, `sheet.png`, and
  `art_pixels.png` (sheet at 1 px per art px, background in magenta).
- Every sheet folder (both trees) has a `description.md` of its content.

- `usecase/<name>/` — projects that use the sprites, each with a `README.md`.
  `pokemon_8x8`: Arduino sketch for the Waveshare ESP32-S3-Matrix, a random
  `alt151` sprite every 20 s. Its `sprites.h` is generated: after changing
  `outputs/alt151/`, rerun `make_sprites.py` then `test_display.py` there.
- `TODO.md` — open work; keep it up to date.

## Pokémon sheets (`outputs/`)

| key | source | layout | notes |
|---|---|---|---|
| `spa-zone_16colors` | `all-151-gen-1-…wfnbxtpk9owf1.webp` (r/Pokemonart 1od9l3f) | grid 12 cols, origin (10,10), pitch 89, 10 px/art px | PICO-8 palette; black = background; enclosed black (eyes) kept via `fill_enclosed` |
| `kanto` | `6q13qraf7e191.png` (r/PixelArt uwmud1) | grid 10 cols, origin (20,0), pitch 100, 10 px/art px | lossless original of `kanto-pokémon-sprites-8x8-v0-6q13qraf7e191.webp`; 40 colours |
| `paldea` | `images.jpeg` | 12x12 opaque tiles, found from dark gutters | 139 tiles ≠ 120 Gen 9 Pokémon → numbered, `name: null`; small JPEG, `merge=70` |
| `alt151` | `e483328b4a83dc325eac4f3f459d20d7.jpg` | free-form, 8 px/art px, row band every 10 art px | sprites up to 13x9, cut per row then centred + nearest-sampled to 8x8; no Krabby/Kingler (149 entries, keyed by Pokédex id); white parts (Seel, Dewgong, Goldeen) lost on white page — no outline and exactly #ffffff like the page, so unrecoverable; rows 7, 9, 11 use hand-set `cuts` |

## Other sheets (`new_outputs/`)

| key | source (`art/`) | sprites | cut |
|---|---|---|---|
| `4apd_cute_items` | `4apd2lzlv1c61.jpg` | 113 | 8x8 tiles, checker bg |
| `cute_items_webp` | `cute-8x8-…4apd2lzlv1c61.webp` | 113 | smaller copy of the above |
| `animal_faces` | `9e5e0088…f76e9.jpg` | 39 | grid; back-arrow button masked |
| `characters_100` | `g8ypig6ybwl41.png` | 100 | grid; black bg, enclosed black kept; signature masked |
| `characters_36` | `dcwfpgm-….png` | 36 | 8x8 tiles, alpha bg |
| `characters_grey` | `capture_0.png` | 80 | 8x8 tiles; bottom row cut off in the source |
| `characters_khaki` | `images (1).jpeg` | 56 | 8x8 tiles |
| `emoji_animals` / `emoji_people` / `emoji_travel` | `animals-and-nature.jpeg`, `people.jpeg`, `travel-and-places.jpeg` (really PNGs) | 116 / 181 / 52 | unit 1, 8x8 tiles, alpha bg |
| `fantasy_small` | `101dd7f8…31333.jpg` | 32 | grid, fractional pitch |
| `farm_animals_16` | `ql9z0pp2s2aa1.png` | 16 | grid |
| `ghosts_100` | `100-8x8-…ghosts….webp` | 100 | 8x8 tiles; white bodies kept via `fill_enclosed` |
| `ghosts_100_banner` | `IVeOJO7G….png` | 96 | grid; backdrop + title masked; 96, not 100 |
| `hlvlwk_characters` | `hlvlwk2khli61.jpg` | 72 | grid; 1 sprite 9 wide, trimmed |
| `icons_64` | `DoJyAHqXgAA1VJm.jpeg` | 64 | 8x8 tiles, black bg, enclosed black kept, despeckled |
| `images_png_animals` | `images.png` | 16 | grid (cells 10 px, sprites ≤ 9) |
| `invaders_16` / `invaders_16_small` | `1000_F_86554402….jpg`, `collection-funny-retro-monsters….webp` | 16 / 16 | 8x8 tiles; identical results |
| `mixed_dense` | `70ac1b16….jpg` | 103 | 8x8 tiles, despeckled; tile 40 ghost hollow (open outline) |

| `invaders_28_white` | `05c2d188-….avif` | 28 | grid 4x7; white on black, eyes are holes; all 9 wide → trimmed (middle column) |
| `invaders_9_colour` | `istockphoto-927374536-612x612.jpg` | 9 | each invader at its own scale → `repack.py` resamples into `repacked.png` (1 px/art px) first |
| `glyphs_1bit` | `6144dce5….jpg` | 137 | 16x9 8x8 tiles, 1-bit black, "1" label masked |
| `arcade_12` | `8-bit-arcade-game-elements-….webp` | 12 | grid 4x3, stock caption masked; 7 sprites up to 9x10 trimmed to 8x8 |
| `hlvlwk_characters_webp` | `spider-man-and-71-more-…hlvlwk2khli61.webp` | 72 | smaller copy of `hlvlwk_characters`; same masks, colours differ slightly |
| `icons_100` | `CSHLy-jVEAQiY8q.png` | 100 | 10x10 8x8 tiles, PICO-8 on black; `fill_enclosed` + per-pixel `mask_out` keeps deliberate holes |
| `dragon_ball_30` | `pixel-eyes-8x8-dragon-ball-characters.jpeg` | 30 | grid 6x5 via `source_padded.png` (JPEG cut at top/bottom); 29 trimmed from up to 10x12 |
| `pmlomb_1bit_set` | `pmlomb8x81bitset_x300.png` | 251 | 12x21 8x8 tiles, 1-bit white on black; title masked; multi-tile pieces cut per tile |

Not processed: `g8ypig6ybwl41 (1).png`, `images (2).jpeg` and
`dcwfpgm-… (1).png` (identical copies), and
`kanto-pokémon-…webp` (lossy copy of `kanto`).

## Gotchas

- Reddit can't be fetched from this environment (curl, WebFetch and the Chrome
  extension are all blocked) — ask the user to download images into `art/`.
- Sample the centre of each art pixel (median), never resize-blur; webp/JPEG
  artefacts are removed by palette merging (`MERGE_DIST`, per-sheet `merge`).
- Names assume standard National Pokédex order.

- "Black" in the extracted sets is rarely `#000000` (`alt151` `#030104`,
  `spa-zone` `#020101`): test for near-black, not equality.

## Working preferences

- Generated outputs (JSON + PNGs) are committed to git and pushed to `main`.
- When a sheet doesn't fit the 8x8 model, ask; for `alt151` the user chose
  "force to 8x8" over keeping native sizes or skipping.
