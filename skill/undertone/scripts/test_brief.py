"""Run: python3 test_brief.py. Brief page: phone folds keep the lead visible and lose no content; source links."""
import re
from types import SimpleNamespace

import generate as g


def page(url, bullets=("one", "two")):
    return g.build_html(SimpleNamespace(
        META={"title": "T", "channel": "C", "speakers": "S", "date": "2026-01-02", "video_url": url, "thread_line": "2 threads"},
        SNAPSHOT=["snap"], TAKEAWAYS=[], HOT_TAKES=[], CLAIMS=[], RELATIONS=[], OTHER_NEWS=[], PLAYBOOK=[], REFERENCES=[], LEADS=[],
        GLOSSARY=[{"term": "X", "def": "x"}],
        THEMES=[{"id": "a", "title": "Theme", "lead": "The lead", "bullets": list(bullets), "quote": {"text": "Said", "cite": "S"},
                 "names": [{"name": "Acme", "blurb": "b", "stance": "OWNS"}]}]))


h = page("https://www.youtube.com/watch?v=abcdefghijk")
theme = re.search(r'<section class="theme fold".*?</section>', h, re.S)[0]
assert theme.index("The lead") < theme.index('class="fold-btn"') < theme.index("bullets"), "lead stays above the fold button"
assert "2 points · 1 name · quote" in theme, "the button says what is inside"
assert 'aria-expanded="false"' in theme and theme.count("fold-body") == 2
assert all(x in theme for x in ("one", "two", "Acme", "Said")), "folded content stays in the page"
assert "1 term</span>" in h, "glossary folds"
assert h.count('class="fold-btn"') == 2, "an empty Relationships section has nothing to fold"
assert "fold-btn" not in g.render_theme({"id": "b", "title": "T", "lead": "L"}), "nothing to hide, no button"
assert "Watch on YouTube" in h
assert "Read the source" in page("https://pomp.substack.com/p/x") and "Watch on YouTube" not in page("https://pomp.substack.com/p/x")
assert 'href=""' not in page("") and "Watch on YouTube" not in page("")
assert h.count("Not investment advice") == 1
assert "None" not in g.claim_line({"who": None, "claim": "Copper doubles", "by": "2027"}) and ":</b>" not in g.claim_line({"claim": "x"})
print("brief ok")
