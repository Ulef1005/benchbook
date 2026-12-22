<p align="center">
  <img src="assets/readme-banner-light.png" alt="benchbook" width="100%">
</p>

<p align="center"><strong>Your AI keeps the wiki. You keep the rules.</strong></p>

<p align="center"><a href="https://ulef1005.github.io/benchbook/">ulef1005.github.io/benchbook</a> — docs, demo wiki, and the contract, rendered</p>

**benchbook is a folder of text files in which your AI agent writes down what you decided, why, and
what you ruled out.** Later you ask, and it answers from those files, with the page it got it from.

It is a template, not an app. You copy this repo, open it in an agent that can read and write files
(Claude Code, Codex, Cursor or similar), and talk to it. The files are plain markdown in git. They
come with written rules: what the agent may write, what it has to ask you first, and what it never
touches.

It's for you if you start many things, such as repairs, builds, purchases or things to learn, and
months later can't say why you did it that way.

---

## What it looks like

These answers come from the demo wiki in this repo, shortened here. Copy it and ask the questions
yourself: the wording will differ, the facts and the pages won't.

> **You:** The dishwasher doesn't drain again. Should I have it repaired?
>
> **Agent:** Up to €150, yes. You set that limit in August, after the last repair (new drain pump,
> €38). Above it, replace. Clean the filter first; if the pump hums, it's only blocked.
> Order by the model number on the door: last time the photo in the shop showed the wrong pump.
> *([dishwasher](wiki/home/entities/dishwasher.md),
> [dishwasher-repair](wiki/projects/completed/dishwasher-repair.md))*

> **You:** Why can't I update the hallway display?
>
> **Agent:** You pinned its firmware in August. The newer version never let the board sleep, and the
> battery lasted four days instead of five months. The logs looked normal, so measure with a meter
> before you try again.
> *([hallway-display](wiki/home/entities/hallway-display.md))*

> **You:** Let's go on with the office sensor.
>
> **Agent:** You chose the €35 sensor, because the €12 one jumps when somebody uses a cleaning
> spray. Nothing is bought, and the plan isn't approved. First open question: where should the
> reading go?
> *([handoff](wiki/handoffs/office-air-quality-sensor-handoff.md))*

You didn't write any of those pages. They were filed while the work happened, and you said yes to
each one.

**A normal week** looks like this:

1. You paste a link, or tell it what you're working on. It proposes a page, and you correct it.
2. You compare options with it. The one you pick is recorded, and so are the ones you didn't.
3. You stop halfway. It writes down where, and tomorrow's session starts there.
4. Every few weeks it checks the wiki for pages that contradict each other and asks you which is
   right.

[**A Day in the Life**](docs/day-in-the-life.md) walks four examples from start to finish: a broken
dishwasher, a display built from a video, a chat bot to host yourself, and learning to fly drones.

---

## Quickstart

You need git and an agent that can read and write files in a folder. benchbook itself is free and
installs nothing. The agent is yours: its price applies, and what it reads goes to the company that
runs its model, so don't file what you wouldn't send there.

```bash
git clone https://github.com/Ulef1005/benchbook.git my-wiki && cd my-wiki
```

1. **Make it private.** `git remote remove origin`, then push it to a private repo of your own, or
   keep it on your computer. It will hold private things.
2. **Start your agent in the folder** and ask it one of the questions above. That is the demo.
3. **File one thing of your own**: an article, a video, a decision you already made. Say *"ingest
   this"* or use `/wiki-ingest`. Watch where it files it and correct it.
4. **Say "remove the demo content"** when you've seen enough. [`wiki/DEMO.md`](wiki/DEMO.md) says
   what each page shows. Git keeps the old state, so nothing is lost.
5. **Read [`agents-core.md`](agents-core.md)**, about five minutes. Those are the rules, and they're
   yours now: change what doesn't fit.

Optional, and worth 30 seconds: let the checks run before each commit.

```bash
python3 scripts/lint.py                                    # full report
ln -s ../../scripts/pre-commit.sh .git/hooks/pre-commit    # block commits on errors
```

Python's standard library only. Errors block a commit, warnings never do, and
`git commit --no-verify` skips the check when you mean to.

You start with three subject areas: `knowledge`, `home` and `projects`. Rules for books, cooking and
gaming are in [`domains/`](domains/README.md); add one when you miss it.

**Already using 0.1.0?** See [16 — Upgrading](docs/16-upgrading.md).

---

## What's in the repo

