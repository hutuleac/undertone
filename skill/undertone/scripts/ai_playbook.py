"""AI Playbook page (dossiers/ai-playbook.html): every AI method, prompt, tip and tool in the library.

Cards come from PLAYBOOK rows with an `ai` area in each brief, plus kb/ai_playbook.json for briefs written
before that field existed. A brief with its own `ai` rows ignores its backfill. Rebuilt by every generate.py run.
"""
import datetime as dt
import glob
import json
import os
import re

import dossier
import question

BACKFILL = os.path.join("kb", "ai_playbook.json")
AREAS = {"coding": "Coding", "agents": "Agents", "research": "Research", "writing": "Writing",
         "business": "Business", "everyday": "Everyday"}
KINDS = {"workflow": "Workflow", "prompt": "Prompt", "tip": "Tip", "tool": "Tool"}
VIDEO_ID = re.compile(r"(?:youtu\.be/|v=|live/|shorts/)([\w-]{11})")


def own_cards():
    """{video id: [cards]} from the briefs' own PLAYBOOK rows that carry an `ai` area."""
    out = {}
    for path in sorted(glob.glob(os.path.join("research-data", "*", "*.json"))):
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        rows = [p for p in d.get("playbook") or [] if p.get("ai")]
        m = VIDEO_ID.search((d.get("meta") or {}).get("video_url") or "") if rows else None
        if m:
            out[m.group(1)] = rows
    return out


def merge(backfill, own):
    """[(video id, card)]; a brief's own cards replace its backfill."""
    both = {**{k: v for k, v in backfill.items() if not k.startswith("_")}, **own}
    return [(vid, c) for vid, rows in both.items() for c in rows]


def cards(db):
    """[(brief row, card)], newest first."""
    backfill = {}
    if os.path.exists(BACKFILL):
        with open(BACKFILL, encoding="utf-8") as f:
            backfill = json.load(f)
    out = []
    for vid, c in merge(backfill, own_cards()):
        theme = c.get("theme")
        row = (question.brief(db, f"{vid}#{theme}") if theme else
               db.execute("SELECT *, NULL AS theme_id FROM briefs WHERE id = ?", (vid,)).fetchone())
        if not row or c.get("ai") not in AREAS or c.get("kind", "workflow") not in KINDS:
            print(f"warning: ai playbook card '{c.get('name')}' ({vid}#{theme}) has no such theme, area or kind")
            continue
        out.append((row, c))
    return sorted(out, key=lambda x: (x[0]["date"], x[1]["name"]), reverse=True)


def card_html(row, c, esc):
    kind = c.get("kind", "workflow")
    month = dt.date.fromisoformat(row["date"][:10]).strftime("%b %Y")
    meta = " · ".join(filter(None, [AREAS[c["ai"]], KINDS[kind], c.get("tool"), month]))
    what = f'<p>{esc(c["what"])}</p>' if c.get("what") else ""
    steps = f'<ol>{"".join(f"<li>{esc(s)}</li>" for s in c["steps"])}</ol>' if c.get("steps") else ""
    by = " · ".join(filter(None, [c.get("who"), row["channel"]]))
    return (f'<details class="ap" data-a="{c["ai"]}" data-k="{kind}" data-t="{1 if c.get("tool") else 0}"><summary><b>{esc(c["name"])}</b>'
            f'<small>{esc(meta)}</small></summary><div class="ap-body">{what}{steps}'
            f'<p class="ap-src">{esc(by)} · <a href="{esc(dossier.link(row))}">From the brief &rarr;</a></p></div></details>')


def _chips(group, labels, used):
    return f'<div class="ap-chips" data-g="{group}">' + "".join(
        f'<button type="button" data-v="{k}" aria-pressed="{str(not k).lower()}">{v}</button>'
        for k, v in [("", "All"), *((k, "Names a tool" if k == "tool" else v) for k, v in labels.items() if k in used or k == "tool")]) + "</div>"


def build_all(db):
    """Writes the page; returns (card count, href)."""
    import generate as g
    import memo
    found = cards(db)
    body = ('<div class="ap-bar"><input type="search" id="ap-q" placeholder="Search tools, tasks, people…" aria-label="Search the playbook">'
            + _chips("a", AREAS, {c["ai"] for _, c in found}) + _chips("k", KINDS, {c.get("kind", "workflow") for _, c in found})
            + '<p id="ap-n" role="status"></p></div>'
            + "".join(card_html(r, c, g.esc) for r, c in found))
    html = memo._page("AI Playbook", "Tools, workflows and prompts",
                      f'{len(found)} cards from {len({r["id"] for r, _ in found})} briefs, newest first',
                      [("Tap a card for the steps. Quotation marks are the speaker's own words.", "What to try", body)])
    html = html.replace("</style>", CSS + "</style>", 1).replace("</body>", f"<script>{JS}</script>\n</body>", 1)
    return len(found), dossier.write("ai-playbook", html, "topics")


CSS = """
.ap-bar{margin:14px 0 6px;}
.ap-bar input{width:100%;max-width:520px;font:inherit;font-size:17.5px;padding:10px 14px;border:1px solid var(--line);border-radius:10px;background:transparent;color:inherit;}
.ap-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;}
.ap-chips button{font:inherit;font-size:15.5px;padding:6px 14px;border:1px solid var(--line);border-radius:99px;background:transparent;color:inherit;cursor:pointer;}
.ap-chips button[aria-pressed=true]{background:var(--brand);border-color:var(--brand);color:#fff;}
html.dark .ap-chips button[aria-pressed=true]{color:#1c1a17;}
#ap-n{font-size:14.5px;color:var(--muted);margin:10px 0 0;}
.ap{border-top:1px solid var(--line);}
.ap summary{cursor:pointer;padding:13px 0;line-height:1.45;}
.ap summary b{font-weight:600;}
.ap summary small{display:block;font-size:14.5px;color:var(--muted);}
.ap-body{padding:0 0 16px 18px;font-size:16.5px;line-height:1.55;max-width:75ch;}
.ap-body p{margin:0 0 8px;}.ap-body ol{margin:0 0 10px;padding-left:20px;}.ap-body li{margin-bottom:4px;}
.ap-src{font-size:14.5px;color:var(--muted);}.ap-src a{color:var(--brand);text-underline-offset:3px;}
"""

# Filters stay out of the address and history: NAV_JS relies on both for its Back link.
JS = """(function(){var q=document.getElementById('ap-q'),n=document.getElementById('ap-n'),on={a:'',k:''},
items=[].slice.call(document.querySelectorAll('details.ap'));
function apply(){var words=q.value.toLowerCase().split(/\\s+/).filter(Boolean),shown=0;items.forEach(function(e){
var t=e.textContent.toLowerCase(),ok=(!on.a||e.dataset.a===on.a)&&(!on.k||(on.k==='tool'?e.dataset.t==='1':e.dataset.k===on.k))&&words.every(function(w){return t.indexOf(w)>=0});
e.hidden=!ok;if(ok)shown++});n.textContent=shown===items.length?'':shown+' of '+items.length}
q.addEventListener('input',apply);[].forEach.call(document.querySelectorAll('.ap-chips'),function(g){g.addEventListener('click',function(ev){
var b=ev.target.closest('button');if(!b)return;on[g.dataset.g]=b.dataset.v;
[].forEach.call(g.children,function(x){x.setAttribute('aria-pressed',x===b)});apply()})})})();"""
