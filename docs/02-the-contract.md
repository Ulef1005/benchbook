# The Contract

Everything else in benchbook is downstream of one file.

`agents-core.md` sits at the repo root. The agent reads it at the start of every session,
before it does anything else. It is the operating contract: what the agent may create, what
it must ask about first, what it is never permitted to touch, and where to find the detailed
rules when it needs them.

If you take one idea from this repo, take this one. Skills without a contract are just
disconnected prompts that each re-invent your conventions slightly differently.

---

## Why a file, and not a system prompt

Three properties matter, and a file has all of them:

**It's versioned.** The contract lives in git alongside the wiki it governs. When a rule
changes you can see when, and the commit sits next to the mess that caused the change. Half
the value of the contract is its own history.

**It's inspectable.** You can read the rules your agent is following. When it does something
surprising, the explanation is in a file you can open, not in a hidden preamble or a vendor's
memory feature.

**It's portable.** It survives model upgrades, tool changes, and starting a fresh session. It
is not tied to any provider's persistence mechanism.

There's a fourth, less obvious one: **a file can be argued with.** The contract is co-owned —
the agent proposes changes to it, and only a human commits them. That turns the schema into a
negotiation with a record, rather than something that drifts silently as the agent improvises.

---

## What's in it

The contract is short by design: about 850 words. Roughly:

```
1. Session Start        — read this file; how to greet; what NOT to preload
2. Hard Rules           — the non-negotiables, numbered
3. Operations           — INGEST / QUERY / LINT, one line each and where the steps are
4. Architecture         — the folder layers, the installed domains, the placement rule
5. Page Conventions     — pointer to the templates
6. Index / Log          — what goes where, and explicitly what doesn't
7. Domain Rules         — pointer to the per-domain files
8. Reference            — connection details, standing facts
```

The Hard Rules section is the load-bearing part. They're numbered so they can be cited in
conversation ("that's Hard Rule 13"), and they're phrased as absolutes. A sample of the ones
that earn their place:

- **Never modify the raw source folder.** Ingested material is immutable. The lint pass may
  *archive* old files after 14 days; nothing deletes them.
- **Always include frontmatter, `publish: false` by default.** Private unless deliberately
  made otherwise.
- **Flag contradictions explicitly — never silently overwrite conflicting information.**
  When new input disagrees with what's on a page, the agent surfaces both and asks.
- **Ask before creating pages.** During an interactive session the agent proposes; the human
  approves.
- **Propose changes to this file — don't modify the schema silently.**
- **The No-Deletion Rule.** Before deleting a file or dropping content during a rewrite, the
  agent must stop and ask: *"about to discard X, which contains Y — does it belong somewhere
  else?"* This applies to migrations, to content that doesn't fit the target page, and to
  links that would break.

Notice how many of these are about *restraint*. That's the pattern. An agent with file-write
access and good intentions will helpfully reorganise your knowledge base into something you
can no longer navigate. Most of the contract exists to prevent enthusiasm.

---

## The satellite pattern

The obvious failure mode of a contract file is that it grows. Every convention you codify
makes it longer, and it's read at the top of every session, so length is a tax on every
single conversation you have.

benchbook solves this by splitting on **load frequency**:

```
agents-core.md                   ← every session. The rules that apply on every turn.
├── agents-core-detail.md        ← when an operation needs it. Steps, folders, formats.
├── agents-core-rationale.md     ← before changing a rule. Why each rule is there.
├── agents-page-conventions.md   ← before creating or editing any page
├── agents-lint-checks.md        ← only when running LINT
└── agents-domain-<name>.md      ← only when working in that domain
```

The core file doesn't restate what's in the others. It says *which* file to read and *when*. The
detail file uses the same section numbers, so "§ 6" means the same thing in both. The cost of every
session stays roughly constant while the total ruleset can grow: nobody pays for the cooking rules
while working on the homelab.

**The first version of this repo got it wrong.** The core file had satellites for pages, checks and
domains, and still reached 2,600 words, because every rule arrived with its reason and every
operation with all its steps. Two things fixed it:

- **Reasons moved out.** "Why" matters when you want to change a rule, not on every turn.
- **The limit became a check.** `scripts/lint.py` warns when the core file passes 1,200 words, so
  adding a rule means moving or merging another. "Keep it short" as a sentence did not work.

This is a context-budget technique more than a documentation one, and it generalises well
beyond wikis. The rule of thumb: **anything read every session belongs in the core file;
anything read conditionally belongs behind a pointer.**

The core file explicitly instructs the agent *not* to preload the indexes, for the same
reason. They're read at the point of use, by the operation that needs them.

---

## How it evolves

The contract changes when reality proves it wrong, and the change gets recorded with its
cause. In practice the cycle is:

1. Something goes wrong or drifts — usually noticed during a lint pass.
2. The agent reports it and proposes a schema change.
3. The human accepts, modifies, or rejects it.
4. The new rule goes into `agents-core.md`. Its reason, its date and the wording it replaced go into
   `agents-core-rationale.md`.

Step 4 is what makes the rules worth arguing with later. A rule like *"`update` is not an op"* is
unhelpful on its own and obvious once you read its reason: it was the escape hatch that made the log
grow ten times faster than intended, and here are the audit numbers.

See [11 — Keeping It Honest](11-keeping-it-honest.md) for the full set of rules that came out
of failures, and the data behind them.

---

## Wiring it to your tool

The contract itself is plain markdown and tool-agnostic. The only tool-specific question is
**how your agent gets told to read it at session start.**

Most agentic tools auto-read a conventional file at the repo root. So the pattern is a
one-line adapter per tool, all pointing at the same contract:

```
agents-core.md      ← the contract. The real thing.
├── CLAUDE.md       ← one line: @agents-core.md
└── AGENTS.md       ← a short "read agents-core.md first"
```

Both ship in this repo, so Claude Code and any `AGENTS.md`-aware tool (Codex, Cursor, and a
growing number of others) pick it up without configuration. For anything else, add its
equivalent file — or simply open a session and say *"read agents-core.md"*.

Keeping the contract in its own neutrally-named file, rather than writing it directly into
`CLAUDE.md`, is deliberate. It means switching tools costs one adapter file instead of a
migration, and it keeps the thing under version control from being named after a vendor.

The only genuinely tool-shaped part of the system is skills — see
[10 — Skills](10-skills.md). Everything else is markdown.

---

## Adapting it

Fork the contract and change it. It is not a standard, and roughly a third of it encodes
decisions specific to one person's setup.

What to keep:

- Session-start read, and the greeting (it's how you confirm the contract actually loaded)
- The hard-rules section, especially the restraint rules — ask before creating, never
  silently overwrite, no deletion without asking
- The split by load frequency
- The operations as ordered, named steps

What to replace:

- The domain list — yours will differ, and should
- Anything in the Reference section
- The page-length thresholds, once you know your own writing

What to add early:

- Any rule you find yourself repeating to the agent twice. That repetition *is* the signal.

---

**Next:** [03 — Architecture](03-architecture.md) covers the folder layers the contract
governs, and why the raw layer is immutable.
