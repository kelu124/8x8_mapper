# kanto — the 151 Kanto Pokémon, tiny muted sprites

**Source:** `art/6q13qraf7e191.png` (1020x1600), from r/PixelArt (post uwmud1).
This is the lossless original of
`kanto-pokémon-sprites-8x8-v0-6q13qraf7e191.webp`.

**Content:** the 151 Gen 1 Pokémon in National Pokédex order, Bulbasaur (id 1)
to Mew (id 151). Names are in the JSON. Many basic forms are drawn smaller
than 8x8 and grow with evolution. Weedle, Kakuna, Rattata, the Nidoran pair,
Zubat, Bellsprout, Geodude and Horsea (ids 13, 14, 19, 29, 32, 41, 69, 74,
116) use 11 pixels or fewer:
- ids 1–30 are the starters, bugs, birds, rats, snakes, Pikachu, Sandshrew and
  Nidoran♀.
- ids 31–80 run from Nidoqueen to Slowbro. Vileplume (id 45) and the winged
  Venomoth (id 49) are among the larger shapes.
- ids 81–130 run from Magnemite to Gyarados. They include the purple Gastly
  line (ids 92–94), Onix as a grey ring (id 95) and the Voltorb pair (ids
  100–101).
- ids 131–151 are Lapras to Mew. They include the fossils, Snorlax (id 143),
  the three legendary birds (ids 144–146), the Dratini line, Mewtwo and Mew.

**Layout:** 151 sprites, read row by row from a 10 x 16 grid. Each cell is
100 px with 10 px per art pixel. The last row holds only Mew.

**Style and palette:** 40 colours across the sheet. Sprites use 2–9 colours
each (4.1 on average), in soft, slightly desaturated tones with darker shading
pixels and black eyes. On the source, the sprites sit on a flat charcoal
background (#262627), which is treated as transparent here.

**Caveats:** none known. The sprites keep their placement inside the 8x8 tile,
so small Pokémon sit low in the tile with empty space around them.
