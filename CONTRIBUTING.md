# Contributing to benchbook

Contributions are welcome, from a typo to a rule that broke for you. One person maintains this in
spare time, so an answer can take a few days.

## Questions, ideas, bugs

Open an [issue](https://github.com/Ulef1005/benchbook/issues/new/choose). One sentence is enough.

The most useful reports:

- **"I read the README and still don't know what this is."** Say where you stopped reading.
- **A rule that failed in your wiki.** What the rule said, what the agent did, what you changed.
- **A step in the Quickstart or the [upgrade guide](docs/16-upgrading.md) that didn't work.**

Never paste private pages from your own wiki. Make up an example instead.

**A security problem**, such as private text that ends up on a published site: open an issue that says
only that you found one, without the details, and the maintainer will ask you for them in private.

## Pull requests

- **Welcome:** clearer wording, a fix with a test, a correction to the demo with its source.
- **Ask first:** a new rule in the contract, a new skill or a new domain pack. Every rule here exists
  because something broke, so say what broke.
- **Out of scope:** a database, a search server, or anything that ties benchbook to one AI tool.
- Written with an agent? Fine. Say so, and read it yourself first.

## Run the checks

```bash
python3 scripts/lint.py           # the wiki
python3 scripts/test_lint.py      # the checks themselves
cd site && npm ci && npm test && npm run build    # the website, needs Node 22
```

GitHub runs the same on every pull request. `scripts/check.sh` runs the first two and a secret scan
with [gitleaks](https://github.com/gitleaks/gitleaks#installing).

By contributing you agree that your contribution is under the repo's [MIT License](LICENSE).
