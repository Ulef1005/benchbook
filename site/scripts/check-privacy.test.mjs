import assert from "node:assert/strict";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { test } from "node:test";
import { gzipSync } from "node:zlib";
import { check } from "./check-privacy.mjs";

const SECRET = "The spare key hangs behind the third \"blue\" flowerpot — don't move it, ever.";
const page = (title, publish, body) =>
  `---\ntitle: "${title}"\n${publish === null ? "" : `publish: ${publish}\n`}---\n\n# ${title}\n\n${body}\n`;

function run(t, files) {
  const root = mkdtempSync(join(tmpdir(), "privacy-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const all = {
    "wiki/home/entities/keys.md": page("House Keys", false, SECRET),
    "wiki/home/entities/lamp.md": page("Lamp", true, "A lamp."),
    "dist/wiki/home/lamp/index.html": "<h1>Lamp</h1><p>A lamp.</p>",
    ...files,
  };
  for (const [f, text] of Object.entries(all)) {
    mkdirSync(dirname(join(root, f)), { recursive: true });
    writeFileSync(join(root, f), text);
  }
  return check(root, join(root, "dist")).leaks;
}

test("a clean build passes", (t) => assert.deepEqual(run(t, {}), []));

test("body text on another page is found, through markup, entities and curly quotes", (t) => {
  const leaks = run(t, {
    "dist/wiki/home/index.html":
      "<p>The <em>spare</em> key hangs behind the third &ldquo;blue&rdquo; flowerpot &#8212; don’t move it</p>",
  });
  assert.equal(leaks.length, 1);
  assert.match(leaks[0], /keys\.md/);
});

test("body text in the search index is found", (t) => {
  const json = "pagefind_dcd" + JSON.stringify({ content: SECRET });
  assert.equal(run(t, { "dist/pagefind/fragment/en_1.pf_fragment": gzipSync(json) }).length, 1);
});

test("a page built for an unpublished file is found", (t) =>
  assert.equal(run(t, { "dist/wiki/home/keys/index.html": "<p>short</p>" }).length, 1));

test("the title as a heading is found, whatever attributes the heading has", (t) =>
  assert.equal(run(t, { "dist/x/index.html": '<h1 class="cap">House Keys</h1>' }).length, 1));

test("a page without `publish:` counts as unpublished", (t) =>
  assert.equal(run(t, {
    "wiki/home/entities/keys.md": page("House Keys", null, SECRET),
    "dist/x/index.html": `<p>${SECRET}</p>`,
  }).length, 1));

test("a domain list headed by the same word is not a leak", (t) =>
  assert.deepEqual(run(t, {
    "wiki/log/log.md": page("Log", false, "Nothing."),
    "dist/wiki/log/index.html": "<h1>log</h1>",
  }), []));

test("template text split by tags is not a leak", (t) =>
  assert.deepEqual(run(t, {
    "site/src/pages/a.astro": `<p class="x">${SECRET.replace("third", "<em class='y'>third</em>")}</p>`,
    "dist/a/index.html": `<p>${SECRET}</p>`,
  }), []));

test("text that a public source also has is not a leak", (t) =>
  assert.deepEqual(run(t, { "docs/a.md": SECRET, "dist/docs/a/index.html": `<p>${SECRET}</p>` }), []));
