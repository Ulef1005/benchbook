# Demo content

The pages listed below are **synthetic examples**, not real notes. They exist so you can see a
populated wiki before you have one — how a source becomes entities, where the Entity Placement
Rule sends things, what a gated plan looks like, and how a finished project forks into a living
entity page.

Every demo **wiki page** carries `demo` in its `tags:`. The three `raw/` files have no
frontmatter — raw files aren't wiki pages — so they're removed by name.

From the repo root:

```bash
grep -rl "demo\]" wiki/ --include="*.md" | xargs rm
rm -rf wiki/DEMO.md raw/esphome-eink-walkthrough.md raw/mdns-workshop-note.md raw/_archived/knowledge
```

Then clear the demo entries out of `wiki/index*.md`, `wiki/overview.md`, `wiki/log/log.md` and
`wiki/log/review.md` — they're all marked *(demo)*.

Easiest route: **ask your agent to "remove the demo content"**. It'll do the files and the
index entries together, which is the bit that's tedious by hand.

## What's here, and what each page demonstrates

**Start with the dishwasher** if you don't build electronics: `dishwasher-repair` →
`dishwasher`. It is the whole idea in two pages.

| Page | Demonstrates |
|---|---|
| `raw/esphome-eink-walkthrough.md` | The **immutable layer** — source material as it arrived, no frontmatter, not a wiki page |
| `raw/_archived/knowledge/older-eink-panel-notes.md` | What LINT's 14-day archival produces. It **moves**, never deletes — and it's why page bodies must never link a `raw/` path |
| `sources/esphome-eink-dashboard-walkthrough.md` | A source page with embedded `## Content`, `channel:`, `raw_file:`, and two-way links to the entities it produced |
| `raw/mdns-workshop-note.md`, `sources/mdns-workshop-note.md`, `knowledge/entities/mdns.md` | The same path for a **dictated note** with no URL |
| `knowledge/entities/esphome.md` | A general **tool** entity — a thing that exists in the world |
| `knowledge/entities/esp32-c6.md` | A general **product** entity, with a `## Relations` table using the controlled predicate vocabulary |
| `knowledge/references/low-power-esp32-boards.md` | A **reference** page whose numbers are **cited claim by claim**, and two sources that disagree: the page says which one wins and why |
| `home/entities/dishwasher.md` | An owned thing everyone knows: model number, repairs, and **a decision made in advance** for the next failure |
| `home/entities/hallway-display.md` | An **owned instance** with `change_history: true` — `## Current State` is overwritten in place |
| `home/entities/history/…-history.md` | Their **history pages** — dated, newest first, one link away from the live page |
| `handoffs/office-air-quality-sensor-handoff.md` | A **handoff**: where the last session stopped, what it ruled out, what to do first |
| `home/references/battery-build-checklist.md` | A `guide`-shaped reference; the two items learned the expensive way are marked as such |
| `projects/completed/dishwasher-repair.md` | A small decision as a project: three options, the reason, and what went wrong on the way |
| `projects/completed/hallway-display-build.md` | A finished project: options table with rejected alternatives, a power budget, and the fork to a living entity page |
| `projects/office-air-quality-sensor.md` | A `planned` project with a **gated** plan stub — the rule that stops an agent building eleven files before you've decided anything |
| `projects/abandoned/kitchen-tablet-dashboard.md` | **Recording why work stopped.** Three dated reasons and the generalisable mistake — nothing is deleted, and this page is why the e-ink build exists |
| `projects/references/build-decision-log.md` | Decisions binding **more than one** project, which is what `projects/references/` is for |
| `people/alex-demo.md` | A person page — humans only, no `status:`, `domain: null` |
| `log/log-archive/2026-07.md` | What log archival produces once the live log passes 500 lines |
| `log/lint-2026-12-22.md` | A **lint report**: what the script found, then what needed reading |
| `log/review.md` | The **review queue** — the one standing list in the wiki, holding contradictions that need a human decision. Its single entry is a demo contradiction, left in on purpose; the file itself is not demo content and should stay |

## Two things worth noticing

**The Entity Placement Rule, in the shape you'll meet it.** `esp32-c6` and `esphome` are in
`knowledge/` because they're things that exist in the world. `hallway-display` is in `home/`
because it's a specific thing that was built and is running. They link to each other. That call
is the one you'll make most often, and the one that's most expensive to get wrong.

**The hallway pages form one story, and the abandoned one carries it.** A tablet was tried first and
abandoned for three specific reasons; those three reasons became the requirements that selected
e-ink; the build then hit a firmware regression that forced a version pin. Read in order —
`kitchen-tablet-dashboard` → `hallway-display-build` → `hallway-display` — you can see the
reasoning survive across a failure, a build, and an operational surprise. (The firmware config the
pages mention, `scripts/hallway-display/`, is not part of the demo.)

That's the whole point of the system, and it's why the abandoned project is not deleted.
