#!/usr/bin/env python3
"""Question the knowledge base: everything on record for a person, company, topic and period.

    python3 ask.py [--who NAME ...] [--entity NAME|TICKER ...] [--topic KEY|WORDS] [--text WORDS]
                   [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--side positive|undecided|negative] [--limit N]
    python3 ask.py --list topics|people|entities

Filters combine (AND); several names inside one filter are OR. Prints positions, claims, quotes,
theme bullets and leads, newest first, each with its brief file and, for quotes, the video second.
Run from the repo root; reads kb/brain.db and research-data/.
"""
import argparse
import json
import os
import re
import sys
import unicodedata

import dossier
import enrich
from entities import Registry


def fold(s):
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()


def resolve(names, reg, people=False):
    """Names or tickers -> keys; exits with suggestions instead of guessing."""
    out = []
    for n in names:
        k = (n if n in reg.ents else None) or reg.find(n) or reg.ticker.get(n.upper())
        if not k:
            near = [x for x, e in reg.ents.items() if fold(n) in fold(e["name"]) and (e["kind"] == "person") == people]
            if len(near) != 1:
                sys.exit(f"{n!r} is not one name in kb/entities.json. Close: {', '.join(near[:12]) or 'none'}")
            k = near[0]
        out.append(k)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--who", action="append", default=[])
    ap.add_argument("--entity", action="append", default=[])
    ap.add_argument("--topic")
    ap.add_argument("--text")
    ap.add_argument("--since", default="0000")
    ap.add_argument("--until", default="9999")
    ap.add_argument("--side", choices=["positive", "undecided", "negative"])
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--list", choices=["topics", "people", "entities"])
    a = ap.parse_args()
    db, reg = dossier.connect(), Registry()

    if a.list:
        group = {"topics": "Topics", "people": "People", "entities": "Companies and assets"}[a.list]
        for g, key, name, ticker, n in dossier.catalog(db):
            if g == group:
                print(f"{key}\t{name}\t{ticker}\t{n} briefs")
        return
    if not (a.who or a.entity or a.topic or a.text):
        ap.error("give at least one of --who, --entity, --topic, --text")

    who, ent = resolve(a.who, reg, people=True), resolve(a.entity, reg)
    topics = enrich.load_topics()
    about = None
    if a.topic:
        t = topics.get(a.topic) or next((v for v in topics.values() if fold(v["name"]) == fold(a.topic)), None)
        about = t["re"] if t else re.compile(r"\b" + re.escape(a.topic), re.I)
    words = fold(a.text).split()

    def ok(text):
        return (not about or about.search(text or "")) and all(w in fold(text) for w in words)

    marks = lambda xs: ",".join("?" * len(xs))
    names = [f for k in ent for f in [reg.get(k)["name"]]]
    period = (a.since, a.until)

    def show(title, lines):
        print(f"\n## {title}: {len(lines)}" + (f" (newest {a.limit})" if len(lines) > a.limit else ""))
        for line in lines[:a.limit]:
            print("- " + line)

    q = """SELECT m.*, e.name AS entity, p.name AS holder, b.date, b.channel, b.html, t.title AS theme, t.lead
           FROM mentions m JOIN briefs b ON b.id = m.brief_id JOIN entities e ON e.key = m.entity_key
           LEFT JOIN entities p ON p.key = m.who_key LEFT JOIN themes t ON t.brief_id = m.brief_id AND t.theme_id = m.theme_id
           WHERE b.date BETWEEN ? AND ? AND m.stance_norm IS NOT NULL AND m.stance_norm != 'CASUAL MENTION'"""
    args = [*period]
    if who:
        q, args = q + f" AND m.who_key IN ({marks(who)})", args + who
    if ent:
        q, args = q + f" AND m.entity_key IN ({marks(ent)})", args + ent
    side = {"positive": 1, "undecided": 0, "negative": -1}.get(a.side)
    rows = [r for r in db.execute(q + " ORDER BY b.date DESC", args)
            if ok(f'{r["entity"]} {r["blurb"]} {r["theme"]} {r["lead"]}') and (side is None or dossier.SIDE[r["stance_norm"]] == side)]
    show("Positions", [
        f'{r["date"]} {r["holder"] or "[holder unclear] " + r["channel"]}'
        + (" [inferred: the interview guest]" if r["who_basis"] == "interview" else "")
        + f' on {r["entity"]}: {dossier.LABEL[r["stance_norm"]]}'
        + "".join(f", {x}" for x in (r["conviction"] and r["conviction"] + " conviction", r["horizon"]) if x)
        + f'. {r["blurb"]} ({r["html"]}#{r["theme_id"]})' for r in rows])
    if side is not None:
        return

    q, args = """SELECT DISTINCT c.*, b.date, b.html FROM claims c JOIN briefs b ON b.id = c.brief_id
                 WHERE b.date BETWEEN ? AND ?""", [*period]
    if who:
        q, args = q + f" AND c.claim_id IN (SELECT claim_id FROM claim_speakers WHERE entity_key IN ({marks(who)}))", args + who
    if ent:
        q, args = q + f" AND c.claim_id IN (SELECT claim_id FROM claim_entities WHERE entity_key IN ({marks(ent)}))", args + ent
    show("Claims", [
        f'{r["date"]} {r["who"]}: {r["claim"]}' + (f' [by {r["by_when"]}]' if r["by_when"] else "")
        + (f' [if {r["condition"]}]' if r["condition"] else "") + f' ({r["html"]})'
        for r in db.execute(q + " ORDER BY b.date DESC", args) if ok(f'{r["claim"]} {r["metric"]} {r["entity_raw"]}')])

    named = lambda s: not names or any(re.search(r"\b" + re.escape(fold(n)), fold(s)) for n in names)
    q, args = """SELECT q.*, b.date, b.html FROM (SELECT take AS q, cite, who_key, theme_id, t_sec, brief_id FROM takes
                 UNION SELECT quote, cite, who_key, theme_id, t_sec, brief_id FROM quotes) q
                 JOIN briefs b ON b.id = q.brief_id WHERE b.date BETWEEN ? AND ?""", [*period]
    if who:
        q, args = q + f" AND q.who_key IN ({marks(who)})", args + who
    show("Quotes", [
        f'{r["date"]} "{r["q"]}" {r["cite"] or ""} ({r["html"]}'
        + (f', https://youtu.be/{r["brief_id"]}?t={max(0, r["t_sec"] - 2)}' if r["t_sec"] is not None else "") + ")"
        for r in db.execute(q + " ORDER BY b.date DESC", args) if ok(r["q"]) and named(r["q"])])

    q, args = """SELECT l.*, p.name AS holder, b.date, b.html, b.channel FROM leads l JOIN briefs b ON b.id = l.brief_id
                 LEFT JOIN entities p ON p.key = l.who_key WHERE b.date BETWEEN ? AND ?""", [*period]
    if who:
        q, args = q + f" AND l.who_key IN ({marks(who)})", args + who
    if ent:
        q, args = q + f" AND l.entity_key IN ({marks(ent)})", args + ent
    show("Stakes and unnamed companies", [
        f'{r["date"]} {r["holder"] or "a speaker on " + r["channel"]} ({r["tie"]}): '
        + (r["name"] or (f'captioned "{r["heard"]}"' if r["heard"] else "not named")) + f'. {r["what"]} ({r["html"]})'
        for r in db.execute(q + " ORDER BY b.date DESC", args) if ok(f'{r["name"]} {r["what"]} {r["sector"]}')])

    # theme prose has no holder field: only useful when a topic, text or entity narrows it
    if about or words or names:
        out = []
        for r in db.execute("SELECT id, slug, date, html, speakers FROM briefs WHERE date BETWEEN ? AND ? ORDER BY date DESC", period):
            if who and not any(fold(reg.get(k)["name"]) in fold(r["speakers"]) for k in who):
                continue
            path = os.path.join("research-data", r["slug"], r["slug"] + ".json")
            for t in json.load(open(path, encoding="utf-8")).get("themes") or []:
                out += [f'{r["date"]} [{t["title"]}] {b} ({r["html"]}#{t["id"]})' for b in t.get("bullets") or [] if ok(b) and named(b)]
        show("Evidence bullets (check who is speaking)", out)


if __name__ == "__main__":
    main()
