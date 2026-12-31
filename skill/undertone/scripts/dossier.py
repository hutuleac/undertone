#!/usr/bin/env python3
"""Dossier pages: everything the library holds on one company, person or topic.

    python3 dossier.py nvidia jordi-visser topic:memory     (repo root; reads kb/brain.db)
    python3 dossier.py --all                                every dossier + leads.html

generate.py runs --all on every rebuild. Writes dossiers/<key>.html (topics: topic-<key>.html),
only when the content changed. One template for all three: positions over time (one row per person,
or per company on a person/topic page), who changed sides, dated calls ahead, quotes linked to
the second they are spoken. "Now" is the date of the newest brief about that subject, so a
page changes only when its own subject gets a new brief; calls already past are hidden in the browser.
"""
import datetime as dt
import os
import re
import sqlite3
import sys
from collections import defaultdict

import enrich
from build_kb import BRIEFS

OUT = "dossiers"
SIDE = {"OWNS": 1, "BUYING-ADDING": 1, "POSITIVE VIEW": 1, "WATCHING": 0, "UNCERTAIN": 0,
        "NEGATIVE VIEW": -1, "SELLING-REDUCING": -1}
LABEL = {"OWNS": "Owns", "BUYING-ADDING": "Buying", "POSITIVE VIEW": "Positive", "WATCHING": "Watching",
         "UNCERTAIN": "Undecided", "NEGATIVE VIEW": "Negative", "SELLING-REDUCING": "Selling"}
CONV = {"High": 3, "Medium": 2, "Low": 1}
DAYS = 183   # width of the positions chart
ROWS = 12    # rows shown before "show the rest"
MIN_BRIEFS = 3  # fewer than this is not a track record worth a page


def collapse(rows):
    """One position per brief: a brief that is both positive and negative on it counts as undecided."""
    by = defaultdict(list)
    for r in rows:
        by[r["brief_id"]].append(r)
    out = []
    for rs in by.values():
        best = dict(max(rs, key=lambda r: (CONV.get(r["conviction"], 0), abs(SIDE[r["stance"]]))))
        sides = {SIDE[r["stance"]] for r in rs}
        best["side"] = 0 if {1, -1} <= sides else SIDE[best["stance"]]
        best["mixed"] = {1, -1} <= sides
        out.append(best)
    return sorted(out, key=lambda r: (r["date"], r["brief_id"]))


def change(points):
    """Latest change of side: (before, after), or None."""
    for a, b in zip(points[-2::-1], points[::-1]):
        if a["side"] != b["side"]:
            return a, b
    return None


def load(db, where, args, join=""):
    return db.execute(f"""
        SELECT m.entity_key, e.name AS entity, e.ticker, m.stance_norm AS stance, m.conviction, m.horizon,
               m.blurb, m.who_key, m.who_basis, p.name AS who, b.id AS brief_id, b.date, b.channel,
               b.title, b.html, m.theme_id
        FROM mentions m JOIN entities e ON e.key = m.entity_key JOIN briefs b ON b.id = m.brief_id
        LEFT JOIN entities p ON p.key = m.who_key {join}
        WHERE m.stance_norm IS NOT NULL AND m.stance_norm != 'CASUAL MENTION' AND {where}
        ORDER BY b.date""", args).fetchall()


def series(rows, by_person):
    """[(label, note, points)], most recent first. With no known holder the show stands in."""
    groups = defaultdict(list)
    for r in rows:
        k = (r["who_key"] or "show:" + r["channel"]) if by_person else r["entity_key"]
        groups[k].append(r)
    out = []
    for k, rs in groups.items():
        r = rs[-1]
        name = (r["who"] or r["channel"]) if by_person else r["entity"]
        note = ("on the show" if k.startswith("show:") else "") if by_person else (r["ticker"] or "")
        out.append((name, note, collapse(rs)))
    return sorted(out, key=lambda s: (s[2][-1]["date"], len(s[2]), s[0]), reverse=True)


def link(r, up="../"):
    return f'{up}{BRIEFS}{r["html"]}' + (f'#{r["theme_id"]}' if r["theme_id"] else "")


