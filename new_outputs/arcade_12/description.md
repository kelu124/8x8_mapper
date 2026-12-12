# arcade_12 — arcade space invaders, UFOs and rockets

**Source:** `art/8-bit-arcade-game-elements-260nw-2438148645.webp` (338x280).
A small stock-image preview titled "8-bit arcade game elements". The caption
"shutterstock.com · 2438148645" on a white band at the bottom is not part of
the art and is masked out.

**Content:** twelve retro shoot-'em-up icons in the style of Space Invaders:
- Row 1 (ids 1–4) holds four invader aliens with antennae and short legs. 1
  has two eye slots, 2 a row of three windows, 3 a frowning mouth, 4 one
  wide visor.
- Row 2 (ids 5–8) holds four flying saucers and walkers. 5 and 7 have domed
  tops and clawed legs. 6 is a flat UFO with an antenna on top. 8 is a domed
  saucer with splayed legs.
- Row 3 (ids 9–12) holds four rockets or player ships with fins. 9 and 11
  are narrow, 10 is wide with an open nose, and 12 has two round portholes.

**Layout:** 12 sprites, read row by row from a 4 x 3 grid. The sprites sit
on uneven spacing, a fraction of an art pixel off from column to column.

**Style and palette:** 1 colour, a dark slate grey (`#323b3c`). These are
silhouettes with holes for eyes, windows and gaps between legs. The light
grey page and the white caption band are treated as transparent. The holes
are deliberate negative space, so they stay transparent.

**Caveats:**
- 7 of the 12 sprites are larger than 8x8 in the source: 2 is 9x7, 8 is
  9x8, 6 and 10 are 9x9, 9 and 11 are 7x10 and 12 is 9x10. They are fitted to
  8x8 by trimming (`"trim": true`, `native_size` recorded): the rows and
  columns that best repeat a neighbour are deleted, with symmetry kept. The
  windows of 2, the portholes of 8 and the rockets 9 and 11 survive intact;
  the rockets are only a little shorter. The native-size art is in
  `art_pixels.png`.
- The source is a small lossy webp, but the image is only two flat colours,
  so the art pixels read cleanly.
