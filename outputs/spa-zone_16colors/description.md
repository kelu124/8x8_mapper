# spa-zone_16colors — all 151 Gen 1 Pokémon in the PICO-8 palette

**Source:** `art/all-151-gen-1-pokemon-as-8x8-pixel-art-with-16-colors-v0-wfnbxtpk9owf1.webp`
(1080x1169), from r/Pokemonart (post 1od9l3f). The sheet's title reads "all 151
Gen 1 Pokémon as 8x8 pixel art with 16 colors". The last row ends with a
yellow "SPA-ZONE.DE" signature, which is not extracted.

**Content:** the 151 original Pokémon in National Pokédex order, Bulbasaur (id
1) to Mew (id 151). Names are in the JSON. Each sprite is a whole-body side or
front view, often reduced to a silhouette with one or two details:
- ids 1–12 are the starters and the bug lines (Caterpie, Weedle).
- ids 13–60 run through the birds, rats, snakes, Pikachu, Nidoran, Clefairy,
  Vulpix, Zubat, Oddish, Diglett, Meowth and Poliwag lines.
- ids 61–120 cover Abra to Staryu. Single-colour shapes stand out: the grey
  Geodude line (ids 74–76), the Magnemite pair (ids 81–82) and the purple
  ghosts (ids 92–94).
- ids 121–151 are Starmie to the legendary birds, the Dratini line, Mewtwo (id
  150) and Mew (id 151).

**Layout:** 151 sprites, read row by row from a 12 x 13 grid. Each grid cell is
89 px with 10 px per art pixel. The last row holds 7 sprites, then the
signature.

**Style and palette:** the fixed 16-colour PICO-8 palette. All 16 colours are used:
black is the background, but enclosed black is kept. Sprites use 1–5 colours each (3.1 on
average), as flat fills with no outline. Dark navy and dark grey stand in for
black on dark Pokémon (Gastly, Onix, Snorlax).

**Caveats:** black is the background colour. Black enclosed inside a sprite
(eyes, mouths) is kept (`fill_enclosed`, restored in 25 sprites such as
Meowth, Kadabra, Chansey and Mewtwo); black on a sprite's outer edge, often
an eye at the edge of the head, is still transparent. The sprites
keep their placement inside the 8x8 tile.
