---
title: "Low-Power ESP32 Boards Compared"
type: reference
created: 2026-08-13
domain: knowledge
subdomain: null
publish: true
tags: [comparison, demo]
sources:
  - id: walkthrough
    page: esphome-eink-dashboard-walkthrough
  - id: c3-datasheet
    url: https://documentation.espressif.com/esp32-c3_datasheet_en.pdf
  - id: c6-datasheet
    url: https://documentation.espressif.com/esp32-c6_datasheet_en.pdf
  - id: s3-datasheet
    url: https://documentation.espressif.com/esp32-s3_datasheet_en.pdf
  - id: esp32-datasheet
    url: https://documentation.espressif.com/esp32_datasheet_en.pdf
---

# Low-Power ESP32 Boards Compared

## Summary

Four ESP32 chips compared on deep-sleep current, because a build walkthrough picks one of them for
that number. The datasheets say the number barely differs. Written while choosing a board for
[hallway-display-build](../../projects/completed/hallway-display-build.md).

> **Why this is a reference page and not four entity pages.** The rule is 4+ entities ranked or
> compared, with human approval — see `agents-page-conventions.md`. At 1–3 you'd write entity
> pages and cross-link them with `## Compared To`.
>
> The cost: this page is a **snapshot** and starts going stale at once, while entity pages
> accumulate. Prefer entities when you can.

## Comparison

| Chip | Deep sleep, timer and RTC memory on | Thread radio | SRAM |
|---|---|---|---|
| ESP32-C3 | 5 µA [@c3-datasheet] | no | 400 KB |
| **ESP32-C6** | 7 µA [@c6-datasheet] | yes | 512 KB |
| ESP32-S3 | 7 µA [@s3-datasheet] | no | 512 KB |
| ESP32 (original) | 10 µA [@esp32-datasheet] | no | 520 KB |

Typical values for the bare chip, from the tables of current consumption in low-power modes
(for the original ESP32, by power mode). Read on 2026-12-22 in datasheet versions 2.5 (C3),
1.6 (C6), 2.2 (S3) and 5.3 (ESP32).

## Where the sources disagree

The walkthrough picks the C6 over the C3 "mostly for the deep sleep number" [@walkthrough]. The
datasheets put the C3 slightly lower. **The datasheets win here:** they state the value and its
conditions, the walkthrough gives neither. Its advice to measure the finished board still holds.

A finished board draws more than its chip. The
[hallway-display](../../home/entities/hallway-display.md) measured 41 µA with a 7 µA chip, because
the panel and the regulator draw too.

## Recommendation

- **Battery, wakes periodically** → any of the four. Spend the effort on the wake interval.
- **Might move to Thread later** → C6, the only one here with the radio.
- **Display with a lot of graphics, or audio** → S3, which can take extra PSRAM.

## Compared To

Only the [ESP32-C6](../entities/esp32-c6.md) has a page of its own. The others get one when a build
uses them.

## Sources

- [ESPHome E-Ink Dashboard Walkthrough](../../sources/esphome-eink-dashboard-walkthrough.md)
- Espressif's datasheets for the
  [ESP32-C3](https://documentation.espressif.com/esp32-c3_datasheet_en.pdf),
  [ESP32-C6](https://documentation.espressif.com/esp32-c6_datasheet_en.pdf),
  [ESP32-S3](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) and
  [ESP32](https://documentation.espressif.com/esp32_datasheet_en.pdf)
