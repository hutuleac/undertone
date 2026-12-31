#!/usr/bin/env python3
"""
YouTube Research Brief generator (v3 — data-file driven, theme-grouped, mobile-first).

This script never needs editing per video. Instead, create a per-video data file
(copy TEMPLATE.py, fill in META / SNAPSHOT / THEMES / TAKEAWAYS / HOT_TAKES / CLAIMS /
RELATIONS / OTHER_NEWS / GLOSSARY — see SKILL.md Sections 3-5 for what each field means), then:

    python3 generate.py <data_file.py>

Writes:
  <slug-channel>_<date>_<slug-title>.html       -> briefs/
  <slug-channel>_<date>_<slug-title>.json       -> research-data/<same-slug>/
  <slug-channel>_<date>_<slug-title>_data.py     -> research-data/<same-slug>/ (archived copy
                                                     of the data file, so the brief can be
                                                     regenerated or edited later)
  index.html                                     -> current working directory, rebuilt from
                                                     every research-data/*/*.json found

Rebuild just the index (e.g. after manually deleting/renaming a brief) without generating
a new one:

    python3 generate.py --reindex

---------------------------------------------------------------------------------------------
HTML/CSS DESIGN — "Editorial Refined, Theme-Grouped" (v2). Implemented below; not reasoned
about per-brief. Only read this if you're actually changing the template/CSS, not when writing
a data file for a video.
---------------------------------------------------------------------------------------------
- Single page, full page width (max ~1600px), cream body (--bg:#efece2) with a warm white page
  card (--card:#fffdf8) and warm line color #e4e2d8 — no dark hero banner.
- Serif headlines (Iowan Old Style/Palatino Linotype/Georgia fallback) for titles, section heads,
  and quotes; system sans for body copy — this pairing is the "analyst report" read.
- Amber/brown brand accent (--brand:#8a5a2e) for kickers, italic eyebrows, and section-heading
  underlines. Header has NO separate "Watch on YouTube" button — it's a small inline link folded
  into the one-line stats row under the byline, to save space.
- Themes, not tables. The main content is a stack of theme-card <section>s (one per theme, 3-6
  total), each with: a color-coded status badge (solid fill, white text — not a pale tint — for
  genuinely obvious at-a-glance scanning) + a caps status line; a bold headline with a colored
  left accent bar in the theme's stance color; a bold one-line lead; 3-5 short bullets (never
  paragraphs) with a dot marker in the theme's color, in the main (left) column. Bullets/badge/
  title-bar all sharing one color per theme is what makes the coding "obvious" rather than
  decorative.
- Side column ("theme-side") is a stack of up to three "sidecards," always in this order:
  pull-quote, names-in-play, worth-noting. Every sidecard shares one shape (rounded card, thin
  colored left bar, small caps label) so the reader learns the pattern once — only the accent
  color changes, and that color is the fast-scan signal for what kind of side content it is:
  pull-quote uses the theme's own stance color (it's telling you more about this theme);
  names-in-play uses a fixed neutral slate #65695f (it's reference material, not a stance
  signal); worth-noting uses a fixed amber #8a6918 regardless of the theme's stance color (it
  always reads as "caution," even inside a green/high-conviction theme). Any of the three is
  omitted if the theme has nothing for it — never an empty card.
- Stance colors (theme accent bar, badge, bullet dots, pull-quote sidecard only): green
  #3f6b2e = positive/confirmed-good, amber #8a6918 = mixed/contested/one-eye-open, gray
  #65695f = speculative/low-confidence, red #a23f22 = negative/bearish. Names-in-play and
  worth-noting sidecards do NOT use the theme's stance color — they use their own fixed colors
  (above) so they stay visually consistent and scannable across every theme regardless of that
  theme's stance.
- No "Jump to a thread" nav strip — it was removed as low-value chrome that just ate vertical
  space; the reader scrolls straight from the snapshot into the theme cards.
- Takeaways and Other Notable News are icon-only cards (no colored side accent bar — keep those
  reserved for theme cards so the color-coding stays meaningful, not decorative everywhere).
  Claim/relation/hot-take boxes reuse one bordered card with a colored side accent bar. No
  warning-triangle glyph anywhere — a plain colored bar carries the "caution" meaning.
- Glossary renders as a grid-template-columns:repeat(auto-fill,minmax(260px,1fr)) grid — pure
  CSS, no media query needed, it reflows column count on its own as the viewport narrows.
- Mobile-first, no hidden columns. There is no data table anywhere in the main content, so
  there is nothing to hide on small screens. Layout is done entirely with flex-wrap:wrap + CSS
  grid auto-fill/auto-fit + clamp() for type/spacing — this reflows continuously from a phone
  (iPhone-width) to a full desktop window. Up to 640px one media block tightens spacing and folds each
  theme to title + lead (FOLD_JS); everything stays in the HTML and is open on desktop, print and without JS.
- No external deps, no JS frameworks, no CDNs.
"""
import glob
import html
import importlib.util
import json
import os
import re
import shutil
import sys
from urllib.parse import quote
import unicodedata

from build_kb import BRIEFS, DB_PATH as KB_PATH, build as build_kb
import dossier
import enrich
import memo
import ai_playbook
import question
import signals
from entities import Registry, split_list as _split_entity_list

sys.dont_write_bytecode = True  # don't litter the working directory with __pycache__

REQUIRED_FIELDS = ["META", "SNAPSHOT", "THEMES", "TAKEAWAYS", "OTHER_NEWS", "GLOSSARY"]
# HOT_TAKES / CLAIMS / RELATIONS are optional so data files written before they existed still
# regenerate. RISKS (removed) is silently ignored if an old data file still defines it.
OPTIONAL_LISTS = ["HOT_TAKES", "CLAIMS", "RELATIONS", "PLAYBOOK", "REFERENCES", "LEADS"]

# Knowledge-graph vocabularies. Data files must draw from these — unknown values print a
# warning (not a hard fail) so an old brief can never be blocked from regenerating.
TAGS = {
    "ai-infra", "semis", "software", "macro-rates", "crypto", "energy", "space", "biotech",
    "robotics", "geopolitics", "policy", "consumer", "finance", "dev-workflow", "career", "health",
    "family", "parenting", "mindset", "relationships", "romania",
}
REL_VERBS = {
    "acquires", "invests_in", "partners_with", "supplies", "customer_of", "competes_with",
    "owns_stake", "endorses", "criticizes",
}
STANCES = {
    "OWNS", "BUYING-ADDING", "WATCHING", "POSITIVE VIEW", "NEGATIVE VIEW", "CASUAL MENTION",
    "UNCERTAIN", "SELLING-REDUCING",
}
LEVEL_TYPES = {"entry", "target", "exit", "sold", "support", "fair_value"}
LEAD_TIES = {"invested", "founded", "incubated", "advises", "board", "works_with", "knows_of"}
REF_KINDS = {"book", "article", "show", "person", "tool", "product", "study"}


