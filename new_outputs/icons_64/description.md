# icons_64 — retro game icons, logos and inventory slots

**Source:** `art/DoJyAHqXgAA1VJm.jpeg` (1920x1080). A screenshot-sized JPEG
with an 8 x 8 block of icons centred on a black screen.

**Content:** a mixed set of retro video-game and home-computer icons:
- Row 1 (ids 1–8) and row 8 (ids 57–64) are dim grey framed "slot" tiles
  with a faint symbol inside each (a gem, a glove, a sword, a dotted frame, a
  hat, a chest and similar). They look like empty inventory or menu slots.
- Row 2 (ids 9–16) holds characters: what appears to be Mario (9), an
  orange-capped hero (10), Mega Man (11), an unidentified purple-haired
  character (12), Q*bert (13), a penguin (14), a blue Pac-Man ghost (15) and
  Ms. Pac-Man (16).
- Row 3 (ids 17–24) holds food and logos: a burger (18), what appear to be
  the rainbow Apple logo (20), the Atari logo (21) and the Commodore logo
  (22), cherries (23) and a strawberry (24). Ids 17 and 19 are unidentified.
- Rows 4–5 (ids 25–40) are RPG items: armour (25), a bomb (26), a sword (28),
  a spear (29), a potion or can (32), a torch (33), a shield (34), a pickaxe
  (35), bows (36, 37), a flame (38), a castle tower (39) and a green snake
  (40).
- Rows 6–7 (ids 41–56) are effects and symbols: a tornado (41), lightning
  bolts (43–45), icicles (46), a die (47) and a rainbow bar (48) in grey frames,
  what appears to be Super Meat Boy (49), a plant leaf (50), the wheelchair
  sign (51), a framed bomb (52), a leaf (53), a yellow "P" (55) and a blue
  sparkle (56).

**Layout:** 64 sprites, read row by row from an 8 x 8 grid with a 1-pixel
gutter between tiles. All cells are filled.

**Style and palette:** 24 colours across the sheet, close to a basic
"web-safe" set of saturated primaries (pure red, green, blue, yellow) plus
greys. Most sprites use 2–6 colours. The framed slot tiles use only 2
greys. The richest sprite is the rainbow tile (48), with 18 one-pixel colours.

**Caveats:** the background is black; black enclosed inside a sprite or
frame (Pac-Man ghost eyes, the penguin's body, the slot interiors) is kept
(`fill_enclosed`), black on a sprite's outer edge is transparent. JPEG
fringe colours are folded into neighbours (`despeckle`).
