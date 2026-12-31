"""Run: python3 test_index.py. Header, filters and links of index.html, on made-up briefs."""
import json
import re

import generate as g


def brief(title, category, region=""):
    return {"title": title, "html": title + ".html", "channel": "Show", "speakers": "", "thread_line": "", "date": "2026-01-02",
            "category": category, "region": region, "tags": [], "entities": []}


briefs = [brief("a", "market"), brief("b", "dev"), brief("c", "life", "ro")]
for html in (g._render_chrono_view(briefs), g._render_channel_view(briefs)):
    assert re.findall(r'data-cat="(\w+)"', html) == ["market", "dev", "life"]
    assert html.count('data-ro="1"') == 1, "Romania is a region on top of the category"
    assert [html.count(f"</i>{x}</span>") for x in ("Markets", "Dev", "Life")] == [1, 1, 1], "colour never stands alone"

    assert re.findall(r'href="([^"]+)"', html) == [f"briefs/{x}.html" for x in "abc"], "brief pages live in briefs/"

# search results link through the same folder; the manifest keeps the bare file name as the brief's id
hits = json.loads(g._content_hits_payload([b | {"hits": []} for b in briefs]))
assert [b[3] for b in hits["b"]] == [f"briefs/{x}.html" for x in "abc"]
assert g.dossier.link({"html": "a.html", "theme_id": "t1"}) == "../briefs/a.html#t1"

cat = [("People", "ann-lee", "Ann Lee", None, 5), ("People", "bo-lee", "Bo Lee", None, 4), ("People", "cy-roy", "Cy Roy", None, 3),
       ("Topics", "topic:memory-chips", "Memory", None, 6), ("Companies and assets", "acme", "Acme", "ACM", 9)]
people, topics = g._render_dossier_links(cat, "People"), g._render_dossier_links(cat, "Topics")
assert people.count('class="dos"') == 3 and "Acme" not in people
assert "|roy|" in people and "|lee|" not in people, "a shared surname must not jump to one of the two"
assert "|memory chips|" in topics

# every section button, filter and old link the script knows has something to land on
src = open(g.__file__, encoding="utf-8").read()
views = set(re.findall(r'<div id="view-(\w+)"', src))
assert views == {"chrono", "channel", "entity", "people", "topics", "signals", "content"}
alias = dict(re.findall(r"(\w+): '(\w+)'", re.search(r"ALIAS = \{(.*?)\}", g.INDEX_JS)[1]))
assert {"dossiers", "channel", "dev", "life", "ro"} <= set(alias) and set(alias.values()) <= views
# sections, filters and searches are history entries; only apply() may rewrite the current one in place
assert "history.pushState" in g.INDEX_JS and "addEventListener('popstate', read)" in g.INDEX_JS
# every page type loads the visit counter: brief, index and memo templates
assert src.count("{ANALYTICS}\n</head>") == 2
assert "{g.ANALYTICS}\n</head>" in open(g.memo.__file__, encoding="utf-8").read()
print("index ok")
