---
title: "Log"
type: overview
created: 2026-08-29
domain: null
subdomain: null
publish: false
tags: [meta]
sources: []
---

# Log

Chronological, append-only. Newest entries at the **bottom**.

Entry format — the consistent prefix makes this parseable with ordinary shell tools
(`grep "^## \[" log.md | tail -10`):

```
## [YYYY-MM-DD] <op> | Subject

One to three lines. ~40 words maximum.
```

Valid ops: `ingest`, `create`, `lint`, `query`, `skill`.

**There is deliberately no `update` op.** Project progress belongs in that project's `## Log`;
entity state changes belong on that entity's history page. See
`agents-core.md § 6 Log` for why.

---

## [2026-08-12] ingest | ESPHome E-Ink Dashboard Walkthrough

Source page plus two knowledge entities (ESPHome, ESP32-C6). Power-budget takeaways fed the
hallway display build. *(demo content)*

## [2026-08-14] create | Hallway Display Build

Project page created, options table filled, plan approved. C3 ruled out for its missing Thread
radio before anything was bought. *(demo content)*

## [2026-08-16] create | Dishwasher

Entity page and a repair-or-replace project; repaired for €38 on 2026-08-19. *(demo content)*

## [2026-08-20] create | Hallway Display

Operational entity created as the build's final phase; project moved to `completed/`.
*(demo content)*

## [2026-08-28] create | Office Air Quality Sensor

Project created with a gated plan. Sensor choice blocks everything. *(demo content)*

## [2026-08-29] create | Wiki scaffold

Initial structure created from the benchbook starter: contract, satellites, folder tree,
index/log/overview/todo stubs. Domains: knowledge, home, projects.

## [2026-08-29] ingest | mDNS Workshop Note

Source page and `mDNS` entity from a dictated note, linked with the existing `ESPHome` page.
*(demo content)*

## [2026-08-29] lint | First run

One contradiction, on the office sensor page; it waits in `wiki/log/review.md`. *(demo content)*

## [2026-09-12] create | Review queue replaces the todo file

`wiki/todo.md` deleted; open work now lives on the page it belongs to. Contradictions moved to
`wiki/log/review.md`, the only standing list. See `agents-core.md` § 6 for why.

## [2026-09-12] create | Relations graph made queryable

Predicate vocabulary 18 → 36; `## Relations` now required on open projects; `scripts/relations.py`
added for inbound+outbound neighbourhood lookup. `scripts/lint.py` + pre-commit hook shipped.

## [2026-12-22] lint | Demo checked against its sources

Board figures corrected from Espressif's datasheets, power budget recalculated. Report:
`wiki/log/lint-2026-12-22.md`. *(demo content)*
