# underTone — Project Notes

Library of structured research briefs generated from YouTube videos (investing/AI-news podcasts,
crypto/market interviews, and dev/career/workflow content), built toward a future knowledge
graph/brain over stocks, investing, and industry trends. Static HTML, no build step, no deps.

## Repo
- **Remote:** https://github.com/hutuleac/undertone.git (`main` branch, no other branches used)
- **Live site:** https://hutuleac.github.io/undertone/ — GitHub Pages serving `main` branch root
- **Name:** underTone (repo `undertone`) since 2026-12-26, "for now". The local folder is
  `~/Projects/undertone`; the skill is `undertone`.
- Finished `.html` briefs go in `briefs/` (since 2026-12-31). The root never gains files, only the refreshed
  `index.html`/`search-hits.json`/`library.json`. Everything else (transcripts, JSON, archived data files) lives in
  `research-data/<slug>/`.
- **A brief's id is its bare file name** (`html` in `library.json`, `brain.db` and memo JSON). Links add `BRIEFS`
  (`build_kb.py`). `404.html` forwards old root addresses to `briefs/`; keep it.
- **Future knowledge-graph build:** use `library.json` + per-brief `.json` as the source (already
  structured: themes, entities/tickers, quotes). Don't parse HTML (pure presentation, redundant
  with the JSON it's generated from) or transcripts (too noisy for direct extraction) — transcripts
  stay archived in `research-data/<slug>/` as the citation/ground-truth layer only.

## Generating a brief
Use the **undertone** skill (`skill/undertone/`, symlinked from
`~/.claude/skills/undertone`) for every new video. Read `SKILL.md` fresh each time — it gets
tuned periodically and this doc is not a substitute for it. `generate.py` is never edited per video;
each video gets a per-video Python data file.
Before changing the scripts, site design, Signals or memos, read `skill/undertone/scripts/CLAUDE.md`.

Key things baked into the current skill that aren't obvious from a first read:
- **`META["category"]`** is `"market"` (default — investing/AI-news mix) or `"dev"` (dev/systems/
  knowledge/AI-workflow content, no market angle). This drives which `index.html` filter a brief
  lands under, and which color/badge vocabulary applies (stock-conviction language for `market`;
  descriptive "character of the claim" language for anything else — never force ticker/stance
  vocabulary onto non-market content).
- **Sponsor content is always excluded.** No sponsor segment, plug, discount code, or "this video
  is sponsored by" read ever goes into a brief — not as a theme, OTHER_NEWS item, CLAIMS row, or
  glossary term. This was an explicit standing instruction, not a default of the skill template.
- `META["category"]` also accepts `"life"` (life/family/mindset/business perspectives, no primary
  investing angle). `index.html` has one sticky bar (Dec 2026 redesign): sections Briefs, Companies, People,
  Topics, Signals, Quotes, with totals that turn into match counts during a search. Briefs has a second row:
  category filters (Markets, Dev, Life, one colour each, never the stance green/red/amber), Romania
  (`region: "ro"`, overlaps the categories) and a List/Channels switch. It is one table filtered in JS;
  old links (`#dev`, `#ro`, `#channel`, `#dossiers`) still work via `ALIAS` in `INDEX_JS`. Test: `test_index.py`.
  Rebuilt automatically on every `generate.py` run, or standalone via `python3 <skill-folder>/generate.py --reindex`.
- **Channel names feed brief slugs.** Never rename `channel` in a data file to merge channels — it
  creates duplicate briefs. Merge display names via `CHANNEL_ALIASES` in `generate.py` and add the
  speaker string as an alias in `kb/entities.json`.
- **Romanian videos (since Oct 2026):** brief written in English so it joins search, Signals and
  the graph; quotes and hot takes stay verbatim Romanian (no diacritics), published title unchanged.
  `META["region"] = "ro"` puts it under the **Romania** filter; the `romania` tag goes only on themes about
  Romania itself (leu, BVB, local airlines), never on a Romanian show's global stories. All 5
  earlier Romanian briefs were backfilled this way — don't revert to Romanian-language briefs.