def more_btn(n):
    """Reveals the hidden rows of the list right before it."""
    return (f'<button class="more" onclick="this.previousElementSibling.querySelectorAll(\'[hidden]\').forEach(e=>e.hidden=false);this.remove()">'
            f'Show {n} more</button>') if n > 0 else ""


def chart(rows, now, esc):
    start = now - dt.timedelta(days=DAYS)
    x = lambda d: round(100 * (dt.date.fromisoformat(d) - start).days / DAYS, 2)
    months, m = [], start.replace(day=1)
    while m <= now:
        if m >= start and x(m.isoformat()) < 94:
            months.append(f'<span style="left:{x(m.isoformat())}%">{m:%b}</span>')
        m = (m + dt.timedelta(days=32)).replace(day=1)
    out = []
    for i, (name, note, pts) in enumerate(rows):
        last = pts[-1]
        vis = [p for p in pts if p["date"] >= start.isoformat()]
        dots = "".join(
            f'<a class="d s{p["side"] + 1} c{CONV.get(p["conviction"], 1)}" style="left:{x(p["date"])}%" href="{esc(link(p))}" '
            f'title="{esc(p["date"])} · {esc(word(p))}: {esc(p["blurb"]).replace(chr(34), "&quot;")}"></a>' for p in vis)
        out.append(
            f'<li{" hidden" if i >= ROWS else ""}><div class="who"><b>{esc(name)}</b>'
            + (f' <small>{esc(note)}</small>' if note else "") + f'</div><div class="track">{dots}</div>'
            f'<div class="now"><span class="st s{last["side"] + 1}">{esc(word(last))}</span> '
            f'<a href="{esc(link(last))}">{esc(last["date"])}</a><p>{esc(last["blurb"])}</p></div></li>')
    more = more_btn(len(rows) - ROWS)
    return (f'<ul class="pos"><li class="axis" aria-hidden="true"><div class="who"></div><div class="track">{"".join(months)}</div>'
            f'<div class="now"></div></li>{"".join(out)}</ul>{more}')


def word(p):
    return "Both sides" if p["mixed"] else LABEL[p["stance"]]


def changes(rows, now, esc):
    since = (now - dt.timedelta(days=DAYS)).isoformat()
    ch = [(n, *change(pts)) for n, note, pts in rows if note != "on the show" and change(pts)]
    ch = sorted((c for c in ch if c[2]["date"] >= since), key=lambda c: c[2]["date"], reverse=True)[:8]
    return "".join(
        f'<li><b>{esc(n)}</b> <span class="st s{a["side"] + 1}">{esc(word(a))}</span> &rarr; '
        f'<span class="st s{b["side"] + 1}">{esc(word(b))}</span>'
        f'<p><a href="{esc(link(a))}">{esc(a["date"])}</a> {esc(a["blurb"])}</p>'
        f'<p><a href="{esc(link(b))}">{esc(b["date"])}</a> {esc(b["blurb"])}</p></li>' for n, a, b in ch)


def ahead(db, where, args, now, esc):
    rows = db.execute(f"""SELECT DISTINCT c.claim, c.who, c.by_when, c.due_date, c.condition, b.date, b.html, c.theme_id
        FROM claims c JOIN briefs b ON b.id = c.brief_id WHERE {where} AND c.due_date >= ?
        ORDER BY b.date DESC, c.due_date LIMIT 14""", (*args, now.isoformat())).fetchall()
    rows = sorted(rows, key=lambda r: (r["due_date"], r["date"]))
    return "".join(f'<li data-due="{r["due_date"]}"><span class="by">{esc(r["by_when"])}</span><div>{esc(r["claim"])}'
                   + (f' <i>If {esc(r["condition"].removeprefix("if ").rstrip("."))}.</i>' if r["condition"] else "")
                   + f'<small>{esc(r["who"])}, <a href="{esc(link(r))}">{esc(r["date"])}</a></small></div></li>' for r in rows)


def says(text, name, listed):
    """Does a quote say this name? Whole words only ("exciting" is not Citi). Captions drop capitals, so a
    lowercase match counts only when the brief lists the company ("nowhere near" is not NEAR)."""
    hits = re.findall(rf"(?<!\w){re.escape(name)}s?(?!\w)", text, re.I)
    return any(listed or h[0] == name[0] for h in hits)


