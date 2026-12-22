import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import { extname, join, relative, sep } from "node:path";
import { fileURLToPath } from "node:url";
import { gunzipSync } from "node:zlib";

/**
 * Post-build assertion: nothing from a page that is not `publish: true` may appear in dist/.
 *
 * It does not trust the build to have filtered. It compares the *text*: every run of
 * SHINGLE consecutive words in an unpublished page is looked up in every built page and in
 * the search index. A run that also occurs in a public source (a published page, the docs,
 * the contract, the site's own templates) is not a leak and is ignored.
 *
 * What it cannot see: an unpublished fact retold in other words on a published page, and
 * fragments shorter than SHINGLE words. Reading the page before setting `publish: true`
 * stays a human job.
 *
 *   node scripts/check-privacy.mjs [repo root] [dist folder]
 */
export const SHINGLE = 8;

const TEXT_FILES = new Set([".html", ".xml", ".json", ".txt", ".md"]);
const PUBLIC_DIRS = ["docs", "domains", "site/src"];

function walk(dir, out = []) {
  if (!existsSync(dir)) return out;
  for (const f of readdirSync(dir)) {
    if (f === "node_modules") continue;
    const p = join(dir, f);
    if (statSync(p).isDirectory()) walk(p, out);
    else out.push(p);
  }
  return out;
}

export function splitPage(src) {
  const m = src.match(/^---\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)([\s\S]*)$/);
  return m ? { fm: m[1], body: m[2] } : { fm: "", body: src };
}

/** Anything but an explicit `publish: true` counts as unpublished. */
export const isPublished = (fm) => /^publish:[ \t]*true[ \t]*(#.*)?$/m.test(fm);

const titleOf = (fm) => fm.match(/^title:[ \t]*(.+?)[ \t]*$/m)?.[1].replace(/^["']|["']$/g, "") ?? "";

/** Lower-case words only, so quotes, dashes, markdown marks and entities cannot hide a match. */
export const words = (text) => text.toLowerCase().match(/[\p{L}\p{N}]+/gu) ?? [];

export const mdWords = (md) => words(
  // comments, the language name on a code fence and link targets are not part of the built text
  md.replace(/<!--[\s\S]*?-->/g, " ").replace(/^([ \t]*(?:```|~~~)).*$/gm, "$1").replace(/\]\([^)]*\)/g, "] "));

export const htmlWords = (html) => words(
  html.replace(/<(script|style)\b[\s\S]*?<\/\1>/gi, " ").replace(/<[^>]*>/g, " ")
    .replace(/&(?:#\d+|#x[\da-f]+|[a-z]+\d*);/gi, " "));

/** Public text is read every way it can be built: markdown, plain, and as a template with tags. */
const readings = (src) => [mdWords(src), words(src), htmlWords(src)];

export function shingles(w, into = new Set()) {
  for (let i = 0; i + SHINGLE <= w.length; i++) into.add(w.slice(i, i + SHINGLE).join(" "));
  return into;
}

/** wiki/home/entities/x.md is built as wiki/home/x/ ; null for index and other root pages. */
function route(relPath) {
  const parts = relPath.replace(/\.md$/, "").split(sep);
  return parts.length < 2 ? null : join("wiki", parts[0], parts.at(-1), "index.html");
}

export function check(root, dist) {
  const wikiDir = join(root, "wiki");
  const hidden = [];
  const allowed = new Set();
  const publicRoutes = new Set();
  const publicTitles = new Set();

  for (const p of walk(wikiDir).filter((f) => f.endsWith(".md"))) {
    const { fm, body } = splitPage(readFileSync(p, "utf8"));
    const rel = relative(wikiDir, p);
    const title = words(titleOf(fm)).join(" ");
    if (isPublished(fm)) {
      readings(body).forEach((w) => shingles(w, allowed));
      publicRoutes.add(route(rel));
      publicTitles.add(title);
    } else hidden.push({ file: join("wiki", rel), title, route: route(rel), body });
  }
  for (const d of PUBLIC_DIRS) {
    for (const p of walk(join(root, d))) {
      readings(readFileSync(p, "utf8")).forEach((w) => shingles(w, allowed));
    }
  }
  for (const f of readdirSync(root).filter((f) => /^(AGENTS|README|agents-.+)\.md$/.test(f))) {
    readings(readFileSync(join(root, f), "utf8")).forEach((w) => shingles(w, allowed));
  }

  const built = [];
  for (const p of walk(dist)) {
    const file = relative(dist, p);
    if (p.endsWith(".pf_fragment")) {
      // The search index keeps the full text of every page, compressed.
      built.push({ file, html: "", set: shingles(words(gunzipSync(readFileSync(p)).toString("utf8"))) });
    } else if (TEXT_FILES.has(extname(p))) {
      const html = readFileSync(p, "utf8");
      built.push({ file, html, set: shingles(htmlWords(html)) });
    }
  }

  const leaks = [];
  for (const h of hidden) {
    if (h.route && !publicRoutes.has(h.route) && existsSync(join(dist, h.route))) {
      leaks.push(`${h.file}: has its own page at ${h.route}`);
    }
    const mine = [...shingles(mdWords(h.body))].filter((s) => !allowed.has(s));
    for (const b of built) {
      const hit = mine.find((s) => b.set.has(s));
      if (hit) leaks.push(`${h.file}: "${hit}" → ${b.file}`);
      // A domain's own list page (wiki/<domain>/) is headed by the domain's name, not by a page title.
      const domainPage = b.file.split(sep).length === 3 && b.file.startsWith(`wiki${sep}`);
      if (h.title && !publicTitles.has(h.title) && !domainPage) {
        for (const m of b.html.matchAll(/<h1\b[^>]*>([\s\S]*?)<\/h1>/gi)) {
          if (htmlWords(m[1]).join(" ") === h.title) leaks.push(`${h.file}: its title is the heading of ${b.file}`);
        }
      }
    }
  }
  return { hidden: hidden.length, pages: built.length, leaks };
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [root = "..", dist = "dist"] = process.argv.slice(2);
  const r = check(root, dist);
  if (!r.pages) {
    console.error(`PRIVACY CHECK FAILED — no built pages in ${dist}/, so nothing was checked`);
    process.exit(1);
  }
  if (r.leaks.length) {
    console.error("PRIVACY CHECK FAILED — unpublished content reached the build:");
    r.leaks.forEach((l) => console.error("  " + l));
    process.exit(1);
  }
  console.log(`privacy check ok — ${r.hidden} unpublished pages, no text of theirs in ${r.pages} built files`);
}
