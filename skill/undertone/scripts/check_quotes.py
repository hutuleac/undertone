#!/usr/bin/env python3
"""
check_quotes.py — are the brief's verbatim quotes actually in the transcript?

    python3 check_quotes.py <research-data/slug folder>

Also checks `names`: each entry must be a ticker-index kind (company/fund/crypto/commodity/unknown
in kb/entities.json) and its name, an alias, its ticker or a `heard` caption spelling must be
spoken in the transcript, which catches countries/products in the index and companies guessed
through a garbled caption. A caption spelling ("cues" for QQQ) is recorded once with
`finish.py --heard key=variant` and never flags again.

Checks every theme `quote` and every `HOT_TAKES.take` against the cleaned transcript (all *.txt
in the folder; a `region: "ro"` brief uses only its *.ro*.txt, so an English back-translation
can't pass against YouTube's auto-translated .en track). Matching is by word 3-grams, ignoring
case and punctuation, so caption-noise tightening passes but a paraphrase or invented line does
not. Prints quotes under 70% overlap. Quoted spans of 6+ words inside bullets, leads, watch lines,
snapshot, takeaways and other news are checked too, at 50% (tightened lines pass; a paraphrase or
translation in quotation marks does not): drop the quotation marks or use the speaker's words.
Also prints, without flagging, themes whose status, title and lead hide the company held, bought or sold.
Exit 1 if anything is flagged; finish.py refuses to commit on exit 1 unless --accept-flags.
Censored words (f***ing) and quotes merged across a speaker turn trip it legitimately.
"""
import glob
import json
import os
import re
import sys
import unicodedata

from enrich import people

INLINE = re.compile(r'[“"]([^“”"]+)[”"]')
SKIP_KEYS = {"icon", "tag", "id", "color", "badge", "status", "tags", "names", "quote"}


def words(s):
    # fold diacritics so Romanian quotes written without them (per ref/romanian.md) still match
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.findall(r"[a-z0-9']+", s.lower())


def grams(w, n=3):
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)} or {tuple(w)}


def transcript(d, region):
    txts = sorted(glob.glob(os.path.join(d, "*.txt")))
    ro = [f for f in txts if ".ro" in os.path.basename(f)]
    use = ro if region == "ro" and ro else txts
    return "\n".join(open(f, encoding="utf-8", errors="replace").read() for f in use)


def strings(x):
    """Every rendered prose string under x, minus the fields checked elsewhere or not prose."""
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in SKIP_KEYS:
                yield from strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from strings(v)


TICKER_KINDS = {"company", "fund", "crypto", "commodity", "unknown"}


def check_names(slug_dir, tw):
    """Flag names entries of a non-index kind, or never spoken in the transcript."""
    slug = os.path.basename(os.path.abspath(slug_dir))
    root = os.path.abspath(os.path.join(slug_dir, "..", ".."))
    try:
        reg = json.load(open(os.path.join(root, "kb", "entities.json"), encoding="utf-8"))
        lib = json.load(open(os.path.join(root, "library.json"), encoding="utf-8"))
    except OSError:
        return 0
    text = "".join(tw)  # spaces squeezed out so "Open AI" matches OpenAI
    bad = 0
    seen = set()
    for b in lib["briefs"]:
        if not b["html"].startswith(slug):
            continue
        for e in b["entities"]:
            if e["key"] in seen:
                continue
            seen.add(e["key"])
            r = reg.get(e["key"])
            if not isinstance(r, dict):
                continue
            if r["kind"] not in TICKER_KINDS:
                bad += 1
                print(f"names: {e['display']} [{e['key']}] is kind {r['kind']}, belongs in bullets")
            forms = [r.get("name", "")] + list(r.get("aliases", [])) + [r.get("ticker") or ""]
            toks = {w for f in forms for w in words(re.sub(r"\(.*?\)", " ", f)) if len(w) >= 4}
            toks |= {t.lower() for t in [r.get("ticker") or ""] if len(t) >= 3}
            toks |= {"".join(words(h)) for h in r.get("heard", [])}
            if toks and not any(t.replace(" ", "") in text for t in toks):
                bad += 1
                print(f"names: {e['display']} [{e['key']}] not found as spoken — a caption spelling: "
                      f"finish.py --heard {e['key']}=<as captioned>; an inference or guess: move it to bullets")
    print(f"{len(seen)} names checked, {bad} flagged")
    return bad


