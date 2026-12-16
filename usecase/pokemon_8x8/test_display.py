#!/usr/bin/env python3
"""Compile display.h on the PC and check it against the source JSON (needs g++)."""
import subprocess
import tempfile
from pathlib import Path

from make_sprites import DEFAULT, is_black, load

HERE = Path(__file__).resolve().parent

HARNESS = r"""
#include <stdio.h>
#include <stdlib.h>
#include "display.h"
uint32_t rnd() { return (uint32_t)rand(); }
int main() {
  for (const Sprite &s : SPRITES) {
    Rgb leds[64];
    renderSprite(s, leds, 0, 40, 8);
    printf("%d|%s|", s.id, s.name);
    for (int i = 0; i < 64; i++)
      if (s.px[i] == TRANSPARENT) printf(". ");
      else printf("%02x%02x%02x ", PALETTE[s.px[i]][0], PALETTE[s.px[i]][1], PALETTE[s.px[i]][2]);
    printf("|");
    for (const Rgb &c : leds) printf("%d,%d,%d ", c.r, c.g, c.b);
    printf("\n");
  }
  for (int r = 0; r < 4; r++) {
    printf("rot");
    for (int y = 0; y < 8; y++) for (int x = 0; x < 8; x++) printf(" %d", ledIndex(x, y, r));
    printf("\n");
  }
  Deck d(rnd);
  printf("deck");
  for (int i = 0; i < SPRITE_COUNT * 2000; i++) printf(" %d", d.next());
  printf("\n");
}
"""

with tempfile.TemporaryDirectory() as tmp:
    cpp, exe = Path(tmp, "t.cpp"), Path(tmp, "t")
    cpp.write_text(HARNESS)
    subprocess.run(["g++", "-std=c++17", "-Wall", "-Werror", f"-I{HERE}", cpp, "-o", exe], check=True)
    lines = subprocess.run([exe], check=True, capture_output=True, text=True).stdout.splitlines()

mons = load(DEFAULT)
n = len(mons)
assert len(lines) == n + 5  # sprites, 4 rotations, deck
for m, line in zip(mons, lines):
    id_, name, px, leds = line.split("|")
    want = ["." if c == "." else m["palette"][int(c, 36)][1:] for row in m["pixels"] for c in row]
    assert (int(id_), name, px.split()) == (m["id"], m["name"], want), m["name"]
    for colour, led in zip(want, leds.split()):
        level = max(map(int, led.split(",")))
        if colour == "." or is_black("#" + colour):
            assert level == 0, (m["name"], colour)
        else:
            assert 8 <= level <= 40, (m["name"], colour, led)

rots = [list(map(int, l.split()[1:])) for l in lines[n:n + 4]]
assert all(sorted(r) == list(range(64)) for r in rots)
assert [r[0] for r in rots] == [0, 7, 63, 56]  # top-left goes TL, TR, BR, BL
assert [r[7] for r in rots] == [7, 63, 56, 0]  # top-right follows it clockwise

deck = list(map(int, lines[n + 4].split()[1:]))
for i in range(0, len(deck), n):
    assert sorted(deck[i:i + n]) == list(range(n))
assert all(a != b for a, b in zip(deck, deck[1:]))
print(f"ok: {n} sprites match the JSON; levels, rotation and shuffle are right")