| Part | What it does |
|---|---|
| **The contract** (`agents-core.md`) | Short, and read at every session start: hard rules and what needs your approval. The detail and the reasons are in two more files, read when needed. The agent proposes changes to it; it never edits it silently. |
| **Domains** | Top-level subject areas, shipped as installable **packs** — rules, skills and page types bundled per subject. Three installed by default (`knowledge`, `home`, `projects`); `books`, `cooking` and `gaming` available. |
| **Page types** | `source`, `entity`, `reference`, `project` — each with a template and required frontmatter. |
| **Indexes** | Per-domain catalogue files the agent reads *before* answering. This is the retrieval layer. There is no vector store. |
| **Relations** | A typed graph across the pages — `Subject \| Predicate \| Object` rows drawn from a 36-term controlled vocabulary. Each fact is stored exactly once, so `scripts/relations.py <page>` reads it back from both directions. |
| **Handoffs and history** | A handoff per project says where the last session stopped and what it ruled out. A history page per thing says what changed and when, so the page itself only says what is true now. |
| **Skills** | Packaged procedures for the recurring operations: ingest a source, start/open a project, lint the wiki, close a session. Your tool may call these skills, commands, prompts, or rules. |
| **Checks** | `scripts/lint.py` — every mechanical rule as a dependency-free script. The error-class checks gate commits via a pre-commit hook; judgement checks stay advisory. |

The agent has three roles in it — **Librarian** (files what comes in), **Advisor** (answers from
what's filed), **Project Manager** (tracks what's in flight).

---

## The problem it actually solves

Building with an LLM is fast, and that speed is the trap. You produce more decisions per week
than you can remember, and none of them write themselves down. Six months of that leaves you
with a homelab, a pile of scripts, and a strong suspicion that past-you had reasons.

What you want to recover later is rarely the code — it's:

- **How** was this built (which stack, which wiring, which files are live)
- **When** was it built, and what has changed since
- **Why** was it built that way — including the options that were considered and dropped

A README in each project captures the first. Git captures the second. Almost nothing captures
the third, and the third is the one you actually miss.

benchbook captures all three as a side effect of working, because the agent that helps you
build is the same agent that files the record.

That creates two problems of its own, and most of the rules here are about them:

- **Wiki abandonment.** People stop keeping a wiki because it's tedious. An agent doesn't get bored,
  so the upkeep costs you almost nothing.
- **Wiki bloat.** When upkeep costs nothing, you get too much of it. A good part of the contract
  exists to make the agent write *less*.

---

## Rules that exist because something broke

The wiki behind this repo has been running since May 2026. In August 2026 it had **1,597 pages
across 9 domains** with **20 skills** and a log going back to the first week. The useful output of that isn't the page count — it's the
rules that are in the contract today only because the obvious version failed in practice:

- **`update` was removed as a valid log operation.** An audit found 17 of 26 recent entries
  were `update`, averaging 139 words against a 1–3 line spec, mostly duplicating text already
  written on a project page in the same session. The log was growing ~10× faster than intended.
- **The central todo file was deleted.** It failed twice: first as a mirror (60 of ~76 copied
  items had silently drifted), then, after being cut back to pointer-only, as a list where
  roughly a third of the remaining entries had a stale or wrong premise. A file whose job is to
  tell you what's open, and which is a third wrong, is worse than no file — you trust it. Open
  work now lives on the page that owns it.
- **The "split pages over ~500 words" rule was made measurable**, with explicit carve-outs,
  after it turned out 27% of all pages breached it — a rule that flags a quarter of your
  content steers nothing.
- **The predicate vocabulary doubled, because its checker had a blind spot.** The check that
  enforced it was scoped to one folder and reported clean for months; measured end to end, 185
  of 709 relations sat outside that scope carrying 124 off-vocabulary predicates. A check that
  is right about the region it inspects is not the same thing as a check that is right.

Anyone can write a schema. The interesting part is which parts of it survived contact with
six months of real use, and that is most of what the docs in this repo are about.

---

## Things built with it

Not demos — these run:

- **A daily two-host podcast.** Calendar, health metrics, weather and news → script → TTS →
  a private feed, generated on demand for the morning commute.
- **A used-marketplace buying assistant.** Hourly listing pickup, scored against
  project-specific criteria by an LLM, high matches pushed to Telegram with a drafted
  seller message and a price-history baseline.
- **A book recommendation pipeline.** Captures recommendations from social posts and
  screenshots, collision-checks them against a ~350-book library across four shelves,
  and ranks what's left against a taste profile.
- **A self-hosted health data store.** Wearable providers into a governed local store,
  feeding a coaching layer with weekly reports and early-warning detection.

Each one has a project page recording its phases, its rejected options, and — in two cases —
an honest post-mortem on the parts that didn't validate.

---

## Lineage

