# Docs rules

## index.html is versioned. Never replace an old explanation.

Each module (a `<section class="mod">`) holds one `<div class="ver">` per explanation, plus its live instruments (`<div class="inst">`) after the panels. The page's script builds the tab bar from the panels. The panel with the highest `data-v` is selected by default and badged "latest". Older panels get an "Archived" note automatically.

When the code changes and a module needs a new explanation:

1. Leave every existing `.ver` panel exactly as it is. Don't edit, reword or delete it.
2. If the module's instruments are going to change, or it is getting its first, keep what it has first. With the outgoing version still the newest panel and committed, run `python3 tools/keep.py <module> ...`, then commit what it writes. It saves the committed page as `versions/<commit>.html` and points the module's newest version, and every older one with no entry yet, at it in the `KEPT_DEMOS` table in `index.html` (a module with no instrument gets `[null, v]` entries and no page). Keep before you commit any change to the instruments. If the new panel was committed with or before the new instruments, it refuses and names the commit to keep instead (`--at <commit>`); an instrument change committed before the new panel looks like a fix to the outgoing version and is not caught. Never edit a page in `versions/`.
3. Add a new panel above the existing ones, with the next version number:
   `<div class="ver" data-v="3" data-date="YYYY-MM-DD" data-code="<short hash the docs were written against>">`
4. Put the eyebrow, `<h2>` and prose inside it, and a `<div class="changed">` list right after the `<h2>` saying what changed since the previous version.
5. Only the instruments (`.inst`, canvases, JavaScript ports) are updated in place, and they run the latest code, which is why they sit outside the version panels. An older tab with an entry in `KEPT_DEMOS` shows its kept instruments in their place (see Kept pages).
6. A module whose code did not change gets no new panel. Versioning is per-module, not across the whole docs: the first version of any module starts at v1 with a single panel (with no "What changed" list). Subsequent updates to that module add a panel with the next version number (v2, v3, etc.).
7. Update the version date and any new facts in the hero if needed, and keep the JavaScript ports matching the C# line for line.

## Where the code is

These pages describe the game in its own repo, Frisccy/nanachef. A panel's `data-code` is the short hash of the game commit it was written against; a trailing `+` means it was written against changes on top of that commit that were not committed yet. When a change to the game needs new docs, write them here, in a commit of their own that names the game commit the panels give.

## How the site is served

GitHub Pages serves this repo's `gh-pages` branch, from the root, at https://frisccy.github.io/nanachef-docs/. `gh-pages` is `main` pushed again: after pushing `main`, push it there too (`git push origin main:gh-pages`), and Pages builds the site in about a minute. `.nojekyll` keeps Pages from running Jekyll, so every file goes out exactly as it is here: `index.html` is the front page and Markdown files go out as plain text. Keep links relative so they work both here and on the site.

## Kept pages

`versions/` holds whole copies of the field guide as it was, each with a short script added at its end (`tools/keep.py`). Opened as `versions/<commit>.html?m=<module>`, a copy shows that module's instruments alone, and the page frames it under an older tab. The `KEPT_DEMOS` table in `index.html` says which copy each older version shows. `[commit, n]` is the copy kept at that commit. Mostly n is the version itself: the version was the newest there, or it is an older one keep.py filled in because its instruments were still the live ones. For a version the history never caught as the newest, n is the version that was newest at that commit, and the tab says it shows the nearest kept. `[null, n]` means there was no instrument then. A version with no entry still has the live instruments. The first 29 copies came from the history of the field guide in the game repo.
