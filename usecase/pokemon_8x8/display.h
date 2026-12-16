// Sprite -> LED values, and shuffled playback order. Plain C++ with no Arduino
// calls, so test_display.py can run it on the PC.
#pragma once
#include <math.h>
#include <stdint.h>
#include "sprites.h"

struct Rgb {
  uint8_t r, g, b;
};

// Gamma-correct a colour and scale it to 0..maxLevel. A dark colour (navy, dark
// grey) is brightened, hue kept, until its strongest channel reaches minPeak;
// otherwise it would be almost invisible. Black stays off: extracted sets store it
// as e.g. #030104, so anything with all channels below BLACK_BELOW counts.
constexpr uint8_t BLACK_BELOW = 24;

inline Rgb ledColour(const uint8_t c[3], float maxLevel, float minPeak) {
  if (c[0] < BLACK_BELOW && c[1] < BLACK_BELOW && c[2] < BLACK_BELOW) return {0, 0, 0};
  float v[3], peak = 0;
  for (int i = 0; i < 3; i++) {
    v[i] = powf(c[i] / 255.0f, 2.2f) * maxLevel;
    if (v[i] > peak) peak = v[i];
  }
  float k = (peak > 0 && peak < minPeak) ? minPeak / peak : 1.0f;
  return {(uint8_t)lroundf(v[0] * k), (uint8_t)lroundf(v[1] * k), (uint8_t)lroundf(v[2] * k)};
}

// Position along the LED chain of the pixel at (x, y), with the picture turned
// clockwise by rotation * 90 degrees. The chain runs row by row, left to right.
inline int ledIndex(int x, int y, int rotation) {
  switch (rotation & 3) {
    case 1: return x * 8 + (7 - y);
    case 2: return (7 - y) * 8 + (7 - x);
    case 3: return (7 - x) * 8 + y;
    default: return y * 8 + x;
  }
}

inline void renderSprite(const Sprite &s, Rgb leds[64], int rotation, float maxLevel, float minPeak) {
  for (int y = 0; y < 8; y++) {
    for (int x = 0; x < 8; x++) {
      uint8_t p = s.px[y * 8 + x];
      leds[ledIndex(x, y, rotation)] =
        p == TRANSPARENT ? Rgb{0, 0, 0} : ledColour(PALETTE[p], maxLevel, minPeak);
    }
  }
}

// Shuffled deck: every sprite once, then reshuffle, never the same twice in a row.
class Deck {
public:
  explicit Deck(uint32_t (*random)()) : random_(random) {
    for (int i = 0; i < SPRITE_COUNT; i++) order_[i] = i;
  }
  int next() {
    if (pos_ == SPRITE_COUNT) {
      int last = order_[SPRITE_COUNT - 1];
      shuffle();
      if (dealt_ && SPRITE_COUNT > 1 && order_[0] == last) swap(0, SPRITE_COUNT - 1);
      dealt_ = true;
      pos_ = 0;
    }
    return order_[pos_++];
  }

private:
  void swap(int a, int b) {
    uint16_t t = order_[a];
    order_[a] = order_[b];
    order_[b] = t;
  }
  void shuffle() {
    for (int i = SPRITE_COUNT - 1; i > 0; i--) swap(i, random_() % (i + 1));
  }
  uint32_t (*random_)();
  uint16_t order_[SPRITE_COUNT];
  int pos_ = SPRITE_COUNT;
  bool dealt_ = false;
};
