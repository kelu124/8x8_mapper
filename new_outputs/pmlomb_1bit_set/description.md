# pmlomb_1bit_set — 1-bit game tileset: creatures, items, font and UI

**Source:** `art/pmlomb8x81bitset_x300.png` (336x576 palette PNG, shown at
x3). A header reads "pmlomb.wordpress.com" and "PMLOMB 1BIT 8X8 SET", and the
whole set sits inside a thin white frame. The header and the frame are not
tiles, so they are left out.

**Content:** a general-purpose tileset for a small game, read row by row:
- Rows 1–3 (ids 1–36): creatures. There are skulls, ghosts, space-invader-like
  aliens, robots, bugs and small walking figures. Ids 14–16 look like low
  mounds or hills.
- Rows 4–8 (ids 37–96): items and icons. These include a lightning bolt (37),
  hearts (39–42), a check mark (43), swords and daggers (49–50, 58–59),
  shields (51–52), a bell (64), what appear to be keys and wands (66–69), a
  musical note and level bars (76–77), male and female symbols (80–81), a house and an
  up arrow (85–86), a menu icon (87), a feather pen (89), fruit and plants (91–94) and
  a cross (95).
- Rows 9–11 (ids 97–132): UI pieces. Square, rounded and dotted frames
  (97–108, 113–115), round buttons (109–112), hands (117–119) and speech
  bubbles (122–132).
- Rows 12–16 (ids 133–192): a small font. Lower-case a–z (133–158), digits
  0–9 (159–168), then `& $ ( ) [ ] ? ! / \ < > # . , ; : + - =` and four
  small arrow heads (189–192).
- Row 17 (ids 193–204): round faces with different expressions.
- Rows 18–21 (ids 205–251): tiles for building larger pieces. There are a
  solid block (205), dither and stripe patterns (206–215), bars and pipes,
  window and panel corners, diagonal lines and framed buttons (241–251).

**Layout:** 251 tiles, cut from a 12 x 21 grid of touching 8x8 tiles. The
grid has 252 cells; cell 229 (row 20, column 1) is empty and is dropped, so
ids from 229 on are one less than their cell number. The pieces at the
bottom that span several tiles (frames, panels, pipes) are cut per tile, so
each part becomes its own sprite.

**Style and palette:** 1 colour. The art is strictly 1-bit: white pixels on a
black page, and the black is treated as transparent here. Holes inside
shapes (eyes, letter counters, frame interiors) are deliberate negative
space and stay transparent.

**Caveats:** the multi-tile pieces in rows 18–21 only make sense when their
tiles are put back together. Identifications of small icons are best
guesses.
