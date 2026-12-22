#!/usr/bin/env python3
"""Tests for lint.py and relations.py: each check fires on a page that breaks its rule, and stays quiet on a good one.

    python3 scripts/test_lint.py

Standard library only, like lint.py itself. Every test builds a tiny wiki in a temporary folder.
"""
import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lint  # noqa: E402
import relations  # noqa: E402

ENTITY = {"title": "Lamp", "type": "entity", "created": "2026-01-02", "domain": "home",
          "publish": "false", "status": "owned", "tags": "[light]", "sources": "[]"}
LONG = "word " * 80
PROJECT_BODY = ("## Summary\n\nx\n\n## Relations\n\n| Subject | Predicate | Object |\n|---|---|---|\n"
                "| a | uses | b |\n\n## Use Cases\n\nx\n\n## Hard- and Software\n\nx\n\n"
                "## Plan / Phases\n\nx\n\n## Open Questions\n\nx\n\n## Log\n\nx\n")


def page(fm, body=LONG):
    return "---\n" + "".join(f"{k}: {v}\n" for k, v in fm.items()) + "---\n\n" + body


class LintTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="lint-")).resolve()
        self.addCleanup(shutil.rmtree, self.root)
        self.write("wiki/index-home.md",
                   page({**ENTITY, "title": "Index", "type": "overview"},
                        "- [Lamp](home/entities/lamp.md) — a lamp\n"))
        self.lamp()

    def write(self, path, text):
        p = self.root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def lamp(self, body=LONG, drop=(), **changes):
        fm = {k: v for k, v in {**ENTITY, **changes}.items() if k not in drop}
        self.write("wiki/home/entities/lamp.md", page(fm, body))

    def project(self, body=PROJECT_BODY, status="active"):
        self.write("wiki/projects/plan.md",
                   page({**ENTITY, "type": "project", "domain": "projects", "status": status}, body))

    def run_lint(self, *args):
        out = io.StringIO()
        with mock.patch.multiple(lint, ROOT=self.root, WIKI=self.root / "wiki",
                                 SKILLS_DIR=self.root / ".claude" / "skills"), \
                mock.patch.object(sys, "argv", ["lint.py", *args]), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = lint.main()
        return code, out.getvalue()

    def assertError(self, text):
        code, out = self.run_lint("--quiet")
        self.assertIn(text, out)
        self.assertEqual(code, 1, out)

    def assertWarning(self, text):
        code, out = self.run_lint()
        self.assertIn(text, out)
        self.assertEqual(code, 0, out)

    def test_good_wiki_is_clean(self):
        code, out = self.run_lint()
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s)", out)

    # claim-level citations and contract size
    def reference(self, sources, body):
        self.write("wiki/home/references/boards.md",
                   page({**ENTITY, "type": "reference", "tags": "[comparison]", "sources": sources},
                        LONG + "\n\n" + body))

    def test_citation_without_source(self):
        self.reference("\n  - id: spec\n    url: https://example.com", "A [@spec], B [@other].")
        self.assertWarning("`[@other]` has no source with that id")

    def test_source_never_cited(self):
        self.reference("\n  - id: spec\n    url: https://example.com", "No claim.")
        self.assertWarning("source `spec` is listed but never cited")

    def test_duplicate_source_id(self):
        self.reference("\n  - id: spec\n  - id: spec", "A [@spec].")
        self.assertWarning("duplicate source id `spec`")

    def test_good_citations_and_plain_sources_are_quiet(self):
        for sources, body in (("\n  - id: spec\n    url: https://example.com", "A [@spec]."),
                              ('["some-page"]', "Shown as code: `[@id]`.")):
            self.reference(sources, body)
            self.assertNotIn("Citations", self.run_lint()[1])

    # history pages and handoffs
    HIST = ("[Lamp](../lamp.md)\n\n## Change History\n\n- 2026-02-02 — new bulb\n"
            "- 2026-01-02 — bought\n")
    LIVE = (LONG + "\n\n## Current State\n\nx\n\n## Change History\n\n"
            "[Lamp — history](history/lamp-history.md)\n")

    def history(self, live=None, hist=None, path="wiki/home/entities/history/lamp-history.md"):
        self.lamp(live or self.LIVE, change_history="true")
        fm = {k: v for k, v in ENTITY.items() if k != "status"}
        self.write(path, page({**fm, "type": "history"}, hist or self.HIST))

    def test_good_history_is_clean(self):
        self.history()
        self.test_good_wiki_is_clean()

    def test_history_strikethrough(self):
        self.history(live=self.LIVE.replace("x\n", "~~old~~ x\n"))
        self.assertError("strikethrough on a live page")

    def test_history_missing(self):
        self.lamp(self.LIVE.replace("[Lamp — history](history/lamp-history.md)", "none"),
                  change_history="true")
        self.assertWarning("no history page at")
        self.assertWarning("must link to history/lamp-history.md")

    def test_history_inline_entries(self):
        self.history(live=self.LIVE + "- 2026-02-02 — new bulb\n")
        self.assertWarning("dated entries belong on the history page")

    def test_history_without_live_page(self):
        self.history(path="wiki/home/entities/history/ghost-history.md")
        self.assertError("its live page wiki/home/entities/ghost.md does not exist")

    def test_history_in_wrong_folder(self):
        self.history(path="wiki/home/entities/lamp-history.md")
        self.assertError("a history page is named")

    def test_history_order_and_backlink(self):
        self.history(hist="## Change History\n\n- 2026-01-02 — a\n- 2026-02-02 — b\n")
        self.assertWarning("not newest first")
        self.assertWarning("no link back")

    HANDOFF = "".join(f"{s}\n\nx\n\n" for s in lint.HANDOFF_SECTIONS)

    def handoff(self, body=None, path="wiki/handoffs/lamp-handoff.md", **changes):
        fm = {k: v for k, v in ENTITY.items() if k != "status"}
        fm.update({"type": "handoff", "domain": "null", "written": lint.date.today(), **changes})
        self.write(path, page(fm, body or self.HANDOFF))

    def test_good_handoff_is_clean(self):
        self.handoff()
        self.test_good_wiki_is_clean()

    def test_handoff_place_and_name(self):
        self.handoff(path="wiki/handoffs/lamp.md")
        self.assertError("a handoff has `type: handoff`")

    def test_handoff_dates(self):
        self.handoff(written="soon")
        self.assertError("`written:` is missing")
        self.handoff(written=lint.date.today() + lint.timedelta(days=2))
        self.assertError("is in the future")
        self.handoff(written=lint.date.today() - lint.timedelta(days=15))
        self.assertWarning("older than 14 days")

    def test_handoff_sections(self):
        self.handoff(body="## Summary\n\nx\n")
        self.assertWarning("missing `## Next Steps`")

    def test_contract_too_long(self):
        self.write("agents-core.md", "word " * lint.CORE_MAX_WORDS)
        self.assertNotIn("Contract size", self.run_lint()[1])
        self.write("agents-core.md", "word " * (lint.CORE_MAX_WORDS + 1))
        self.assertWarning("agents-core.md: 1201 words (limit 1200)")

    def test_python_cache_is_not_a_script_folder(self):
        self.write("scripts/__pycache__/x.pyc", "")
        self.assertNotIn("__pycache__", self.run_lint()[1])

    # frontmatter
    def test_no_frontmatter(self):
        self.write("wiki/home/entities/x.md", "# X\n")
        self.assertError("no YAML frontmatter")

    def test_each_required_field(self):
        for field in ("title", "type", "created", "domain", "publish", "sources"):
            with self.subTest(field):
                self.lamp(drop=(field,))
                self.assertError(f"missing `{field}:`")

    def test_empty_required_field(self):
        self.lamp(title="")
        self.assertError("missing `title:`")

    def test_empty_sources_is_fine(self):
        self.lamp(sources="")
        self.assertEqual(self.run_lint("--quiet")[0], 0)

    def test_unknown_type(self):
        self.lamp(type="gadget")
        self.assertError("unknown type `gadget`")

    def test_publish_must_be_boolean(self):
        self.lamp(publish="maybe")
        self.assertError("`publish:` must be true or false")

    def test_bad_date(self):
        self.lamp(created="02.01.2026")
        self.assertError("is not YYYY-MM-DD")

    def test_entity_status(self):
        self.lamp(status="broken")
        self.assertError("entity status `broken`")

    def test_reference_needs_shape_tag(self):
        self.lamp(type="reference")
        self.assertError("needs one shape tag")

    def test_domain_must_match_folder(self):
        self.write("wiki/knowledge/entities/y.md", page({**ENTITY, "domain": "knowledge"}))
        self.lamp(domain="knowledge")
        self.assertError("but the file sits under wiki/home/")

    # templates
    def test_source_sections(self):
        self.write("wiki/sources/s.md", page({**ENTITY, "type": "source"}, "## Summary\n\nx\n"))
        self.assertError("missing `## Sources`")

    def test_good_project(self):
        self.project()
        self.assertEqual(self.run_lint("--quiet"), (0, ""))

    def test_project_missing_section(self):
        self.project(PROJECT_BODY.replace("## Open Questions", "## Ideas"))
        self.assertError("missing `## Open Questions`")

    def test_project_section_order(self):
        self.project(PROJECT_BODY.replace("## Log", "## T").replace("## Use Cases", "## Log")
                     .replace("## T", "## Use Cases"))
        self.assertError("out of order")

    def test_open_project_needs_relations(self):
        self.project(PROJECT_BODY.replace("## Relations", "## Relationship"))
        self.assertError("requires a `## Relations` section")

    def test_deployed_project_needs_backup(self):
        self.project(status="deployed")
        self.assertError("also requires `## Backup Concept`")

    # links
    def test_broken_link(self):
        self.lamp(LONG + "[gone](gone.md)")
        self.assertError("`gone.md` does not resolve")

    def test_link_in_code_is_ignored(self):
        self.lamp(LONG + "`[gone](gone.md)`\n\n```\n[gone](gone.md)\n```\n")
        self.assertEqual(self.run_lint("--quiet")[0], 0)

    def test_raw_link(self):
        self.lamp(LONG + "[file](../../../raw/a.pdf)")
        self.assertError("raw paths belong in frontmatter")

    def test_dead_index_link(self):
        (self.root / "wiki/home/entities/lamp.md").unlink()
        self.assertError("dead link `home/entities/lamp.md`")

    def test_sync_duplicate(self):
        self.write("wiki/home/entities/lamp 2.md", page(ENTITY))
        self.assertError("sync-tool artifact")

    # log, scripts, skills
    def test_log_op(self):
        self.write("wiki/log/log.md", page(ENTITY, "## [2026-01-02] update | Lamp\n\nx\n"))
        self.assertError("`update` is not a valid op")

    def test_literal_secret(self):
        self.write("scripts/x/conf.yaml", "password: hunter2\n")
        self.assertError("looks like a literal value")

    def test_secret_reference_is_fine(self):
        self.write("scripts/x/conf.yaml", "password: ${DB_PASSWORD}\n")
        self.assertEqual(self.run_lint("--quiet")[0], 0)

    def test_skill_name(self):
        self.write(".claude/skills/a/SKILL.md", "---\nname: b\ndescription: x\n---\n")
        self.assertError("directory name")

    # warnings never block
    def test_warnings(self):
        for name, body, text in (
                ("predicate", LONG + "\n## Relations\n\n| Subject | Predicate | Object |\n|---|---|---|\n"
                              "| a | likes | b |\n", "`likes` is not in the controlled vocabulary"),
                ("thin", "short", "real page, or a stub?"),
                ("long", "word " * 3100, "consider splitting")):
            with self.subTest(name):
                self.lamp(body)
                self.assertWarning(text)

    def test_unlisted_page(self):
        self.write("wiki/home/entities/z.md", page(ENTITY))
        self.assertWarning("not listed in any index file")

    def test_history_does_not_count_as_length(self):
        self.lamp(LONG + "\n## Change History\n\n" + "word " * 3100)
        self.assertNotIn("consider splitting", self.run_lint()[1])



