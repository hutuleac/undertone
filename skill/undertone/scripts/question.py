#!/usr/bin/env python3
"""Question pages: one real question, answered across the Life and Dev briefs.

    python3 question.py            build dossiers/question-<slug>.html (repo root; reads kb/brain.db)
    python3 question.py check      every quote is in its transcript, every source link resolves
    python3 question.py match      new Life/Dev briefs that touch a question and still need a look
    python3 question.py reviewed <video id>...    looked at: stop listing them

Content is written by hand in kb/questions/<slug>.json; generate.py renders it on every rebuild.
A source is "<video id>#<theme id>". People and briefs are counted from the sources, never typed.
"""
import glob
import json
import math
import os
import sys
from collections import Counter

import check_quotes
import dossier
import enrich

SRC = os.path.join("kb", "questions")
REVIEWED = os.path.join("kb", "question_reviews.json")   # video ids already weighed against every question
MIN_MATCH = 0.18   # on the first seven pages: finds 68% of cited briefs when hidden, 0.4 extra hints per brief

CSS = """
.q-ans{font-family:var(--serif);font-size:clamp(21px,1.88vw,27px);line-height:1.45;margin:14px 0 0;max-width:62ch;text-wrap:pretty;}
.q-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:8px 44px;margin:14px 0 0;}
.q-grid h3,.q-split h3{font-size:18.5px;margin:0 0 4px;font-weight:600;}
.q-it{padding:16px 0;border-top:1px solid var(--line);font-size:16.5px;line-height:1.55;}
.q-it p,.q-split p{margin:0;}
.q-n{display:flex;align-items:center;gap:4px;margin:0 0 8px;font-size:13.5px;color:var(--muted);}
.q-n i{width:8px;height:8px;border-radius:50%;background:var(--brand);}.q-n span{margin-left:5px;}
.q-who{margin:8px 0 0!important;font-size:14.5px;line-height:1.7;color:var(--muted);}
.q-who a,.q-it small a{color:var(--muted);text-underline-offset:3px;}
.q-it blockquote{margin:10px 0 0;font-family:var(--serif);font-size:18.5px;line-height:1.45;}
.q-it blockquote small{display:block;font-family:-apple-system,BlinkMacSystemFont,sans-serif;margin-top:3px;}
.q-play{color:var(--brand)!important;margin-left:6px;white-space:nowrap;font-variant-numeric:tabular-nums;}
.q-two{display:grid;grid-template-columns:1fr 1fr;gap:0 44px;margin:14px 0 0;}
.q-two h3{font-size:18.5px;margin:0 0 10px;font-weight:600;}
.q-read,.q-split .q-read{margin:18px 0 0;font-size:17px;line-height:1.55;max-width:80ch;}.q-read b{color:var(--brand);}
.q-split{padding:22px 0;border-top:1px solid var(--line);font-size:16.5px;line-height:1.55;}
.q-split>h3{font-family:var(--serif);font-size:22px;}
.q-it ol{margin:8px 0 0;padding-left:20px;}.q-it li{margin-bottom:5px;}
.q-when{color:var(--muted);font-size:15px;}
@media (max-width:760px){.q-two{grid-template-columns:1fr;row-gap:22px;}}
"""


def load():
    return [(os.path.basename(p)[:-5], json.load(open(p, encoding="utf-8"))) for p in sorted(glob.glob(os.path.join(SRC, "*.json")))]


def walk(x):
    if isinstance(x, dict):
        yield x
        x = list(x.values())
    if isinstance(x, list):
        for v in x:
            yield from walk(v)


def sources(q):
    """(refs, people): every source on the page, every named person once."""
    refs, ppl = set(), set()
    for d in walk(q):
        if isinstance(d.get("who"), dict):
            ppl |= set(d["who"])
            refs |= set(d["who"].values())
        elif "q" in d and "who" in d:
            ppl.add(d["who"])
        if "ref" in d:
            refs.add(d["ref"])
    return refs, ppl


def quotes(q):
    return [d for d in walk(q) if "q" in d and "ref" in d]


def brief(db, ref):
    return db.execute("""SELECT b.*, t.theme_id FROM briefs b JOIN themes t ON t.brief_id = b.id
                         WHERE b.id = ? AND t.theme_id = ?""", ref.split("#")).fetchone()


def folder(b):
    return os.path.join("research-data", b["html"][:-5])


