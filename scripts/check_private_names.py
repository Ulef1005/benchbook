#!/usr/bin/env python3
"""Private names must never reach this public repository (Repo Gates, 2026-11-26).

    python3 scripts/check_private_names.py            # every file of HEAD, as it lands (scripts/check.sh)
    python3 scripts/check_private_names.py --staged   # the staged content (the commit hook)

File names are checked as well as file content; text that is not UTF-8 is read with replacement characters, so a
name in Latin-1 text is still found. A git error fails the check.

The patterns are the maintainer's own, one regular expression per line, `#` starts a comment, matched case-insensitively.
They live outside the repository and never go to CI: BENCHBOOK_PRIVATE_PATTERNS_FILE, else the shared file in ai-wiki
(~/Workspace/ai-wiki/scripts/brick-work-private-patterns.txt; Ulf, 2026-11-26: "Reuse brick-work's file"). A missing file
fails the check for the maintainer (the variable is set, or ~/Workspace/ai-wiki exists). Everybody else has no such list:
the check says so and passes, so the commit hook works in any clone. On GitHub Actions it says it cannot run and passes. A hit prints the path and
line number only, never the matched text, because this output can land in a public log.

Exit 0 clean or no list to check against, 1 a private name found or the maintainer's patterns file missing, 2 usage."""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = Path.home() / "Workspace" / "ai-wiki" / "scripts" / "brick-work-private-patterns.txt"
SELF = "scripts/check_private_names.py"


def patterns(path):
    lines = [ln.strip() for ln in path.read_text().splitlines()]
    expr = [ln for ln in lines if ln and not ln.startswith("#")]
    if not expr:
        raise SystemExit(f"private names: FAILED, {path} holds no patterns")
    try:   # each line its own group, so one line's alternation cannot swallow another's
        return re.compile("|".join(f"(?:{e})" for e in expr), re.IGNORECASE)
    except re.error as e:
        raise SystemExit(f"private names: FAILED, a pattern in {path} is not a valid regex ({e})") from None


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), "-c", "core.quotePath=false", *args],
                          capture_output=True, check=True).stdout


def main(argv):
    if argv not in ([], ["--staged"]):
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    staged = argv == ["--staged"]
    if os.environ.get("GITHUB_ACTIONS"):
        print("private names: not checked on GitHub (the patterns file never leaves the Mac)")
        return 0
    path = Path(os.environ.get("BENCHBOOK_PRIVATE_PATTERNS_FILE", DEFAULT)).expanduser()
    if not path.is_file():
        if "BENCHBOOK_PRIVATE_PATTERNS_FILE" not in os.environ and not DEFAULT.parents[1].is_dir():
            print("private names: not checked, there is no list on this computer (to use one of your own: "
                  "BENCHBOOK_PRIVATE_PATTERNS_FILE)")
            return 0
        print(f"private names: FAILED, no patterns file at {path} (set BENCHBOOK_PRIVATE_PATTERNS_FILE)", file=sys.stderr)
        return 1
    rx = patterns(path)
    try:
        if staged:
            changed = set(n for n in git("diff", "--cached", "--name-only", "-z", "--diff-filter=ACMRT")
                          .decode("utf-8", "replace").split("\0") if n)
            entries = git("ls-files", "-s", "-z").decode("utf-8", "replace").split("\0")
            names = [e.split("\t", 1)[1] for e in entries if "\t" in e and e.split("\t", 1)[1] in changed
                     and not e.startswith("160000")]   # gitlinks (submodules) have no content here
        else:
            entries = git("ls-tree", "-r", "-z", "HEAD").decode("utf-8", "replace").split("\0")
            names = [e.split("\t", 1)[1] for e in entries if "\t" in e and e.split()[1] == "blob"]
        hits, name_hits = [], 0
        for name in names:
            if rx.search(name):
                name_hits += 1   # the path itself would show the name in a public log: count it, never print it
            if name == SELF:
                continue
            data = git("show", f":./{name}" if staged else f"HEAD:./{name}")
            if b"\0" in data[:8000]:
                continue   # binary: gitleaks covers secrets, names live in text
            text = data.decode("utf-8", errors="replace")
            shown = "(withheld path)" if rx.search(name) else name
            hits += [f"{shown}:{n}" for n, line in enumerate(text.splitlines(), 1) if rx.search(line)]
    except subprocess.CalledProcessError as e:
        print(f"private names: FAILED, git {' '.join(e.cmd[5:7])} did not answer: the check cannot run", file=sys.stderr)
        return 1
    if name_hits:
        print(f"private names: FAILED, {name_hits} file name(s) contain a private name (paths withheld: "
              f"`git ls-files` and the patterns file show which)", file=sys.stderr)
    if hits:
        print(f"private names: FAILED, {len(hits)} line(s) match the maintainer's patterns:", file=sys.stderr)
        for h in hits[:40]:
            print(f"  {h}", file=sys.stderr)
    if hits or name_hits:
        return 1
    print(f"private names: clean ({len(names)} {'staged ' if staged else ''}file(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
