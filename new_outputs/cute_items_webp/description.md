# cute_items_webp — cute items, creatures and effects (lower-res copy)

**Source:** `art/cute-8x8-pixel-art-with-max-3-colours-per-sprite-with-the-v0-4apd2lzlv1c61.webp`
(1080x576, about 7.1 px per art pixel). This is a smaller, lossy webp copy of
the same sheet as `4apd_cute_items` (1520x812 JPEG). Its Reddit title is
"cute 8x8 pixel art with max 3 colours per sprite".

**Content:** the same 113 sprites, in the same order, as `4apd_cute_items`;
see that sheet's description for the details. In short:
- Rows 1–3 (ids 1–45) are mostly items: a mug, a bell, a heart, a battery,
  a key, a light bulb, a skull, an apple, a potion, an ice lolly, a
  mushroom, a cactus, a TV, a gem, a crown, a floppy disk, a moon and a
  rain cloud.
- Rows 4–5 (ids 46–75) mix objects (an umbrella, cocktail glasses, a
  padlock, sparkles) with animals (a cat, a chicken, a goose, a fox).
- Rows 6–8 (ids 76–113) are small monsters and critters (ghosts,
  jellyfish, frogs, dinosaurs, bunnies, bugs), ending with skulls.

**Layout:** 113 sprites, read row by row from a 15 x 8 grid. The last 7 cells
are empty. As in the 4apd sheet, the sprites keep their placement inside
the 8x8 tile.

**Style and palette:** 35 colours across the sheet, against 39 for the
4apd sheet. 100 sprites use 3 colours, 10 use 2, 2 use 4 and 1 uses 1. The
sprites use flat bright colours with no outline. The dark purple
checkerboard and black are treated as transparent.

**Differences from `4apd_cute_items`:**
- The opaque pixels match exactly in all 113 sprites.
- The exact RGB values differ a little everywhere, because of compression.
- 7 sprites lose a highlight colour, which merges into a nearby shade: ids
  4, 20, 21, 24, 37, 51 and 83.

**Caveats:** prefer `4apd_cute_items`. This copy has the same shapes but
slightly less accurate colours.