def render(db, slug, q, times):
    import generate as g
    import memo
    esc = g.esc
    refs, ppl = sources(q)
    rows = {r: brief(db, r) for r in refs}
    for r in sorted(r for r, b in rows.items() if not b):
        print(f"warning: question '{slug}': no theme {r}")
    a = lambda ref, text: f'<a href="{esc(dossier.link(rows[ref]))}">{esc(text)}</a>' if rows[ref] else esc(text)
    who = lambda d: '<p class="q-who">' + ", ".join(a(r, n) for n, r in d.items()) + "</p>"

    def quote(d):
        b = rows[d["ref"]]
        t = times.get(b["id"], folder(b), [d["q"]]).get(d["q"]) if b else None
        at = (f'<a class="q-play" href="https://www.youtube.com/watch?v={esc(b["id"])}&amp;t={max(0, t - 2)}s" target="_blank" '
              f'rel="noopener">&#9654; {t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}</a>') if t is not None else ""
        return f'<blockquote>&ldquo;{esc(d["q"])}&rdquo;<small>{a(d["ref"], d["who"])}{at}</small></blockquote>'

    agree = "".join(
        f'<div class="q-it"><div class="q-n">{"<i></i>" * len(x["who"])}<span>{len(x["who"])} people</span></div>'
        f'<h3>{esc(x["h"])}</h3><p>{esc(x["text"])}</p>{quote(x["quote"])}{who(x["who"])}</div>'
        for x in sorted(q["agree"], key=lambda x: -len(x["who"])))
    facts = lambda h, xs: f'<div><h3>{h}</h3>' + "".join(
        f'<div class="q-it"><p>{esc(x["text"])}</p><small>{a(x["ref"], x["src"])}</small></div>' for x in xs) + "</div>"
    reading = lambda t: f'<p class="q-read"><b>Takeaway.</b> {esc(t)}</p>'
    side = lambda s: f'<div><h3>{esc(s["h"])}</h3><p>{esc(s["text"])}</p>{who(s["who"])}</div>'
    splits = "".join(f'<div class="q-split"><h3>{esc(s["q"])}</h3><div class="q-two">{side(s["a"])}{side(s["b"])}</div>'
                     f'{reading(s["reading"])}</div>' for s in q["splits"])
    methods = "".join(
        f'<div class="q-it"><h3>{esc(m["name"])}</h3><p class="q-when">{esc(m["when"])}</p>'
        f'<ol>{"".join(f"<li>{esc(s)}</li>" for s in m["steps"])}</ol>{who(m["who"])}</div>' for m in q["methods"])
    o, c = q["outlier"], q["catch"]
    known = {b["id"]: b for b in rows.values() if b}
    chan = {}
    for b in known.values():
        chan[b["channel"]] = chan.get(b["channel"], 0) + 1
    top = max(chan, key=chan.get)
    limits = q["limits"] + ([f"{chan[top]} of the {len(known)} videos come from one show, {top}."] if chan[top] > 2 and chan[top] * 3 >= len(known) else [])
    html = memo._page("Question", q["title"], f'{len(ppl)} people in {len(known)} briefs, through {max(b["date"] for b in known.values())}', [
        ("The short answer", esc(q["answer_h"]), "".join(f'<p class="q-ans">{esc(p)}</p>' for p in q["answer"])),
        ("Most named first", "What they agree on", f'<div class="q-grid">{agree}</div>'),
        (esc(c["eye"]), esc(c["title"]),
         f'<div class="q-two">{facts(esc(c["now_h"]), c["now"])}{facts(esc(c["later_h"]), c["later"])}</div>{reading(c["reading"])}'),
        ("Both sides, side by side", "Where they split", splits),
        ("The outlier", esc(o["h"]), f'<div class="q-it" style="border:0"><p>{esc(o["text"])}</p>{quote(o["quote"])}</div>'),
        ("Steps taken from the videos", "What to try", f'<div class="q-grid">{methods}</div>'),
        ("Worth keeping in mind", "Who is speaking", '<ul class="memo-list">' + "".join(f"<li>{esc(x)}</li>" for x in limits) + "</ul>"),
    ])
    return dossier.write(f"question-{slug}", html.replace("</style>", CSS + "</style>", 1), "topics")


def build_all(db):
    """[(title, href)] of every question page."""
    times, out = enrich.Times(), []
    for slug, q in load():
        out.append((q["title"], render(db, slug, q, times)))
    times.save()
    return out


