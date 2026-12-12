# emoji_travel — emoji-style travel, places and vehicles

**Source:** `art/travel-and-places.jpeg` (64x56). Despite the `.jpeg` name the
file is a lossless RGBA PNG at 1 pixel per art pixel, with real transparency.
The name matches the "Travel & Places" emoji category; it is one of three
sheets from the same set, with `emoji_animals` and `emoji_people`.

**Content:** landscapes, buildings and vehicles:
- Rows 1–4 (ids 1–32) are mostly opaque scene tiles: map-like road, river and
  rail tiles with green fields (10–15), a desert (9), a city at night (16), a
  chequered flag (19), a snowy mountain (20), a city skyline (24), a pyramid
  (28) and a hospital with a red cross (32). Several tiles are abstract at
  this size and stay unidentified.
- Rows 5–7 (ids 33–52) are mostly vehicles and buildings: an aeroplane (35), a
  red car (36), a sunset over the sea (37), a rocket (38), the Earth at night
  (40), a yellow taxi or car (41), a starry night (43), a torii gate (44), a
  desert island with a palm (45), a sailing boat (46), a police car (48), a
  house (49), a lorry (50), a church with a cross (51) and a white building
  with towers (52).

**Layout:** 52 sprites, read row by row from an 8 x 7 grid of 8x8 tiles with
no gutter. The last 4 cells are empty.

**Style and palette:** 10 colours across the sheet, the bright "Open Color"
set shared by all three emoji sheets. Sprites use 1–10 colours, about 4.3 on
average. 31 sprites fill the whole tile with a background.

**Caveats:** none known. The source is already 8x8 per tile, so the
extraction is exact.
