---
title: "Office Air Quality Sensor — handoff"
type: handoff
created: 2026-08-29
written: 2026-08-29
domain: null
publish: true
tags: [demo]
sources: []
---

# Office Air Quality Sensor — handoff

## Summary

Compared the two kinds of CO₂ sensor and settled on NDIR. Nothing is bought or built: the plan still
waits for approval.

## Read First

- [Office Air Quality Sensor](../projects/office-air-quality-sensor.md), § Hard- and Software and
  § Open Questions
- [Build Decision Log](../projects/references/build-decision-log.md): what the hallway build already
  decided for this one

## State

- **Finished:** the sensor choice and the power supply (mains), in the project's § Open Questions.
- **Waiting for a human:** one open question and the plan approval. No ordering before that.

## Open Threads

1. Where the reading is shown. A second e-ink panel is the obvious idea and the weakest one: nobody
   in the office looks at the wall.

**Ruled out:**

- *The cheap eCO₂ sensor.* It estimates CO₂ from other gases and jumps when someone uses a cleaning
  spray. Saving €23 on a reading nobody trusts is no saving.
- *Battery power, copied from the hallway build.* There is a socket behind the desk, and an NDIR
  sensor has to warm up on every wake.

## Next Steps

1. Ask where the reading should go: a small display, the existing dashboard, or a notification.
2. Write the answer into § Open Questions, then propose the plan for approval.
