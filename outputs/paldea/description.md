# paldea — Gen 9 (Paldea) Pokémon face icons

**Source:** `art/images.jpeg` (554x554). It is a small, low-quality JPEG, and
it is signed "GEN9" in large white letters at the bottom right. The signature
is not extracted.

**Content:** square close-up faces of Gen 9 Pokémon, not full bodies. Entries
have numbers but no names (`name: null`). The tiles seem to follow the Paldea
Pokédex order, with alternate forms as separate tiles. This would explain why
there are 139 tiles for 120 Pokémon:
- ids 1–12 appear to be the starter lines (Sprigatito, Fuecoco, Quaxly; ids
  1–9), then Lechonk and both Oinkologne forms (ids 10–12).
- ids 13–24 appear to be Tarountula, Spidops, Nymble, Lokix, the Pawmi line,
  Tandemaus with two Maushold tiles (ids 20–22), Fidough and Dachsbun.
- ids 25–31 appear to be the Smoliv line and the four Squawkabilly plumages
  (green, blue, yellow, white; ids 28–31).
- Later rows have many dark-grey and black faces (the Paradox Pokémon and
  legendaries). There are pink runs: likely the Tinkatink line (ids 45–47) and
  the Tatsugiri forms (ids 67–69, orange, pink and yellow). The last tiles (ids
  133–139) end with two purple faces. These are unidentified.

**Layout:** 139 sprites, read row by row from a 12 x 12 grid of opaque tiles
separated by dark gutters. The last row holds 7 tiles, then the signature.

**Style and palette:** every tile is a full opaque 8x8 square, with the
Pokémon's face or body colour filling the frame. 59 colours across the sheet
(`merge=70`), and 4–17 colours per sprite (10 on average). That is high for 8x8
art and comes mostly from JPEG noise that survives the merge.

**Caveats:** the source is a small JPEG, so some colours are blended or
slightly off, and close shades may be merged or split. The names above are
guesses from the order, not checked against a reference. There is no
transparency.
