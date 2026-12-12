# animal_faces — animal heads and small animals

**Source:** `art/9e5e00887756c309150e5ebfcc0f76e9.jpg` (576x768). A screenshot
of an app page, about 9 px per art pixel, with a green "back" arrow button at
the top left.

**Content:** a set of animals, first as front-facing head icons, then as
small side-view animals:
- Ids 1–15 are heads: a bear or hamster, a lion, a monkey, a deer, a white
  tiger, a grey koala or mouse, a giraffe, a frog, a tiger, a brown boar, a
  fox, a horned ox, a pig, a grey ape with a white face and a panda.
- Ids 16–25 are full-body animals in profile: a brown fox, a black bat, a grey
  rat with red eyes, a grey donkey or wolf, a turtle, a mallard duck, a
  scorpion, a red crab, a black dog and an orange fox.
- Ids 26–39 mix heads and bodies: a bluebird, a brown cat head, a guinea pig
  head, a green snake, a brown dog head, a grey hippo, a black-and-white cow
  head, a frog head, a white hen, a green fish, an orange tabby cat, a brown
  bear, a small blue fish and a blue bird.

**Layout:** 39 sprites, read row by row from a 5 x 8 grid. The last cell is
empty. The back-arrow button is masked out and is not part of the sprites.

**Style and palette:** 78 colours across the sheet. Each sprite uses 2–10
colours (most 3–6), with soft natural colours, black dot eyes and no outline.
The heads fill most of the tile; the full-body animals are smaller.

**Caveats:** the source is a JPEG on a white page with a non-integer pitch, so
colours were merged and near-white parts (the hen 34, the cow 32) depend on
the background threshold. The contact sheet uses a lavender background so that
white pixels stay visible.