def quotes(db, where, args, esc):
    rows = db.execute(f"""SELECT * FROM (
          SELECT take AS q, cite, who_key, theme_id, t_sec, brief_id FROM takes
          UNION SELECT quote, cite, who_key, theme_id, t_sec, brief_id FROM quotes) q
        JOIN briefs b ON b.id = q.brief_id WHERE {where} ORDER BY b.date DESC, q.t_sec""", args).fetchall()
    out, seen, per = [], set(), defaultdict(int)
    for r in rows:
        k = " ".join(r["q"].lower().split()[:6])
        if k in seen or per[r["brief_id"]] >= 2:
            continue
        seen.add(k)
        per[r["brief_id"]] += 1
        t = r["t_sec"]
        at = (f' <a class="play" href="https://www.youtube.com/watch?v={esc(r["brief_id"])}&amp;t={max(0, t - 2)}s" target="_blank" '
              f'rel="noopener">&#9654; {t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}</a>') if t is not None and len(r["brief_id"]) == 11 else ""
        out.append(f'<li><q>{esc(r["q"])}</q><small>{esc((r["cite"] or "").lstrip("— "))}, '
                   f'<a href="{esc(link(r))}">{esc(r["date"])}</a>{at}</small></li>')
        if len(out) == 12:
            break
    return "".join(out)


def lead_items(rows, esc, shown=None):
    import generate as g
    out = []
    for i, r in enumerate(rows):
        who = r["who"] or f'A speaker on {r["channel"]}'
        tie = {"knows_of": "describes it", "works_with": "works with it", "board": "is on the board"}.get(r["tie"], r["tie"] or "mentions it")
        t = r["t_sec"]
        at = (f' <a class="play" href="https://www.youtube.com/watch?v={esc(r["brief_id"])}&amp;t={max(0, t - 2)}s" target="_blank" '
              f'rel="noopener">&#9654; {t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}</a>') if t is not None else ""
        out.append(f'<li{" hidden" if shown and i >= shown else ""}><b>{g.lead_name(r)}</b><p>{esc(r["what"] or "")}</p><small>{esc(who)} {esc(tie)}, '
                   f'<a href="{esc(link(r))}">{esc(r["date"])}</a>{at}</small></li>')
    return "".join(out)


def leads(db, where, args):
    return db.execute(f"""SELECT l.*, p.name AS who, b.date, b.channel, b.html FROM leads l
        JOIN briefs b ON b.id = l.brief_id LEFT JOIN entities p ON p.key = l.who_key
        WHERE {where} ORDER BY b.date DESC, l.t_sec""", args).fetchall()


def threads(db, where, args, esc):
    rows = db.execute(f"""SELECT DISTINCT t.title, t.lead, t.theme_id, b.date, b.channel, b.html FROM themes t
        JOIN briefs b ON b.id = t.brief_id WHERE {where} ORDER BY b.date DESC LIMIT 8""", args).fetchall()
    return "".join(f'<li><a href="{esc(link(r))}">{esc(r["title"])}</a><p>{esc(r["lead"]).replace("**", "")}</p>'
                   f'<small>{esc(r["channel"])}, {esc(r["date"])}</small></li>' for r in rows)


def ties(db, key, esc):
    rows = db.execute("""SELECT r.rel, r.src_key = ? AS out, e.name, COUNT(DISTINCT r.brief_id) AS n
        FROM relations r JOIN entities e ON e.key = CASE WHEN r.src_key = ? THEN r.dst_key ELSE r.src_key END
        WHERE ? IN (r.src_key, r.dst_key) GROUP BY 1, 2, 3 ORDER BY n DESC, e.name""", (key, key, key)).fetchall()
    say = {("supplies", 1): "Supplies", ("supplies", 0): "Supplied by", ("customer_of", 1): "Customer of",
           ("customer_of", 0): "Customers", ("invests_in", 1): "Invests in", ("invests_in", 0): "Backed by",
           ("acquires", 1): "Acquires", ("acquires", 0): "Acquired by", ("owns_stake", 1): "Owns a stake in",
           ("owns_stake", 0): "Shareholders", ("criticizes", 1): "Criticizes", ("criticizes", 0): "Criticized by",
           ("endorses", 1): "Endorses", ("endorses", 0): "Endorsed by"}
    g = defaultdict(list)
    for r in rows:
        g[say.get((r["rel"], r["out"]), {"partners_with": "Partners", "competes_with": "Competes with"}.get(r["rel"]))].append(
            esc(r["name"]) + (f' <small>{r["n"]} briefs</small>' if r["n"] > 1 else ""))
    return "".join(f'<li><b>{k}</b> {", ".join(v[:10])}</li>' for k, v in sorted(g.items(), key=lambda kv: -len(kv[1])))