- **Dubbed videos (Jan 2027):** channels add dubbed audio to English and Romanian videos, and YouTube's plain `en`/`ro` track can then
  be a dub translated back. `start.py` takes only the video's original-language track (`<lang>-orig`); never fetch plain `en` by hand.
  12 older briefs built from translated captions were reread and repaired on 2027-01-01. Sign of a translation: spaces before
  punctuation and no fillers. `check_quotes.py` can't catch it, since it compares the brief with the same wrong captions.
- **yt-dlp 429 / missing:** `start.py` falls back to `scripts/fetch_transcript_api.py` itself
  (`youtube_transcript_api`); no manual step.
- **`names` is the permanent ticker index, not a general "notable things" slot.** Every entry
  becomes a row in By Company/Ticker across every brief, forever — companies/funds/orgs only.
  Countries, product and model names, and concepts go in `bullets`. Comma-splitting is
  deliberate (`"JPMorgan (JPM), Goldman Sachs (GS)"` = two rows); join with `/` when you don't
  want a split. Verify after generating:
  `python3 -c "import json;d=json.load(open('library.json'));b=d['briefs'][0];print(b['html']);print([e['display'] for e in b['entities']])"`
- **There is no RISKS section (removed Sept 2026).** Conflicts of interest and undisclosed
  positions go in the affected theme's `watch`. Label provenance, never grade a prediction, no
  audit vocabulary (`unverified`, `uncorroborated`), never tell the reader to go verify.
- **Graph layer (since Sept 2026):** every `names` entry carries `stance`/`conviction`/`horizon`;
  each theme has `tags` from the fixed `TAGS` set in `generate.py`; top-level `CLAIMS` (dated/
  numeric calls) and `RELATIONS` (entity edges with a fixed verb set) are the knowledge-graph
  payload. `generate.py` warns on unknown tag/stance/verb — a clean run prints no `warning:`.
  Older briefs lack these fields and regenerate fine; no backfill unless asked.
- **Leads (Dec 2026):** `LEADS` in a brief = stakes a speaker disclosed, and companies they described
  without naming (never guess the name; an unconfirmed caption spelling goes in `heard`). `start.py`
  prints `lead?` lines so they aren't missed. Older briefs: `kb/leads_backfill.json` (keyed by video id,
  171 rows; every older transcript passed through a wide first-person filter and the hits read, so
  stakes phrased unusually can still be missing; plain positions in listed shares stay in stances). Table `leads` in `brain.db`, page `dossiers/leads.html`.
  Those rows also show inside the older briefs (`leads_for` in `generate.py`).
- **Older briefs (Jan 2027):** all Life and Dev briefs now have `REFERENCES` and `PLAYBOOK`, written from the brief plus filtered
  transcript passages, not a full re-read, so small mentions can be missing. In older Market briefs, 106 had their
  "Sources referenced" line turned into `REFERENCES` (lines with only news outlets stay as they were) and 24 with a repeatable
  method got a `PLAYBOOK`; the rest have neither on purpose.
- **Question pages (Dec 2026, seven so far):** one real question answered across Life and Dev briefs: what people agree on,
  where they split, what to try. Content is hand-written in `kb/questions/<slug>.json` (sources are
  `<video id>#<theme id>`), rendered by `scripts/question.py` on every rebuild to `dossiers/question-<slug>.html`,
  linked above Topics. Check speakers in the transcript, not the brief: hosts often cite the study or say the line.
  `question.py check` tests quotes and sources. Every rebuild prints `question match:` for new Life/Dev briefs that touch a
  page, until `question.py reviewed <video id>` (`kb/question_reviews.json`, committed); workflow in `ref/question-pages.md`.
  Page updates stay hand-written.
