# icons_100 — emoji-style icons, faces and digits

**Source:** `art/CSHLy-jVEAQiY8q.png` (506x512, lossless PNG, 4 image px per
art pixel).

**Content:** 100 small icons in the spirit of an emoji or UI icon set:
- Row 1 (ids 1–10): a pale blocky face, a red angry face, an up arrow, a
  diagonal arrow, a globe, lips, scissors (id 7), a red frame, a green tick
  and a red cross.
- Row 2 (ids 11–20): yellow smiley faces with different moods (laughing,
  crying, angry in red at id 16, blushing, tongue out, sad).
- Row 3 (ids 21–30): a heart, a broken heart, a pile of poop, a hash sign,
  a question mark, an exclamation mark, a star, a single and a double
  musical note, and a flame.
- Row 4 (ids 31–40): weather and nature — lightning, a rain cloud, a sun, a
  snowflake, a water drop, a sun behind a cloud, a crescent moon, a
  four-leaf clover, a fir tree and a skull.
- Row 5 (ids 41–50): a girl, a boy, a blue bird, a brown cat, a dog, a
  trophy, a crown, a fork, a knife and a spanner-like tool.
- Row 6 (ids 51–60): hand gestures (thumbs up, thumbs down, pointing, peace
  sign), a bell, a gem, crossed swords, a shield, a magnifying glass and a
  broken grey object (id 60).
- Row 7 (ids 61–70): the digits 0 to 9.
- Row 8 (ids 71–80): a bomb, a baseball, an American football, a ring or
  eye-like disc (id 74), a green ball, a basketball, a clock, an envelope,
  "Zz" (sleep) and a gift box.
- Row 9 (ids 81–90): a key, a blue crystal, a traffic cone, a flower, a
  pencil, a speech bubble, a grey stone face, a castle tower and two red
  objects that are hard to read (ids 89, 90).
- Row 10 (ids 91–100): UI pieces — corner-bracket frames, a heart, a red
  dot, and small grey/white panels with dark dashes, probably window or
  dialogue-box parts.

**Layout:** 100 sprites, read row by row from a 10 x 10 grid. The icons sit
in exact 8-pixel cells 13 art pixels apart horizontally and 12 vertically,
and keep their placement inside the cell.

**Style and palette:** 16 colours, the PICO-8 palette. Flat colours with no
outline; most icons use 2–4 colours. The page is black, which is treated as
transparent. Black inside an icon is kept when it draws a feature: eyes and
mouths of the faces (ids 1, 11–20), the skull (id 40), the characters
(ids 41–45), the crack of the broken heart (id 22), the clock hands (id 77),
the envelope (id 78) and the speech-bubble dots (id 86).

**Caveats:** black that is enclosed but is really a hole stays transparent:
the digit counters (ids 61, 65, 67, 69, 70), the scissor handles (id 7), the
hash sign (id 24), the key bow (id 81) and small gaps in ids 33, 57, 59, 60,
71, 74 and 79. This split is a judgement call, made through `mask_out` (see
the `note` in `config.json`). Black that touches the cell edge is always
transparent, so a few open shapes (the frames at ids 91 and 93)
show the page through them as on the source.