CSS = """
.pos{list-style:none;margin:18px 0 0;padding:0;}
.pos li:not([hidden]){display:grid;grid-template-columns:minmax(120px,1.1fr) minmax(220px,3fr) minmax(220px,2.6fr);gap:6px 24px;padding:14px 0;border-bottom:1px solid var(--line);align-items:center;}
.pos .axis:not([hidden]){padding:0 0 4px;font-size:13px;color:var(--muted);}
.pos .axis .track{height:18px;background:none;}.pos .axis span{position:absolute;}
.who b{font-weight:600;}small{color:var(--muted);font-size:13.5px;}
.track{position:relative;height:54px;margin-right:10px;background:linear-gradient(var(--line),var(--line)) 0 50%/100% 1px no-repeat;}
.d{position:absolute;width:9px;height:9px;margin:-4.5px 0 0 -4.5px;border-radius:50%;opacity:.95;}
.d::after{content:"";position:absolute;inset:-7px;}
.d.c2{width:11px;height:11px;margin:-5.5px 0 0 -5.5px;}.d.c3{width:14px;height:14px;margin:-7px 0 0 -7px;}
.d.s2{top:16%;background:var(--pos);}.d.s1{top:50%;background:var(--mid);}.d.s0{top:84%;background:var(--neg);}
.d:hover,.d:focus-visible{outline:2px solid var(--ink);outline-offset:2px;z-index:2;}
:root{--pos:#3f6b2e;--mid:#a37a14;--neg:#a23f22;}html.dark{--pos:#86bd6c;--mid:#d9b04a;--neg:#e58264;}
.st{font-weight:600;}.st.s2{color:var(--pos);}.st.s1{color:var(--mid);}.st.s0{color:var(--neg);}
.now{font-size:15.5px;line-height:1.5;}.now p,.dl p{margin:3px 0 0;}
.dl a,.now a{color:var(--muted);text-underline-offset:3px;}
.dl{list-style:none;margin:16px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:0 44px;font-size:16.5px;line-height:1.55;}
.dl li{padding:13px 0;border-bottom:1px solid var(--line);}.dl small{display:block;margin-top:4px;}.dl b small{display:inline;}
.dl.th a{color:var(--ink);font-weight:600;}.dl q{font-family:var(--serif);font-size:18.5px;}
.dl.next li{display:flex;gap:16px;}.by{flex:0 0 114px;color:var(--brand);font-weight:600;font-size:15.5px;}
.dl .play{color:var(--brand);margin-left:8px;white-space:nowrap;font-variant-numeric:tabular-nums;}
.ties small{display:inline;}
.key{font-size:15px;color:var(--muted);margin:12px 0 0;max-width:80ch;}
.more{margin:16px 0 0;font:inherit;font-size:15.5px;font-weight:600;color:var(--brand);background:none;border:1px solid var(--line);border-radius:20px;padding:9px 18px;cursor:pointer;}
@media (max-width:760px){.pos li:not([hidden]){grid-template-columns:1fr;}.pos .axis .who,.pos .axis .now{display:none;}.track{margin:0 8px;}
/* phone: a track keeps only the lanes it uses, and one dot says nothing the date below doesn't */
.pos li:not(.axis) .track{height:44px;}
.pos li:not(.axis) .track:not(:has(.s0)){height:32px;background-position:0 78%;}.track:not(:has(.s0)) .s2{top:22%;}.track:not(:has(.s0)) .s1{top:78%;}
.pos li:not(.axis) .track:not(:has(.s2)){height:32px;background-position:0 22%;}.track:not(:has(.s2)) .s1{top:22%;}.track:not(:has(.s2)) .s0{top:78%;}
.pos li:not(.axis) .track:not(:has(.s0,.s1)),.pos li:not(.axis) .track:not(:has(.s0,.s2)),.pos li:not(.axis) .track:not(:has(.s1,.s2)){height:18px;background-position:0 50%;}
.track:not(:has(.s0,.s1)) .d,.track:not(:has(.s0,.s2)) .d,.track:not(:has(.s1,.s2)) .d{top:50%;}
.pos li:not(.axis) .track:not(:has(.d~.d)){display:none;}
.dl a,.now a{padding:8px 0;}}
"""


