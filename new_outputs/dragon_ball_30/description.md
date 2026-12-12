# dragon_ball_30 — Dragon Ball characters

**Source:** `art/pixel-eyes-8x8-dragon-ball-characters.jpeg` (520x520 JPEG).
The file name reads "pixel eyes 8x8 dragon ball characters". The JPEG is
cropped through the top row of art pixels (hair tips of ids 2 and 4) and the
bottom row (feet of ids 25–30). The extractor reads it through
`source_padded.png`, which is the same image unchanged on an 8 px white
margin, so these edge rows are kept (see `note` in `config.json`).

**Content:** 30 chibi Dragon Ball characters, shown from the front, with big
heads, two black eye pixels and short legs. Many are Saiyans with spiky black
hair. Characters that can be recognised with fair confidence:
- id 1 appears to be Goku (orange gi, blue undershirt). Ids 4, 7 and 13 are
  similar spiky-haired figures in variant outfits.
- id 3 appears to be Piccolo (green skin, white turban and cape).
- id 5 appears to be Krillin (bald).
- id 6 appears to be Master Roshi (bald, white beard, walking stick).
- id 12 appears to be Mr. Popo (black face, white turban).
- id 14 appears to be Trunks (lavender hair).
- id 19 appears to be a Super Saiyan (spiky blond hair).
- id 26 appears to be Bulma (teal hair).
The rest include white- and grey-haired figures (ids 8, 10, 18, 24), a
purple-and-white one (id 9), a brown-skinned one with a mohawk (ids 15, 21),
one with an orange bandana (id 22) and one with orange flame-like hair (id 29).
All names in the JSON are `null`.

**Layout:** 30 sprites, read row by row from a 6 x 5 grid on a white page.
The art-pixel size is about 8.15 image px. Sprites are about 6–10 art px wide
and 9–12 tall, and some stick out of their cell (the hair, Roshi's stick, the
white tip at the bottom right of id 30).

**Style and palette:** 20 colours across the sheet after merging JPEG noise.
The style is flat: skin tones, near-black hair, orange/blue gi colours, and
greens, purples and browns for the other characters. There is no outline. The
white page is treated as transparent; white areas enclosed by a sprite are
kept.

**Caveats:**
- 29 of the 30 sprites are larger than 8x8 (only id 5 fits). They are fitted
  to 8x8 by trimming (`"trim": true`, `native_size` recorded): up to 2
  columns and 4 rows that best repeat a neighbour are deleted, mostly torso
  and leg rows, so faces and eyes are kept. The bodies come out shorter and
  stockier than the source.
- White details that touch the page (the white parts of capes, hair and
  clothes on ids 3, 8, 10, 17, 18 and 24) count as background unless they are
  enclosed. Their outer edges are therefore approximate.
- Lossy JPEG: fringe colours were folded with `despeckle` 90 and `merge` 40.
  A few shades may still be off by one step.
