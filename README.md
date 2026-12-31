# underTone

**Hours of podcasts and interviews, turned into briefs you can scan, search and compare.**

I follow more channels on markets, AI and work than anyone can watch. underTone turns each
video into one structured page, then connects the pages, so you can see who said what about
a company, when, and how the view changed.

### [Browse the library →](https://hutuleac.github.io/undertone/)

500+ briefs · 140+ channels · English and Romanian sources

![The underTone index: briefs filtered by category, with the threads covered in each](docs/index.png)

## What you get

- **A brief per video**, organized by theme, with quotes, hot takes and dated calls. No sponsor reads.
- **One search** across briefs, companies, people, topics and quotes.
- **Views over time.** Every company, person and topic with 3+ briefs has its own page,
  with positions side by side and no prediction scores.
- **Early signals.** Companies that start being named together, before the story is everywhere.
- **Works on a phone**, in light or dark, and can be added to the home screen.

## Start here

| If you want to see | Open |
| --- | --- |
| What people think about Nvidia | [Nvidia](https://hutuleac.github.io/undertone/dossiers/nvidia.html) |
| What the sources are converging on | [Signals](https://hutuleac.github.io/undertone/#signals) |
| AI methods, prompts and tools worth trying | [AI Playbook](https://hutuleac.github.io/undertone/dossiers/ai-playbook.html) |
| Stakes speakers disclosed | [Stakes and unnamed companies](https://hutuleac.github.io/undertone/dossiers/leads.html) |
| What stays valuable when AI does the execution | [Question page](https://hutuleac.github.io/undertone/dossiers/question-what-stays-valuable.html) |

![A company dossier: where each speaker stands on Nvidia, and when](docs/dossier.png)

## How it works

```
YouTube URL → transcript → brief (HTML + JSON) → knowledge base → dossiers, signals, memos
```

1. `start.py` checks for duplicates, fetches the captions and cleans them.
2. The [`undertone`](skill/undertone/SKILL.md) agent skill writes the brief as structured data.
3. `generate.py` renders the pages and rebuilds the index and the knowledge base.
4. `finish.py` archives the transcript, checks quotes against it, commits and pushes.

The site is static HTML on GitHub Pages: no framework and no server.

## The data

| Path | What it holds |
| --- | --- |
| [`library.json`](library.json) | Manifest of every brief and its companies, people and tags |
| `briefs/` | The brief pages, one per video |
| `research-data/<slug>/` | Transcript, JSON and data file behind each brief |
| [`kb/`](kb) | Entity registry, topics, question pages and other hand-kept knowledge |
| `dossiers/`, `memos/` | Generated company, person and topic pages; weekly and monthly memos |
| [`skill/`](skill) | The pipeline, plus [`ask-brain`](skill/ask-brain/SKILL.md) for questions across all briefs |

To rebuild the pages and the SQLite knowledge base (`kb/brain.db`) from a clone:

```bash
python3 skill/undertone/scripts/generate.py --reindex
python3 skill/undertone/scripts/ask.py --entity Nvidia --since 2026-12-01
```

## A note on use

These are summaries of what speakers said, for information only. **Not investment advice.**
Views belong to the people quoted, and each brief comes from a video you should watch if it
matters to you.
