# Pokémon on the Waveshare ESP32-S3-Matrix

Shows one of the original Pokémon on the 8x8 LED matrix, changing every
20 s. The order is shuffled: all of them appear before any comes back. The number
and name are printed on USB serial.

Sprites: 148 Pokémon from `outputs/alt151/`, stored in flash. The source sheet
has no Krabby or Kingler. Dewgong is skipped: only its black eyes survived
extraction (its white body matched the page), so it would light no LED. Seel
and Goldeen are sparse for the same reason.

No Wi-Fi and no extra library; only the `esp32:esp32` Arduino core (tested with 3.3.12).

## Build and flash

From this folder (`sketch.yaml` selects the board and turns USB serial on):

```
arduino-cli compile .
arduino-cli upload -p /dev/ttyACM0 .
arduino-cli monitor -p /dev/ttyACM0
```

In the Arduino IDE, pick "Waveshare ESP32-S3-Matrix" and set
"USB CDC On Boot" to Enabled.

## Settings (top of `pokemon_8x8.ino`)

| constant | default | meaning |
|---|---|---|
| `SHOW_MS` | 20000 | time per sprite |
| `MAX_LEVEL` | 40 | brightest LED value, of 255; the board gets hot if driven hard |
| `MIN_PEAK` | 8 | minimum brightness for dark colours such as navy; near-black (below `BLACK_BELOW` in `display.h`) is off |
| `ROTATION` | 0 | quarter turns clockwise |
| `ORDER_GRB` | false | set to true if red and green are swapped |

## Next

Touch buttons and an I2C OLED: see [PLAN_touch_oled.md](PLAN_touch_oled.md).

## Files

- `make_sprites.py [json]` writes `sprites.h`. Pass another set's JSON, e.g.
  `../../outputs/kanto/pokemon_8x8.json`, to change sprites.
- `display.h`: colour correction, rotation and shuffle.
- `test_display.py`: runs `display.h` on the PC and compares it with the
  default set's JSON (needs `g++`, and `sprites.h` made from that set).
