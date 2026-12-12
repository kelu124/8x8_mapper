# emoji_people — emoji-style faces, characters and figures

**Source:** `art/people.jpeg` (112x104). Despite the `.jpeg` name the file is
a lossless RGBA PNG at 1 pixel per art pixel, with real transparency. The name
matches the "People" emoji category; it is one of three sheets from the same
set, with `emoji_animals` and `emoji_travel`.

**Content:** people, costumed characters and monsters. Many look like
pop-culture references, but few are clear at this size:
- Rows 1–5 (ids 1–70) are mostly portraits and busts on a coloured background:
  a heart face (1), a smiley (33), a devil or trident (36), a grinning mouth
  (41), a skull (53) and many hatted, masked or helmeted heads. A cowled black
  head with a pink face (18) looks like Batman, and a black hood with a white
  mask (56) looks like Ghostface from Scream.
- Rows 6–10 (ids 71–140) are mostly transparent heads and creatures: a red
  ghost with blue eyes (80) like the Pac-Man ghosts, a green big-eared figure in
  a brown robe (78) that appears to be Yoda, a knight's helmet (83), eyeballs
  (105, 124), a ghost (122), skulls (120–121), a green alien (119) and a man
  in a tuxedo (126).
- Rows 11–13 (ids 141–181) are mostly full-body figures: crowned heads
  (143–144), sword-bearing warriors (145–148, 161–162), a green muscleman
  (153) that appears to be the Hulk, a ghost (160), a clown (166), a snowman
  (171) and a Scream mask again (177).

**Layout:** 181 sprites, read row by row from a 14 x 13 grid of 8x8 tiles with
no gutter. The last cell is empty.

**Style and palette:** 10 colours across the sheet, the bright "Open Color"
set shared by all three emoji sheets; skin is drawn in pink. Sprites use 1–8
colours, about 4.5 on average. 48 sprites fill the whole tile, mostly in the
first five rows.

**Caveats:** none known. The source is already 8x8 per tile, so the
extraction is exact. Sprites 106 and 107 are the same figure in different
colours (green and red).