def load_data(path):
    spec = importlib.util.spec_from_file_location("video_data", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    missing = [f for f in REQUIRED_FIELDS if not hasattr(mod, f)]
    if missing:
        sys.exit(f"{path} is missing required field(s): {', '.join(missing)}")
    for f in OPTIONAL_LISTS:
        if not hasattr(mod, f):
            setattr(mod, f, [])
    for t in mod.THEMES:
        for tag in set(t.get("tags") or []) - TAGS:
            print(f"warning: theme '{t.get('id')}' has unknown tag '{tag}' (TAGS in generate.py)")
        for n in t.get("names") or []:
            st = n.get("stance")
            if st and st not in STANCES:
                print(f"warning: '{n.get('name')}' has unknown stance '{st}' (STANCES in generate.py)")
            for x in n.get("levels") or []:
                if x.get("type") not in LEVEL_TYPES:
                    print(f"warning: '{n.get('name')}' has unknown level type '{x.get('type')}' (LEVEL_TYPES in generate.py)")
    ids = {t.get("id") for t in mod.THEMES}
    for row in [*mod.CLAIMS, *mod.HOT_TAKES]:
        if row.get("theme") and row["theme"] not in ids:
            print(f"warning: theme '{row['theme']}' on '{(row.get('claim') or row.get('take'))[:50]}' is not a theme id")
    for x in mod.LEADS:
        if x.get("tie") not in LEAD_TIES or x.get("sector") not in TAGS or not x.get("what") or not x.get("quote"):
            print(f"warning: lead '{x.get('name') or x.get('what')}' needs what, quote, a tie from LEAD_TIES and a sector from TAGS")
    for x in mod.REFERENCES:
        if x.get("kind") not in REF_KINDS:
            print(f"warning: reference '{x.get('name')}' has unknown kind '{x.get('kind')}' (REF_KINDS in generate.py)")
    for p in mod.PLAYBOOK:
        if p.get("ai") and (p["ai"] not in ai_playbook.AREAS or p.get("kind", "workflow") not in ai_playbook.KINDS):
            print(f"warning: playbook '{p.get('name')}' has unknown ai area or kind (AREAS, KINDS in ai_playbook.py)")
    if any("dev-workflow" in (t.get("tags") or []) for t in mod.THEMES) and not any(p.get("ai") for p in mod.PLAYBOOK):
        print("ai playbook: a dev-workflow theme but no PLAYBOOK row with `ai`; add rows if the video says how to use AI")
    for r in mod.RELATIONS:
        if r.get("rel") not in REL_VERBS:
            print(f"warning: relation {r.get('from')} -> {r.get('to')} has unknown rel '{r.get('rel')}'")
    return mod


# ---------------------------------------------------------------------------
# GENERATOR — should not need editing per video
# ---------------------------------------------------------------------------

STANCE_COLORS = {
    "green": "#3f6b2e",
    "amber": "#8a6918",
    "gray": "#65695f",
    "red": "#a23f22",
}

CSS = """
:root{
  --ink:#20231f; --muted:#6b6f66; --faint:#8a8d81; --line:#e4e2d8; --card:#fffdf8; --bg:#efece2;
  --brand:#8a5a2e; --serif:'Iowan Old Style','Palatino Linotype',Georgia,serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;
  font-size:clamp(16.5px,1.16vw,19.5px);line-height:1.7;-webkit-font-smoothing:antialiased;}
.page{max-width:1600px;width:100%;margin:0 auto;background:var(--card);box-shadow:0 0 0 1px var(--line);}
.hero{padding:clamp(18px,2.4vw,34px) clamp(18px,4vw,56px) clamp(14px,1.8vw,22px);border-bottom:1px solid var(--line);}
.kicker{font-family:var(--serif);font-style:italic;font-size:clamp(14.5px,1.12vw,17.5px);color:var(--brand);margin-bottom:10px;}
.backlink{margin-bottom:12px;}
.backlink a{font-size:clamp(13.5px,1.03vw,15.5px);color:var(--muted);text-decoration:none;border:1px solid var(--line);
  border-radius:20px;padding:5px 14px;transition:color .15s,border-color .15s;}
.backlink a:hover{color:var(--brand);border-color:var(--brand);}
.backlink a+a{margin-left:8px;}
.topnav{display:none;}
@media screen and (max-width:767px){
  .topnav{position:fixed;top:0;left:0;right:0;z-index:5;display:flex;align-items:center;gap:10px;height:48px;padding:0 18px;
    background:var(--card);border-bottom:1px solid var(--line);transition:transform .2s,visibility .2s;}
  .topnav a{flex:none;padding:12px 0;color:var(--brand);font-size:15.5px;font-weight:600;text-decoration:none;}
  .topnav select{flex:1;min-width:0;height:44px;border:0;background:none;color:var(--muted);font:inherit;font-size:17.5px;text-align:right;text-align-last:right;}
  .bar{transition:transform .2s;}
  .topnav.away,.bar.away{transform:translateY(-101%);}.topnav.away{visibility:hidden;}
}
@media (prefers-reduced-motion:reduce){.topnav,.bar{transition:none!important;}}
.hero h1{text-wrap:balance;font-family:var(--serif);margin:0 0 14px;font-size:clamp(26px,3.68vw,42px);line-height:1.15;
  letter-spacing:-.01em;font-weight:600;color:#171916;max-width:42ch;}
.byline{border-top:1px solid var(--line);padding-top:12px;color:var(--muted);font-size:clamp(14.5px,1.12vw,16.5px);line-height:1.6;}
.byline b{color:var(--ink);font-weight:600;}
.stats-line{font-family:var(--serif);font-style:italic;color:var(--brand);font-size:clamp(13.5px,1.03vw,16px);margin-top:4px;}
.stats-line a{color:var(--brand);}
.inner{padding:10px clamp(18px,4vw,56px) 48px;}
section.sec{padding:34px 0;border-bottom:1px solid var(--line);}
.sec-eye{font-family:var(--serif);font-style:italic;font-size:15.5px;color:var(--brand);margin-bottom:4px;}
.sec h2{font-family:var(--serif);margin:0;font-size:clamp(22px,2.2vw,28px);font-weight:600;color:#171916;
  border-bottom:2px solid var(--brand);display:inline-block;padding-bottom:5px;}
.card{background:#fbf7ef;border:1px solid var(--line);border-radius:14px;padding:clamp(18px,3vw,28px);}
.snap{list-style:none;margin:0;padding:0;}
.snap li{padding:12px 0;border-bottom:1px solid var(--line);line-height:1.6;font-size:clamp(17px,1.15vw,19px);}
.snap li:last-child{border-bottom:none}
.partnav{display:flex;flex-wrap:wrap;gap:8px;padding:20px 0;border-bottom:1px solid var(--line);}
.partnav a{border:1px solid var(--line);border-radius:99px;padding:6px 14px;font-size:15.5px;color:var(--brand);text-decoration:none;}
h2.part{font-family:var(--serif);font-style:italic;font-weight:600;color:var(--brand);font-size:clamp(28px,3.66vw,40px);margin:0;padding:48px 0 0;}
.playbook{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin-top:16px;}
.playbook h3{font-family:var(--serif);margin:0 0 8px;font-size:19.5px;}
.playbook ol{margin:0;padding-left:18px;font-size:16px;}
.playbook li{margin-bottom:5px;}
html.dark .playbook .card{background:var(--card);}
.theme{padding:36px 0;border-bottom:1px solid var(--line);}
.theme-badgerow{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;margin-bottom:10px;}
.badge{display:inline-block;padding:5px 13px;border-radius:3px;font-size:13px;font-weight:700;
  white-space:nowrap;letter-spacing:.03em;text-transform:uppercase;color:#fffdf8;}
.theme-status{font-family:var(--serif);font-style:italic;font-size:15px;color:var(--muted);}
.theme h2{font-family:var(--serif);margin:0 0 20px;font-size:clamp(22px,2.42vw,30px);font-weight:600;
  color:#171916;line-height:1.25;max-width:32ch;padding-left:16px;}
.theme-body{display:flex;flex-wrap:wrap;gap:28px;}
.theme-main{flex:3 1 400px;min-width:0;}
.theme-side{flex:2 1 260px;min-width:0;}
.lead{margin:0 0 18px;font-size:clamp(18.5px,1.3vw,21px);line-height:1.6;color:#171916;font-weight:600;max-width:70ch;}
.bullets{list-style:none;margin:0 0 22px;padding:0;max-width:76ch;}
.bullets li{position:relative;padding:9px 0 9px 20px;border-bottom:1px solid var(--line);
  font-size:clamp(17px,1.15vw,18.5px);line-height:1.6;color:#2c2f28;}
.bullets li .dot{position:absolute;left:0;top:calc(9px + .8em - 3.5px);width:7px;height:7px;border-radius:50%;}
.sidecard{position:relative;background:#fffefb;border:1px solid var(--line);border-radius:12px;
  padding:14px 16px 14px 26px;max-width:76ch;margin:0 0 18px;}
.sidecard:last-child{margin-bottom:0;}
.sidecard::before{content:"";position:absolute;left:11px;top:12px;bottom:12px;width:7px;border-radius:5px;
  background:var(--sc-accent);}
.sidecard .lbl{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;
  color:var(--sc-accent);margin-bottom:8px;}
.sidecard.quote{font-family:var(--serif);font-style:italic;font-size:clamp(16.5px,1.21vw,19.5px);
  line-height:1.5;color:#2c2f28;}
.sidecard.quote .lbl{font-family:-apple-system,sans-serif;font-style:normal;}
.sidecard.quote cite{display:block;font-family:-apple-system,sans-serif;font-style:normal;font-size:14.5px;
  color:var(--muted);margin-top:9px;}
.sidecard .txt{font-size:16px;line-height:1.55;color:#3a3d35;}
.namechip{padding:0 0 10px;margin:0 0 10px;border-bottom:1px solid var(--line);}
.namechip:last-child{padding-bottom:0;margin-bottom:0;border-bottom:none;}
.namechip b{display:block;font-weight:600;font-size:16px;color:#171916;}
.namechip span{font-size:14.5px;color:#4a4d44;line-height:1.5;}
.icardbox{background:#fffefb;border:1px solid var(--line);border-radius:12px;padding:2px 18px;}
.irow{display:flex;gap:14px;align-items:flex-start;padding:13px 0;}
.irow+.irow{border-top:1px solid var(--line);}
.irow .ic{flex:none;width:30px;height:30px;border-radius:6px;display:grid;place-items:center;
  font-size:15.5px;background:#f4e9db;line-height:1;}
.irow .title{font-weight:600;font-size:clamp(15.5px,1.05vw,17px);color:#171916;line-height:1.42;}
.irow .tag{display:inline-block;font-family:var(--serif);font-style:italic;font-size:13.5px;font-weight:600;color:var(--brand);margin-left:6px;}
.irow .detail{font-size:15px;color:#4a4d44;line-height:1.55;margin-top:4px;}
.irow .tline{font-size:clamp(15.5px,1.05vw,17px);line-height:1.48;}
.irow .tline .cat{font-family:var(--serif);font-style:italic;font-weight:700;color:var(--brand);margin-right:6px;}
.irow .tline .txt{font-weight:600;color:#171916;}
b{font-weight:700;}
i{font-style:italic;}
.riskcard{position:relative;background:#fffefb;border:1px solid var(--line);border-radius:12px;
  padding:14px 18px 14px 28px;margin:11px 0;}
.riskcard::before{content:"";position:absolute;left:11px;top:12px;bottom:12px;width:7px;border-radius:5px;background:#a23f22;}
.riskbox{position:relative;background:#fffefb;border:1px solid var(--line);border-radius:12px;
  padding:2px 18px 2px 28px;}
.riskbox::before{content:"";position:absolute;left:11px;top:14px;bottom:14px;width:7px;border-radius:5px;background:var(--box-accent,#a23f22);}
.riskbox .cmeta{font-weight:600;color:#2d6a4f;white-space:nowrap;}
.riskbox .rel{font-family:var(--serif);font-style:italic;color:#3b5b8c;}
.riskbox .tag{font-size:13px;color:var(--faint);margin-left:6px;}
.namechip .stance{display:inline-block;margin-left:8px;padding:1px 7px;border-radius:999px;color:#fff;font-size:13px;font-weight:600;letter-spacing:.02em;vertical-align:middle;}
.theme-badgerow .ttag{font-size:13px;color:var(--faint);border:1px solid var(--line);border-radius:999px;padding:1px 8px;margin-left:6px;}
.riskbox .ritem{font-size:clamp(16px,1.1vw,17.5px);color:#171916;line-height:1.55;padding:13px 0;}
.riskbox .ritem+.ritem{border-top:1px solid var(--line);}
.riskcard.takecard::before{background:#6d4b9c;}
.riskcard.takecard .txt{font-family:var(--serif);font-style:italic;font-weight:400;font-size:clamp(17.5px,1.42vw,21px);line-height:1.5;}
.riskcard cite{display:inline;margin-left:6px;font-size:13px;color:var(--faint);font-style:normal;white-space:nowrap;}
.riskcard .txt{font-weight:500;font-size:clamp(16px,1.1vw,17.5px);color:#171916;line-height:1.55;}
.gloss{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:6px 30px;}
.gloss div{padding:9px 0;border-bottom:1px solid var(--line);font-size:15.5px;line-height:1.55;}
.gloss b{font-family:var(--serif);color:#171916;}
.empty{color:var(--muted);font-style:italic;font-size:16px;}
html{-webkit-text-size-adjust:100%;}
@media (max-width:640px){.riskbox .cmeta,.badge{white-space:normal;}.theme h2{padding-left:0;}}
html.dark{color-scheme:dark;}
.hero{position:relative;}
.theme-toggle{position:absolute;top:clamp(14px,2vw,26px);right:clamp(14px,3vw,40px);width:40px;height:40px;border-radius:50%;border:1px solid var(--line);background:var(--card);color:var(--muted);display:grid;place-items:center;cursor:pointer;padding:0;}
.theme-toggle:hover{color:var(--brand);border-color:var(--brand);}
.theme-toggle .sun,html.dark .theme-toggle .moon{display:none;}
html.dark .theme-toggle .sun{display:block;}
html.dark{--ink:#e6e2d6;--muted:#9c978a;--faint:#c4bfb2;--line:#34322b;--card:#1b1a17;--bg:#121210;--brand:#d39c63;}
html.dark .hero h1,html.dark .sec h2,html.dark .theme h2,html.dark .lead,html.dark .namechip b,html.dark .irow .title,html.dark .irow .tline .txt,html.dark .riskbox .ritem,html.dark .riskcard .txt,html.dark .gloss b{color:#f2eee3;}
html.dark .bullets li,html.dark .sidecard.quote{color:#d4cfc2;}
html.dark .sidecard .txt,html.dark .namechip span,html.dark .irow .detail{color:#b3ae9f;}
html.dark .card{background:#211f1b;}
html.dark .sidecard,html.dark .icardbox,html.dark .riskcard,html.dark .riskbox{background:#23211d;}
html.dark .irow .ic{background:#342c22;}
html.dark .riskbox .cmeta{color:#74c79b;}
html.dark .riskbox .rel{color:#93b4e6;}
html.dark .namechip .stance{color:#fff;}
.disc{margin:0;padding:18px clamp(18px,4vw,56px) 24px;font-size:14.5px;line-height:1.5;color:var(--muted);}
.fold-btn{display:none;}
@media (max-width:640px){
  .hero{padding:14px 18px 12px;}
  .hero h1{font-size:25px;margin-bottom:10px;}
  .byline{padding-top:9px;}
  .inner{padding-top:0;padding-bottom:32px;}
  section.sec,.theme{padding:22px 0;}
  .card{padding:8px 16px;}
  .snap li,.bullets li{font-size:17px;line-height:1.5;padding-top:8px;padding-bottom:8px;}
  .bullets li .dot{top:calc(8px + .75em - 3.5px);}
  .bullets{margin-bottom:0;}
  .theme h2{margin-bottom:10px;padding-left:12px;}
  .theme-body{gap:16px;}
  .lead{font-size:18px;line-height:1.5;margin-bottom:10px;}
  .riskcard{padding-top:10px;padding-bottom:10px;margin:8px 0;}
  .riskbox .ritem,.irow{padding-top:10px;padding-bottom:10px;}
  .riskbox .ritem,.namechip span,.gloss div{font-size:16px;line-height:1.5;}
  .brief .kicker,.brief .threads,.brief .sec>.sec-eye{display:none;}
  .brief .backlink{margin-bottom:10px;}
  .theme-badgerow{display:block;line-height:1.7;margin-bottom:6px;}
  .badge{padding:2px 8px;margin-right:8px;font-size:13px;line-height:1.5;}
  .riskcard cite,.riskbox .tag{font-size:13.5px;}
}
@media screen and (max-width:640px){
  .js .fold:not(.open) .fold-body,.js .fold:not(.open) .ttag{display:none;}
  .js .fold-btn{display:flex;align-items:center;justify-content:space-between;gap:12px;width:100%;min-height:44px;margin:0;padding:8px 14px;
    border:1px solid var(--line);border-radius:12px;background:none;color:var(--brand);font-family:inherit;font-weight:600;font-size:15.5px;line-height:1.35;text-align:left;cursor:pointer;}
  .js .sec>.fold-btn{margin-top:14px;}
  .js .open>.fold-btn,.js .open .theme-main>.fold-btn{margin-bottom:6px;}
  .js .fold-btn svg{flex:none;transition:transform .15s;}
  .js .open .fold-btn svg{transform:rotate(180deg);}
  .js .fold-all{justify-content:center;margin-top:18px;}
}
@media (prefers-reduced-motion:reduce){.js .fold-btn svg{transition:none;}}
"""

INDEX_CSS = CSS + """
.sig-memos{margin:0 0 14px;font-size:15px;}
.sig-memos summary{cursor:pointer;color:var(--muted);}
.sig-memos summary span{font-weight:600;color:var(--brand);margin-right:8px;}
.sig-memos a{color:var(--brand);text-underline-offset:3px;}
.sig-memos .all{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:8px;}.sig-intro{font-size:15.5px;color:var(--muted);line-height:1.55;margin:4px 0 18px;max-width:760px;}
.sig-h{font-family:var(--serif);font-size:clamp(19.5px,1.52vw,24px);margin:28px 0 2px;}
.sig-note{font-size:14.5px;color:var(--muted);font-style:italic;margin:0 0 12px;}
.sig-fwd{margin-top:10px;padding:10px 12px;border-radius:8px;background:var(--line);font-size:15px;line-height:1.5;}
.sig-fwd span{display:block;font-weight:600;font-size:13px;color:var(--brand);margin-bottom:4px;}
.sig-fwd ul{margin:0;padding-left:18px;}
.sig-by{color:var(--muted);font-size:13px;white-space:nowrap;}
.sig-theme{font-size:15px;line-height:1.5;margin-top:5px;}
.sig-theme b{font-weight:600;}
.sig-more{margin-top:8px;}
.sig-more>summary{cursor:pointer;list-style:none;}
.sig-more>summary::-webkit-details-marker{display:none;}
.sig-more>summary h2::after{content:" \\25B8";color:var(--brand);font-size:15.5px;}
.sig-more[open]>summary h2::after{content:" \\25BE";}
:root{--c-market:#2f5f9e;--c-dev:#1c7479;--c-life:#96407a}
html.dark{--c-market:#8fb4ea;--c-dev:#6fc3c6;--c-life:#dc93c2}
.bar{position:sticky;top:0;z-index:5;background:var(--card);border-bottom:1px solid var(--line);padding:0 clamp(18px,4vw,56px)}
.r1{display:flex;align-items:center;gap:28px;height:60px}
.r1 h1{font-family:var(--serif);font-size:22px;font-weight:600;margin:0;white-space:nowrap;letter-spacing:-.01em}
.sec-nav{display:flex;gap:22px;height:100%}
.bar button:not(.theme-toggle){font:inherit;background:none;border:0;border-radius:0;color:var(--muted);cursor:pointer;white-space:nowrap}
.bar .sec-nav .tab{display:flex;align-items:center;gap:6px;padding:0;font-size:16.5px;font-weight:500;border-block:2px solid transparent}
.bar button:not(.theme-toggle):hover{color:var(--ink)}
.bar .sec-nav .tab[aria-current]{color:var(--ink);font-weight:650;border-bottom-color:var(--brand)}
#q:focus-visible,.bar button:focus-visible{outline:2px solid var(--brand);outline-offset:-2px}
.bar small{font-size:13px;font-weight:500;color:var(--muted);font-variant-numeric:tabular-nums}
.sec-nav.q small{background:var(--brand);color:var(--card);border-radius:9px;padding:0 7px;font-weight:700;line-height:18px}
.r2.q small{color:var(--brand);font-weight:700}
.bar .zero small{background:var(--line);color:var(--muted)}.r2.q .zero small{background:none}
.sb{flex:1;min-width:180px;max-width:420px;margin-left:auto;position:relative}
#q{width:100%;height:38px;border:1px solid var(--line);border-radius:10px;font-family:inherit;color:var(--ink);background:var(--bg);font-size:16px;padding:0 12px 0 36px}
.sb svg{position:absolute;left:11px;top:11px;color:var(--muted);pointer-events:none}
.bar .theme-toggle{position:static;width:38px;height:38px;flex:none}
.r2{display:flex;align-items:center;gap:20px;height:42px;border-top:1px solid var(--line);font-size:15px}
.bar .r2 button{padding:6px 0;display:inline-flex;align-items:center;gap:6px}
.bar .r2 button[aria-pressed=true]{color:var(--ink);font-weight:650}
.bar .r2>button{align-self:stretch;border-block:2px solid transparent}.bar .r2>button[aria-pressed=true]{border-bottom-color:var(--brand)}
.dt{width:9px;height:9px;border-radius:3px;background:var(--c);flex:none}
.bar .r2 .rg{position:relative;margin-left:20px}.r2 .rg::before{content:"";position:absolute;left:-20px;top:11px;bottom:11px;width:1px;background:var(--line)}
.n{display:none}
.seg{margin-left:auto;display:flex;border:1px solid var(--line);border-radius:8px;padding:2px}
.bar .r2 .seg button{padding:2px 11px;border-radius:6px}.bar .r2 .seg button[aria-pressed=true]{background:var(--line)}
.cat{display:flex;align-items:center;gap:5px;font-size:13px;font-weight:600;color:var(--c)}
ul.rows .cat{display:inline-flex;margin:0 6px 0 4px}
.inner{padding-top:14px;}
#q::placeholder{color:var(--muted);}
[hidden]{display:none!important;}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;}
.view{display:none;}
.view.active{display:block;}
table.idx{width:100%;border-collapse:collapse;}
table.idx th{text-align:left;font-family:var(--serif);font-style:italic;font-weight:600;
  color:var(--brand);font-size:14.5px;padding:8px 14px 8px 0;border-bottom:2px solid var(--brand);}
table.idx th button{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;}
table.idx th button::after{content:"↕";margin-left:5px;font-style:normal;opacity:.55;}
table.idx th button:hover::after{opacity:.7;}
table.idx th[aria-sort=ascending] button::after{content:"↑";opacity:1;}
table.idx th[aria-sort=descending] button::after{content:"↓";opacity:1;}
table.idx td{padding:12px 14px 12px 0;border-bottom:1px solid var(--line);vertical-align:top;
  font-size:clamp(15px,1.06vw,16.5px);}
table.idx tr:hover td{background:#fbf7ef;}
.idx-date{white-space:nowrap;color:var(--muted);font-variant-numeric:tabular-nums;}
.idx-channel{white-space:nowrap;font-weight:600;}
.idx-title a,ul.rows a,ul.mentions a{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--line);}
.idx-title a:hover,ul.rows a:hover,ul.mentions a:hover{color:var(--brand);border-bottom-color:var(--brand);}
.idx-thread{color:var(--muted);font-size:14.5px;}
.grp{border:1px solid var(--line);border-radius:12px;background:#fbf7ef;margin:0 0 12px;overflow:hidden;}
.grp[hidden]{display:none;}
.grp summary{list-style:none;cursor:pointer;padding:14px 18px;display:flex;align-items:center;
  gap:12px;font-weight:600;}
.grp summary::-webkit-details-marker{display:none;}
.grp summary::before{content:"\\25B8";color:var(--brand);font-size:13px;transition:transform .15s;}
.grp[open] summary::before{transform:rotate(90deg);}
.grp summary b{font-family:var(--serif);font-size:clamp(16.5px,1.21vw,19.5px);font-weight:600;color:#171916;}
.grp summary .cnt{margin-left:auto;font-size:13.5px;color:var(--muted);font-weight:500;white-space:nowrap;}
.tkr{display:inline-block;min-width:44px;text-align:center;padding:3px 8px;border-radius:5px;
  background:#171916;color:#fffdf8;font-size:13px;font-weight:700;letter-spacing:.02em;}
.tkr.none{background:var(--line);color:var(--muted);}
.grp-body{padding:0 18px 14px;}
ul.rows{list-style:none;margin:0;padding:0;}
ul.rows li{padding:9px 0;border-bottom:1px solid var(--line);font-size:15.5px;}
ul.rows li:last-child{border-bottom:none;}
ul.mentions{list-style:none;margin:0;padding:0;}
ul.mentions li{position:relative;padding:10px 0 10px 18px;border-bottom:1px solid var(--line);}
ul.mentions li:last-child{border-bottom:none;}
ul.mentions .dot{position:absolute;left:0;top:16px;width:7px;height:7px;border-radius:50%;}
.m-date{white-space:nowrap;color:var(--muted);font-variant-numeric:tabular-nums;font-size:13.5px;margin-right:8px;}
.m-channel{font-weight:600;font-size:13.5px;margin-right:8px;}
.m-stance{display:block;font-size:13px;color:var(--brand);font-style:italic;margin-top:2px;}
.m-blurb{font-size:15px;color:#3a3d35;line-height:1.5;margin-top:4px;}
.noresults{color:var(--muted);font-style:italic;padding:20px 0;display:none;}
#tkcard{display:flex;align-items:center;flex-wrap:wrap;gap:6px 10px;padding:10px 14px;margin:0 0 16px;border:1px solid var(--line);border-radius:10px;}
#tkcard .cnt{color:var(--muted);font-size:14.5px;}
#tkcard .jump{margin-left:auto;padding:0;}
.dos-list{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 8px;}
.dos{display:inline-flex;align-items:baseline;gap:7px;padding:8px 14px;border:1px solid var(--line);border-radius:20px;color:var(--ink);text-decoration:none;font-size:16px;}
.dos small{color:var(--muted);font-size:13px;font-variant-numeric:tabular-nums;}
.dos:hover,.dos:focus-visible{border-color:var(--brand);color:var(--brand);}
.dos-lead{margin:0 0 6px;font-size:16px;color:var(--muted);}
.dos-lead a,.dos-open a,.dos-go{color:var(--brand);font-weight:600;text-underline-offset:3px;}
.dos-open{margin:0 0 4px;font-size:15.5px;}#tkcard .dos-go{margin-left:auto;}
.sig-how{margin:4px 0 18px;max-width:760px;}
.sig-how summary{cursor:pointer;font-size:15.5px;color:var(--ink);}
.sig-how .sig-intro{margin:8px 0 0;}
td.idx-title{width:34%;}
.showall{display:block;margin:18px auto 8px;font:inherit;font-size:15.5px;font-weight:600;color:var(--brand);background:none;border:1px solid var(--line);border-radius:20px;padding:9px 18px;cursor:pointer;}
td.idx-channel{max-width:210px;overflow:hidden;text-overflow:ellipsis;}
td.idx-thread span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;}
.noresults .jump,#tkcard .jump{font:inherit;font-style:normal;font-weight:600;color:var(--brand);background:none;border:0;padding:0 0 0 6px;cursor:pointer;text-decoration:underline;text-underline-offset:3px;}
.hits{display:flex;flex-direction:column;}
.hitrow{display:flex;gap:12px;padding:12px 0;border-bottom:1px solid var(--line);}
.hitrow:last-child{border-bottom:none;}
.htype{flex:none;margin-top:1px;padding:3px 9px;border-radius:20px;background:#171916;color:#fffdf8;
  font-size:13px;font-weight:700;letter-spacing:.03em;text-transform:uppercase;white-space:nowrap;height:fit-content;}
.hit-body{min-width:0;}
.hit-text{font-size:15.5px;line-height:1.5;color:#232520;}
.hit-cite{color:var(--muted);font-style:italic;font-size:13.5px;}
.hit-meta{margin-top:5px;font-size:13.5px;}
.hit-meta a{color:var(--brand);text-decoration:none;border-bottom:1px solid var(--line);}
.hit-meta a:hover{border-bottom-color:var(--brand);}
.hit-more{color:var(--muted);font-style:italic;padding:14px 0 4px;font-size:14.5px;}
mark{background:#f3dcb0;color:inherit;border-radius:2px;padding:0 1px;}
html.dark mark{background:#5c4422;}
@media (max-width:640px){
  .grp summary{flex-wrap:wrap;position:relative;padding-left:34px;}
  .grp summary::before{position:absolute;left:14px;top:19px;}
  .hitrow{display:block;}.htype{display:inline-block;margin:0 0 7px;}
  .idx-title a,.hit-meta a{padding-top:7px;padding-bottom:7px;border-bottom:none;text-decoration:underline;text-decoration-color:var(--line);text-underline-offset:4px;}
  .grp summary .cnt{white-space:normal;}
  table.idx,table.idx tbody{display:block;}
  table.idx thead{display:none;}
  table.idx tr{display:block;padding:12px 0;border-bottom:1px solid var(--line);}
  table.idx td{display:inline;padding:0;border:none;white-space:normal;}
  table.idx .idx-date{margin-right:10px;}
  table.idx .idx-title{display:block;width:auto;margin:4px 0 2px;font-size:17px;line-height:1.45;}
  table.idx .idx-thread{display:block;}
  table.idx tr:hover td{background:none;}
}
html.dark .grp{background:#211f1b;}
html.dark table.idx tr:hover td{background:#211f1b;}
html.dark .grp summary b{color:#f2eee3;}
html.dark .tkr,html.dark .htype{background:#e6e2d6;color:#121210;}
html.dark .tkr.none{background:var(--line);color:var(--muted);}
html.dark .m-blurb,html.dark .hit-text{color:#c4bfb2;}
@media(max-width:1240px){.r1{flex-wrap:wrap;height:auto;gap:0 14px;padding-top:9px}.sec-nav{order:9;width:100%;height:42px;gap:26px}.sb{max-width:none}}
@media(max-width:767px){.w{display:none}.n{display:inline}.r1 h1{font-size:18px}.sb{min-width:0}#q{font-size:17.5px}
.sec-nav{height:50px;gap:0;justify-content:space-between}
.bar .sec-nav .tab{flex-direction:column;gap:0;justify-content:center;font-size:13.5px;line-height:1.35}.bar .sec-nav small{font-size:12px;line-height:1.3}.bar .sec-nav.q small{line-height:15px;padding:0 6px}
.r2{gap:0;justify-content:space-between;font-size:14px;height:44px}.bar .r2 button{gap:4px;padding:10px 0}.bar .r2 small{display:none}.bar .r2 .rg{margin-left:9px}.r2 .rg::before{left:-9px}
.seg{margin:0}.bar .r2 .seg button{padding:7px 10px}}
@media(max-width:640px){table.idx .cat{display:inline-flex;margin-left:9px}}
"""


SITE_NAME = "underTone"
SITE_URL = "https://hutuleac.github.io/undertone/"
# Visit counter, no cookies. Skips localhost and file://; a device opts out by opening any brief with #toggle-goatcounter.
ANALYTICS = '<script data-goatcounter="https://undertone-hithub.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>'


def write_sitemap():
    pages = ["index.html"] + sorted(p for d in (BRIEFS, "dossiers/", "memos/") for p in glob.glob(d + "*.html"))
    urls = "\n".join(f"<url><loc>{SITE_URL}{'' if p == 'index.html' else quote(p)}</loc></url>" for p in pages)
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                f"{urls}\n</urlset>\n")


