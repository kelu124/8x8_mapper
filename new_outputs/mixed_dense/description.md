# mixed_dense — animals, monsters and an RPG cast

**Source:** `art/70ac1b166f3ebfc77b8ca93b1a0cc4ac.jpg` (256x416). A small JPEG
of a densely packed sheet, 4 px per art pixel, with no gutter between tiles.

**Content:** a large, mixed RPG-style set that moves from animals and monsters
to a cast of people, then plants and undead:
- Ids 1–16 are animals and creatures: a fox, a dog, a black dog, a green
  snake, an orange cat, a brown bear, a golden crab, two red "space invader"
  monsters (8–9), a green frog-like blob, an orange flame spirit, a blue ghost,
  a grey stone golem, a small purple potion (14), a blonde figure in white and
  a striped spinning top or hive (16).
- Ids 17–24 are golden beasts (apes, crabs and centaur-like figures), ending
  with a green-skinned zombie (24).
- Ids 25–31 are skeletons (one with a red shield, one with a spear), a
  crowned figure in green, grey gargoyles and a brown cloaked figure.
- Ids 32–39 are pure black silhouettes that grow in size from a small blob to
  a tall shadow monster (32–37), a black spiked shape (38) and a white ghost
  (39).
- Ids 40–71 are people: villagers, knights, wizards, archers, scientists and
  princesses. Some have dark skin and many have coloured hats or hair (blue,
  red, purple, pink, green).
- Ids 72–79 are grey wolves or werewolves. Ids 80–87 are green plants, vines
  and snakes, plus a berry bush (87).
- Ids 88–103 are green-skinned zombies in peasant clothes mixed with farmers
  in straw hats (94, 102), a black-hatted figure (100) and a grey-haired old
  man (103).

**Layout:** 103 sprites, read row by row from an 8 x 13 grid. The empty cell
at the end of the first source row is skipped, so contact-sheet rows are
shifted by one from the source rows. The last cell of the contact sheet is
empty.

**Style and palette:** 72 colours across the sheet, the most of these four
sheets. Sprites use 1–12 colours (the silhouettes 32–38 use just black). The
people have small skin-tone faces with two black eyes and full-body clothing.

**Caveats:** the tiles touch, so JPEG bleed from neighbours left stray fringe
colours; colours used by only 1–2 pixels next to a similar colour are folded
into it (`despeckle`). White areas enclosed inside a sprite are kept
(`fill_enclosed`, flooded per tile). The ghost (39) is still mostly hollow:
its outline is open, so its inside touches the page.