def check(db):
    """Problems on any question page: a source that doesn't resolve, a quote that isn't in its transcript."""
    bad = []
    for slug, q in load():
        bad += [f"{slug}: no theme {r}" for r in sources(q)[0] if not brief(db, r)]
        for d in quotes(q):
            b = brief(db, d["ref"])
            if not b:
                continue
            said = check_quotes.grams(check_quotes.words(check_quotes.transcript(folder(b), "")))
            want = check_quotes.grams(check_quotes.words(d["q"]))
            if len(want & said) / len(want) < 0.9:
                bad.append(f'{slug}: not in the transcript: {d["q"]}')
    return bad


# --- which new briefs touch a question ----------------------------------------------------------

def _stem(w):
    return next((w[:-len(s)] for s in ("ing", "ed", "es", "s", "ly") if w.endswith(s) and len(w) - len(s) >= 4), w)


def _bag(text):
    return Counter(_stem(w) for w in enrich.tokens(text) if w not in enrich._STOP and len(w) > 2)


def _unit(v):
    n = math.sqrt(sum(x * x for x in v.values())) or 1
    return {w: x / n for w, x in v.items()}


def _own_text(q):
    """The page's own words, without names and sources."""
    keep = ("title", "h", "text", "q", "name", "when", "reading")
    return " ".join([*q.get("answer", []), *(d[k] for d in walk(q) for k in keep if isinstance(d.get(k), str)),
                     *(s for m in q.get("methods", []) for s in m["steps"])])


def match(themes, questions, new, min_score=MIN_MATCH):
    """[(score, slug, ref)]: best theme per new brief and question. themes = {ref: text}, new = video ids.
    A question is the average of the themes it cites plus its own words; a pair already cited is skipped."""
    bags = {r: _bag(t) for r, t in themes.items()}
    df = Counter(w for b in bags.values() for w in b)

    def vec(b):
        return _unit({w: (1 + math.log(c)) * math.log(1 + len(bags) / df[w]) for w, c in b.items() if df[w] > 1})

    vecs, out = {r: vec(b) for r, b in bags.items()}, []
    for slug, q in questions:
        refs = sources(q)[0]
        cited = [vecs[r] for r in refs if r in vecs]
        mean = Counter()
        for v in cited + [vec(_bag(_own_text(q)))] * max(1, len(cited) // 3):
            mean.update(v)
        mean, done, best = _unit(mean), {r.split("#")[0] for r in refs}, {}
        for r, v in vecs.items():
            vid = r.split("#")[0]
            if vid in new and vid not in done:
                best[vid] = max(best.get(vid, (0, "")), (sum(x * mean.get(w, 0) for w, x in v.items()), r))
        out += [(s, slug, r) for s, r in best.values() if s >= min_score]
    return sorted(out, reverse=True)


def reviewed():
    return set(json.load(open(REVIEWED, encoding="utf-8")))


def candidates(db):
    """One printable line per new brief and question that belong together."""
    rows = {r["id"]: r for r in db.execute("SELECT * FROM briefs WHERE category IN ('life', 'dev')")}
    new = set(rows) - reviewed()
    if not new:
        return []
    themes = {}
    for vid, b in rows.items():
        d = json.load(open(os.path.join(folder(b), b["html"][:-5] + ".json"), encoding="utf-8"))
        themes.update({f'{vid}#{t["id"]}': (t["title"], enrich.theme_text(t)) for t in d.get("themes") or []})
    return [f"{s:.2f} {slug} <- {ref} | {themes[ref][0]}" for s, slug, ref in match({r: t for r, (_, t) in themes.items()}, load(), new)]


def mark_reviewed(db, ids):
    unknown = [i for i in ids if not db.execute("SELECT 1 FROM briefs WHERE id = ?", (i,)).fetchone()]
    if unknown:
        sys.exit(f"no such brief: {', '.join(unknown)}")
    done = sorted(reviewed() | set(ids))   # read before opening for writing, which empties the file
    with open(REVIEWED, "w", encoding="utf-8") as f:
        json.dump(done, f, indent=0)
        f.write("\n")


if __name__ == "__main__":
    con = dossier.connect()
    if sys.argv[1:] == ["match"]:
        print("\n".join(candidates(con)) or "no new brief touches a question")
        sys.exit()
    if sys.argv[1:2] == ["reviewed"]:
        mark_reviewed(con, sys.argv[2:])
        sys.exit()
    if sys.argv[1:] == ["check"]:
        problems = check(con)
        print("\n".join(problems) or "question check ok")
        sys.exit(bool(problems))
    print("\n".join(f"Wrote {p}" for _, p in build_all(con)))
