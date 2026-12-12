# glyphs_1bit — 1-bit glyph-like creatures and symbols

**Source:** `art/6144dce516c342b326847635ebfea630.jpg` (640x360). A black box
labelled "1" sits in the top-left corner; it is a page label, not a sprite, and
is masked out.

**Content:** a dense set of small black shapes that sit between glyphs and
tiny creatures. Many read as little animals or critters seen from the side,
with legs on the bottom row (for example ids 79–81 and 100). Others look
like abstract runes or symbols with deliberate holes. A few stand out: id 74
is a box with a face-like pattern, id 113 is a solid square with an
exclamation-mark-shaped hole, and id 71 is a sparse scatter of single pixels. There is no obvious
order or theme from one row to the next. The shapes look as if they were
generated or drawn as a batch of variations, not as named characters.

**Layout:** 137 sprites, read row by row from a 16 x 9 grid of 8 x 8 tiles.
Each shape fills at most the left 7 columns and bottom 7 rows of its tile; the
eighth column and the top row are the gutter. Row 1 holds 14 sprites (ids
1–14), because its first cell holds the "1" label and its second cell is
empty. Rows 2–8 are full, with 16 sprites each (ids 15–126). Row 9 holds 11
sprites (ids 127–137) and its last 5 cells are empty.

**Style and palette:** strict 1-bit: every sprite is black (`#020202`) on
transparent, with 9 to 44 filled pixels (median 27). The white page is
treated as transparent. White areas inside a shape are kept transparent on
purpose: they are the eyes, gaps and counters of the design.

**Caveats:** none known. The JPEG samples are cleanly two-tone, so no pixel
was ambiguous. The sprites keep their placement inside the tile, so every
sprite has an empty right column and top row.
