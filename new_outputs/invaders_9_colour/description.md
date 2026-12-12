# invaders_9_colour — coloured space invaders

**Source:** `art/istockphoto-927374536-612x612.jpg` (612x612). It is an iStock
preview of a vector illustration, and no watermark is visible. Each invader
was drawn at its own scale, with art pixels of 16 px for ids 2 and 7 and about
18 px for the others. `repack.py` therefore resamples each invader on its own
into `repacked.png` (one pixel per art pixel), and that file is what
`config.json` reads.

**Content:** nine arcade-style alien invaders, each in a single flat colour:
- id 1 is an orange invader with diagonal antennae.
- id 2 is a wide, blue crab-like invader.
- id 3 is a pink invader with three legs.
- id 4 is a purple, skull-like invader.
- id 5 is a teal invader with long antennae.
- id 6 is a red, round invader on two short legs.
- id 7 is a white crab invader.
- id 8 is a green invader standing on two legs.
- id 9 is a yellow invader.

**Layout:** 9 sprites, read row by row from a 3 x 3 grid. They range from
7x6 to 8x7 art pixels.

**Style and palette:** 9 colours, one per sprite: orange, sky blue, pink,
purple, teal, red, white, green and yellow. There is no outline. The eyes are
holes that show the dark navy page, which is treated as transparent.

**Caveats:** the art-pixel grid was rebuilt for each sprite from the JPEG's
colour edges. The results matched the source by eye. Nothing was forced.
