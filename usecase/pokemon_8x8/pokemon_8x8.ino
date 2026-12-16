// Shows a random original-151 Pokemon every 20 s on a Waveshare ESP32-S3-Matrix.
#include <esp_random.h>
#include "display.h"

constexpr uint32_t SHOW_MS = 20000;
constexpr float MAX_LEVEL = 40;  // brightest LED value, of 255. The board overheats when driven hard.
constexpr float MIN_PEAK = 8;    // floor for dark colours, so navy stays visible
constexpr int ROTATION = 0;      // 0..3, quarter turns clockwise
constexpr bool ORDER_GRB = false;  // set true if red and green are swapped
constexpr uint8_t LED_PIN = WS_MATRIX_DIN;

constexpr uint32_t RESEND_MS = 1000;  // repeat the frame so a glitched LED heals

Deck deck(esp_random);
Rgb leds[64];
uint32_t shownAt, sentAt;

void sendLeds() {
  static rmt_data_t bits[64 * 24];
  int n = 0;
  for (const Rgb &c : leds) {
    const uint8_t bytes[3] = {ORDER_GRB ? c.g : c.r, ORDER_GRB ? c.r : c.g, c.b};
    for (uint8_t v : bytes) {
      for (int bit = 7; bit >= 0; bit--) {
        bool one = v >> bit & 1;
        rmt_data_t &d = bits[n++];  // 0.1 us ticks: 1 = 0.8 high + 0.4 low, 0 = the reverse
        d.level0 = 1;
        d.duration0 = one ? 8 : 4;
        d.level1 = 0;
        d.duration1 = one ? 4 : 8;
      }
    }
  }
  rmtWrite(LED_PIN, bits, n, RMT_WAIT_FOR_EVER);
  sentAt = millis();
}

void showNext() {
  const Sprite &s = SPRITES[deck.next()];
  renderSprite(s, leds, ROTATION, MAX_LEVEL, MIN_PEAK);
  sendLeds();
  shownAt = millis();
  Serial.printf("#%03u %s\n", s.id, s.name);
}

void setup() {
  Serial.begin(115200);
  if (!rmtInit(LED_PIN, RMT_TX_MODE, RMT_MEM_NUM_BLOCKS_2, 10000000)) {
    while (true) {
      Serial.println("LED driver init failed");
      delay(1000);
    }
  }
  showNext();
}

void loop() {
  if (millis() - shownAt >= SHOW_MS) showNext();
  else if (millis() - sentAt >= RESEND_MS) sendLeds();
  delay(10);
}
