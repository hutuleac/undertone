---
name: ask-brain
version: 1.0.0
allowed-tools: Read, Bash, Grep
description: |
  Answer questions from the underTone library (formerly YT Stocks Brain): what a person thinks about a company or topic, how a view changed, who disagrees, what is predicted, what stakes were disclosed. Use for questions about people, companies, tickers or themes covered in the user's YouTube research briefs. Triggers on: "ask the brain", "întreabă baza", "ce spune X despre Y", "what does X say about Y", "who is bearish on", "cine e negativ pe", "what do my sources say about".
---

# Ask the brain

1. Work in `~/Projects/YT-Stocks-Brain`. If `kb/brain.db` is missing or older than the newest
   `research-data/*/*.json`, run `python3 skill/yt-stocks-brain/scripts/generate.py --reindex`.
2. Turn the question into filters and run (several calls in parallel for a comparison):
   ```bash
   python3 skill/yt-stocks-brain/scripts/ask.py --who "Jordi Visser" --who "Raoul Pal" --topic memory --since 2026-10-01
   ```
   `--entity` takes a name or ticker, `--topic` a key from `--list topics` or any word, `--text` words
   that must all appear, `--side negative` only the bearish positions. An unknown name exits with suggestions.
3. If results are thin, widen once: drop a filter, try a synonym, or grep the transcripts
   (`research-data/*/*.txt`) for the wording. Then say what is missing.
4. Answer in the user's language, conclusion first, then 3-6 dated points. Rules:
   - Every point carries its date and a link to the brief (`https://hutuleac.github.io/undertone/<html>`);
     quotes also carry the video link.
   - Show changes of mind in date order and name who disagrees.
   - `[holder unclear]` and evidence bullets have no confirmed speaker: say "on <show>", or open the brief to check.
   - Captioned names (`captioned "..."`) are unconfirmed; never present a guess as the company's name.
   - Speaker views are not advice and not facts. Don't score who was right. Say how many briefs the answer rests on.
5. For a broad "tell me about X", link the ready page as well: `dossiers/<key>.html`, `dossiers/topic-<key>.html`.
