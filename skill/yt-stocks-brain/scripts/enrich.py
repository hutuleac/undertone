"""Derived joins for kb/brain.db, computed from what the briefs already hold (no re-extraction):
who holds a stance, which theme a claim or take belongs to, which second-level topic a theme
covers, and where in the video a quote is spoken. Explicit fields in a brief always win; these
fill the gap for briefs written before the fields existed. Anything ambiguous stays None.
"""
import glob
import hashlib
import functools
import json
import math
import os
import re
import unicodedata
from collections import Counter, defaultdict

from entities import split_list

TIMES_PATH = os.path.join("kb", "quote_times.json")
TOPICS_PATH = os.path.join("kb", "topics.json")
LEADS_PATH = os.path.join("kb", "leads_backfill.json")

# Phrases that usually announce a stake, or a company the speaker describes but does not name.
# start.py lists the paragraphs so the brief can't miss them; most hits still need a human read.
_ME = r"\b(?:I|we|I'm|we're|I've|we've|I'd|my|our)\b"
LEAD_CUES = re.compile(
    # first person, then a tie within a few words: "I'm blessed to be an investor in", "we have our company X"
    _ME + r"(?:\W+[\w'-]+){0,7}?\W+(?:investors? (?:in|on)|(?:early|earliest|seed|small|angel) (?:\w+ )?investors?|shareholders?"
    r"|invest(?:ed|ing) (?:in|so|early|twice|three)|investments? in (?:a|an|this|that|one|some|the)|(?:invest|investments?|made) in (?:\w+ ){0,3}compan\w+|advis(?:ing|er to|or to|ers? (?:at|for))"
    r"|incubated|co-?founded|(?:helped found|founded) \w+|financial interest|(?:angel|first|small) check|led the (?:first|seed|series|round)"
    r"|involved (?:with|in) (?:a|an|this|one|it)|on the board of|have (?:our|a|an) (?:\w+ ){0,2}company|bought an? (?:\w+ ){0,2}(?:plant|company|business)"
    r"|(?:made|make) (?:\w+ ){0,2}investments?|invested (?:\w+ ){1,4}(?:in|into)|been investing (?:in|for)|co-led"
    r"|(?:minority|massive|huge|big|large|small) (?:\w+ ){0,2}stake in|(?:on|joined) (?:the|her|his|their) board of|minority co-?founder|just sold [A-Z]\w+)\b"
    r"|\b(?:full|quick|personal) disclosure\b|\bfull transparency\b|\bboth investors\b|\byou(?:'re| are) an investor in\b"
    r"|\b(?:my|our) portfolio\b|\bportfolio (?:compan|CEO|founder)\w*|\bportfolio company of (?:mine|ours)\b"
    r"|\b(?:one of|another) (?:my|our) (?:companies|investments|startups)\b|\bcompany (?:that )?(?:I|we)(?:'m| am|'re| are)? (?:recently |got |very )*(?:involved|founded|helped|backed|funded)\b"
    r"|\binvestor in a company\b|\bthat I am involved\b|\bstealth\b|\b(?:I|we) (?:\w+ ){0,2}(?:backed|seeded|funded) (?:a|an|this|one|the)\b|\bearliest \w+ investor"
    r"|\b(?:can't|cannot|won't|shouldn't|not going to|don't want to) (?:say|name|mention|tell you)\b(?=[^.?]{0,30}(?:\b(?:name|compan\w+|startup|which|who|them|here)|[.,]))"
    r"|\b(?:sunt|r[aă]mas)[^.]{0,20} ac[tțţ]ionar [iî]n\b"
    r"|\bam (?:mai )?investit [iî]n\b|\bnu (?:pot|vreau|o) s[aă] (?:spun|zic|dau)[^.]{0,20}(?:nume|compani)", re.I)
FILLERS = re.compile(r"\b(?:uh|um)\b,? ?|\b(\w+) (?=\1\b)", re.I)


