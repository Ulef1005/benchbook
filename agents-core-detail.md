# benchbook — Agent Contract, Detail

The long form of `agents-core.md` §§ 3–7. **Loaded on demand: read the section you need, when an
operation needs it.** The section numbers are the same in both files, so "`agents-core.md` § 6"
finds its detail under § 6 here. Where the two differ, `agents-core.md` wins.

---

## 3. Operations

### INGEST

**Pre-flight** (universal): (1) read the raw file; (2) propose `domain` (+`subdomain`) — human
confirms before any page is created; (3) read `agents-domain-<name>.md`; (4) extract
`source_url` from the raw if obvious, else leave empty and set `raw_file`; (5) discuss key
takeaways; (6) read `agents-page-conventions.md` before writing.
*Chat-dictation domains (projects) skip steps 1 & 4.*

**Dispatch** (domain-specific) — run the ordered steps in that domain's rules file. Installed
domains only; a domain not listed here is not installed, and its pack is never loaded.

| Domain | Rules file | Flow |
|---|---|---|
| knowledge | `domains/knowledge/agents-domain-knowledge.md` | source → entities (Entity Placement Rule) → 3-source channel trigger → reference only if 4+ entities |
| home | `domains/home/agents-domain-home.md` | source → owned/considered/referenced checkpoint → entities → reference only if 4+ entities |
| projects | `domains/projects/agents-domain-projects.md` | new vs existing → confirm status → write/update project page |

Further packs (books, cooking, gaming) ship in `domains/` and are **not installed**. See
`domains/README.md` to install one.

**Post-flight** (universal): flag contradictions; update `index-<domain>.md` (master
`index.md` changes only when a domain or meta page is added); update `overview.md` if the big
picture shifted; append to `log.md` **only if a page was created or a source ingested** (1–3
lines — see § 6 Log); report what was created, updated, and flagged.

### QUERY

Read `wiki/index.md`, then the relevant `index-<domain>.md`, then the pages themselves →
synthesize with markdown-link citations. Offer to file substantial, reusable answers. If the
wiki is insufficient, fall back to `raw/` then general knowledge — **always disclose non-wiki
sources**. Append to `log.md` if significant (1–3 lines) — a `query` op is one of the few
things git history can't capture, so it genuinely belongs there.

### LINT

Manual trigger only. **Report-only** for wiki content — never edits page bodies or
frontmatter; writes a full report to `wiki/log/lint-YYYY-MM-DD.md`, prints an inline summary,
and appends one line to `log.md`. Write-capable only for two mechanical operations:

- **Raw-file archival:** for each page with a `raw_file:`, if that file exists in `raw/` and
  `mtime < now−14 days`, `mv` it to `raw/_archived/<domain>/`. Never delete.
- **Log archival:** when `log.md` exceeds 500 lines, move the oldest entries to
  `wiki/log/log-archive/YYYY-MM.md` until ≤350 lines remain.

Mechanical checks live in `scripts/lint.py` (`python3 scripts/lint.py`; exit 1 = findings). The
LLM-judgment checks — entity placement, contradictions, staleness — live in
`agents-lint-checks.md`; read it before running LINT.

**The error-class mechanical checks gate commits** via `scripts/pre-commit.sh` (install:
`ln -s ../../scripts/pre-commit.sh .git/hooks/pre-commit`). Errors block; warnings never block;
the judgment checks are not involved. Bypass deliberately with `git commit --no-verify`.

---

## 4. Architecture & Structure

**Layers:** `raw/` (immutable drop zone, read-only to the agent) → `wiki/` (agent-owned pages)
→ `scripts/` (code store) → `agents-core.md` (co-owned schema).

**Folders:**

