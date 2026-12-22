# Upgrading

From 0.1.0 to 0.2.0. Your wiki pages keep working as they are: no field was renamed and no page has to
move on the day you upgrade. What's new are rules and checks, and you can take them one at a time.

**Let your agent do it.** Commit everything first, then say: *"Read docs/16-upgrading.md from the
benchbook repo and upgrade this wiki. Ask me before you overwrite a file I changed."*

---

## 1. Get the new files next to yours

```bash
git remote add benchbook https://github.com/Ulef1005/benchbook.git
git fetch benchbook --tags
git diff v0.1.0 -- agents-core.md agents-page-conventions.md .claude/skills domains   # what YOU changed
```

Files you never changed can be taken over whole:

```bash
git checkout benchbook/main -- scripts/lint.py scripts/relations.py scripts/pre-commit.sh \
  scripts/check_private_names.py agents-core-detail.md agents-core-rationale.md \
  agents-lint-checks.md .claude/skills
```

Files with your own rules in them, above all `agents-core.md`, are merged by hand or by your agent.
Never take over `wiki/`: that's the demo.

## 2. The contract is three files now

| File | What's in it | Read |
|---|---|---|
| `agents-core.md` | The rules that hold in every session | at every start |
| `agents-core-detail.md` | Procedures, the table of domains, where a page goes | when the core file points there |
| `agents-core-rationale.md` | Why a rule exists | when you want to change it |

If you added a domain, its row now goes into the table in `agents-core-detail.md` § 3. Rules you
added stay in `agents-core.md` if they matter in every session, and move to the detail file if not.

## 3. Run the lint, and don't panic

```bash
python3 scripts/lint.py
```

0.1.0 had no lint script, so the first run on a grown wiki can report a lot. **Errors** are worth
fixing now: a missing field, a broken link, a page in the wrong folder, an open
project without a `## Relations` section. **Warnings** can wait until
you touch the page anyway. One of them will be about the length of your `agents-core.md`: that goes away
with the split in step 2. Turn on the commit hook once the errors are at zero.

## 4. History moves to its own page, when you touch it

A page with `change_history: true` used to end with a growing list of dated entries. Now they live in
`history/<page>-history.md` next to it, and the page says only what is true today. The lint warns
about each old page. Say *"move the history of X to its own page"* the next time you're there.

## 5. `todo.md` is gone

Open work lives on the page it belongs to. Go through your `wiki/todo.md` once with your agent: move
each entry to its page or drop it, then delete the file. Contradictions that need your decision go to
`wiki/log/review.md`. [11 — Keeping It Honest](11-keeping-it-honest.md) says why.

## 6. Handoffs start by themselves

`/wiki-session-close` now writes `wiki/handoffs/<project>-handoff.md`, and `/wiki-project-open` reads
it. Nothing to convert.

---

**Something didn't work?** That's the most useful report there is:
[open an issue](https://github.com/Ulef1005/benchbook/issues/new/choose).