def social_meta(title, desc):
    t, d = html.escape(title), html.escape(desc)
    return (f'<meta name="description" content="{d}">\n'
            f'<meta property="og:site_name" content="{SITE_NAME}">\n'
            f'<meta property="og:title" content="{t}">\n<meta property="og:description" content="{d}">\n'
            f'<meta property="og:image" content="{SITE_URL}og.png">\n<meta name="twitter:card" content="summary_large_image">')


def topics(line):
    """A thread_line without its count: "6 threads · rates · gold" -> "rates · gold"."""
    return re.sub(r"^\d+ threads?\s*[·:—]?\s*", "", line or "")


def describe(meta):
    """Search/share description: the topics first, the thread count dropped, the channel last."""
    return " · ".join(x for x in (topics(meta.get("thread_line")), meta["channel"]) if x)


def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s


def esc(s):
    if s is None:
        return ""
    return (
        str(s)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


_MD_BOLDITAL = re.compile(r"\*\*\*(.+?)\*\*\*")
_MD_BOLD = re.compile(r"\*\*(.+?)\*\*")
_MD_ITAL = re.compile(r"(?<!\*)\*([^*]+?)\*(?!\*)")
_AUTO_ANCHOR = re.compile(
    r"\$[\d][\d,.]*\s*(?:trillion|billion|million|[TBMK])?\b"
    r"|\b\d[\d,.]*%"
    r"|\([A-Z]{1,6}(?:\.[A-Z]{2,4})?\)"
)


def emph(s, auto=True):
    """Escape, then render **bold**/*italic* markdown, then (if auto and no
    manual markup was used) bold the single first $-amount / percentage /
    ticker in the string — one scannable anchor per line, not a wall of bold."""
    if s is None:
        return ""
    t = esc(s)
    had_markup = "**" in t or _MD_ITAL.search(t)
    t = _MD_BOLDITAL.sub(r"<b><i>\1</i></b>", t)
    t = _MD_BOLD.sub(r"<b>\1</b>", t)
    t = _MD_ITAL.sub(r"<i>\1</i>", t)
    if auto and not had_markup:
        t = _AUTO_ANCHOR.sub(lambda m: f"<b>{m.group(0)}</b>", t, count=1)
    return t


def render_snapshot(items):
    if not items:
        return '<p class="empty">No clear snapshot could be extracted from this transcript.</p>'
    lis = "".join(f"<li>{emph(b)}</li>" for b in items)
    return f'<ol class="snap">{lis}</ol>'


NAMES_ACCENT = "#65695f"  # fixed neutral slate — distinct from stance colors, reads as "reference"
WATCH_ACCENT = "#8a6918"  # fixed amber — reads as "caution", regardless of the theme's own stance color


# Phones show each theme as title + lead; the rest opens on tap. The content is always in the HTML and
# folding is CSS under .js + max-width, so desktop, print and no-JS readers get everything open.
FOLD_JS = """(function(){
var folds=[].slice.call(document.querySelectorAll('.fold')),all=document.querySelector('.fold-all');
function set(f,on){f.classList.toggle('open',on);f.querySelector('.fold-btn').setAttribute('aria-expanded',on)}
function sync(){var on=folds.every(function(f){return f.classList.contains('open')});
  if(all){all.setAttribute('aria-expanded',on);all.textContent=on?'Close all details':'Open all details'}}
folds.forEach(function(f){f.querySelector('.fold-btn').addEventListener('click',function(){set(f,!f.classList.contains('open'));sync()})});
if(all)all.addEventListener('click',function(){var on=all.getAttribute('aria-expanded')!=='true';folds.forEach(function(f){set(f,on)});sync()});
function hash(stay){var e=location.hash&&document.getElementById(decodeURIComponent(location.hash.slice(1))),f=e&&e.closest('.fold');
  if(f){set(f,true);sync();if(stay!==true)e.scrollIntoView()}}
var nt=performance.getEntriesByType('navigation')[0];
addEventListener('hashchange',hash);hash(!!nt&&nt.type==='back_forward');  // coming back keeps the old position
})();"""


# The top bar slides away on the way down and returns on the way up. from = how far down it may first show/hide.
SCROLL_JS = """function awayOnScroll(el,from,atTop){var y0=scrollY;addEventListener('scroll',function(){
  var y=Math.max(0,scrollY),d=y-y0;if(Math.abs(d)<8&&y>from)return;y0=y;
  el.classList.toggle('away',y<=from?!atTop:d>0&&!(document.activeElement&&document.activeElement.id==='q'))},{passive:true});
  el.addEventListener('focusin',function(){el.classList.remove('away')})}"""

# Back returns to the exact place on the page the reader came from; the section link stays when that page wasn't the index.
NAV_JS = SCROLL_JS + """
(function(){var home=document.querySelector('.backlink a');if(!home)return;
var site=new URL(home.href).pathname.replace(/[^\\/]*$/,''),from=null,n=history.length;
try{var r=new URL(document.referrer);if(r.origin===location.origin&&r.pathname.indexOf(site)===0&&r.pathname!==location.pathname&&n>1)from=r.pathname.slice(site.length)||'index.html'}catch(e){}
function back(){var a=document.createElement('a');a.href=from?document.referrer:home.href;a.textContent=from?'\u2190 Back':home.textContent;
  if(from)a.addEventListener('click',function(e){if(history.length===n&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey){e.preventDefault();history.back()}});return a}
var bar=document.createElement('nav'),jump=document.createElement('select');bar.className='topnav away';bar.setAttribute('aria-label','Page');
jump.setAttribute('aria-label','Jump to a section');jump.add(new Option('Jump to\u2026',''));
var hs=[].slice.call(document.querySelectorAll('.theme h2,.sec h2'));hs.forEach(function(h,i){jump.add(new Option(h.textContent.trim(),i))});
jump.addEventListener('change',function(){var h=hs[jump.value];jump.selectedIndex=0;jump.blur();if(h)(h.closest('section')||h).scrollIntoView()});
bar.appendChild(back());if(hs.length>1)bar.appendChild(jump);document.body.appendChild(bar);awayOnScroll(bar,400,false);
if(from==='index.html')home.replaceWith(back());else if(from)home.parentNode.insertBefore(back(),home);
})();"""

THEME_BTN = '<button class="theme-toggle" onclick="toggleTheme()" aria-label="Toggle light/dark mode" title="Toggle light/dark mode"><svg class="moon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="sun" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>'
DISCLAIMER = '<footer class="disc">Summaries of what speakers said, for information only. Not investment advice.</footer>'


def plural(n, word):
    return f"{n} {word}{'s' * (n != 1)}"


def fold_btn(label):
    return ('<button type="button" class="fold-btn" aria-expanded="false"><span>' + esc(label) + '</span>'
            '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>')


def source_link(url):
    """Written notes have no video: link what exists under its real name, or nothing."""
    if not url:
        return ""
    label = "Watch on YouTube" if re.search(r"youtu\.?be", url) else "Read the source"
    return f'<a href="{esc(url)}" target="_blank" rel="noopener">{label} &#8599;</a>'


def render_theme(t):
    color = STANCE_COLORS.get(t.get("color", "gray"), STANCE_COLORS["gray"])
    bullets = "".join(
        f'<li><span class="dot" style="background:{color};"></span>{emph(b)}</li>'
        for b in t.get("bullets", [])
    )
    quote_html = ""
    q = t.get("quote")
    if q:
        quote_html = (
            f'<div class="sidecard quote" style="--sc-accent:{color};">'
            f'<div class="lbl">Pull quote</div>'
            f'&#8220;{emph(q["text"], auto=False)}&#8221;<cite>{esc(q.get("cite",""))}</cite></div>'
        )
    names_html = ""
    names = t.get("names")
    if names:
        chips = []
        for n in names:
            bits = [x for x in (n.get("stance"), n.get("conviction"), n.get("horizon")) if x and x != "None"]
            chip = (f'<span class="stance" style="background:{STANCE_COLORS[_stance_color(n.get("stance"))]};">'
                    f'{esc(" · ".join(bits))}</span>') if bits else ""
            who = f'{esc(n["who"])}: ' if n.get("who") else ""
            levels = " · ".join(esc(" ".join(str(v) for v in (x["type"].replace("_", " "), x.get("value"), x.get("date")) if v))
                                for x in n.get("levels") or [])
            chips.append(f'<div class="namechip"><b>{esc(n["name"])}{chip}</b><span>{who}{emph(n["blurb"], auto=False)}'
                         + (f'<br><i>{levels}</i>' if levels else "") + '</span></div>')
        chips = "".join(chips)
        names_html = (
            f'<div class="sidecard" style="--sc-accent:{NAMES_ACCENT};">'
            f'<div class="lbl">Names in play</div>{chips}</div>'
        )
    watch_html = ""
    if t.get("watch"):
        watch_html = (
            f'<div class="sidecard" style="--sc-accent:{WATCH_ACCENT};">'
            f'<div class="lbl">Worth noting</div>'
            f'<div class="txt">{emph(t["watch"], auto=False)}</div></div>'
        )

    tags_html = "".join(f'<span class="ttag">{esc(x)}</span>' for x in t.get("tags") or [])
    inside = [x for x in (plural(len(t["bullets"]), "point") if t.get("bullets") else "",
                          plural(len(names), "name") if names else "",
                          "quote" if q else "", "note" if t.get("watch") else "") if x]
    btn = fold_btn(" · ".join(inside)) if inside else ""
    return f"""
<section class="theme{' fold' if btn else ''}" id="{t['id']}">
  <div class="theme-badgerow">
    <span class="badge" style="background:{color};">{esc(t.get('badge',''))}</span>
    <span class="theme-status">{esc(t.get('status',''))}</span>{tags_html}
  </div>
  <h2 style="border-left:4px solid {color};">{esc(t['title'])}</h2>
  <div class="theme-body">
    <div class="theme-main">
      <p class="lead">{emph(t.get('lead',''), auto=False)}</p>
      {btn}
      <ul class="bullets fold-body">{bullets}</ul>
    </div>
    <div class="theme-side fold-body">
      {quote_html}
      {names_html}
      {watch_html}
    </div>
  </div>
</section>
"""


def render_themes(themes):
    """Long-form briefs may set theme['part']: each new part gets a divider and a jump link."""
    out, parts, last = [], [], None
    for t in themes:
        part = t.get("part")
        if part and part != last:
            last = part
            parts.append(part)
            out.append(f'<h2 class="part" id="part-{len(parts)}">{esc(part)}</h2>')
        out.append(render_theme(t))
    return "".join(out), parts


def render_partnav(parts, playbook):
    if not parts:
        return ""
    links = [f'<a href="#part-{i}">{esc(p)}</a>' for i, p in enumerate(parts, 1)]
    if playbook:
        links.append('<a href="#playbook">The playbook</a>')
    return f'<nav class="partnav" aria-label="Parts">{"".join(links)}</nav>'


def render_playbook(items):
    """Optional PLAYBOOK: [{"name", "when", "steps": [...]}] -- the exercises, as cards."""
    if not items:
        return ""
    cards = "".join(
        f'<div class="card"><div class="sec-eye">{esc(p.get("when", ""))}</div><h3>{esc(p["name"])}</h3>'
        + (f'<p>{esc(p["what"])}</p>' if p.get("what") else "")
        + f'<ol>{"".join(f"<li>{emph(x, auto=False)}</li>" for x in p.get("steps") or [])}</ol></div>'
        for p in items
    )
    return (f'<section class="sec" id="playbook"><div class="sec-eye">Do these, not just read them</div>'
            f'<h2>The Playbook</h2><div class="playbook">{cards}</div></section>')


def lead_name(x):
    """'Galvanic', '"LRA Labs" (as captioned)' or 'Not named'."""
    return esc(x["name"]) if x["name"] else f'&#8220;{esc(x["heard"])}&#8221; <small>as captioned</small>' if x["heard"] else f'Not named <small>{esc((x["sector"] or "").replace("-", " "))}</small>'


def leads_for(own, url):
    """A brief's own LEADS, else its rows in kb/leads_backfill.json."""
    vid = re.search(r"[\w-]{11}$", url or "")
    return own or (vid and enrich.load_leads().get(vid[0])) or []


def render_leads(items):
    """Optional LEADS: stakes the speakers disclosed and companies they described without naming."""
    if not items:
        return ""
    rows = "".join(
        f'<div class="ritem"><b>{lead_name({"name": None, "heard": None, "sector": "", **x})}</b> '
        f'<span class="rel">{esc(x.get("who") or "a speaker")} {esc((x.get("tie") or "mentions it").replace("_", " "))}</span> '
        f'&mdash; {emph(x.get("what") or "", auto=False)}</div>' for x in items)
    return (f'<section class="sec" id="leads"><div class="sec-eye">Said on air, easy to miss</div>'
            f'<h2>Stakes &amp; Unnamed Companies</h2><div style="margin-top:16px;">'
            f'<div class="riskbox" style="--box-accent:#6d4b9c;">{rows}</div></div></section>')


def render_other_news(items):
    if not items:
        return ""
    return f"""<section class="sec">
      <div class="sec-eye">Beyond the main threads</div>
      <h2>Other Notable News</h2>
      <div style="margin-top:16px;">{render_icards(items, with_tag_detail=True)}</div>
    </section>"""


def render_references(items):
    """Optional REFERENCES: [{"kind", "name", "by", "note"}] -- what the speakers cite or recommend."""
    if not items:
        return ""
    rows = "".join(
        f'<div class="ritem"><b>{esc(x["name"])}</b> <span class="rel">{esc(x["kind"])}</span>'
        + (f' &mdash; {emph(x["note"], auto=False)}' if x.get("note") else "")
        + (f' <span class="tag">{esc(x["by"])}</span>' if x.get("by") else "") + '</div>' for x in items)
    return (f'<section class="sec" id="references"><div class="sec-eye">Cited or recommended</div>'
            f'<h2>Books, Tools &amp; Sources</h2><div style="margin-top:16px;">'
            f'<div class="riskbox" style="--box-accent:#3b5b8c;">{rows}</div></div></section>')


def render_icards(items, icon_default="\U0001F4CC", with_tag_detail=False, inline_tag=False):
    if not items:
        return '<p class="empty">Nothing notable found in this category for this video.</p>'
    rows = []
    for it in items:
        if inline_tag:
            tag = esc(it.get("tag", ""))
            cat = f'<span class="cat">{tag}:</span> ' if tag else ""
            rows.append(
                f'<div class="irow"><div class="ic">{it.get("icon", icon_default)}</div>'
                f'<div class="tline">{cat}<span class="txt">{emph(it["title"])}</span></div></div>'
            )
        elif with_tag_detail:
            tag = esc(it.get("tag", ""))
            detail = it.get("detail", "")
            rows.append(
                f'<div class="irow"><div class="ic">{it.get("icon", icon_default)}</div>'
                f'<div><div class="title">{emph(it["title"])}'
                + (f' <span class="tag">{tag}</span>' if tag else "")
                + '</div>'
                + (f'<div class="detail">{emph(detail)}</div>' if detail else "")
                + '</div></div>'
            )
        else:
            rows.append(
                f'<div class="irow"><div class="ic">{it.get("icon", icon_default)}</div>'
                f'<div><div class="title">{emph(it["title"])}</div>'
                f'<div class="tag">{esc(it.get("tag",""))}</div></div></div>'
            )
    return '<div class="icardbox">' + "".join(rows) + '</div>'


def claim_line(c):
    """One-line rendering of a CLAIMS row; also used as its search-hit text."""
    head = " · ".join(esc(x) for x in (c.get("metric"), c.get("target"), c.get("by")) if x)
    tail = f' <i>if {esc(c["condition"])}</i>' if c.get("condition") else ""
    ent = f' <span class="tag">{esc(c["entity"])}</span>' if c.get("entity") else ""
    who = f'<b>{esc(c["who"])}:</b> ' if c.get("who") else ""
    return (f'{who}{emph(c.get("claim",""), auto=False)}'
            + (f' <span class="cmeta">{head}</span>' if head else "") + tail + ent)


def render_claims(items):
    if not items:
        return '<p class="empty">No dated or numeric calls made in this video.</p>'
    rows = "".join(f'<div class="ritem">{claim_line(c)}</div>' for c in items)
    return f'<div class="riskbox" style="--box-accent:#2d6a4f;">{rows}</div>'


def render_relations(items):
    if not items:
        return '<p class="empty">No company-to-company relationships stated in this video.</p>'
    rows = "".join(
        f'<div class="ritem"><b>{esc(r.get("from",""))}</b> '
        f'<span class="rel">{esc(r.get("rel","")).replace("_", " ")}</span> <b>{esc(r.get("to",""))}</b>'
        + (f' &mdash; {emph(r["note"], auto=False)}' if r.get("note") else "") + '</div>'
        for r in items
    )
    return f'<div class="riskbox" style="--box-accent:#3b5b8c;">{rows}</div>'


def render_hot_takes(items):
    if not items:
        return '<p class="empty">No standout hot takes or personal convictions in this video.</p>'
    out = []
    for t in items:
        cite = t.get("cite", "")
        out.append(
            '<div class="riskcard takecard"><div class="txt">&#8220;' + emph(t["take"], auto=False) + '&#8221;'
            + (f' <cite>{esc(cite)}</cite>' if cite else "")
            + '</div></div>'
        )
    return "".join(out)


def render_glossary(items):
    if not items:
        return '<p class="empty">No glossary terms extracted for this video.</p>'
    return '<div class="gloss">' + "".join(
        f'<div><b>{esc(g["term"])}</b> &mdash; {emph(g["def"], auto=False)}</div>' for g in items
    ) + "</div>"


def build_html(data):
    META = data.META
    thread_count = len(data.THEMES)
    thread_line = META.get("thread_line") or f"{thread_count} threads"
    themes_html, parts = render_themes(data.THEMES)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<script>(function(){{var d=document.documentElement,t,m=matchMedia('(prefers-color-scheme: dark)');try{{t=localStorage.getItem('theme')}}catch(e){{}}function a(){{d.classList.toggle('dark',t?t==='dark':m.matches)}}a();m.addEventListener('change',function(){{if(!t)a()}});window.toggleTheme=function(){{t=d.classList.contains('dark')?'light':'dark';try{{localStorage.setItem('theme',t)}}catch(e){{}}a()}}}})();</script>
<title>Research: {esc(META['title'])}</title>
{social_meta(META['title'], describe(META))}
<style>{CSS}</style>
<script>document.documentElement.classList.add('js')</script>
{ANALYTICS}
</head>
<body>
<div class="page brief">
  <header class="hero">
    {THEME_BTN}
    <div class="backlink"><a href="../index.html">&#8592; All Research Briefs</a></div>
    <div class="kicker">A YouTube Research Brief</div>
    <h1>{esc(META['title'])}</h1>
    <div class="byline">
      Channel: <b>{esc(META['channel'])}</b> &middot; Speaker: <b>{esc(META['speakers'])}</b> &middot; <b>{esc(META['date'])}</b>
      <div class="stats-line"><span class="threads">{esc(thread_line)}{" &middot; " if META['video_url'] else ""}</span>{source_link(META['video_url'])}</div>
    </div>
  </header>
  <div class="inner">
    <section class="sec">
      <div class="sec-eye">The one-paragraph takeaway</div>
      <h2>Video Snapshot</h2>
      <div class="card" style="margin-top:16px;">{render_snapshot(data.SNAPSHOT)}</div>
    </section>

    {render_partnav(parts, data.PLAYBOOK)}
    <button type="button" class="fold-btn fold-all" aria-expanded="false">Open all details</button>
    {themes_html}
    {render_playbook(data.PLAYBOOK)}

    <section class="sec">
      <div class="sec-eye">What to do with this</div>
      <h2>Best Actionable Takeaways</h2>
      <div style="margin-top:16px;">{render_icards(data.TAKEAWAYS, inline_tag=True)}</div>
    </section>

    <section class="sec">
      <div class="sec-eye">Where they stuck their neck out</div>
      <h2>Hot Takes &amp; Personal Convictions</h2>
      <div style="margin-top:16px;">{render_hot_takes(data.HOT_TAKES)}</div>
    </section>

    <section class="sec">
      <div class="sec-eye">Numbers and dates someone can be held to</div>
      <h2>Predictions &amp; Dated Calls</h2>
      <div style="margin-top:16px;">{render_claims(data.CLAIMS)}</div>
    </section>

    <section class="sec{' fold' if data.RELATIONS else ''}">
      <div class="sec-eye">Who is tied to whom</div>
      <h2>Relationships</h2>
      {fold_btn(plural(len(data.RELATIONS), "tie")) if data.RELATIONS else ""}
      <div{' class="fold-body"' if data.RELATIONS else ''} style="margin-top:16px;">{render_relations(data.RELATIONS)}</div>
    </section>

    {render_other_news(data.OTHER_NEWS)}

    {render_leads(leads_for(data.LEADS, META.get("video_url")))}
    {render_references(data.REFERENCES)}

    <section class="sec{' fold' if data.GLOSSARY else ''}" style="border-bottom:none;">
      <div class="sec-eye">Names and terms at a glance</div>
      <h2>Glossary &amp; Entities</h2>
      {fold_btn(plural(len(data.GLOSSARY), "term")) if data.GLOSSARY else ""}
      <div{' class="fold-body"' if data.GLOSSARY else ''} style="margin-top:16px;">{render_glossary(data.GLOSSARY)}</div>
    </section>
  </div>
{DISCLAIMER}
</div>
<script>{FOLD_JS}</script>
<script>{NAV_JS}</script>
</body>
</html>"""
    return html


SCHEMA_VERSION = 2  # 1 = pre-Oct-2026 briefs (no field); 2 = adds schema_version itself


def build_json(data):
    return {
        "schema_version": SCHEMA_VERSION,
        "meta": data.META,
        "snapshot": data.SNAPSHOT,
        "themes": data.THEMES,
        "takeaways": data.TAKEAWAYS,
        "hot_takes": data.HOT_TAKES,
        "claims": data.CLAIMS,
        "relations": data.RELATIONS,
        "other_news": data.OTHER_NEWS,
        "glossary": data.GLOSSARY,
        **({"playbook": data.PLAYBOOK} if data.PLAYBOOK else {}),
        **({"references": data.REFERENCES} if data.REFERENCES else {}),
        **({"leads": data.LEADS} if data.LEADS else {}),
    }


# ---------------------------------------------------------------------------
# CROSS-VIDEO INDEX — scans research-data/*/*.json, rebuilt on every run.
# Builds three facets over the same underlying data: chronological, by-channel,
# and by-company/ticker (the entity cross-reference used to build an investing
# thesis across many videos). See _entities_from_theme / _entities_from_conviction
# for how each JSON schema (current 'meta' vs legacy 'metadata') is parsed.
# ---------------------------------------------------------------------------

TICKER_RE = re.compile(r"\(([A-Z]{1,5})\)\s*$")
BARE_TICKER_RE = re.compile(r"^[A-Z]{1,5}$")
TICKER_BLACKLIST = {
    "ADR", "IPO", "CEO", "CFO", "CTO", "ETF", "AI", "GPU", "SEC", "IRA", "WACC",
    "SOFR", "CPI", "PPI", "FOMC", "OER", "US", "UK", "EU", "GDP", "FED", "Q1",
    "Q2", "Q3", "Q4", "YOY", "MOM", "ATH", "IRL", "CEO", "COO", "R&D",
}
STANCE_KEYWORDS_RED = ("NEGATIVE", "BEARISH", "SELL", "AVOID", "SHORT")
STANCE_KEYWORDS_GREEN = ("OWN", "BUY", "ADD", "POSITIVE", "LONG")
STANCE_KEYWORDS_AMBER = ("WATCH", "UNCERTAIN", "CASUAL", "MIXED", "CONTESTED")
INVESTABLE_CATEGORY_HINTS = (
    "stock", "crypto", "equity", "etf", "sector", "compan", "hardware", "semic",
    "commodity", "big tech", "financ", "infrastructure", "market",
)




def _parse_ticker(piece):
    m = TICKER_RE.search(piece)
    if m and m.group(1) not in TICKER_BLACKLIST:
        return m.group(1), piece[: m.start()].strip()
    if BARE_TICKER_RE.match(piece) and piece not in TICKER_BLACKLIST:
        return piece, piece
    return None, piece


def _stance_color(stance_text):
    s = (stance_text or "").upper()
    if any(k in s for k in STANCE_KEYWORDS_RED):
        return "red"
    if any(k in s for k in STANCE_KEYWORDS_GREEN):
        return "green"
    if any(k in s for k in STANCE_KEYWORDS_AMBER):
        return "amber"
    return "gray"


def _entities_from_theme(theme):
    out = []
    for n in theme.get("names") or []:
        raw = n.get("name", "")
        blurb = n.get("blurb", "")
        for piece in _split_entity_list(raw):
            ticker, display = _parse_ticker(piece)
            stance = n.get("stance")
            out.append({
                "ticker": ticker, "display": display or piece, "raw": piece, "theme_id": theme.get("id"),
                "stance_label": stance or theme.get("badge", ""),
                "conviction": n.get("conviction"), "horizon": n.get("horizon"),
                "color": _stance_color(stance) if stance else theme.get("color", "gray"),
                "blurb": blurb, "who": n.get("who"), "levels": n.get("levels"),
            })
    return out


def _entities_from_conviction(conviction_map):
    out = []  # legacy schema: no per-entity horizon
    for c in conviction_map or []:
        raw = c.get("topic", "")
        category = c.get("category", "") or ""
        investable = any(k in category.lower() for k in INVESTABLE_CATEGORY_HINTS)
        for piece in _split_entity_list(raw):
            ticker, display = _parse_ticker(piece)
            if not ticker and not investable:
                continue
            stance = c.get("stance", "")
            out.append({
                "ticker": ticker, "display": display or piece, "raw": piece,
                "stance_label": stance, "conviction": c.get("conviction"),
                "color": _stance_color(stance), "blurb": c.get("core_thesis", ""),
            })
    return out


def _legacy_thread_line(d):
    """Legacy schema has no thread_line field — derive a short one so the chronological
    view isn't blank: first sentence of the executive takeaway, or a company/ticker count."""
    exec_take = (d.get("executive_takeaway") or "").strip()
    if exec_take:
        first = re.split(r"(?<=[.!?])\s+", exec_take)[0]
        return first if len(first) <= 160 else first[:157].rstrip() + "..."
    n = len(d.get("conviction_map") or [])
    if n:
        return f"{n} companies/tickers covered"
    return ""


def _content_hits(d):
    """Flatten a brief's raw JSON into searchable snippets — quotes, hot takes/
    claims, relations, recommendations, glossary terms, company notes — each
    optionally anchored to the theme section it came from (current schema only;
    legacy fixed-table briefs link to the brief page itself). Powers the
    Quotes & Takes search view. Handles both the current ('meta'/'themes') and
    legacy ('metadata'/'conviction_map') JSON schemas."""
    hits = []

    def add(kind, text, cite="", theme_id=None):
        text = (text or "").strip()
        if text:
            hits.append({"type": kind, "text": text, "cite": cite or "", "theme_id": theme_id})

    if "meta" in d:  # current schema
        for t in d.get("themes", []) or []:
            tid = t.get("id")
            for b in t.get("bullets", []) or []:
                add("Bullet", b, theme_id=tid)
            q = t.get("quote")
            if q:
                add("Quote", q.get("text", ""), q.get("cite", ""), theme_id=tid)
            if t.get("watch"):
                add("Watch", t["watch"], theme_id=tid)
            for n in t.get("names") or []:
                add("Company note", f'{n.get("name","")}: {n.get("blurb","")}', theme_id=tid)
        for it in d.get("takeaways", []) or []:
            add("Takeaway", it.get("title", ""), it.get("tag", ""))
        for it in d.get("hot_takes", []) or []:
            add("Hot take", it.get("take", ""), it.get("cite", ""))
        for c in d.get("claims", []) or []:
            add("Claim", " ".join(x for x in (c.get("claim"), c.get("metric"), c.get("target"), c.get("by")) if x), c.get("who", ""))
        for r in d.get("relations", []) or []:
            add("Relation", f'{r.get("from","")} {r.get("rel","").replace("_"," ")} {r.get("to","")}' + (f' — {r["note"]}' if r.get("note") else ""))
        for it in d.get("other_news", []) or []:
            add("News", it.get("title", ""), it.get("tag", ""))
        for x in leads_for(d.get("leads"), d["meta"].get("video_url")):
            add("Lead", f'{x.get("name") or x.get("heard") or "Not named"}: {x.get("what", "")}', x.get("who", ""))
        for x in d.get("references", []) or []:
            add("Reference", " — ".join(v for v in (x.get("name"), x.get("note")) if v), x.get("by", ""))
        for g in d.get("glossary", []) or []:
            add("Glossary", f'{g.get("term","")}: {g.get("def","")}')
    elif "metadata" in d:  # legacy fixed-table schema — no theme anchors
        for c in d.get("conviction_map", []) or []:
            add("View", f'{c.get("topic","")}: {c.get("core_thesis","")}', c.get("stance", ""))
        for c in d.get("companies_assets", []) or []:
            add("Company note", f'{c.get("company","")}: {c.get("view","")}', c.get("status", ""))
        for t in d.get("technology_ai_views", []) or []:
            add("View", f'{t.get("theme","")}: {t.get("view","")}')
        for w in d.get("ai_workflows", []) or []:
            add("Workflow", f'{w.get("name","")}: {w.get("goal","")}')
        for p in d.get("predictions", []) or []:
            add("Prediction", p.get("prediction", ""), p.get("horizon", ""))
        for q in d.get("notable_quotes", []) or []:
            add("Quote", q.get("quote", ""), q.get("speaker", ""))
        for it in d.get("actionable_takeaways", []) or []:
            add("Takeaway", it.get("item", ""), it.get("type", ""))
        for it in d.get("other_notable_news", []) or []:
            add("News", it.get("title", ""), it.get("category", ""))
        for g in d.get("glossary", []) or []:
            add("Glossary", f'{g.get("term","")}: {g.get("definition","")}')
    return hits


# Same channel published under two names; merged for the index only (brief slugs stay as they are).
CHANNEL_ALIASES = {"GrowYourWealth": "Grow your WEALTH - Valentin Dragu si Alex Marian"}


def _load_brief(json_path):
    try:
        d = json.load(open(json_path, encoding="utf-8"))
    except Exception:
        return None
    base = os.path.splitext(os.path.basename(json_path))[0]
    html_name = f"{base}.html"
    if not os.path.exists(BRIEFS + html_name):
        return None
    if "meta" in d:  # current schema
        m = d["meta"]
        date = m.get("date", "")
        speakers = m.get("speakers", "")
        thread_line = m.get("thread_line", "")
        category = m.get("category") or "market"
        region = m.get("region") or ""
        entities = [e for t in d.get("themes", []) for e in _entities_from_theme(t)]
        tags = sorted({x for t in d.get("themes", []) for x in (t.get("tags") or [])})
    elif "metadata" in d:  # legacy fixed-table schema
        m = d["metadata"]
        date = m.get("publication_date") or m.get("analysis_date", "")
        speakers = m.get("speaker", "")
        thread_line = _legacy_thread_line(d)
        category = "market"
        region = ""
        entities = _entities_from_conviction(d.get("conviction_map"))
        tags = []
    else:
        return None
    return {
        "html": html_name,
        "title": m.get("title", base),
        "channel": CHANNEL_ALIASES.get(m.get("channel", ""), m.get("channel", "")),
        "date": date,
        "speakers": speakers,
        "thread_line": thread_line,
        "category": category,
        "region": region,
        "tags": tags,
        "entities": entities,
        "hits": _content_hits(d),
        "_raw": d,
    }


def _date_sort_key(date_str):
    try:
        return -int(date_str.replace("-", ""))
    except (ValueError, AttributeError):
        return 0


def _search_blob(*parts):
    """Word-normalized blob: lowercase, no accents/apostrophes, punctuation -> single spaces,
    space-padded so the index JS can prefix-match words with indexOf(' ' + token).
    Must stay in sync with norm() in INDEX_JS."""
    s = unicodedata.normalize("NFKD", " ".join(p for p in parts if p).lower())
    s = re.sub(r"['’]", "", "".join(c for c in s if not unicodedata.combining(c)))
    return " " + re.sub(r"[^a-z0-9]+", " ", s).strip() + " "


def _entity_words(b):
    return " ".join(f'{e["ticker"] or ""} {e["display"]}' for e in b["entities"])


CATS = {"market": "Markets", "dev": "Dev", "life": "Life"}


def _cat_attrs(b):
    return f' data-cat="{b["category"]}"' + (' data-ro="1"' if b["region"] == "ro" else "")


def _cat_mark(b):
    return f'<span class="cat" style="--c:var(--c-{b["category"]})"><i class="dt"></i>{CATS[b["category"]]}</span>'


def _render_chrono_view(briefs):
    rows = "".join(
        f'<tr class="row"{_cat_attrs(b)} data-search="{_search_blob(b["title"], b["channel"], b["speakers"], b["thread_line"], " ".join(b["tags"]), _entity_words(b))}">'
        f'<td class="idx-date">{esc(b["date"])}{_cat_mark(b)}</td>'
        f'<td class="idx-channel" title="{esc(b["channel"])}">{esc(b["channel"])}</td>'
        f'<td class="idx-title"><a href="{BRIEFS}{esc(b["html"])}">{esc(b["title"])}</a></td>'
        f'<td class="idx-thread"><span title="{esc(b["thread_line"])}">{esc(topics(b["thread_line"]) or b["thread_line"])}</span></td></tr>'
        for b in briefs
    ) or '<tr><td colspan="4" class="empty">No briefs found yet.</td></tr>'
    return f"""<table class="idx">
      <thead><tr><th aria-sort="descending"><button>Date</button></th><th><button>Channel</button></th><th><button>Title</button></th><th><button>Threads</button></th></tr></thead>
      <tbody>{rows}</tbody>
    </table><button class="showall" hidden></button>"""


def _render_channel_view(briefs):
    by_channel = {}
    for b in briefs:
        by_channel.setdefault(b["channel"], []).append(b)
    groups = sorted(
        by_channel.items(),
        key=lambda kv: min(_date_sort_key(b["date"]) for b in kv[1]),
    )
    out = []
    for channel, items in groups:
        items = sorted(items, key=lambda b: _date_sort_key(b["date"]))
        search = _search_blob(channel, *(p for b in items for p in (
            b["title"], b["speakers"], b["thread_line"], " ".join(b["tags"]), _entity_words(b))))
        rows = "".join(
            f'<li{_cat_attrs(b)} data-row="{_search_blob(channel, b["title"], b["speakers"], b["thread_line"], " ".join(b["tags"]), _entity_words(b))}"><span class="idx-date">{esc(b["date"])}</span> {_cat_mark(b)} '
            f'<a href="{BRIEFS}{esc(b["html"])}">{esc(b["title"])}</a> '
            f'<span class="idx-thread">{esc(topics(b["thread_line"]) or b["thread_line"])}</span></li>'
            for b in items
        )
        out.append(
            f'<details class="grp" data-search="{search}">'
            f'<summary><b>{esc(channel)}</b><span class="cnt">{len(items)} brief{"s" if len(items) != 1 else ""}</span></summary>'
            f'<div class="grp-body"><ul class="rows">{rows}</ul></div></details>'
        )
    return "".join(out) or '<p class="empty">No briefs found yet.</p>'


# "unknown" = auto-registered and not yet classified; hiding it would make new tickers vanish
TICKER_KINDS = {"company", "fund", "crypto", "commodity", "unknown"}


def _render_dossier_links(cat, group):
    """Links to the dossiers of one group (People, Topics); company dossiers open from their Companies
    row. data-names lets an exact search jump straight to one."""
    rows = [c for c in cat if c[0] == group]
    surnames = [c[2].split()[-1].lower() for c in rows]
    links = []
    for _, key, name, ticker, n in rows:
        names = {_search_blob(x).strip() for x in (name, ticker) if x}
        surname = name.split()[-1]
        if group == "Topics":
            names.add(_search_blob(key.split(":")[1].replace("-", " ")).strip())
        if group == "People" and surnames.count(surname.lower()) == 1:
            names.add(_search_blob(surname).strip())
        links.append(f'<a class="dos" href="{dossier.href(key)}" data-search="{_search_blob(name, ticker)}" '
                     f'data-names="|{"|".join(sorted(names))}|">{esc(name)}<small>{n}</small></a>')
    return f'<div class="dos-list">{"".join(links)}</div>'


def _render_question_links(pages):
    """Question pages listed above the topics; dos-lead lines stay visible during a search."""
    links = "".join(f'<p class="dos-lead"><a href="{esc(p)}">{esc(t)}</a></p>' for t, p in pages)
    return links and f'<p class="dos-lead">Questions answered across the Life and Dev briefs:</p>{links}'


LEADS_LINK = ('<p class="dos-lead"><a href="dossiers/leads.html">Stakes and unnamed companies</a> '
              'What speakers say they back, and companies they describe without naming.</p>')


def _render_entity_view(briefs, pages=()):
    entities = {}  # canonical key (see entities.py) -> {ticker, display, mentions: []}
    for b in briefs:
        for e in b["entities"]:
            if e.get("kind") not in TICKER_KINDS:
                continue  # people/countries/products stay findable via All Briefs search
            slot = entities.setdefault(e["key"], {"key": e["key"], "ticker": e["ticker"], "display": e["display"], "mentions": []})
            slot["mentions"].append({**e, "brief": b})

    ordered = sorted(
        entities.values(),
        key=lambda s: (-len(s["mentions"]), 0 if s["ticker"] else 1, s["display"].lower()),
    )
    out = []
    for s in ordered:
        mentions = sorted(s["mentions"], key=lambda m: _date_sort_key(m["brief"]["date"]))
        search = _search_blob(
            s["ticker"] or "", s["display"],
            " ".join(m["brief"]["title"] for m in mentions),
            " ".join(m["brief"]["channel"] for m in mentions),
        )
        tkr_badge = f'<span class="tkr">{esc(s["ticker"])}</span>' if s["ticker"] else '<span class="tkr none">—</span>'
        items = []
        for m in mentions:
            color = STANCE_COLORS.get(m["color"], STANCE_COLORS["gray"])
            b = m["brief"]
            stance_bits = " · ".join(x for x in [m["stance_label"], m["conviction"]] if x and x != "None")
            items.append(
                f'<li><span class="dot" style="background:{color};"></span>'
                f'<span class="m-date">{esc(b["date"])}</span>'
                f'<span class="m-channel">{esc(b["channel"])}</span>'
                f'<a href="{BRIEFS}{esc(b["html"])}">{esc(b["title"])}</a>'
                + (f'<span class="m-stance">{esc(stance_bits)}</span>' if stance_bits else "")
                + (f'<div class="m-blurb">{emph(m["blurb"], auto=False)}</div>' if m["blurb"] else "")
                + "</li>"
            )
        out.append(
            f'<details class="grp" data-search="{search}" data-key="{_search_blob(s["ticker"] or "", s["display"])}">'
            f'<summary>{tkr_badge}<b>{esc(s["display"])}</b>'
            f'<span class="cnt">{len(mentions)} mention{"s" if len(mentions) != 1 else ""}</span></summary>'
            f'<div class="grp-body">' + (f'<p class="dos-open"><a href="{dossier.href(s["key"])}">Open the dossier &rarr;</a></p>' if s["key"] in pages else "")
            + f'<ul class="mentions">{"".join(items)}</ul></div></details>'
        )
    return "".join(out) or '<p class="empty">No companies or tickers extracted yet.</p>'


def _content_hits_payload(briefs):
    """Compact JSON payload for the Quotes & Takes view. Brief fields are stored once in "b"
    ([date, channel, title, link, speakers]) and each of the ~25k hits in "x" points at its brief
    by index: [brief_idx, theme anchor or "", type, text, cite]. The search blobs are built in the
    browser on first search (getData in INDEX_JS), not shipped: that halves the payload."""
    out_b, out_x = [], []
    for i, b in enumerate(briefs):
        out_b.append([b["date"], esc(b["channel"]), esc(b["title"]), BRIEFS + esc(b["html"]), esc(b["speakers"])])
        for h in b["hits"]:
            out_x.append([i, h["theme_id"] or "", esc(h["type"]), esc(h["text"]), esc(h["cite"])])
    return json.dumps({"b": out_b, "x": out_x}, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")


INDEX_JS = SCROLL_JS + """
(function(){
  var q = document.getElementById('q');
  var tabs = document.querySelectorAll('.tab[data-view]');
  var LIMIT = 300;
  // must stay in sync with _search_blob() in generate.py
  function norm(s){
    return (s || '').toLowerCase().normalize('NFKD').replace(/[\\u0300-\\u036f]/g, '')
      .replace(/['\\u2019]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
  }
  // word-prefix match; "metas"/"meta's"/"bitcoins" also match the bare word
  function has(blob, t){
    return blob.indexOf(' ' + t) !== -1 ||
      (t.length > 3 && t.charAt(t.length - 1) === 's' && blob.indexOf(' ' + t.slice(0, -1) + ' ') !== -1);
  }
  var CAP = 50;
  function hasAll(blob, toks){ for (var i = 0; i < toks.length; i++) if (!has(blob, toks[i])) return false; return true; }
  var data = null, failed = false;
  function unesc(s){ return s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&'); }
  function blob(){ return ' ' + norm(unesc([].join.call(arguments, ' '))) + ' '; }
  function getData(){
    return data || {b: [], x: []};
  }
  // ~5 MB quote index lives in its own file so it never blocks first paint; searches re-run once it lands
  fetch('search-hits.json').then(function(r){ return r.json(); }).then(function(d){
    d.b.forEach(function(b){ b[5] = blob(b[2], b[1], b[4]); });
    d.x.forEach(function(h){ h[5] = blob(h[2], h[3], h[4]); });
    data = d;
    apply();
    if (pending){ place(pending); pending = null; }
  }).catch(function(){ failed = true; apply(); });
  function reEsc(s){ return s.replace(/[.*+?^${}()|[\\]\\\\]/g, '\\\\$&'); }
  function highlight(html, toks){
    if (!toks.length) return html;
    var re = new RegExp('(^|[^a-z0-9&#])(' + toks.map(reEsc).join('|') + ')', 'gi');
    return html.split(/(<[^>]*>)/).map(function(part){
      return part.charAt(0) === '<' ? part : part.replace(re, '$1<mark>$2</mark>');
    }).join('');
  }

  // Quotes & Takes: every word must appear in the quote or its brief; quotes that
  // contain all the words themselves rank first, newest first within a tier.
  function findHits(toks){
    var d = getData(), out = [];
    d.x.forEach(function(h, i){
      var b = d.b[h[0]], inText = 0;
      for (var k = 0; k < toks.length; k++){
        if (has(h[5], toks[k])) inText++;
        else if (!has(b[5], toks[k])) return;
      }
      out.push({h: h, b: b, score: inText, i: i});
    });
    out.sort(function(a, z){ return (z.score - a.score) || (a.i - z.i); });
    return out;
  }
  function renderHits(hits, toks){
    var mount = document.getElementById('hits-mount');
    if (!data){ mount.innerHTML = '<p class="empty">' + (failed ? 'Quotes could not be loaded. Reload the page to try again.' : 'Loading quotes\\u2026') + '</p>'; return; }
    var lead = '';
    if (!toks.length){  // no search: the newest quotes and takes, at most two per brief
      var per = {}; hits = [];
      for (var i = 0; i < data.x.length && hits.length < 24; i++){
        var x = data.x[i];
        if ((x[2] === 'Quote' || x[2] === 'Hot take') && (per[x[0]] = (per[x[0]] || 0) + 1) <= 2) hits.push({h: x, b: data.b[x[0]]});
      }
      lead = '<p class="dos-lead">Newest quotes and takes. Search to look through all of them.</p>';
    }
    if (!hits.length){ mount.innerHTML = '<p class="empty">No matches.</p>'; return; }
    var html = hits.slice(0, LIMIT).map(function(m){
      var h = m.h, b = m.b, href = b[3] + (h[1] ? '#' + h[1] : '');
      return '<div class="hitrow"><span class="htype">' + h[2] + '</span><div class="hit-body">'
        + '<div class="hit-text">' + highlight(h[3].replace(/\\*\\*(.+?)\\*\\*/g, '<b>$1</b>'), toks) + (h[4] ? ' <span class="hit-cite">' + highlight(h[4], toks) + '</span>' : '') + '</div>'
        + '<div class="hit-meta"><span class="m-date">' + b[0] + '</span><span class="m-channel">' + b[1] + '</span>'
        + '<a href="' + href + '">' + b[2] + '</a></div></div></div>';
    }).join('');
    if (hits.length > LIMIT){
      var more = hits.length - LIMIT;
      html += '<p class="hit-more">' + more + ' more match' + (more === 1 ? '' : 'es') + ' \\u2014 add a word to narrow further.</p>';
    }
    mount.innerHTML = lead + html;
  }

  // Row/group views. On By Company / Ticker, groups whose name/ticker matches one of the
  // words win: if any exist, groups that only matched via a brief title or channel are hidden.
  function hasAny(blob, toks){ for (var i = 0; i < toks.length; i++) if (has(blob, toks[i])) return true; return false; }
  // the category filter and the search combine; rows without data-cat (companies, people...) ignore it
  var cat = 'all', mode = 'chrono';
  function inCat(el, c){ return c === 'all' || (c === 'ro' ? !!el.dataset.ro : el.dataset.cat === c); }
  function filterView(view, toks){
    var els = view.querySelectorAll('[data-search]'), n = 0;
    var isPrimary = function(el){ return hasAny(el.dataset.key, toks) && hasAll(el.dataset.search + el.dataset.key, toks); };
    var primary = view.id === 'view-entity' && toks.length && Array.prototype.some.call(els, isPrimary);
    els.forEach(function(el){
      var hit = !toks.length || (primary ? isPrimary(el) : hasAll(el.dataset.search, toks));
      if (el.dataset.cat && !inCat(el, cat)) hit = false;
      var rows = el.querySelectorAll('[data-row]'), shown = 0;
      rows.forEach(function(li){ li.hidden = !inCat(li, cat) || (toks.length > 0 && !hasAll(li.dataset.row, toks)); if (!li.hidden) shown++; });
      if (rows.length && !shown) hit = false;
      el.hidden = !hit;
      if (hit) n++;
      var cnt = rows.length && el.querySelector('.cnt');
      if (cnt){ cnt.dataset.all = cnt.dataset.all || cnt.textContent; cnt.textContent = shown < rows.length ? shown + ' of ' + cnt.dataset.all : cnt.dataset.all; }
      if (el.tagName === 'DETAILS'){  // a search opens and closes groups; without one, what the reader opened stays open
        if (toks.length){ el.open = hit && n <= 5; el.dataset.auto = '1'; }
        else if (el.dataset.auto){ el.open = false; delete el.dataset.auto; }
      }
    });
    var empty = view.querySelector('.noresults');
    if (!empty){ empty = document.createElement('p'); empty.className = 'noresults'; empty.textContent = 'No matches here.'; view.prepend(empty); }
    empty.style.display = toks.length && !n ? 'block' : 'none';
    return n;
  }

  var LABELS = {}, ALIAS = {dossiers: 'people', channel: 'chrono', dev: 'chrono', life: 'chrono', ro: 'chrono', market: 'chrono'};
  tabs.forEach(function(t){ LABELS[t.dataset.view] = t.dataset.label; });
  var active = 'chrono', nav = document.querySelector('.sec-nav');
  var fbtns = document.querySelectorAll('[data-catf]'), mbtns = document.querySelectorAll('[data-mode]');
  function put(el, n, searching){ var s = el.querySelector('small'); s.textContent = !searching ? s.dataset.all : n === null ? '\\u2026' : n > 999 ? '999+' : n; el.classList.toggle('zero', searching && n === 0); }
  function shown(){ return active === 'chrono' ? mode : active; }
  function safe(){ return '\\u201c' + q.value.trim().replace(/[&<>"]/g, function(c){ return '&#' + c.charCodeAt(0) + ';'; }) + '\\u201d'; }
  function apply(){
    var qv = norm(q.value), toks = qv ? qv.split(' ') : [], on = toks.length > 0, counts = {};
    nav.classList.toggle('q', on); document.querySelector('.r2').classList.toggle('q', on);
    tabs.forEach(function(tab){
      var v = tab.dataset.view, n;
      if (v === 'content'){ var h = on ? findHits(toks) : []; if (active === v) renderHits(h, toks); n = data ? h.length : null; }
      else n = filterView(document.getElementById('view-' + v), toks);
      counts[v] = n; put(tab, n, on);
    });
    filterView(document.getElementById('view-channel'), toks);
    var trs = Array.prototype.slice.call(document.querySelectorAll('#view-chrono tr.row'));
    var m = trs.filter(function(r){ return !on || hasAll(r.dataset.search, toks); });
    fbtns.forEach(function(b){ put(b, m.filter(function(r){ return inCat(r, b.dataset.catf); }).length, on);
      b.setAttribute('aria-pressed', b.dataset.catf === cat); });
    mbtns.forEach(function(b){ b.setAttribute('aria-pressed', b.dataset.mode === mode); });
    // empty: offer the way out
    var msg = document.querySelector('#view-' + shown() + ' .noresults');
    if (msg && on && !counts[active]){
      var best = Object.keys(counts).sort(function(a, z){ return counts[z] - counts[a]; })[0], h = 'No matches for ' + safe();
      if (active === 'chrono' && cat !== 'all' && m.length) h += ' in this filter. <button class="jump" data-c="all">' + m.length + ' in all briefs \\u2192</button>';
      else if (counts[best]) h += ' here. <button class="jump" data-v="' + best + '">' + counts[best] + ' in ' + LABELS[best] + ' \\u2192</button>';
      else h += ' anywhere. <button class="jump clearq">Clear search</button>';
      msg.innerHTML = h;
    }
    // exact company, ticker, person or topic
    var card = document.getElementById('tkcard'), ent = null;
    if (qv) document.querySelectorAll('#view-entity details[data-key]').forEach(function(d){
      var t = d.querySelector('.tkr'), b = d.querySelector('summary b');
      if (!ent && ((t && norm(t.textContent) === qv) || norm(b.textContent) === qv)) ent = d;
    });
    var dos = qv && document.querySelector('.dos[data-names*="|' + qv + '|"]'), eh = ent && ent.querySelector('.dos-open a');
    // not needed when the match itself is already on screen in People, Topics or Companies
    card.hidden = !(dos || ent) || (dos && dos.closest('.view').id === 'view-' + active) || (active === 'entity' && !eh);
    if (dos || ent) card.innerHTML = (ent ? ent.querySelector('summary').innerHTML : '<b>' + dos.firstChild.textContent + '</b><span class="cnt">' + dos.querySelector('small').textContent + ' briefs</span>')
      + (dos || eh ? '<a class="dos-go" href="' + (dos || eh).getAttribute('href') + '">Open dossier \\u2192</a>' : '<button class="jump" data-v="entity">Open in Companies \\u2192</button>');
    // table: best titles first while searching, newest 50 otherwise; the cap counts visible rows only
    var t = document.querySelector('table.idx'), body = t.tBodies[0];
    var terms = qv ? [qv].concat(ent ? [norm(ent.querySelector('summary b').textContent)] : []) : [];
    if (terms.length || t.dataset.ranked){
      var top = function(r){ var x = norm(r.cells[2].textContent); return terms.some(function(w){ return x.indexOf(w) >= 0; }) ? 0 : 1; };
      trs.sort(function(a, z){ return (top(a) - top(z)) || z.cells[0].textContent.slice(0,10).localeCompare(a.cells[0].textContent.slice(0,10)); }).forEach(function(r){ body.appendChild(r); });
      t.dataset.ranked = terms.length ? '1' : '';
    }
    var vis = trs.filter(function(r){ return !r.hidden; }), cap = !on && !t.dataset.all && vis.length > CAP;
    if (cap) vis.slice(CAP).forEach(function(r){ r.hidden = true; });
    var sa = document.querySelector('.showall'); sa.hidden = !cap; t.hidden = !vis.length; sa.textContent = 'Show all ' + vis.length + ' briefs';
    document.getElementById('qstatus').textContent = on ? counts[active] + ' matches in ' + LABELS[active] : '';
    history.replaceState(history.state, '', url());
  }
  function url(){
    var hash = active !== 'chrono' ? active : [cat === 'all' ? '' : cat, mode === 'channel' ? mode : ''].filter(Boolean).join('+') || 'chrono';
    return location.pathname + (q.value.trim() ? '?q=' + encodeURIComponent(q.value.trim()) : '') + '#' + hash;
  }
  // Back and Forward: every section, filter and new search is a history entry that remembers its scroll and open groups
  var table = document.querySelector('table.idx'), groups = Array.prototype.slice.call(document.querySelectorAll('.view details')), pending = null, saver;
  history.scrollRestoration = 'manual';
  function keep(){
    clearTimeout(saver);
    if (pending) return;
    history.replaceState({y: window.scrollY, all: table.dataset.all || '', open: groups.map(function(d, i){ return d.open ? i : -1; }).filter(function(i){ return i >= 0; })}, '');
  }
  function keepSoon(){ clearTimeout(saver); saver = setTimeout(keep, 200); }
  function place(st){
    groups.forEach(function(d, i){ d.open = st.open.indexOf(i) >= 0; });
    window.scrollTo({top: st.y, behavior: 'instant'});
  }
  function read(){  // the address decides what is shown
    var st = history.state;
    cat = 'all'; mode = 'chrono'; active = 'chrono';
    decodeURIComponent(location.hash.slice(1)).split('+').forEach(select);
    select(active);
    q.value = new URLSearchParams(location.search).get('q') || '';
    if (st) table.dataset.all = st.all;
    apply();
    if (st){ place(st); pending = active === 'content' && !data && !failed ? st : null; }
    else window.scrollTo({top: 0, behavior: 'instant'});
  }
  function push(){ if (url() !== location.pathname + location.search + location.hash) history.pushState(null, '', url()); }
  window.addEventListener('popstate', read);
  window.addEventListener('scroll', keepSoon, {passive: true});
  document.addEventListener('toggle', keepSoon, true);
  window.addEventListener('pagehide', keep);
  ['wheel', 'touchmove'].forEach(function(e){ window.addEventListener(e, function(){ pending = null; }, {passive: true}); });
  function select(v){
    if (['dev','life','ro','market'].indexOf(v) >= 0) cat = v;
    if (v === 'channel') mode = 'channel';
    v = ALIAS[v] || v;
    if (!LABELS[v]) return;
    active = v;
    tabs.forEach(function(t){ if (t.dataset.view === v) t.setAttribute('aria-current', 'page'); else t.removeAttribute('aria-current'); });
    document.querySelectorAll('.view').forEach(function(el){ el.classList.toggle('active', el.id === 'view-' + shown()); });
    document.querySelector('.r2').hidden = v !== 'chrono';
  }
  function go(v, c, m){ keep(); pending = null; cat = c || cat; mode = m || mode; select(v); push(); apply(); window.scrollTo({top: 0, behavior: 'instant'}); }
  tabs.forEach(function(t){ t.addEventListener('click', function(){ go(t.dataset.view); }); });
  fbtns.forEach(function(b){ b.addEventListener('click', function(){ go('chrono', b.dataset.catf); }); });
  mbtns.forEach(function(b){ b.addEventListener('click', function(){ go('chrono', null, b.dataset.mode); }); });
  document.querySelector('.showall').addEventListener('click', function(){ document.querySelector('table.idx').dataset.all = '1'; apply(); });
  var timer; q.addEventListener('input', function(){ clearTimeout(timer); timer = setTimeout(function(){
    if (q.value.trim() && !new URLSearchParams(location.search).get('q')){ keep(); push(); }  // Back leaves the search
    pending = null; apply(); window.scrollTo({top: 0, behavior: 'instant'}); }, 90); });
  document.addEventListener('click', function(e){
    var j = e.target.closest('.jump'); if (!j) return;
    if (j.classList.contains('clearq')){ q.value = ''; apply(); q.focus(); }
    else if (j.dataset.c) go('chrono', j.dataset.c);
    else go(j.dataset.v);
  });
  document.addEventListener('keydown', function(e){
    if (e.key === '/' && document.activeElement !== q){ e.preventDefault(); q.focus(); q.select(); }
    else if (e.key === 'Escape' && document.activeElement === q){ q.value = ''; apply(); }
  });
  document.querySelectorAll('table.idx th').forEach(function(th, col, ths){
    th.querySelector('button').addEventListener('click', function(){
      var dir = th.getAttribute('aria-sort') === 'ascending' ? -1 : 1, body = document.querySelector('table.idx').tBodies[0];
      ths.forEach(function(o){ o.removeAttribute('aria-sort'); }); th.setAttribute('aria-sort', dir === 1 ? 'ascending' : 'descending');
      var x = function(r, c){ return c ? r.cells[c].textContent : r.cells[0].textContent.slice(0,10); };
      Array.prototype.slice.call(body.rows).sort(function(a, z){ return dir * x(a, col).localeCompare(x(z, col)) || x(z, 0).localeCompare(x(a, 0)); }).forEach(function(r){ body.appendChild(r); });
      apply();
    });
  });
  // old links (#dev, #life, #ro, #channel, #dossiers) still land in the right place
  read();
  awayOnScroll(document.querySelector('.bar'), 160, true);
})();
"""


def _canonicalize_entities(briefs):
    """Resolve every entity string (names, claim entities/speakers, relation endpoints) through
    the kb/entities.json registry, then rewrite each mention's display/ticker from it and add
    its permanent "key". Claims and relations go first so a ticker written there reaches the
    index in the same run. Speakers go last: a one-word `who` like "Stifel" that the brief also
    names resolves to that firm instead of being scoped to the channel as an unknown first name."""
    reg = Registry()
    for b in briefs:
        claims = b["_raw"].get("claims") or []
        for c in claims:
            reg.resolve_list(c.get("entity"))
        for x in b["_raw"].get("relations") or []:
            reg.resolve_list(x.get("from"))
            reg.resolve_list(x.get("to"))
        for e in b["entities"]:
            e["key"] = reg.resolve(e["raw"])
        for c in claims:
            reg.resolve_who(c.get("who"), b["speakers"], b["channel"])
        for e in b["entities"]:
            e["who_keys"] = reg.resolve_who(e.get("who"), b["speakers"], b["channel"])[0]
    for b in briefs:
        for e in b["entities"]:
            ent = reg.get(e["key"])
            e["display"], e["ticker"], e["kind"] = ent["name"], ent.get("ticker"), ent.get("kind")
    return reg


def build_index():
    briefs = [b for b in (_load_brief(p) for p in sorted(glob.glob(os.path.join("research-data", "*", "*.json")))) if b]
    briefs.sort(key=lambda b: _date_sort_key(b["date"]))
    reg = _canonicalize_entities(briefs)
    kb_warnings = build_kb(briefs, reg, stances=STANCES)
    con = dossier.connect()
    cat = dossier.build_all(con)
    questions = question.build_all(con)
    ai_count, ai_page = ai_playbook.build_all(con)
    question_matches = question.candidates(con)
    con.close()
    memos = [(f'{m.get("week") or m["month"]} · {m.get("title") or "memo"}', p[:-5] + ".html")
             for m, p in ((json.load(open(p, encoding="utf-8")), p) for p in memo.newest_first())
             if os.path.exists(p[:-5] + ".html")]

    n_cat = {c: sum(b["category"] == c for b in briefs) for c in CATS}
    n_ro = sum(b["region"] == "ro" for b in briefs)
    hit_count = sum(len(b["hits"]) for b in briefs)

    signals_html = signals.render(signals.compute(KB_PATH), memos)
    entity_html = _render_entity_view(briefs, {c[1] for c in cat})
    small = lambda n, short=None: f'<small data-all="{short or n}">{short or n}</small>'
    nav = "".join(
        f'<button class="tab" data-view="{v}" data-label="{label}"{" aria-current=page" if v == "chrono" else ""}>{label}{small(n, short)}</button>'
        for v, label, n, short in (
            ("chrono", "Briefs", len(briefs), None),
            ("entity", "Companies", entity_html.count('<details class="grp"'), None),
            ("people", "People", sum(c[0] == "People" for c in cat), None),
            ("topics", "Topics", sum(c[0] == "Topics" for c in cat), None),
            ("signals", "Signals", signals_html.count('<details class="grp"'), None),
            ("content", "Quotes", hit_count, f"{hit_count // 1000}k" if hit_count > 999 else None)))
    filters = f'<button data-catf="all" aria-pressed="true">All {small(len(briefs))}</button>' + "".join(
        f'<button data-catf="{c}"><i class="dt" style="--c:var(--c-{c})"></i>{label} {small(n_cat[c])}</button>' for c, label in CATS.items())

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<script>(function(){{var d=document.documentElement,t,m=matchMedia('(prefers-color-scheme: dark)');try{{t=localStorage.getItem('theme')}}catch(e){{}}function a(){{d.classList.toggle('dark',t?t==='dark':m.matches)}}a();m.addEventListener('change',function(){{if(!t)a()}});window.toggleTheme=function(){{t=d.classList.contains('dark')?'light':'dark';try{{localStorage.setItem('theme',t)}}catch(e){{}}a()}}}})();</script>
<title>{SITE_NAME} — YouTube Research Briefs</title>
{social_meta("YouTube Research Briefs", f"{len(briefs)} theme-grouped briefs on markets, AI and the people building them: tickers, quotes and takes.")}
<style>{INDEX_CSS}</style>
{ANALYTICS}
</head>
<body>
<div class="page">
  <header class="bar">
    <div class="r1">
      <h1>{SITE_NAME}</h1>
      <nav class="sec-nav" aria-label="Sections">{nav}</nav>
      <div class="sb"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/></svg><input id="q" type="search" placeholder="Search" aria-label="Search briefs, companies, people and quotes" autocomplete="off"></div>
      <button class="theme-toggle" onclick="toggleTheme()" aria-label="Toggle light/dark mode" title="Toggle light/dark mode"><svg class="moon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="sun" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
    </div>
    <div class="r2" role="group" aria-label="Filter briefs">{filters}<button class="rg" data-catf="ro" aria-label="Romania"><span class="w">Romania</span><span class="n">RO</span> {small(n_ro)}</button>
      <span class="seg"><button data-mode="chrono" aria-pressed="true" aria-label="List" title="List"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg><span class="w">List</span></button><button data-mode="channel" aria-label="Group by channel" title="Group by channel"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 5h16M8 10h12M4 15h16M8 20h12"/></svg><span class="w">Channels</span></button></span>
    </div>
  </header>
  <p id="qstatus" class="sr-only" aria-live="polite"></p>
  <div class="inner">
    <div id="tkcard" hidden></div>
    <div id="view-chrono" class="view active">{_render_chrono_view(briefs)}</div>
    <div id="view-channel" class="view">{_render_channel_view(briefs)}</div>
    <div id="view-entity" class="view">{LEADS_LINK}{entity_html}</div>
    <div id="view-people" class="view">{_render_dossier_links(cat, "People")}</div>
    <div id="view-topics" class="view"><p class="dos-lead"><a href="{esc(ai_page)}">AI Playbook</a> {ai_count} tools, workflows, prompts and tips for using AI.</p>{_render_question_links(questions)}{_render_dossier_links(cat, "Topics")}</div>
    <div id="view-signals" class="view">{signals_html}</div>
    <div id="view-content" class="view"><div id="hits-mount"></div></div>
  </div>
  {DISCLAIMER}
</div>
<script>{INDEX_JS}</script>
</body>
</html>"""
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    with open("search-hits.json", "w", encoding="utf-8") as f:
        f.write(_content_hits_payload(briefs))

    manifest = {
        "generated_from": "youtube-research-brief generate.py --reindex",
        "briefs": [{k: v for k, v in b.items() if k not in ("entities", "hits", "_raw")} | {
            "entities": [{"key": e["key"], "ticker": e["ticker"], "display": e["display"], "stance": e["stance_label"],
                          "conviction": e["conviction"], "horizon": e.get("horizon"), "color": e["color"]}
                         for e in b["entities"]]
        } for b in briefs],
    }
    with open("library.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
    write_sitemap()

    for w in reg.summary_warnings() + kb_warnings:
        print(f"warning: {w}")
    for m in question_matches:
        print(f"question match: {m}")
    if memo.is_due():
        print(f"memo due: weekly memo for {memo.week_key()} — see SKILL.md 'Weekly memo'")
    if memo.month_due():
        print(f"memo due: monthly memo for {memo.month_due()} — see ref/weekly-memo.md 'Monthly memo'")
    if reg.save():
        print(f"Updated {reg.path} (new entities/aliases — commit it with the brief)")

    return "index.html"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)

    if sys.argv[1] in ("--reindex", "--index"):
        print(f"Wrote {build_index()}")
        return

    data_path = sys.argv[1]
    data = load_data(data_path)

    channel_slug = slugify(data.META["channel"])
    date_slug = slugify(data.META["date"])
    title_slug = slugify(data.META["title"])
    base = f"{channel_slug}_{date_slug}_{title_slug}"

    os.makedirs(BRIEFS, exist_ok=True)
    html_path = f"{BRIEFS}{base}.html"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(build_html(data))

    data_dir = os.path.join("research-data", base)
    os.makedirs(data_dir, exist_ok=True)
    json_path = os.path.join(data_dir, f"{base}.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(build_json(data), f, indent=1, ensure_ascii=False)

    data_copy_path = os.path.join(data_dir, f"{base}_data.py")
    if os.path.abspath(data_path) != os.path.abspath(data_copy_path):
        shutil.copyfile(data_path, data_copy_path)

    print(f"Wrote {html_path}")
    print(f"Wrote {json_path}")
    print(f"Archived data file to {data_copy_path}")
    print(f"Wrote {build_index()}")


if __name__ == "__main__":
    main()
