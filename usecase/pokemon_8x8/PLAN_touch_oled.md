# Plan: touch buttons and I2C OLED

Status: planned, not started (2026-12-16). Board: Waveshare ESP32-S3-Matrix.

## Wiring

| Part | Board pin |
|---|---|
| OLED SDA | GPIO 38 |
| OLED SCL | GPIO 39 |
| OLED VCC | 3V3 |
| OLED GND | GND |
| Touch pads | GPIO 1, 2, 4 (spare: 5, 6, 7, then 3) |

- **Touch:** the ESP32-S3 has capacitive touch on GPIO 1-14; the header exposes
  1-7. GPIO 14 drives the LED matrix, 10-13 the onboard motion sensor; 8 and 9
  are not on the header. Use GPIO 3 last: it is a strapping pin, read at boot.
- **Pads:** a wire to copper, foil or a coin, no resistor. Keep the wires short
  and away from the OLED wires. Thin tape or plastic on top is fine.
- **I2C:** works on almost any free pin. The default pins (SDA 11, SCL 12) go to
  the motion sensor and are not on the header, so call `Wire.begin(38, 39)`.
- **OLED power:** 3V3, not 5V. Many modules pull SDA/SCL up to their supply, and
  the S3 pins are not 5V tolerant. If the module has no pull-ups, add about
  4.7 kohm from SDA and SCL to 3V3.
- **OLED address:** usually `0x3C`, sometimes `0x3D`.

## Firmware (proposed)

- Buttons: previous (GPIO 1), next (GPIO 2), pause (GPIO 4).
- OLED: number and name of the current Pokémon.
- `touchRead()` is built into the Arduino core. On the S3 the value goes **up**
  when touched, the opposite of the original ESP32.
- Calibrate touch thresholds at startup, with the pads untouched.
- "Previous" needs a history: `Deck` in `display.h` only deals forward.

## Open questions

- Are previous / next / pause the right buttons?
- Which OLED: size, and SSD1306 or SH1106? This decides the library.