def lead_spots(text):
    """Snippets around each cue, one per 300 characters, with fillers and doubled words removed first."""
    text, out, last = FILLERS.sub("", re.sub(r"\s+", " ", text)), [], -300
    for m in LEAD_CUES.finditer(text):
        if m.start() - last >= 300:
            out.append(text[max(0, m.start() - 80):m.end() + 140].strip())
            last = m.start()
    return out


@functools.lru_cache
def load_leads():
    """Curated LEADS rows for older briefs: {video id: [row]}."""
    try:
        return json.load(open(LEADS_PATH, encoding="utf-8"))
    except FileNotFoundError:
        return {}

# Labels written before the fixed STANCES set. Everything else outside the set is a theme badge
# ("Contested", "Structural bet"), which says nothing about the entity, so it becomes None.
_LEGACY_STANCE = (("POSITIVE / CONFIRMED", "POSITIVE VIEW"), ("WATCHING / ", "WATCHING"))


def norm_stance(label, known):
    if label in known:
        return label
    return next((new for old, new in _LEGACY_STANCE if (label or "").startswith(old)), None)


def tokens(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.findall(r"[a-z0-9]+", s.replace("'", ""))


# --- who said it -----------------------------------------------------------------------------

_ROLE = re.compile(r"^(?:and\s+|with\s+)?(?:the\s+)?(co-?hosts?|hosts?|guests?|moderators?|narrator|panel)\b[:\s]*", re.I)
_GENERIC = re.compile(r"\b(hosts?|moderator|narrator|panel|unnamed|brief|audience|others?|team)\b", re.I)


def people(speakers, channel=""):
    """'Ann Lee (host), Bob Roy' -> [('Ann Lee', True), ('Bob Roy', False)] (name, is_host)."""
    out, ch = [], " ".join(tokens(channel))
    for chunk in (p for s in (speakers or "").split(";") for p in split_list(s)):
        chunk_host = bool(re.match(r"\s*(co-?)?hosts?\b", chunk, re.I))
        for part in re.split(r"\s+(?:and|si|with)\s+|\s*[&/]\s*(?![^()]*\))", chunk):
            role = " ".join(re.findall(r"\(([^()]*)\)", part))
            name = re.sub(r"\s*\([^()]*\)?", "", part).strip()
            m = _ROLE.match(name)
            name = _ROLE.sub("", name).strip()
            if not name or _GENERIC.search(name):
                continue
            is_host = chunk_host or bool(re.search(r"\bhosts?\b", role, re.I)) or bool(m and "host" in m[1].lower()) \
                or " ".join(tokens(name)) in ch
            out.append((name, is_host))
    return out


def attribute(blurb, ppl, claim_who, find):
    """Stance holder -> (person key, basis) or (None, None).
    solo      only one person speaks in the video
    named     the note names exactly one of the speakers
    interview one guest, and at least 80% of the brief's claims by its speakers are the guest's
    ppl: people() output; claim_who: Counter of claim speaker keys; find: name -> key or None."""
    keyed = [(n, h, find(n)) for n, h in ppl]
    if len(ppl) == 1:
        return (keyed[0][2], "solo") if keyed[0][2] else (None, None)
    words = set(tokens(re.sub(r"['’]s\b", "", blurb or "")))
    first = Counter(tokens(n)[0] for n, _ in ppl if tokens(n))
    named = [k for n, _, k in keyed if tokens(n) and (
        tokens(n)[-1] in words or (first[tokens(n)[0]] == 1 and tokens(n)[0] in words))]
    if named:
        return (named[0], "named") if len(named) == 1 and named[0] else (None, None)
    guests = [k for _, h, k in keyed if not h]
    if len(guests) == 1 and guests[0]:
        total = sum(claim_who[k] for _, _, k in keyed if k)
        if total >= 2 and claim_who[guests[0]] / total >= 0.8:
            return guests[0], "interview"
    return None, None


# --- which theme it belongs to ----------------------------------------------------------------

_STOP = set("the a an and or of to in on for is are be by with at as it its that this from will not "
            "than he she they his her their was were has have had more over about you your i we our "
            "but if can so no do just what which who when into out up".split())


def theme_text(t, quote=True):
    return " ".join([t.get("title") or "", t.get("lead") or "", *(t.get("bullets") or []),
                     *(f'{n.get("name")} {n.get("blurb")}' for n in t.get("names") or []),
                     ((t.get("quote") or {}).get("text") or "") if quote else ""])


def match_theme(text, bags, min_score=0.3, margin=1.25):
    """Best theme id for a line by rare-word overlap, or None when weak or a near tie."""
    df = Counter(w for _, bag in bags for w in bag)
    ws = {w for w in tokens(text) if w not in _STOP}
    idf = {w: math.log(1 + len(bags) / (df[w] or 1)) for w in ws}
    total = sum(idf.values())
    if not total:
        return None
    sc = sorted(((sum(idf[w] for w in ws if w in bag) / total, tid) for tid, bag in bags),
                key=lambda x: -x[0])
    if not sc or sc[0][0] < min_score or (len(sc) > 1 and sc[0][0] < margin * sc[1][0]):
        return None
    return sc[0][1]


# --- second-level topics ------------------------------------------------------------------------

def load_topics():
    try:
        raw = json.load(open(TOPICS_PATH, encoding="utf-8"))
    except FileNotFoundError:
        return {}
    return {k: {**v, "re": re.compile(r"\b(?:" + "|".join(v["terms"]) + r")\b", re.I)}
            for k, v in raw.items() if not k.startswith("_")}


def theme_topics(t, topics):
    """[(topic, 1 if the headline or lead says it, 0 if only two or more bullets do)]"""
    head = f'{t.get("title") or ""} {t.get("lead") or ""}'
    return [(k, int(bool(v["re"].search(head)))) for k, v in topics.items()
            if v["re"].search(head) or sum(bool(v["re"].search(b)) for b in t.get("bullets") or []) >= 2]


# --- where in the video ---------------------------------------------------------------------------

def read_srt(path):
    words, t = [], 0
    for line in open(path, encoding="utf-8", errors="ignore"):
        m = re.match(r"(\d+):(\d+):(\d+)[,.]\d+ -->", line)
        if m:
            t = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3])
        elif not line.strip().isdigit():
            words += [(w, t) for w in tokens(line)]
    return words


