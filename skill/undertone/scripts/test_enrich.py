"""Run: python3 test_enrich.py"""
from collections import Counter

import enrich as e

K = {"POSITIVE VIEW", "WATCHING", "OWNS"}
assert e.norm_stance("OWNS", K) == "OWNS"
assert e.norm_stance("POSITIVE / CONFIRMED position or named holding", K) == "POSITIVE VIEW"
assert e.norm_stance("Contested", K) is None, "a theme badge is not a stance on the entity"

assert e.people("Ann Lee (host), Bob Roy (CEO, Acme)") == [("Ann Lee", True), ("Bob Roy", False)]
assert e.people("Natalie Brunell, Jordi Visser", "Natalie Brunell") == [("Natalie Brunell", True), ("Jordi Visser", False)]
assert e.people("Greg L (co-founder); hosts Graham Stephan, Jack Selby")[1] == ("Graham Stephan", True)
assert e.people("Raoul Pal (guest, Real Vision), host") == [("Raoul Pal", False)]

find = {"Ann Lee": "ann", "Bob Roy": "bob", "Cy Poe": "cy"}.get
two, three = [("Ann Lee", True), ("Bob Roy", False)], [("Ann Lee", True), ("Bob Roy", False), ("Cy Poe", False)]
assert e.attribute("x", [("Bob Roy", False)], Counter(), find) == ("bob", "solo")
assert e.attribute("Lee's holding", two, Counter(bob=9), find) == ("ann", "named"), "the note beats the guest rule"
assert e.attribute("Roy buys, Lee waits", two, Counter(bob=9), find) == (None, None), "two holders: ambiguous"
assert e.attribute("cheap", two, Counter(bob=4, ann=1), find) == ("bob", "interview")
assert e.attribute("cheap", two, Counter(bob=2, ann=2), find) == (None, None), "host has views too"
assert e.attribute("cheap", three, Counter(bob=9), find) == (None, None), "two guests"

bags = [("mem", set(e.tokens("HBM memory prices Micron cycle"))), ("btc", set(e.tokens("Bitcoin quantum plan price")))]
assert e.match_theme("Micron memory margins peak", bags) == "mem"
assert e.match_theme("Tariffs go up", bags) is None

words = [(w, 5 * i) for i, w in enumerate("so hello there i think the cycle is dead and memory is next year".split())]
assert e.locate("the cycle is dead and memory", e.index_words(words)) == 25
again = words + [(w, 900 + t) for w, t in words]
assert e.locate("the cycle is dead and memory", e.index_words(again)) == 925, "skip the cold-open teaser"
assert e.locate("completely different words were said here", e.index_words(words)) is None
tp = {"mem": {"re": e.re.compile(r"\b(?:DRAM|HBM)\b")}}
assert e.theme_topics({"title": "DRAM is short"}, tp) == [("mem", 1)]
assert e.theme_topics({"title": "Hedge funds", "bullets": ["DRAM up", "HBM up"]}, tp) == [("mem", 0)]
assert e.theme_topics({"title": "Hedge funds", "bullets": ["DRAM up"]}, tp) == []
for s in ("full disclosure, it's mine", "I'm an investor in a company called X", "one of our portfolio companies",
          "it's still in stealth", "I can't say the name of the company", "am investit in"):
    assert e.LEAD_CUES.search(s), s
for s in ("investors are nervous", "I can't say I agree", "the company reported earnings"):
    assert not e.LEAD_CUES.search(s), s
for s in ("like, I'm uh blessed to be an investor in in them", "an example of a company that I helped found Foo", "we have an investment in space company called Portal",
          "there's a startup but I'm not going to mention them", "I bought a power plant myself",
          "we acquired a minority stake in a platform", "I had invested all my savings into Facebook", "before I joined the board of Silvia",
          "we just co-led the round", "am rămas în continuare acționar în compania respectivă"):
    assert e.lead_spots(s), s
print("enrich ok")