- **Domains installed:** `knowledge` (what exists in the world), `home` (what you own and
  operate), `projects` (what you're building). These three are the minimum coherent set: see
  `agents-core-rationale.md` § Why three domains. Further packs available in `domains/`.
- **Globals:** `sources/` (all source pages, flat, regardless of domain), `people/` (humans
  only).
- **Domain-local:** `<domain>/entities/` + `<domain>/references/`. Subdomain distinctions live
  in `subdomain:` frontmatter, not folders.
- **Meta:** `index.md`, `index-<domain>.md`, `overview.md`, `log/log.md` (overflow
  → `log/log-archive/YYYY-MM.md`; LINT reports → `log/lint-YYYY-MM-DD.md`). There is
  deliberately **no todo file** — see § 6.

**Entity Placement Rule** — decided at first ingest by what the entity *is* (not how many
domains reference it); existing entities are reviewed only when next touched:

| Entity | Folder |
|---|---|
| Concrete humans | `wiki/people/` |
| Owned/specific instances (your particular server, your specific device) | `wiki/home/entities/`, or another domain's `entities/` if one fits better |
| General concepts / products / tools | `wiki/knowledge/entities/` |

Cross-folder relations are first-class and expected — the general product and your specific
instance of it are two pages that link to each other.

**Adding a domain.** Domains ship as **packs** in `domains/<name>/` — rules file, skills, and
an install note in that pack's README. `knowledge`, `home` and `projects` are installed;
`books`, `cooking` and `gaming` are available and inert.

To install one, read `domains/<name>/README.md` and follow its steps: add a dispatch row in § 3 above,
add the domain to the list in `agents-core.md` § 4, create its folders and index, copy its skills, and — if the
pack extends the schema — add its page types to `agents-page-conventions.md`. The human may
simply ask *"install the books domain pack"*; do the steps and report what changed.

**Stop at three for a while.** The installed set already covers the Entity Placement Rule. Add
a fourth only when an existing domain genuinely can't hold something — not merely when you have
a lot of pages about a subject. Domains are cheap to add and expensive to abandon
half-populated.

### `scripts/` — Code Store

Holds code that is **not** a live deployed service: wiki tooling loose at root, and per-project
build recipes or firmware source whose deployed form is a separate artifact (`scripts/<slug>/`,
each with a `README.md` linking back to its wiki page).

Shipped tooling:

| Script | What it does |
|---|---|
| `lint.py` | All mechanical LINT checks. `python3 scripts/lint.py`; exit 1 = findings |
| `pre-commit.sh` | Git hook wrapper — runs `lint.py` and blocks the commit on errors only |
| `relations.py` | Neighbourhood lookup over the `## Relations` graph: `./scripts/relations.py <slug>` reports a page's inbound **and** outbound edges. Needed because each edge is stored exactly once, on whichever page reads naturally, so a page's own table shows only half its relations. `--depth` walks further (capped); **depth 1 is the usable unit** |

Continuously-running deployed services belong in their own infrastructure repo, where the
on-host path **is** the git working tree — so a field hotfix is a real commit rather than a
copy that rots.

Conventions: (1) **faithful backup** — byte-for-byte copies, no added headers; re-copy after
any edit. (2) **No secrets** — only environment variables, secret references, or vault
indirection. (3) **Two-way link** — the page links to the files, the subfolder README links
back; never paste standalone code into a page body. (4) **Not a wiki page** — no frontmatter,
not indexed.

---

## 5. Page Conventions

Full frontmatter field tables and per-page-type templates are in
**`agents-page-conventions.md`** — read it before creating or editing a page. Core rules:

**Structure:** one H1 matching frontmatter `title`; `## Summary` (2–4 sentences) required;
`## Sources` required on source pages; relative markdown links throughout; filenames
lowercase-with-hyphens; split beyond ~500 words (see Hard Rule 10 for how that's measured);
never link a `raw/` path from the body.

**Page types & locations:**

| Type | Location |
|---|---|
| source | `wiki/sources/` (global, flat) |
| entity | `people/` (humans), `<domain>/entities/` (owned/specific), or `knowledge/entities/` (general) |
| reference | `<domain>/references/` (only when a source ranks/compares 4+ entities) |
| project | `wiki/projects/` (+ `completed/`, `abandoned/`) |
| overview | `wiki/overview.md` |
| history | `history/<slug>-history.md`, next to the page it belongs to |
| handoff | `wiki/handoffs/<slug>-handoff.md` (global, flat) |

**Channel/author entity trigger** — propose at the **3rd** source from one origin, tracked via
the `channel:` frontmatter field. Template → `agents-domain-knowledge.md`.

---

## 6. Index, Log, Overview

**Index (split):** `wiki/index.md` (master, ~50 lines) = `## People` + `## Domain Indexes`
pointer list + `## Meta`; changes only when a domain or meta page is added.
`wiki/index-<domain>.md` = that domain's full catalog, `###` order Sources / Entities /
References / Projects. Each entry: `- [Title](path.md) — one-line summary`. Frontmatter:
`type: overview`, `domain: <domain>`, `tags: [meta, index]`. An empty domain has no index file
until it has content.

**Log (`wiki/log/log.md`):** chronological, append-only. Entry:
`## [YYYY-MM-DD] <op> | Subject` followed by **1–3 lines, ~40 words max**. Ops: `ingest`,
`create`, `lint`, `query`, `skill`. Never delete entries; LINT archives overflow.

**What belongs here — and what doesn't.** This log tracks **wiki-structural events**: a page
created, a source ingested, a LINT run, a significant query answered, a skill run. It is *not*
a general activity log. The two things most often mis-filed here:

| Kind of change | Belongs in | Why not log.md |
|---|---|---|
| Project progress, decisions, build narrative | that project's `## Log` | you'd look for it on the project page, not by date |
| Entity state change (versions, config, deployments) | that entity's history page | the entity page holds what is true now, its history page how it got there |
| Where a session stopped | the handoff | it is overwritten; a log is not |

`update` is deliberately **not** a valid op: it was the escape hatch that
made this file grow about ten times faster than intended. If an event seems to need a long log entry,
that's the signal it belongs on a page instead — with at most a one-line pointer here.

**Handoff (`wiki/handoffs/<slug>-handoff.md`):** what the next session needs to go on, written by
`wiki-session-close` when work is left open. One file per piece of work, named after its project
page, or `wiki` for general work. It is **overwritten** at each close; git keeps the older ones. It
points at pages and repeats none of them: a decision goes into the project's `## Log` first, then
the handoff may mention it. Older than 14 days, treat it as a hint and check it against the pages.
Not listed in any index. Template: `agents-page-conventions.md`.

**Overview (`wiki/overview.md`):** `## Themes` (cross-cutting synthesis) + `## By Domain` (one
paragraph each).

**Todo — there is deliberately no todo file.** Open work lives where the work lives:

| Open work | Lives in |
|---|---|
| Project todos | that project page's required `## Open Questions` |
| Entity / people todos | the entity or person page |
| Contradictions needing a human decision | `wiki/log/review.md` — drained by LINT before it looks for new work |
| LINT findings | the dated `wiki/log/lint-YYYY-MM-DD.md` report |
| Schema proposals | wherever you track wiki-meta work — a project page, not a list |

If you want one view of everything open, *generate* it — `grep` the unchecked boxes out of
`## Open Questions` across the project folder. A derived view can be stale for exactly as long
as it takes to re-run it.

---

## 7. Domain Rules

Per-domain dispatch flows and conventions live in `domains/<name>/agents-domain-<name>.md` —
load the relevant one at INGEST pre-flight, and only for installed domains.

**Shared Flow — source-style domains:**

1. Create the source page (`wiki/sources/<slug>.md`; body `## Summary` → `## Key Takeaways` →
   `## Sources`).
2. Domain checkpoint (per that domain's file).
3. Propose entity page(s) if warranted — apply the Entity Placement Rule; create only approved
   ones; update existing entities silently and note it in the report.
4. Two-way link — entity `sources:` frontmatter (plain slug) ↔ source-body relative link to
   the entity.
5. **References — flag, don't auto-update.** A new reference needs human approval **and** 4+
   entities. If a source adds to an existing reference, never edit silently: ask to (a) update
   now, (b) record it as an open question **on the reference page itself**, or (c) deprecate →
   split into entities with `## Compared To` cross-links.