def check_who(brief):
    """Stances with no named holder, for information: the view is kept either way and never blocks a commit."""
    meta = brief.get("meta", {})
    if len(people(meta.get("speakers"), meta.get("channel"))) < 2:
        return 0
    bad = [n["name"] for t in brief.get("themes", []) for n in t.get("names") or []
           if n.get("stance") not in (None, "CASUAL MENTION") and not n.get("who")]
    if bad:
        print(f"who (info only): {len(bad)} stances without a named holder: {', '.join(bad[:12])}")
    return len(bad)


HELD = {"OWNS", "BUYING-ADDING", "SELLING-REDUCING"}

def hidden_positions(themes, reg):
    """Themes whose status, title and lead (all a phone shows before a tap) name none of the companies held, bought or sold."""
    by_name = {a: e for e in reg.values() if isinstance(e, dict) for a in [e["name"].lower(), *e.get("aliases", [])]}
    out = []
    for t in themes:
        held = [n["name"] for n in t.get("names") or [] if n.get("stance") in HELD]
        shown = f" {' '.join(re.sub(r"'s$", "", w) for w in words(' '.join(t.get(k) or '' for k in ('status', 'title', 'lead'))))} "
        def visible(name):
            plain = re.sub(r"\s*\(.*?\)", "", name)
            e = by_name.get(name.lower()) or by_name.get(plain.lower()) or {}
            forms = [plain, e.get("name", ""), *e.get("aliases", []), e.get("ticker") or ""]
            return any(f" {' '.join(words(f))} " in shown for f in forms if words(f))
        if held and not any(map(visible, held)):
            out.append(f"{t['id']}: {', '.join(held)}")
    return out

def garbled_numbers(text):
    """Captions drop digits ("from 200 to,400"). Printed for review, never blocking."""
    for m in list(re.finditer(r"(?<![\d,.]),\d{3}\b", text))[:8]:
        print(f"garbled number in captions, don't guess it: ...{text[max(0, m.start() - 50):m.end() + 30]!r}")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    d = sys.argv[1].rstrip("/")
    js = os.path.join(d, os.path.basename(d) + ".json")
    if not os.path.exists(js) or not glob.glob(os.path.join(d, "*.txt")):
        sys.exit("need the brief .json and the cleaned transcript .txt in the folder")
    brief = json.load(open(js, encoding="utf-8"))
    text = transcript(d, brief.get("meta", {}).get("region"))
    garbled_numbers(text)
    tw = words(text)
    corpus = grams(tw)

    items = []
    for t in brief.get("themes", []):
        q = t.get("quote")
        if q:
            items.append(("quote", 0.7, q["text"] if isinstance(q, dict) else q))
    for h in brief.get("hot_takes", []):
        items.append(("take", 0.7, h.get("take", "")))
    items += [("lead", 0.7, x.get("quote") or "") for x in brief.get("leads", [])]
    for s in strings([brief.get(k) for k in ("themes", "snapshot", "takeaways", "other_news")]):
        items += [("inline", 0.5, q) for q in INLINE.findall(s) if len(words(q)) >= 6]

    bad = 0
    for kind, floor, line in items:
        g = grams(words(line))
        score = len(g & corpus) / len(g) if g else 1
        if score < floor:
            bad += 1
            print(f"{score:.0%} {kind}: {line[:110]}")
    print(f"{len(items)} quotes/takes checked, {bad} flagged")
    bad += check_names(d, tw)
    check_who(brief)
    root = os.path.abspath(os.path.join(d, "..", ".."))
    reg = json.load(open(os.path.join(root, "kb", "entities.json"), encoding="utf-8"))
    for h in hidden_positions(brief.get("themes", []), reg):
        print(f"lead (info only): held, bought or sold but not in the status, title or lead -> {h}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
