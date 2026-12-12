# hlvlwk_characters — pop-culture characters from cartoons, comics, films and games

**Source:** `art/hlvlwk2khli61.jpg` (1640x1562). A black sheet of small
fan-art characters, each row grouped by franchise. Names below are best
guesses from the pixels; none are stored in the JSON (`name` is null).

**Content:** a "who's who" of pop culture, mostly one franchise per row:
- Row 1 (ids 1–9) appears to be Spider-Man and his foes: Spider-Man (1), a
  black-and-red Spider-Man such as Miles Morales (2), Mysterio with his glass
  helmet (3), Doctor Octopus with four metal arms (4), Electro (5), the Lizard
  (6), Kingpin (7) and the Green Goblin on his glider (9). 8 is unidentified.
- Row 2 (ids 10–18) is South Park: Stan, Kyle, Cartman and Kenny (10–13),
  probably Mr. Mackey (14), Butters (15), Mr. Hankey in a Santa hat (16) and
  Towelie (18). 17 is unidentified.
- Row 3 (ids 19–27) is a row of martial-arts fighters, likely Mortal Kombat:
  a blue ninja (19, Sub-Zero), a dark fighter with metal arms (21, Jax),
  bare-chested fighters (22–24), a wide grey hat (25, Raiden) and a blonde
  kicking fighter (26). 20 and 27 are unidentified.
- Row 4 (ids 28–36) is the Scooby-Doo gang (28–32: Daphne, Shaggy, Scooby,
  Velma, Fred), then four Pokémon-like creatures (33–36), perhaps
  Bulbasaur, Pikachu, Charmander and Meowth.
- Row 5 (ids 37–45) starts with Futurama (37–41: Leela, Fry, Professor
  Farnsworth, Bender with his cigar, Zoidberg), then Marvel heroes: Captain
  America with his shield (42), Black Widow (43) and Iron Man firing a beam
  (44). 45 (pink and yellow, caped) is unidentified.
- Row 6 (ids 46–54) is the X-Men and friends: Wolverine (46), Deadpool with
  swords (47), Cyclops (48), Gambit (49), Rogue (50), Jubilee (51), a big
  brown brute (52, perhaps Juggernaut), Magneto (53) and Mystique (54).
- Row 7 (ids 55–63) mixes Harry Potter (55–58: Draco, Ron, Hermione or
  Ginny, Harry) and Star Wars (60 Boba Fett, 61 Yoda with a green
  lightsaber, 62–63 perhaps Rey and Han Solo or Kylo Ren). 59 (white mask,
  blue robe, staff) is unidentified.
- Row 8 (ids 64–72) seems to hold The Simpsons (66 Mr. Burns, 67 Kang or
  Kodos in a glass dome, 68 Homer with a beer; 64–65 unidentified), an
  unidentified man in a grey shirt (69), Spyro (70), Harley Quinn (71) and
  Sonic (72).

**Layout:** 72 sprites, read row by row from a 9 x 8 grid with no empty
cells. Each sprite is cropped and centred, so its position inside the cell
is not kept.

**Style and palette:** 32 colours across the sheet. Sprites are busy for
their size: most use 5–8 colours, up to 11 (only 7 use 3–4). They are
full-body chibi figures with big heads. There is no outline. The flat black
background is treated as transparent.

**Caveats:**
- Black means background, so black details inside a sprite (pupils, such as
  the South Park eyes, and dark gaps) are transparent holes (35 enclosed
  one-pixel holes on the sheet).
- Sprite 52 (the big brown brute) is 9x8 in the source and was forced to
  8x8 by nearest sampling (`native_size` [9, 8]), so a column is lost.
- The source is a JPEG, so artefacts were merged into the nearest colour.
  Shades that are very close may have merged too.
