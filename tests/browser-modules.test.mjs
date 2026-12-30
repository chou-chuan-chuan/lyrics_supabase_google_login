import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const pages = {
  "index.html": "app.js",
  "admin.html": "admin.js",
  "song.html": "song.js",
  "playlist.html": "playlist-page.js",
  "playlists.html": "playlists-page.js"
};

test("versioned page entries resolve their local module imports", async () => {
  const root = new URL("../", import.meta.url);
  const visited = new Set();

  async function visit(url) {
    if (visited.has(url.href)) return;
    visited.add(url.href);
    const source = await readFile(url, "utf8");
    for (const [, path] of source.matchAll(/\b(?:from|import)\s*["'](\.\.?\/[^"']+)["']/g)) {
      await visit(new URL(path, url));
    }
  }

  for (const [page, entry] of Object.entries(pages)) {
    const html = await readFile(new URL(page, root), "utf8");
    const src = html.match(/<script\b[^>]*type="module"[^>]*src="([^"]+)"/)?.[1];
    assert.ok(src, page);
    const url = new URL(src, root);
    assert.equal(url.pathname, new URL("assets/" + entry, root).pathname);
    assert.ok(url.searchParams.get("v"), page);
    await visit(url);
  }
});
