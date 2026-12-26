#!/usr/bin/env python3
"""Question pages: one real question, answered across the Life and Dev briefs.

    python3 question.py            build dossiers/question-<slug>.html (repo root; reads kb/brain.db)
    python3 question.py check      every quote is in its transcript, every source link resolves

Content is written by hand in kb/questions/<slug>.json; generate.py renders it on every rebuild.
A source is "<video id>#<theme id>". People and briefs are counted from the sources, never typed.
"""
import glob
import json
import os
import sys

import check_quotes
import dossier
import enrich

SRC = os.path.join("kb", "questions")

CSS = """
.q-ans{font-family:var(--serif);font-size:clamp(19px,1.7vw,25px);line-height:1.45;margin:14px 0 0;max-width:62ch;text-wrap:pretty;}
.q-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:8px 44px;margin:14px 0 0;}
.q-grid h3,.q-split h3{font-size:17px;margin:0 0 4px;font-weight:600;}
.q-it{padding:16px 0;border-top:1px solid var(--line);font-size:15px;line-height:1.55;}
.q-it p,.q-split p{margin:0;}
.q-n{display:flex;align-items:center;gap:4px;margin:0 0 8px;font-size:12.5px;color:var(--muted);}
.q-n i{width:8px;height:8px;border-radius:50%;background:var(--brand);}.q-n span{margin-left:5px;}
.q-who{margin:8px 0 0!important;font-size:13px;line-height:1.7;color:var(--muted);}
.q-who a,.q-it small a{color:var(--muted);text-underline-offset:3px;}
.q-it blockquote{margin:10px 0 0;font-family:var(--serif);font-size:17px;line-height:1.45;}
.q-it blockquote small{display:block;font-family:-apple-system,BlinkMacSystemFont,sans-serif;margin-top:3px;}
.q-play{color:var(--brand)!important;margin-left:6px;white-space:nowrap;font-variant-numeric:tabular-nums;}
.q-two{display:grid;grid-template-columns:1fr 1fr;gap:0 44px;margin:14px 0 0;}
.q-two h3{font-size:17px;margin:0 0 10px;font-weight:600;}
.q-read,.q-split .q-read{margin:18px 0 0;font-size:15.5px;line-height:1.55;max-width:80ch;}.q-read b{color:var(--brand);}
.q-split{padding:22px 0;border-top:1px solid var(--line);font-size:15px;line-height:1.55;}
.q-split>h3{font-family:var(--serif);font-size:20px;}
.q-it ol{margin:8px 0 0;padding-left:20px;}.q-it li{margin-bottom:5px;}
.q-when{color:var(--muted);font-size:13.5px;}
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
    limits = q["limits"] + [f"{chan[top]} of the {len(known)} videos come from one show, {top}, so many of these people were asked similar questions."]
    html = memo._page("Question", q["title"], f'{len(ppl)} people in {len(known)} briefs, through {max(b["date"] for b in known.values())}', [
        ("The short answer", "What holds its value", "".join(f'<p class="q-ans">{esc(p)}</p>' for p in q["answer"])),
        ("Most named first", "What they agree on", f'<div class="q-grid">{agree}</div>'),
        ("What the studies say", "The catch: better results, weaker skills",
         f'<div class="q-two">{facts("With AI, today", c["now"])}{facts("Your skill, later", c["later"])}</div>{reading(c["reading"])}'),
        ("Both sides, side by side", "Where they split", splits),
        ("The one who disagrees with the question", esc(o["h"]), f'<div class="q-it" style="border:0"><p>{esc(o["text"])}</p>{quote(o["quote"])}</div>'),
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


if __name__ == "__main__":
    con = dossier.connect()
    if sys.argv[1:] == ["check"]:
        problems = check(con)
        print("\n".join(problems) or "question check ok")
        sys.exit(bool(problems))
    print("\n".join(f"Wrote {p}" for _, p in build_all(con)))
