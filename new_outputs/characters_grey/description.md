# characters_grey — fantasy RPG party and monsters

**Source:** `art/capture_0.png` (777x247). A screenshot of a sprite sheet on
a grey checkerboard (alternating 128 and 192 grey blocks), probably taken
from an editor.

**Content:** a generic fantasy RPG cast in one shared body shape, with
many palette-swapped variants:
- Rows 1–4 (ids 1–64) are mostly humanoids standing with arms out:
  - blond and brown-haired villagers in different tunics (1–4, 17–20, 35–36,
    51–52);
  - wizards in pointed hats, in green, blue, teal and orange (5–8, 37–40,
    53–56);
  - helmeted knights with coloured plumes (21–24, 27);
  - pink and red witches (33–34, 49–50);
  - grey-haired dwarves or old men (41–42, 57–58);
  - more villagers (43–45, 59–61).
  Monsters sit among them: goblins (10–13), red, navy, black and purple
  horned imps (14–15, 30–31, 46–47, 62–63), each column ending in a grey imp
  (16, 32, 48, 64), plus a skeleton-like figure (29). Animals: a brown horse
  (9) and a deer (25).
- Row 5 (ids 65–80): four small slimes or cubes (65–68), two big-eared
  gremlins (69–70), green orcs (71–74) and lime-green goblins (75–80).

**Layout:** 80 sprites, read row by row from a 16 x 5 grid of 8 x 8 tiles
with no gutter. All cells are filled.

**Style and palette:** 27 colours. They match the DB32 (DawnBringer 32)
palette. Sprites use 3–7 colours each, usually 4–6. Faces are a simple
skin block with black eyes. The sheet is shown on a dark navy background.

**Caveats:** both checkerboard greys are treated as transparent, so any
pixel of exactly those greys would be lost (none seen). Many sprites are
recolours of the same shape.
