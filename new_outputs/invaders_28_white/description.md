# invaders_28_white — white space invaders

**Source:** `art/05c2d188-7baa-4705-aa9e-09d8e1d28dff.avif` (857x1200). It is
a poster-style AVIF with no title or credit.

**Content:** 28 different alien invaders in the style of the classic arcade
game. Most have two antennae or horns, a body with two or three eye holes and
legs or claws along the bottom. They are variations on a few body plans:
- Rows 1–3 (ids 1–12) are squat, pyramid-like crab and squid shapes with
  antennae.
- Row 4 (ids 13–16) has rounder heads with long, straight legs.
- Row 5 (ids 17–20) has wide, flat domed heads, a bit like saucers.
- Rows 6–7 (ids 21–28) go back to the crab shapes. The bottom row is one art
  pixel taller (9x7).

**Layout:** 28 sprites, read row by row from a 4 x 7 grid. There are no gaps
in the grid.

**Style and palette:** 1 colour. The art is pure white on a black page, and
the black page is treated as transparent. Eyes and gaps are holes that show
the page through, so they stay transparent.

**Caveats:** every invader is 9 art pixels wide (9x6, or 9x7 for ids 25–28).
All 28 were forced to 8x8, with `native_size` recorded: each one is centred
on a 9x9 canvas and nearest-sampled. This drops one column and usually one row.
Symmetry is lost and some details vanish. For example, id 1 loses its row of
eye holes. Treat these sprites as approximations of the source.
