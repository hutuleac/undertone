"""AI Playbook: a brief's own cards replace its backfill, and every backfill card points at a real theme."""
import glob
import json
import os

import ai_playbook as ap

own = {"aaaaaaaaaaa": [{"ai": "coding", "name": "new"}]}
backfill = {"_doc": "x", "aaaaaaaaaaa": [{"ai": "coding", "name": "old"}], "bbbbbbbbbbb": [{"ai": "agents", "name": "kept"}]}
assert sorted(c["name"] for _, c in ap.merge(backfill, own)) == ["kept", "new"]

themes = {}
for path in glob.glob(os.path.join("research-data", "*", "*.json")):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    m = ap.VIDEO_ID.search((d.get("meta") or {}).get("video_url") or "")
    if m:
        themes[m.group(1)] = {t.get("id") for t in d.get("themes") or []}
if os.path.exists(ap.BACKFILL):
    with open(ap.BACKFILL, encoding="utf-8") as f:
        real = json.load(f)
    for vid, c in ap.merge(real, {}):
        assert vid in themes and (not c.get("theme") or c["theme"] in themes[vid]), (vid, c["name"])
        assert c["ai"] in ap.AREAS and c.get("kind", "workflow") in ap.KINDS and c["name"], (vid, c["name"])
print("ai playbook ok")
