"""
Per-video data for youtube-research-brief. Copy this file, fill in every field, then:

    python3 <skill-folder>/scripts/generate.py <this-file>

See SKILL.md Section 3 (coverage/inventory) and Section 4 (themes, incl. category-conditional
color/badge/names rules) for what belongs where and the rules for each field (dedup, labeling,
bullet counts, etc.) — this file only has the shape.
"""

META = {
    "title": "",
    "channel": "",
    "speakers": "",
    "date": "",           # YYYY-MM-DD, video upload date — drives filename + index sort order
    "video_url": "",
    "thread_line": "",    # e.g. "5 threads · topic · topic"; most searched-for names first,
                          # they open the Google/share description
    "category": "market", # "market" (investing/AI-news, default), "dev" (dev/systems/knowledge/
                           # AI-workflow) or "life" (life/family/mindset/business perspectives) — drives which index.html filter shows the brief
    "region": "",         # "ro" for Romanian-language videos (Romania filter); empty otherwise
}

SNAPSHOT = [
    # 5-8 scannable bullets: the one-paragraph read of the whole video
]

THEMES = [
    {
        "id": "",              # short anchor slug, e.g. "elon-thesis"
        "tags": [],            # 1-3 from generate.py TAGS: ai-infra semis software macro-rates crypto
                               # energy space biotech robotics geopolitics policy consumer finance
                               # dev-workflow career health family parenting mindset relationships
                               # romania (only on themes about Romania itself, never global stories)
        "color": "green",      # green | amber | gray | red
        "badge": "",           # e.g. "High conviction" / "Contested" / "Speculative" / "Recommendation"
        "status": "",          # one caps line of context, e.g. "RELEASED JULY 27, 2026"
        "title": "",           # specific, concrete headline (not a category name)
        "lead": "",            # one sentence, under ~150 chars, no **. Phones show only title + lead:
                               # name the company and action, or the deciding number
        "bullets": [
            # 5-7 short, concrete, evidence-carrying bullets, strongest first, one fact each.
            # **bold**/*italic* markdown supported; the renderer auto-bolds the first $/%/
            # (TICKER) in each line for you — only hand-bold a line that has none of those but
            # still has one keyword worth anchoring (max one bold phrase per line).
        ],
        "quote": None,         # {"text": "...", "cite": "— speaker"} or None
        "watch": None,         # str caveat ("this isn't settled") or None
        "names": None,         # [{"name": "Nvidia (NVDA)", "blurb": "...",
                               #   "who": "Valentin Dragu",     # who holds this view: full name if clear, else omit;
                               #                                # two views = two entries
                               #   "stance": "POSITIVE VIEW",   # OWNS | BUYING-ADDING | WATCHING |
                               #                                # POSITIVE VIEW | NEGATIVE VIEW |
                               #                                # CASUAL MENTION | UNCERTAIN |
                               #                                # SELLING-REDUCING
                               #   "levels": [{"type": "entry", "value": "$90", "date": None}],
                               #                                # optional, only prices they stated: entry |
                               #                                # target | exit | sold | support | fair_value
                               #   "conviction": "High",        # High | Medium | Low | None
                               #   "horizon": "by 2030"}]       # short text or None
                               # or None. stance/conviction only as explicitly stated — never inferred.
    },
    # 3-6 themes total
]

TAKEAWAYS = [
    # {"icon": "\U0001F3AF", "tag": "...", "title": "..."} × 4-6, imperative and distinct
    # tag = short topic category (1-3 words: "Markets", "Macro", "AI ethics", "Health", "Energy",
    # "Geopolitics", "Crypto", "Robotics", "Space", "Policy", "Careers", ...) — not an action verb.
    # Renders inline, leading the line: "Markets: Track RSP and IGV first..." — title carries the verb.
]

HOT_TAKES = [
    # {"take": "...", "cite": "— Speaker", "theme": "theme-id", "why": "what makes it a take"} × 0-6
    # theme = id of the theme it belongs to, or None
    # only take + cite render (cite inline, end of the same line) — why is a drafting aid only
    # Verbatim-or-near-verbatim opinions the speaker owns: hot takes, unpopular/contrarian calls,
    # personal convictions, predictions with a number or date, dismissals. See SKILL.md Section 5.
]

CLAIMS = [
    # One row per dated or numeric call — the graph's checkable predictions layer.
    # {"who": "Jensen Huang", "claim": "China reaches native advanced lithography",
    #  "metric": "lithography capability", "target": "native/advanced", "by": "2030",
    #  "condition": None, "entity": "China", "theme": "theme-id"}
    # claim required, who None if unclear; at least one of metric/target/by; entity = ticker/company/asset or None.
]

RELATIONS = [
    # Graph edges between named entities, only as stated in the video.
    # {"from": "Nvidia (NVDA)", "rel": "acquires", "to": "Hugging Face", "note": "..."}
    # rel ∈ acquires | invests_in | partners_with | supplies | customer_of | competes_with |
    #       owns_stake | endorses | criticizes
]

LEADS = [
    # Stakes a speaker discloses, and companies they describe without naming. One row each:
    # {"name": "Galvanic", "heard": None, "who": "Speaker" or None, "tie": "invested", "sector": "software",
    #  "what": "one sentence: what the company or product does", "quote": "verbatim words proving it", "theme": "theme-id"}
    # name = only when certain; a caption spelling you can't confirm goes in heard, both None = never named.
    # tie ∈ invested | founded | incubated | advises | board | works_with | knows_of; sector = one of TAGS.
]

REFERENCES = [
    # What speakers cite, use or recommend. {"kind": "book", "name": "...", "by": "Speaker", "note": "why"}
    # kind ∈ book | article | show | person | tool | product | study. Never a sponsor.
]

OTHER_NEWS = [
    # {"icon": "...", "title": "...", "tag": "..."} or leave as [] if everything folded into a theme
]

GLOSSARY = [
    # {"term": "...", "def": "..."} × as needed, one tightened sentence each
]

PLAYBOOK = [
    # Every method the speaker lays out as steps (expected in dev/life briefs, rare in market ones):
    # {"name": "...", "when": "daily", "steps": ["..."]}
    # AI use (any category, market too): add "ai" and the row joins the AI Playbook page.
    # {"name": "...", "ai": "coding|agents|research|writing|business|everyday", "kind": "workflow|prompt|tip|tool",
    #  "what": "one line", "steps": [] (tips need none), "tool": "...", "who": "Full Name", "theme": "theme-id"}
]

# Optional, long-form/masterclass briefs only (omit otherwise):
#   theme["part"] = "Part I · Create"  -> part divider + jump links
