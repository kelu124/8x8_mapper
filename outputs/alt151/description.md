# alt151 — Gen 1 Pokémon, alternative free-form sheet

**Source:** `art/e483328b4a83dc325eac4f3f459d20d7.jpg` (936x1048), a JPEG of
Gen 1 sprites drawn at varying sizes on a white page.

**Content:** 149 of the 151 Gen 1 Pokémon in National Pokédex order, keyed by
Pokédex id. Krabby and Kingler (#98, #99) are not on the sheet, so after #97
the sheet position and the id differ by 2. Names are in the JSON. Most
Pokémon are drawn side-on, facing right, as chunky full-body figures:
- #1–#31 are the starters, the bug and bird lines, the rats, the snakes,
  Pikachu, Sandshrew and the Nidoran♀ line.
- #32–#80 run from Nidoran♂ to Slowbro. They include the blue Poliwag line
  (#60–62) and the yellow Abra line (#63–65).
- #81–#130 run from Magnemite to Gyarados (without #98–99). They include the
  purple Grimer and Gastly lines (#88–94) and the red Voltorb pair (#100–101).
- #131–#151 are Lapras to Mew: the Eevee family, the fossils, Snorlax, the
  legendary birds, the Dratini line, Mewtwo and Mew.

**Layout:** 149 sprites, read row by row. The source has 13 rows of sprites,
one every 10 art pixels at 8 px per art pixel, with 11–13 sprites per row and
no fixed grid. Each sprite is cut out of its row. Rows 7, 9 and 11 use
hand-set column cuts.

**Style and palette:** 19 colours across the sheet, and 1–6 colours per
sprite (3.4 on average). The colours are flat and pastel (mint, salmon, sky
blue, lilac, pink, cream), with black eyes and no outline. The white page is
treated as transparent.

**Caveats:** the native sprites range up to 13x9 (see `native_size`), and 70
of the 149 are larger than 8 in at least one direction. Each sprite is centred
on a square canvas and nearest-sampled down to 8x8, so wide sprites (Ninetales,
Vaporeon, Goldeen, Arcanine) lose columns and look squashed. Since white
cannot be told apart from the page, white parts are lost. Seel (#86) and
Dewgong (#87) are reduced to a few eye pixels (Dewgong to just 2). Goldeen
(#118) also loses its white body and keeps only a few red, cream, blue and black pixels.