def page(db, arg):
    import generate as g
    import memo
    esc = g.esc
    if arg.startswith("topic:"):
        key = arg[6:]
        name = db.execute("SELECT name FROM topics WHERE topic = ?", (key,)).fetchone()
        if not name:
            sys.exit(f"no topic {key!r} in kb/topics.json")
        kind, about = "Topic", enrich.load_topics()[key]["re"]
        db.create_function("about", 1, lambda s: bool(about.search(s or "")))
        rows = load(db, "g.topic = ? AND g.headline", (key,), "JOIN theme_topics g ON g.brief_id = m.brief_id AND g.theme_id = m.theme_id")
        # a theme on the topic also covers other things: a call or quote must itself be about it
        claim_w, quote_w = "about(c.claim || ' ' || coalesce(c.entity_raw, '')) AND ? != ''", "about(q.q) AND ? != ''"
        thread_w = "(t.brief_id, t.theme_id) IN (SELECT brief_id, theme_id FROM theme_topics WHERE topic = ? AND headline)"
        n, now = db.execute("""SELECT COUNT(DISTINCT brief_id), MAX(date) FROM theme_topics
            JOIN briefs ON id = brief_id WHERE topic = ?""", (key,)).fetchone()
        lead_w, label, file = "about(l.what) AND ? != ''", "Topic", f"topic-{key}"
        ticker, args = "", (key,)
    else:
        key = arg
        name = db.execute("SELECT name, ticker, kind FROM entities WHERE key = ?", (key,)).fetchone()
        if not name:
            sys.exit(f"no entity {key!r} in kb/brain.db")
        person, ticker, args = name["kind"] == "person", name["ticker"] or "", (key,)
        kind = "Person" if person else "Company"
        label, file = name["kind"].capitalize(), key
        lead_w = "l.who_key = ?" if person else "l.entity_key = ?"
        if person:
            rows = load(db, "m.who_key = ?", args)
            claim_w = "c.claim_id IN (SELECT claim_id FROM claim_speakers WHERE entity_key = ?)"
            quote_w = "q.who_key = ?"
            thread_w = "(t.brief_id, t.theme_id) IN (SELECT brief_id, theme_id FROM mentions WHERE who_key = ?)"
            n, now = db.execute(f"""SELECT COUNT(DISTINCT brief_id), MAX(date) FROM (SELECT brief_id FROM mentions WHERE who_key = ?
                UNION SELECT brief_id FROM claims c WHERE {claim_w} UNION SELECT brief_id FROM takes WHERE who_key = ?)
                JOIN briefs ON id = brief_id""", args * 3).fetchone()
        else:
            rows = load(db, "m.entity_key = ?", args)
            claim_w = "c.claim_id IN (SELECT claim_id FROM claim_entities WHERE entity_key = ?)"
            # quotes that say the name, not every quote from a theme that lists it
            db.create_function("says", 3, says)
            quote_w = ("says(q.q, ?, ? OR EXISTS (SELECT 1 FROM mentions m WHERE m.brief_id = q.brief_id "
                       "AND m.entity_key = ?))")
            thread_w = ("(t.brief_id, t.theme_id) IN (SELECT brief_id, theme_id FROM mentions WHERE entity_key = ? "
                        "AND stance_norm != 'CASUAL MENTION')")
            n, now = db.execute("""SELECT COUNT(DISTINCT brief_id), MAX(date) FROM mentions
                JOIN briefs ON id = brief_id WHERE entity_key = ?""", args).fetchone()
    title, now = name["name"], dt.date.fromisoformat(now)
    rows_s = series(rows, by_person=kind == "Company")
    if kind != "Company":  # the names they come back to, not every name once
        rows_s.sort(key=lambda s: (-len(s[2]), s[0]))
    guessed = kind != "Topic" and any(r["who_basis"] == "interview" for r in rows)
    keyline = ("High on the track is positive, low is negative; a bigger dot is stronger conviction. Every dot opens its brief."
               + (" In one-guest interviews with no name on a view, the view is counted as the guest's." if guessed else ""))
    head = {"Company": "Where people stand", "Person": "Positions", "Topic": "The names in play"}[kind]
    dl = lambda items, cls="": f'<ul class="dl {cls}">{items}</ul>'
    secs = [("Newest first" if kind == "Company" else "Most discussed first", head,
             (chart(rows_s, now, esc) + f'<p class="key">{keyline}</p>') if rows_s else "")]
    ch = changes(rows_s, now, esc) if kind != "Topic" else ""
    if ch:
        secs.append(("Last change of side", "Who changed their mind" if kind == "Company" else "What they changed their mind on", dl(ch)))
    ld = lead_items(leads(db, lead_w, args), esc)
    if ld:
        secs.append(("Said on air, with the moment in the video", {"Person": "Stakes and companies they mention"}.get(
            kind, "Who has a stake" if kind == "Company" else "Early names and unnamed companies"), dl(ld)))
    th = threads(db, thread_w, args, esc)
    if th:
        secs.append(("Latest briefs", "What is being said" if kind != "Person" else "What they talk about", dl(th, "th")))
    nx = ahead(db, claim_w, args, now, esc)
    if nx:
        secs.append(("From the newest briefs, by deadline", "Calls with a date ahead", dl(nx, "next")))
    qs = quotes(db, quote_w, (title, name["kind"] == "commodity", key) if kind == "Company" else args, esc)
    if qs:
        secs.append(("Play opens the video at that second", "In their words", dl(qs)))
    t = ties(db, key, esc) if kind == "Company" else ""
    if t:
        secs.append(("As stated in the videos", "Tied to", dl(t, "ties")))
    secs = [s for s in secs if s[2]]
    return write(file, memo._page(label, title + (f" ({ticker})" if ticker else ""), f"{n} brief{'s' * (n != 1)}, through {now}", secs),
                 {"Topic": "topics", "Person": "people"}.get(label, "entity"))


