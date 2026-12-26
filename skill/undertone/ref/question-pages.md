# Updating a question page from a new brief

`question match:` is a hint from word overlap, not a verdict. Strongest first: 0.22 and up is usually relevant, near
0.18 it is often noise. It finds about two in three relevant briefs, so if you notice a missed one, use it too.

1. Read the matched theme and the page's `kb/questions/<slug>.json`.
2. Does it add something: a new side in a split, counter-evidence, a better method or quote, or another person who
   holds an existing point? If it only repeats the page, skip to step 5.
3. Check the speaker and wording in the transcript, not the brief: hosts often cite the study or say the line.
4. Edit the JSON by hand. Keep the page the same length: replace a weaker point rather than adding a sixth. A source is
   `<video id>#<theme id>`; people and brief counts are computed. No grading, no audit vocabulary, no sponsors.
5. When every match for that video is handled: `python3 <skill-folder>/scripts/question.py reviewed <video id>`.
6. Run `generate.py --reindex` and `question.py check`, then commit `kb/`, `dossiers/` and `index.html` and push.

Report it in one sentence, only if a page changed. A newly written page is not matched against old briefs, because they
are already marked reviewed: search the library by hand when you write one.
