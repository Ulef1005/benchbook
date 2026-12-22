---
title: "ESP32-C6"
type: entity
created: 2026-08-12
domain: knowledge
subdomain: null
publish: true
status: reference-only
tags: [demo]
sources: ["esphome-eink-dashboard-walkthrough"]
---

# ESP32-C6

## Summary

A RISC-V microcontroller with Wi-Fi 6, Bluetooth LE and native 802.15.4 (Thread and Zigbee).
Notable against its siblings for the 802.15.4 radio. Its deep-sleep current is as low as theirs,
not lower.

## Relations

| Subject | Predicate | Object |
|---|---|---|
| ESP32-C6 | `is_a` | microcontroller |
| ESP32-C6 | `supports` | Thread |

## Key Facts

- Deep-sleep current is 7 µA in the datasheet, against 5 µA for the C3. Often quoted the other
  way round; see [the comparison](../references/low-power-esp32-boards.md)
- Native 802.15.4 means Thread without an extra radio — useful even if you don't use it today
- Wi-Fi 6 support is largely irrelevant at this scale; don't let it drive the decision

## When to Use

Pick it when the device may move from Wi-Fi to Thread or Zigbee later. If it never will, the C3 is
cheaper and sleeps just as well.

## Compared To

Against the **ESP32-C3**: native Thread, slightly higher cost, no gain in deep sleep. Against
the **ESP32-S3**: the S3 has two cores, USB-OTG and room for PSRAM, which matter for displays and
audio. Choose by radio and peripherals, not by battery.

## Sources

- [ESPHome E-Ink Dashboard Walkthrough](../../sources/esphome-eink-dashboard-walkthrough.md)