- **AI Playbook (Dec 2026):** `dossiers/ai-playbook.html` (`scripts/ai_playbook.py`, rebuilt by every run, first link in
  Topics) lists AI methods, prompts, tips and tools. New briefs: `PLAYBOOK` rows with `ai`/`kind`. Older briefs:
  `kb/ai_playbook.json`, ignored for a brief that has its own `ai` rows. Test: `test_ai_playbook.py`.
- **Asking questions:** the `ask-brain` skill (`skill/ask-brain/`, symlinked from `~/.claude/skills`)
  runs `scripts/ask.py --who --entity --topic --text --since --side`.
- **Coverage is checked mechanically, not from memory:**
  `python3 <skill-folder>/check_coverage.py <inventory.md> <slug> --ignore=Surname`
  Point it at the slug, never at `library.json` — that's the manifest and has no bullets, so it
  reports nearly every fact as missing. Exit 1 means something is unplaced.
- **Knowledge base layers (since Oct 2026):**
  - `research-data/*/*.json` — source of truth per video (`schema_version` 2; absent = 1).
  - `kb/entities.json` — committed identity registry, one line per entity/speaker: permanent
    slug key + editable `name`/`ticker`/`kind`/`aliases`. Every entity string (names, claim
    `entity` and `who`, relation endpoints) resolves through it (`scripts/entities.py`). Unknown
    strings auto-register as `kind: unknown` with a `warning:`; set the kind and commit the file
    with the brief. A split company row is fixed by moving aliases here, nowhere else.
  - `kb/claim_outcomes.json` — committed claim verdicts keyed by `claim_id`.
  - `kb/brain.db` — derived SQLite, gitignored, rebuilt by every `generate.py` run. Stable ids:
    brief = YouTube video id, claim = video id + hash(who+claim). Tables `briefs, entities,
    entity_aliases, themes, theme_tags, mentions, claims (+due_date), claim_entities,
    claim_speakers, relations, takes`; views `entity_timeline`, `co_mentions`, `speaker_claims`.
  - Registry/KB checks warn, never fail a run (explicit decision).

## Backlog (agreed, not built — Oct 2026)
- **Scheduled memo routine: parked by the user on 2026-12-26**, don't raise it again. Memos are written by hand when `memo due:` prints.
  If wanted later: create it at claude.ai/code/routines (no environment id needed), instructions in `ref/scheduled-memo.md`.
- **Weekly memo W53 was written early, on Sat 2026-12-26**. The December monthly memo
  is written (2027-01-01) from the weekly memos only. Next: the weekly in W01 (from Mon 2027-01-04), which also picks up the
  37 briefs no memo covers yet (26 from December). Workflow: `ref/weekly-memo.md`.
- **Claim outcomes:** `kb/claim_outcomes.json` exists but stays empty by design (direction over
  precision). Only fill it if the user asks for speaker track records.
- **Fixing a brief after the root data file is deleted:** edit
  `research-data/<slug>/<slug>_data.py` in place and run `generate.py` against that path.
  Commit it by hand: `finish.py` would label it "Add brief". `check_quotes.py` checks wording only, so check who said it in the transcript.

## Sibling repo
**yt-studio** (`~/Projects/yt-studio`, remote `hutuleac/yt-studio`) turns short-form
video into teaching lessons via the **youtube-lessons** skill. Different artifact — a brief is for
recall, a lesson is for comprehension. Short-form content goes there, not here; don't force a
300-word short through this repo's theme structure.

## Git conventions for this repo
- **Never add a `Co-Authored-By: Claude...` trailer to commits** in this repo — removed once
  already by explicit request, don't reintroduce it.
- Commit and push after generating each new brief (or batch of briefs) unless told otherwise.
- Local tool directories (`.claude/`, `.gstack/`, `.opencode/`, `.DS_Store`) are gitignored —
  they're editor/agent tooling, not project content, and don't belong in this repo.