This is an instantiation of Andrej Karpathy's
[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern — a
deliberately abstract "idea file" describing three layers (immutable raw sources, an
LLM-owned wiki, a co-evolved schema file) and three operations (ingest, query, lint). It
closes by saying the directory structure, schema conventions, page formats and tooling "will
depend on your domain, your preferences, and your LLM of choice," and invites you to build a
version that fits.

benchbook is what that turned into after six months of daily use. The three layers and the
three operations survived unchanged — they're right. Most of this repo is the specifics the
gist deliberately left open, plus the rules that turned out to be necessary past the scale it
scopes for.

What got added along the way:

| Addition | Why |
|---|---|
| **Domains** as a first-class concept | One flat wiki stops being navigable somewhere in the low hundreds of pages |
| **A split index** | The gist notes a single index works well at "~hundreds of pages." The wiki this came from had 1,597 in August 2026; the index is now one small master file plus a catalogue per domain |
| **Page types with templates** | source / entity / reference / project, each with required frontmatter and a placement rule |
| **Projects** | The gist's examples are research, reading, and business. Tracking things *you are building* — phases, rejected options, status — is a different shape and needed its own page type |
| **Human approval gates** | The gist mentions humans-in-the-loop only for the team case. In personal use they turned out to be the thing that keeps the wiki trustworthy |
| **Anti-bloat discipline** | See below — this is where experience actually contradicted the theory |

### The one place six months disagreed with the gist

The gist's argument for why this works is that humans abandon wikis because the maintenance
burden grows faster than the value, and LLMs fix that because they don't get bored and the
cost of maintenance falls to near zero.

That's true, and it creates a second problem the gist doesn't anticipate: **when maintenance
costs nothing, you get too much of it.** The failure mode in practice was never a neglected
wiki. It was a wiki growing faster than anyone could read — logs filling with narrative that
already existed on a project page, lists mirroring state that then drifted, pages accreting
past the point of usefulness. Boredom was never the enemy. Enthusiasm was.

So a real chunk of the contract exists to make the agent write *less*, in more specific
places. The numbers behind those rules are in
[11 — Keeping It Honest](docs/11-keeping-it-honest.md), and they're the part of this repo I'd
read first.

---

## Documentation

Start with [**A Day in the Life**](docs/day-in-the-life.md). The numbered pages are the reference
behind it.

| Doc | What's in it |
|---|---|
| [01 — Concept](docs/01-concept.md) | The problem in depth, the lineage, why not a notes app or a file search |
| [02 — The Contract](docs/02-the-contract.md) | `agents-core.md` and its two companion files, session start, hard rules, the satellite-file pattern |
| [03 — Architecture](docs/03-architecture.md) | `raw/` → `wiki/` → `scripts/`, immutability, git as the substrate |
| [04 — Domains](docs/04-domains.md) | What a domain is, the special ones, and the nine in real use |
| [05 — Page Types](docs/05-page-types.md) | source / entity / reference / project, frontmatter, the Entity Placement Rule |
| [06 — Indexes](docs/06-indexes.md) | How retrieval works with no embeddings |
| [07 — Operations](docs/07-operations.md) | INGEST, QUERY, LINT |
| [08 — Logs](docs/08-logs.md) | How logs work and why they carry the orientation load |
| [09 — Projects](docs/09-projects.md) | The project page, its template, the status lifecycle |
| [10 — Skills](docs/10-skills.md) | The core six, plus two showing more advanced patterns |
| [11 — Keeping It Honest](docs/11-keeping-it-honest.md) | Anti-rot rules, the failure data behind them, human approval gates |
| [12 — Case Studies](docs/12-case-studies.md) | The four builds above, in detail |
| [13 — Privacy](docs/13-privacy.md) | `publish: false`, and sanitising a personal wiki before sharing |
| [14 — Limits](docs/14-limits.md) | What it's bad at, honestly |
| [15 — Publishing](docs/15-publishing.md) | Turning the wiki into a website — design before tooling, and why GitHub Pages is the default recommendation |
| [16 — Upgrading](docs/16-upgrading.md) | From 0.1.0 to the current version, step by step |

---

## Status

In daily use since May 2026, by one person. This repo is the cleaned copy of that wiki's rules, so it
changes when they change, and they change when they break. [CHANGELOG](CHANGELOG.md) lists what's
new.

Questions, ideas and corrections are welcome: [CONTRIBUTING](CONTRIBUTING.md).

**See also:** [q-circle](https://github.com/Ulef1005/q-circle), a way of building and running your
own apps with agents, by the same author. benchbook doesn't need it, and shares no code with it.

## License

MIT.
