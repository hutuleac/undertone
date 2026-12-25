# YT Stocks Brain

Structured research briefs generated from YouTube videos (investing, AI/tech, and mixed-topic
podcasts). Each brief is a standalone, mobile-friendly HTML page built from the video's
transcript, organized by theme rather than fixed category tables.

**Browse live:** https://hutuleac.github.io/YT-Stocks-Brain/

- `index.html` — searchable index: Briefs (filter by Markets, Dev, Life, Romania; list or by channel), Companies, People, Topics, Signals, Quotes
- `<channel>_<date>_<title>.html` — individual briefs
- `dossiers/` — one page per company, person and topic with 3+ briefs, showing how views changed over time;
  `dossiers/leads.html` lists stakes speakers disclosed and companies they described without naming
- `memos/` — weekly and monthly memos
- `research-data/` — archived transcripts, JSON, and data files behind each brief
- `library.json` — machine-readable manifest of every brief and its extracted entities

Briefs are generated with the `yt-stocks-brain` skill (`skill/yt-stocks-brain/`: `start.py` to fetch and clean, `generate.py` to build, `finish.py` to archive, check and commit). The `ask-brain` skill (`skill/ask-brain/`) answers questions across all briefs. See `CLAUDE.md` for the layout.

## On your phone

The index and every brief are fully responsive. Open the live link above in your mobile
browser, then use **Add to Home Screen** (Safari: Share → Add to Home Screen; Chrome: menu →
Add to Home Screen) to get one-tap access like a native app.
