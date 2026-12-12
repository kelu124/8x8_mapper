# characters_khaki — cartoon and game characters

**Source:** `art/images (1).jpeg` (447x447). A small JPEG of a character
grid on a khaki background.

**Content:** fan-art heads and figures, grouped by show or game:
- Row 1 (ids 1–8): Mario (1) and Luigi (2), then what appear to be Steven
  Universe characters — Steven (3), Garnet (4), Amethyst (5), Pearl (6) —
  and Hollow Knight's Knight (7) and Hornet (8).
- Row 2 (ids 9–16): what appears to be Yoda (9), then Avatar: The Last
  Airbender — Aang (10), Zuko (11), Toph (12), Sokka (13), Katara (14). Ids 15
  (a white skull-like creature) and 16 (a dark hooded figure) are
  unidentified.
- Row 3 (ids 17–24): SpongeBob SquarePants — Gary (17), Patrick (18),
  SpongeBob (19), Mr. Krabs (20), probably Squidward (21), Sandy (22), an
  unidentified grey figure (23) and Karen the computer (24).
- Rows 4–5 (ids 25–40): what appears to be Courage the Cowardly Dog (25),
  then mostly Adventure Time — Finn (28), Jake (29), Flame Princess (31), BMO
  (33), Peppermint Butler (34), Princess Bubblegum (35) and the Ice King
  (36). The rest are unidentified.
- Row 6 (ids 41–48): Sonic (41), Amy (42), Shadow (43), Tails (44), Knuckles
  (45), what appear to be Gengar (46) and Goku (47), and an unidentified
  brown-haired figure (48).
- Row 7 (ids 49–56): generic or unidentified figures: a green creature, a
  shadow with yellow eyes, a gravestone (51), a hatted mage with a staff, a
  pink-haired swordswoman, a grey knight with a sword, a cowgirl and a dark
  ninja.

**Layout:** 56 sprites, read row by row from an 8 x 7 grid with no gutter.
All cells are filled.

**Style and palette:** the art seems to use the DB32 palette, but JPEG
noise spreads it to 63 colours across the sheet even after merging
(`merge` 40). Sprites use 2–8 colours each. Most characters are front-facing
heads with a small body.

**Caveats:** the source is a small, blurry JPEG, so some colours are
slightly off and near-duplicate shades remain. The khaki background is
removed with a wide tolerance (`bg_dist` 40); a check found only 5 art
pixels in the uncertain range, all background noise, so no sprite detail
is lost to it.
