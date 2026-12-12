# hlvlwk_characters_webp — pop-culture characters from cartoons, comics, films and games

**Source:** `art/spider-man-and-71-more-characters-8x8-inspired-by-johan-v0-hlvlwk2khli61.webp`
(1080x1028). This is a smaller lossy webp copy of the sheet in
`hlvlwk_characters` (`art/hlvlwk2khli61.jpg`, 1640x1562). Its Reddit title
reads "Spider-Man and 71 more characters … inspired by Johan". Prefer
`hlvlwk_characters`, which comes from the larger file.

**Content:** the same 72 fan-art characters, one franchise per row for the
most part. They appear to be Spider-Man and his foes (ids 1–9), South Park
(10–18), Mortal Kombat fighters (19–27), the Scooby-Doo gang and some
Pokémon (28–36), Futurama and Marvel heroes (37–45), the X-Men (46–54),
Harry Potter and Star Wars (55–63), and The Simpsons with a few others such
as Spyro, Harley Quinn and Sonic (64–72). See
`new_outputs/hlvlwk_characters/description.md` for the guesses for each
id. The ids match one to one. `name` is null in the JSON.

**Layout:** 72 sprites, read row by row from a 9 x 8 grid with no empty
cells. The grid in art pixels is the same as in `hlvlwk_characters`. Each
sprite is cropped and centred.

**Style and palette:** 32 colours across the sheet. Most sprites use 5–8
colours, up to 11. They are full-body chibi figures with big heads and no
outline. The flat black background is treated as transparent.

**Caveats:**
- Compared with `hlvlwk_characters`, every sprite has the same shape and
  the same split into colours, pixel for pixel. Only the colour values
  differ: they shift by up to 40 per channel because of the lossy
  compression, for example `#fefffe` against `#fdfefc` and `#e37433`
  against `#f26e13`. The sheet palettes are ordered differently too.
- As in `hlvlwk_characters`, black details inside a sprite (pupils, dark
  gaps) are transparent holes. Sprite 52 is 9x8 in the source and is
  fitted to 8x8 by trimming one column (`native_size` [9, 8]).
