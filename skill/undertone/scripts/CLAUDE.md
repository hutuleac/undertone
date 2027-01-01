# underTone scripts: design and internals

Read before changing anything here. Moved from the root `CLAUDE.md`.

## Site design
- **Index behaviour (Nov 2026 critique rounds):** brief tables show the newest 50 + "Show all" (all rows
  stay in the HTML for SEO); search ranks titles naming the query/matched company first; an exact
  ticker/company query shows a card linking to Companies. The ~5 MB Quotes data is written to
  `search-hits.json` and fetched after first paint — commit it with `index.html` (`finish.py` does).
  Design changes go in `generate.py`/`signals.py`, never in the generated HTML. Critique snapshots:
  `.impeccable/critique/`.
- **Phone layout (Dec 2026):** up to 640px a brief shows each theme as title + lead, with details, relationships and
  glossary behind a tap (`fold_btn`, `FOLD_JS`, one media block in `CSS`). Everything stays in the HTML and is open on
  desktop, in print and without JS. Test: `test_brief.py`. So title + lead must stand alone: `check_quotes.py` prints
  `lead (info only)` when a held, bought or sold company is missing from title, lead and status. `thread_line` topics open the Google/share description (`describe`).
  Dossier tracks on phones keep only the lanes in use and hide single dots (CSS in `dossier.py`).
- **Navigation (Dec 2026):** on the index every section, filter and new search is a history entry; `keep`/`read` in `INDEX_JS`
  save and restore scroll, "Show all" and open groups, so never rewrite the address outside `apply`/`push`. Other pages get
  `NAV_JS`: "← Back" when the reader came from the site, plus a slim bar (Back, Jump to) on scroll up, phones only. The index bar
  hides on scroll down (`SCROLL_JS`). Memos W40 and W41 were patched by hand: re-rendering them changes their content.

## Internals
- **Join layer and dossiers (Dec 2026):** `scripts/enrich.py` derives, for `kb/brain.db`, who holds
  each stance (`mentions.who_key`, `who_basis` = stated/solo/named/interview; NULL when ambiguous),
  the theme of claims/takes, second-level topics (terms in `kb/topics.json`) and quote timestamps
  (cached in `kb/quote_times.json`, committed). Explicit brief fields always win. `scripts/dossier.py
  --all` writes `dossiers/<key>.html` (topics: `topic-<key>.html`) for every company, person and topic
  with 3+ briefs; every `generate.py` run does it, and Companies, People, Topics and search link to them.
  Dossiers show views side by side, never prediction scores.
- **Signals tab** (`scripts/signals.py`, rendered from `kb/brain.db` on every run): spot ideas
  before they go mainstream. Redesigned Oct 2026 after the user rejected calendar windows
  (uneven input makes month-over-month comparisons measure curation, not attention):
  **market briefs only**, windows counted in briefs (latest 30 vs the 90 before), no channel
  counts, no contested/gaining/turning lenses (user doesn't want them). The unit is the
  **narrative**: entities named together cluster automatically (cosine co-mention, label
  propagation; hubs in >20% of briefs left out). Each gets a vector (convergence = briefs naming
  >=2 members, growth = recent vs prior share, direction = net stance) and rows show the
  converging information itself (theme titles + leads, forward claims). Emerging = growing
  (>=1.25x) and under 30% of recent briefs; the rest sit collapsed under Established. **New
  names** = entities first seen in the recent window, in >=2 briefs, not yet in any narrative.
  Week-to-week narrative identity = >=50% member overlap (memo diff: new / faded / share moves /
  now emerging). Labels stick by carrying forward through the memo snapshots (memo.py
  `carry_labels`), so no separate narrative registry. Don't turn this into prediction scoring.
- **By Company / Ticker** shows registry kinds company/fund/crypto/commodity/unknown only
  (`TICKER_KINDS` in `generate.py`); people, countries, products stay findable via All Briefs
  search. `unknown` stays visible on purpose so new auto-registered tickers don't vanish.

## Memos
- **Weekly memo** (`scripts/memo.py`, `memos/<ISO-week>.{json,html}`, linked from Signals):
  `generate.py` prints `memo due:` once a week; the workflow is in `ref/weekly-memo.md`. Each
  memo records the `briefs` it covered (new = not listed by any earlier memo; W40-W45 backfilled
  from git), watch items carry `entities` for a computed follow-up next week, and narrative
  `label`s carry forward to matching clusters so names stay stable.
- **Monthly memo** (`memo.py month`, `memos/<YYYY-MM>.{json,html}`): due once last month has
  weekly memos; computed month diff + trajectory across the weekly snapshots, written title +
  summary only.