class RelationsTest(unittest.TestCase):
    """A page names itself by its title, without a link. The lookup must still find those edges."""

    def test_a_page_named_by_its_title_is_that_page(self):
        root = Path(tempfile.mkdtemp(prefix="rel-")).resolve()
        self.addCleanup(shutil.rmtree, root)
        head = "## Relations\n\n| Subject | Predicate | Object |\n|---|---|---|\n"
        (root / "big-lamp.md").write_text(
            page({**ENTITY, "title": '"Big Lamp"'}, head + "| Big Lamp | uses | [Bulb](bulb.md) |\n"
                 "| Big Lamp | is_a | lamp |\n"), encoding="utf-8")
        (root / "bulb.md").write_text(page({**ENTITY, "title": "Bulb"}), encoding="utf-8")
        with mock.patch.multiple(relations, WIKI=str(root), ROOT=str(root)):
            edges = relations.load_edges()
        self.assertEqual(2, len(relations.neighbourhood(edges, "big-lamp", 1)[1]))
        (_, edge), = relations.neighbourhood(edges, "bulb", 1)[1]
        self.assertEqual(("big-lamp", True), (edge["subject"], edge["subject_is_page"]))
        self.assertEqual([False], [e["object_is_page"] for e in edges if e["object"] == "lamp"])



