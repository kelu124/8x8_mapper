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
All 28 are fitted to 8x8 by trimming (`"trim": true`, `native_size`
recorded). The least informative column, usually the middle one, is deleted,
so each invader stays symmetric and keeps its eyes, antennae and legs, but
drops 1–3 pixels of its centre detail (for example the middle eye of id 1).
The height already fits, so no row is lost.
