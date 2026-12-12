# fantasy_small — fantasy RPG monsters and heroes

**Source:** `art/101dd7f890b2b83332cc18fb9c531333.jpg` (232x236). A tiny,
low-quality JPEG of a dungeon-crawler style character sheet, about 4 px per
art pixel.

**Content:** a bestiary of fantasy enemies followed by a small party of
heroes. Most figures face forward and carry a weapon:
- Ids 1–9 are knights and hooded fighters: silver-helmeted soldiers with
  swords and shields (1–3, 7–9), a black hooded archer with red eyes (4), and
  green (5) and dark red (6) hooded rogues with glowing yellow eyes.
- Ids 10–18 are humanoid monsters: a red horned demon with a green shield
  (10), two orcs with clubs (11–12), a skeleton (13), a purple-robed lich or
  necromancer with a staff (14), a green goblin (15), a grey wraith with an
  open mouth (16), a yellow one-eyed floating creature (17) and a green slime
  (18).
- Ids 19–27 are beasts and more villains: a green lizard or small dragon (19),
  a grey rat with red eyes (20), a bat (21), a red spider (22), a brown dog or
  wolf (23), two orcs in a black hood and in a helmet (24–25), a red devil with
  gold horns (26) and a pale vampire in a purple coat (27).
- Ids 28–32 are the heroes: a blue wizard with a staff, a green archer, a
  silver-armoured knight with a shield, a blonde cleric or paladin and a
  blonde hero in blue.

**Layout:** 32 sprites from a 6 x 6 grid. The source rows are uneven (6, 6, 6,
5, 4 and 5 figures), so empty cells are skipped and the contact sheet packs the
sprites in reading order. The last 4 cells of the contact sheet are empty.

**Style and palette:** 24 colours across the sheet. Sprites use 2–6 colours
(mostly 3), in a dark, saturated "retro RPG" style: black or grey armour,
bright eyes, and small weapon details in brown, silver or gold.

**Caveats:** the source is a small JPEG with a non-integer pitch (about 4.02 px
per art pixel), so colours were merged hard (`merge` 60) and a few pixels may
be off by one shade. The white page is the background, so any pure white
detail is transparent here.
