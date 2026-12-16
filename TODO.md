# TODO

## usecase/pokemon_8x8 (ESP32-S3-Matrix)

- [ ] Add touch buttons and an I2C OLED: [plan](usecase/pokemon_8x8/PLAN_touch_oled.md)
  - [ ] Decide what the buttons do
  - [ ] Confirm the OLED model (size, SSD1306 or SH1106)
  - [ ] Wire the OLED and check that it answers on I2C
  - [ ] Wire the touch pads and read their values
  - [ ] Firmware: buttons, then OLED
- [x] Cycle the `alt151` sprites every 20 s