SECTIONS = {"entity": "Companies", "people": "People", "topics": "Topics"}

HIDE_PAST = """<script>(function(){var d=new Date().toISOString().slice(0,10);
document.querySelectorAll('[data-due]').forEach(function(e){if(e.dataset.due<d)e.remove()});
document.querySelectorAll('.next').forEach(function(u){if(!u.children.length)u.closest('section').remove()});})();</script>
"""


def write(name, html, section="entity"):
    """section = the index section the page is listed in, where its back link goes."""
    html = (html.replace("</style>", CSS + "</style>", 1).replace("</body>", HIDE_PAST + "</body>", 1)
            .replace('<a href="../index.html#signals">&#8592; Signals</a>', f'<a href="../index.html#{section}">&#8592; {SECTIONS[section]}</a>', 1))
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"{name}.html")
    if not os.path.exists(path) or open(path, encoding="utf-8").read() != html:
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
    return path


def leads_page(db):
    import generate as g
    import memo
    rows = leads(db, "1", ())
    named = [r for r in rows if r["name"]]
    hidden = [r for r in rows if not r["name"]]
    dl = lambda rs: f'<ul class="dl">{lead_items(rs, g.esc, 20)}</ul>{more_btn(len(rs) - 20)}'
    return write("leads", memo._page(
        "Off the radar", "Stakes and unnamed companies",
        "Companies speakers say they back, and ones they describe without naming. Names in quotation marks are caption spellings, not confirmed.",
        [("Described on air, name withheld or unclear", "Not named", dl(hidden)),
         ("The speaker says they have a tie to it", "Disclosed stakes", dl(named))]))


