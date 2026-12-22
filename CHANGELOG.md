# Changelog

## Unreleased

- Security problems can be reported privately on GitHub.

## 0.2.0 (2026-12-22)

**New**

- **Handoffs.** At the end of a session the agent writes down where it stopped, what's open and what
  it ruled out. The next session reads that first.
- **History pages.** A page says what is true now; what changed and when is one link away.
- **A lint script and a commit hook.** Every rule that has one right answer is checked by
  `scripts/lint.py`, with tests for the checks.
- **Relations you can query.** `scripts/relations.py <page>` shows what a page depends on and what
  depends on it.
- **Citations claim by claim**, for reference pages whose numbers matter. Optional.
- **A test for new pages.** Before it creates one, the agent has to say who will look it up.
- A demo without electronics: repair or replace a dishwasher.
- An [upgrade guide](docs/16-upgrading.md), a contribution guide and issue templates.

**Changed**

- The contract is a short core file plus two files that are read only when needed.
- `wiki/todo.md` is gone. Open work lives on the page it belongs to, and `wiki/log/review.md` holds
  contradictions that need a decision.
- The README starts with what benchbook is and what it answers.

**Fixed**

- The demo's battery figures. They're recalculated from the chip makers' datasheets, and the reason
  for choosing the board is a different one now.
- `scripts/relations.py` missed relations in which a page names itself by its title.
- The website fits a phone, and each page shows its title once.
- The commit hook no longer blocks everybody who isn't the maintainer.
- The website's privacy check looks at the text of unpublished pages, not only at file names, and
  runs on every pull request.

## 0.1.0 (2026-08-29)

The first release: contract, skills, domain packs, docs and demo wiki.