class PrivateNamesTest(unittest.TestCase):
    """The maintainer's list must be there on his computer. A newcomer has none and can still commit."""

    def run_check(self, home, **env):
        base = {k: v for k, v in os.environ.items()
                if k not in ("GITHUB_ACTIONS", "BENCHBOOK_PRIVATE_PATTERNS_FILE")}
        script = Path(__file__).resolve().parent / "check_private_names.py"
        return subprocess.run([sys.executable, str(script), "--staged"], capture_output=True, text=True,
                              env={**base, "HOME": str(home), **env})

    def setUp(self):
        self.home = Path(tempfile.mkdtemp(prefix="home-"))
        self.addCleanup(shutil.rmtree, self.home)

    def test_a_newcomer_without_a_list_can_commit(self):
        done = self.run_check(self.home)
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("not checked", done.stdout)

    def test_the_maintainer_without_the_list_is_blocked(self):
        (self.home / "Workspace" / "ai-wiki").mkdir(parents=True)
        self.assertEqual(1, self.run_check(self.home).returncode)

    def test_a_named_list_that_is_missing_blocks(self):
        done = self.run_check(self.home, BENCHBOOK_PRIVATE_PATTERNS_FILE=str(self.home / "none.txt"))
        self.assertEqual(1, done.returncode)


if __name__ == "__main__":
    unittest.main()