def catalog(db):
    """What gets a page: [(group, key, name, ticker, briefs)], most covered first."""
    out = [("Topics", f"topic:{r[0]}", r[1], "", r[2]) for r in db.execute(
        """SELECT t.topic, t.name, COUNT(DISTINCT g.brief_id) AS n FROM topics t JOIN theme_topics g ON g.topic = t.topic
           GROUP BY 1 HAVING n >= ? ORDER BY n DESC""", (MIN_BRIEFS,))]
    out += [("People", r[0], r[1], "", r[2]) for r in db.execute(
        """SELECT e.key, e.name, COUNT(DISTINCT x.b) AS n FROM entities e JOIN (
             SELECT who_key AS k, brief_id AS b FROM mentions UNION SELECT who_key, brief_id FROM takes
             UNION SELECT s.entity_key, c.brief_id FROM claim_speakers s JOIN claims c ON c.claim_id = s.claim_id) x ON x.k = e.key
           WHERE e.kind = 'person' GROUP BY 1 HAVING n >= ? ORDER BY n DESC, e.name""", (MIN_BRIEFS,))]
    out += [("Companies and assets", *r) for r in db.execute(
        """SELECT e.key, e.name, COALESCE(e.ticker, ''), (SELECT COUNT(DISTINCT brief_id) FROM mentions WHERE entity_key = e.key) AS n
           FROM entities e JOIN mentions m ON m.entity_key = e.key
           WHERE e.kind IN ('company', 'fund', 'crypto', 'commodity') AND m.stance_norm != 'CASUAL MENTION'
           GROUP BY 1 HAVING COUNT(DISTINCT m.brief_id) >= ? ORDER BY n DESC, e.name""", (MIN_BRIEFS,))]
    return out


def href(key):
    return f"{OUT}/{key.replace('topic:', 'topic-')}.html"


def build_all(db):
    cat = catalog(db)
    for c in cat:
        page(db, c[1])
    leads_page(db)
    return cat


def moves(db, htmls):
    """Speakers in these briefs who now sit on another side of a name than in their previous brief."""
    out = []
    for h in htmls:
        for k, w in db.execute("""SELECT DISTINCT m.entity_key, m.who_key FROM mentions m JOIN briefs b ON b.id = m.brief_id
                WHERE b.html = ? AND m.who_key IS NOT NULL""", (h,)).fetchall():
            pts = collapse(load(db, "m.entity_key = ? AND m.who_key = ?", (k, w)))
            i = next((i for i, p in enumerate(pts) if p["html"] == h), 0)
            if i and pts[i]["side"] != pts[i - 1]["side"]:
                a, b = pts[i - 1], pts[i]
                out.append(f'{b["who"]} on {b["entity"]}: {word(a)} ({a["date"]}) -> {word(b)} ({b["date"]}): {b["blurb"]}')
    return out


def connect():
    con = sqlite3.connect("file:kb/brain.db?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def _selftest():
    r = lambda b, d, s, c="High": {"brief_id": b, "date": d, "stance": s, "conviction": c, "blurb": ""}
    pts = collapse([r("a", "2026-01-01", "OWNS"), r("b", "2026-02-01", "NEGATIVE VIEW"), r("b", "2026-02-01", "WATCHING", "Low"),
                    r("c", "2026-03-01", "SELLING-REDUCING"), r("d", "2026-04-01", "OWNS"), r("d", "2026-04-01", "NEGATIVE VIEW")])
    assert [p["side"] for p in pts] == [1, -1, -1, 0] and pts[3]["mixed"] and not pts[1]["mixed"]
    a, b = change(pts[:3])
    assert (a["date"], b["date"]) == ("2026-01-01", "2026-02-01"), "the change, not the latest repeat"
    assert change(pts[:1]) is None
    for text, name, listed, want in [
            ("highly volatile options are exciting", "Citi", True, False), ("Citi's traders", "Citi", False, True),
            ("nowhere near the final product", "NEAR", False, False), ("I work at anthropic", "Anthropic", True, True),
            ("Anthropics models", "Anthropic", False, True), ("own some gold", "Gold", True, True)]:
        assert says(text, name, listed) == want, (text, name)
    print("dossier selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]:
        _selftest()
    elif len(sys.argv) < 2:
        sys.exit(__doc__)
    else:
        con = connect()
        if sys.argv[1:] == ["--all"]:
            print(f"{len(build_all(con))} dossiers + leads.html")
        else:
            for a in sys.argv[1:]:
                print("Wrote", page(con, a))
