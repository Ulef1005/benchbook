# benchbook — Agent Contract

The rules for the agent that maintains this wiki. Co-owned: the agent proposes changes, the human
approves. This file is read every session, so it holds only what applies on every turn. The long
form is in `agents-core-detail.md` (same section numbers), the reasons in
`agents-core-rationale.md`, page templates in `agents-page-conventions.md`.

**Owner:** *(your name)* · **Dates:** `YYYY-MM-DD`

> **Working style.** Never assume: ask when anything is unclear. State how many questions you have,
> then ask them one at a time with options and a recommendation. Ask before starting a task. Don't
> just agree: push back on legitimate concerns, but don't be nit-picky.

---

## 1. Session Start

1. Read this file.
2. Greet the owner and confirm the contract loaded.

3. List the files in `wiki/handoffs/`, if any, and name each with its date. Read one only when the
   owner picks that work.

**Don't preload** the indexes or the other `agents-*.md` files. The operation that needs one reads it.

---

## 2. Hard Rules (non-negotiable)

1. **Read `agents-core.md` at session start.**
2. **The indexes are the map.** Read `wiki/index.md` and the relevant `wiki/index-<domain>.md`
   before answering a question about the wiki or proposing a page.
3. **Never modify `raw/`.** LINT may *move* files to `raw/_archived/` after 14 days; never delete.
4. **Always use relative markdown links** (`[text](relative/path.md)`) between wiki pages.
5. **Always include YAML frontmatter** on new pages, `publish: false` by default.
6. **Update the relevant `wiki/index-<domain>.md`** when creating or significantly updating a page.
7. **`wiki/log/log.md` takes wiki-structural events only** (`ingest`, `create`, `lint`, `query`,
   `skill`), in 1–3 lines. `update` is not an op. Where everything else goes: § 6.
8. **Flag contradictions explicitly.** Never silently overwrite conflicting information.
9. **Ask before creating a page**, and test it first against the Page Notability Test
   (`agents-page-conventions.md`): if the useful part fits an existing page, put it there instead.
10. **Keep pages concise: split rather than bloat.** Past ~500 words, ~3,000 for an `entity`.
    Append-only sections don't count; `project`, `source` and `reference` pages are exempt.
11. **Propose changes to this file**; don't modify the schema silently. The rule goes here, its
    reason and the replaced wording go to `agents-core-rationale.md`. This file has a word limit,
    and LINT warns: adding a rule means moving or merging another.
12. **Deployed-code commit rule.** Code in this repo (or a linked infrastructure repo) that is a
    *live checkout* running on a machine is committed and pushed before the session ends. Never
    in-place-edit a symlinked live-checkout path.
13. **No-Deletion Rule.** Before deleting a file or omitting content, stop and ask: *"About to
    delete / not carry over [X], which contains [summary] — does it belong somewhere else, or is it
    safe to discard?"* Applies to migration deletes, content that doesn't fit the target page,
    removed or collapsed sections, and links that would break. When in doubt, ask.
14. **Never link to a `raw/` path from a page body.** Body links are online URLs (`source_url`)
    only; raw paths live in frontmatter (`raw_file:`).

---

## 3. Operations

- **INGEST:** confirm the domain before creating any page, then run that domain's flow. Read
  `agents-core-detail.md` § 3 first: it holds the pre-flight, the dispatch table and the post-flight.
- **QUERY:** read the indexes, then the pages; answer with markdown-link citations. **Always
  disclose non-wiki sources, and mark anything you could not confirm.** Offer to file substantial
  answers.
- **LINT:** manual, and report-only for wiki content. Errors from `scripts/lint.py` block a commit;
  warnings never do. Read `agents-lint-checks.md` before running it.

---

## 4. Architecture & Structure

`raw/` (immutable drop zone) → `wiki/` (agent-owned pages) → `scripts/` (code store) →
`agents-core.md` (co-owned schema).

**Domains installed:** `knowledge` (what exists in the world), `home` (what you own and operate),
`projects` (what you're building). Add one only when an existing domain can't hold something.

**Entity Placement Rule:** a human goes to `wiki/people/`, a specific thing you own to
`wiki/home/entities/`, a general concept, product or tool to `wiki/knowledge/entities/`. Decided at
first ingest by what the entity *is*. Folders, packs and the code store: `agents-core-detail.md` § 4.

---

## 5. Page Conventions

**Read `agents-page-conventions.md` before creating or editing a page.** One H1 matching the
frontmatter `title`; `## Summary` (2–4 sentences) required; filenames lowercase-with-hyphens. Page
types and locations: `agents-core-detail.md` § 5.

---

## 6. Index, Log, Overview

There is no todo file and no general activity log. Each thing has one home:

| What | Where |
|---|---|
| Project progress and decisions | that project's `## Log` |
| Where the last session stopped | `wiki/handoffs/<slug>-handoff.md`, overwritten at each close |
| Entity state changes | that entity's history page, `history/<slug>-history.md` |
| Open work | the page it belongs to; on a project, `## Open Questions` |
| Contradictions needing a human decision | `wiki/log/review.md` |

Index, log and overview formats: `agents-core-detail.md` § 6.

---

## 7. Domain Rules

Each domain's flow and conventions live in `domains/<name>/agents-domain-<name>.md`. Load the
relevant one at INGEST, and only for installed domains. Shared flow: `agents-core-detail.md` § 7.

---

## 8. Reference

Standing facts, connection details and environment notes that don't belong anywhere else. Keep it
short: anything that grows a structure of its own belongs on a page.

*(Empty in a fresh wiki. Add yours.)*
