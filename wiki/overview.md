---
title: "Overview"
type: overview
created: 2026-08-29
domain: null
subdomain: null
publish: false
tags: [meta]
sources: []
---

# Overview

The synthesis layer. Updated during INGEST post-flight **only when the big picture actually
shifted** — which is rarely.

## Themes

Cross-cutting observations that don't belong to a single domain. The connections between
things you've filed, rather than the things themselves.

- **How often a device wakes decides its battery life, not which chip it has.** Going from 5 to 15
  minutes tripled it. The one thing that beats the interval is a board that never sleeps, and no
  log shows that; only a meter and the battery curve do. *(demo)*
- **Set the limit before the next failure.** The dishwasher's repair page and the hallway display's
  version pin both hold a decision made calmly, for a moment that won't be. *(demo)*

## By Domain

### Knowledge

Two sources ingested, producing three entities: [ESPHome](knowledge/entities/esphome.md),
[ESP32-C6](knowledge/entities/esp32-c6.md) and [mDNS](knowledge/entities/mdns.md). All are things
that exist in the world — the specific device built from them lives in `home`. *(demo)*

### Home

Two things owned: the [Hallway Display](home/entities/hallway-display.md), pinned to a known-good
firmware version, and a [Dishwasher](home/entities/dishwasher.md) with a new drain pump. *(demo)*

### Projects

Two completed ([hallway-display-build](projects/completed/hallway-display-build.md),
[dishwasher-repair](projects/completed/dishwasher-repair.md)), one abandoned
([kitchen-tablet-dashboard](projects/abandoned/kitchen-tablet-dashboard.md)) and one planned with
its plan still gated ([office-air-quality-sensor](projects/office-air-quality-sensor.md)). *(demo)*