def index_words(words):
    pos = defaultdict(list)
    for i in range(len(words) - 2):
        pos[tuple(w for w, _ in words[i:i + 3])].append(words[i][1])
    return pos


def locate(text, pos, window=60, need=0.6):
    """Second the quote starts at: the 60s window holding at least 60% of its word trigrams."""
    n = tokens(text)
    grams = [tuple(n[i:i + 3]) for i in range(len(n) - 2)]
    ev = sorted({(ts, i) for i, g in enumerate(grams) for ts in pos.get(g, ())})
    best, at = 0, None
    for ts, _ in ev:
        got = len({i for t2, i in ev if ts <= t2 <= ts + window})
        if got >= best:  # a tie goes to the later one: the first is often the cold-open teaser
            best, at = got, ts
    return at if grams and best / len(grams) >= need else None


class Times:
    """Quote timestamps, cached in kb/quote_times.json so only new quotes read a transcript."""

    def __init__(self, path=TIMES_PATH):
        self.path, self.dirty = path, False
        try:
            self.data = json.load(open(path, encoding="utf-8"))
        except FileNotFoundError:
            self.data = {}

    def get(self, bid, folder, texts):
        have = self.data.get(bid, {})
        ids = {x: hashlib.sha1(x.encode()).hexdigest()[:8] for x in texts if x}
        if any(h not in have for h in ids.values()):
            srt = sorted(glob.glob(os.path.join(glob.escape(folder), "*.srt")))
            if not srt:
                return {}
            pos = index_words([w for f in srt for w in read_srt(f)])  # .en and .ro share one clock
            self.data[bid] = have = {h: have[h] if h in have else locate(x, pos) for x, h in ids.items()}
            self.dirty = True
        return {x: have.get(h) for x, h in ids.items()}

    def save(self):
        if self.dirty:
            with open(self.path, "w", encoding="utf-8") as f:
                f.write("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(self.data[k], sort_keys=True)}"
                                           for k in sorted(self.data)) + "\n}\n")
