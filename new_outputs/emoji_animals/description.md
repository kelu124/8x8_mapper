# emoji_animals — emoji-style animals and nature

**Source:** `art/animals-and-nature.jpeg` (88x88). Despite the `.jpeg` name the
file is a lossless RGBA PNG at 1 pixel per art pixel, with real transparency.
The name matches the "Animals & Nature" emoji category; it is one of three
sheets from the same set, with `emoji_people` and `emoji_travel`.

**Content:** animals, plants and weather, in the spirit of emoji. The sheet
starts with framed icons and ends with free-standing silhouettes:
- Rows 1–6 (ids 1–66) are mostly opaque tiles with a coloured background:
  a frog (2), a poop-like brown blob (4), a horse or bull face (7), a duckling
  (10), an elephant (13), an owl (14), a frog face (16), a sunflower (17),
  bamboo (18), a bear face (20), a zebra or similar striped animal (21), a bat
  (31), a goose (35), a cactus (36), a penguin (43), a snail-like spiral (45),
  snowflakes (47), a panda (51), a fish (55) and black-and-white cats (62–63).
  Many of these tiles are hard to read at this size and stay unidentified.
- Rows 7–11 (ids 67–116) are animals and plants on a transparent background:
  a goat (71), a deer (74), a bee (76), a goldfish bowl (78), a pig (79), a
  chicken (80), a sprout (81), a black cat (83), a palm tree (88), a turtle
  (89), a crocodile (90), a long-necked dinosaur (91), a T-rex (92), a volcano
  (93), a mouse (94), a white owl (96), a fire-breathing dragon (97), a rose
  (98), a tree (101), a rain cloud (107), red-capped mushrooms (108, 114), a
  duck (109), a sun (111), a flamingo (112), a rabbit (113) and a hen (116).

**Layout:** 116 sprites, read row by row from an 11 x 11 grid of 8x8 tiles with
no gutter. The last 5 cells are empty.

**Style and palette:** 10 colours across the sheet, the bright "Open Color"
set (green, blue, red, pink, orange, yellow, brown, near-black, grey, white)
shared by all three emoji sheets. Sprites use 1–8 colours, about 4 on average.
38 sprites fill the whole tile; the rest are silhouettes without outline.

**Caveats:** none known. The source is already 8x8 per tile, so the
extraction is exact.
