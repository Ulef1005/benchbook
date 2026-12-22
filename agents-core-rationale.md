# benchbook — Agent Contract, Rationale

Why the rules in `agents-core.md` read the way they do. **Not loaded by default.** Read it before
you propose a change to a rule, so an old mistake is not reintroduced as a new idea.

When a rule changes, `agents-core.md` gets the new wording only. The date, the reason and the
replaced wording go here. That keeps the file every session loads short, and keeps the argument.

---

## The split into three files

`agents-core.md` was one file of about 2,600 words, read at the start of every session, and most of
a session needed only a small part of it. It is now three, by how often each is needed:

| File | Holds | Read |
|---|---|---|
| `agents-core.md` | rules that apply on every turn | every session |
| `agents-core-detail.md` | operations, folders, formats | when an operation needs it |
| `agents-core-rationale.md` | the reasons | before changing a rule |

LINT warns when `agents-core.md` passes its word limit (`CORE_MAX_WORDS` in `scripts/lint.py`).
Adding a rule then means moving or merging another one. A rule that a script can check belongs in
the script, not in the file.

## Hard Rule 10 — what the length limit leaves out

Measured excluding append-only sections (`## Log`, `## Change History`, `## Modifications`): a
project's build history growing is not bloat. `project`, `source` and `reference` pages are exempt:
a project's own template mandates its sections, a source page transcribes external material so its
length is inherent, and every shape a reference takes (install runbook, multi-entity comparison,
project-attached analysis) is long by construction. The `entity` limit is 6× higher because
operational hub pages are dense on purpose, and splitting one lookup into three is a downgrade.
Every carve-out was added after measuring which pages the rule actually flagged: see
`docs/11-keeping-it-honest.md` Rule 3.

## Hard Rule 12 — live checkouts

A live checkout is not an auto-committing daemon, so an uncommitted fix silently rots. Editing a
symlinked path in place replaces the symlink with a plain file.

## LINT — the commit gate

The gate is the one place LINT is not purely advisory, and it is deliberately restricted to checks
with exactly one correct answer.

## Why three domains

The Entity Placement Rule has three branches, and each needs a
destination. `people/` covers humans and `knowledge/` covers general things; without `home/`,
an owned thing has nowhere correct to go — `projects/` is wrong, because a project is something
you're *building*, not something you *have*. Drop any of the three and the rule becomes
unsatisfiable.

## Log — why `update` is not an op

It was the escape hatch that made the log grow about ten times faster than intended. An audit of
the original wiki found **17 of 26 recent entries were `update`, averaging 139 words against a 1–3
line spec**, largely duplicating content already written to a project `## Log` in the same session.

## Todo — why there is no list

The original wiki had one, and it failed twice in the same way. First
as a *mirror*: it copied project open-items, and a lint pass found 60 of ~76 had silently
drifted from the pages they came from. So it was cut back to **pointer-only** — links to project
pages, nothing duplicated. That version failed too, just more slowly: measured four times over
four weeks, roughly a third of its remaining entries had a stale or wrong premise, and of the
last five deferred items, **every single one** turned out on inspection to be already resolved
or based on something no longer true.

The lesson is sharper than "don't duplicate state". **A file whose whole job is to tell you what
is open, and which is a third wrong, actively misleads** — it is worse than no file, because you
trust it. Pointer-only fixed the drift and left the rot. Both versions were a second index over
work that already had a home.

## Handoffs — why a file that is thrown away

A project's `## Log` says what happened. It does not say what the next step is, what was tried and
ruled out this afternoon, or which file is half done. Without that, a new session proposes the dead
end the last one already walked into.

It is overwritten on purpose. A handoff that is kept turns into a second log, and a second place for
open work rots the way the todo list did (see above). Two rules keep it from becoming one: it holds
nothing that is not also on a page, and it has an expiry date.

## History pages — why not a section

`## Change History` used to sit at the bottom of the entity page. It worked until the page had
thirty entries: every question about *now* paid for reading all of *then*, and an agent answering
"which version runs?" could quote an old line. Now the live page holds only what is true, and the
history is one link away, read when the question is *why* or *since when*.

## Page Notability Test — why it was added

The wiki had page types and an approval gate, but nothing the gate could be applied *against*: the
agent asks, the human says yes, a page appears. The original wiki passed 1,500 pages that way. The
test is the counter-pressure.

## Claim-level citations — why opt-in

`reference` pages carry the prices, specs and head-to-head numbers, where an invented figure does
the most damage and is hardest to spot later. Asking for a citation on every claim everywhere would
fire on nearly every page and soon be ignored. The check proves that a claim is *attributed*, not
that the attribution is right. It raises the cost of inventing a number; it does not remove the
possibility.
