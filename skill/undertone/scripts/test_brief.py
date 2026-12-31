"""Run: python3 test_brief.py. Brief page: phone folds keep the lead visible and lose no content; source links."""
import re
from types import SimpleNamespace

import check_quotes
import generate as g


def page(url, bullets=("one", "two"), leads=()):
    return g.build_html(SimpleNamespace(
        META={"title": "T", "channel": "C", "speakers": "S", "date": "2026-01-02", "video_url": url, "thread_line": "2 threads"},
        SNAPSHOT=["snap"], TAKEAWAYS=[], HOT_TAKES=[], CLAIMS=[], RELATIONS=[], OTHER_NEWS=[], PLAYBOOK=[], REFERENCES=[], LEADS=list(leads),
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
assert g.describe({"channel": "C", "thread_line": "3 threads · rates · gold"}) == "rates · gold · C", "description opens with the topics"
assert g.describe({"channel": "C", "thread_line": "3 threads: rates"}) == "rates · C"
assert g.describe({"channel": "C"}) == "C"
assert 'content="2 threads' not in h and "2 threads" in h, "the count stays on the page, not in the description"
older = "https://www.youtube.com/watch?v=" + next(k for k in g.enrich.load_leads() if k != "_doc")
assert 'id="leads"' in page(older) and 'id="leads"' not in h, "an older brief shows its rows from kb/leads_backfill.json"
assert "Own Co" in page(older, leads=[{"name": "Own Co", "what": "w"}]) and page(older, leads=[{"name": "Own Co", "what": "w"}]).count('class="ritem"') == 1, "own leads win"
reg = {"alphabet": {"name": "Alphabet", "ticker": "GOOGL", "aliases": ["google"]}, "arm": {"name": "Arm", "ticker": "ARM", "aliases": []}}
def hidden(title, *names):
    return check_quotes.hidden_positions([{"id": "a", "title": title, "lead": "", "names": [{"name": n, "stance": s} for n, s in names]}], reg)
assert hidden("Google slips", ("Alphabet (GOOGL)", "OWNS")) == [], "an alias counts as naming it"
assert hidden("Arm's chips slip", ("Arm (ARM)", "OWNS")) == [], "a possessive counts"
assert hidden("Farmers slip", ("Arm (ARM)", "OWNS")) == ["a: Arm (ARM)"], "whole words only"
assert hidden("Google slips", ("Alphabet (GOOGL)", "OWNS"), ("Arm (ARM)", "OWNS")) == [], "one held company in view is enough"
assert hidden("Chips slip", ("Arm (ARM)", "POSITIVE VIEW")) == [], "views are not positions"
assert g.topics("3 threads · rates · gold") == "rates · gold" and g.topics(None) == ""
import dossier
assert dossier.more_btn(0) == "" and "Show 5 more" in dossier.more_btn(5)
assert h.count('class="backlink"') == 1 and "topnav" in h, "the back link works without JS, the bar comes on top"
assert "Other Notable News" not in h, "no empty news section"
print("brief ok")
