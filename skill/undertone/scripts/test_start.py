#!/usr/bin/env python3
"""Captions must be the speaker's own words: the original language's track, never a dub or a translation.
On a dubbed video yt-dlp's plain `en` is the last dub translated back to English (Seth Godin, 2026-12-31)."""
import os
import tempfile
from types import SimpleNamespace

import start


def fetch(language, tracks, api=()):
    """Run fetch_captions against a fake YouTube that has `tracks` (yt-dlp) and `api` (transcript API)."""
    with tempfile.TemporaryDirectory() as out:
        def run(cmd, **kw):
            if cmd[0] == "yt-dlp":
                code = cmd[cmd.index("--sub-lang") + 1]
                name, found = f"vid.{code}.srt", code in tracks
            else:
                code = cmd[-1]
                name, found = f"vid.{code}.srt", code in api
            if found:
                with open(os.path.join(out, name), "w") as f:
                    f.write(f"{cmd[0] == 'yt-dlp' and 'yt-dlp' or 'api'}:{code}")
            return SimpleNamespace(stdout="", stderr="", returncode=0)
        srt = start.fetch_captions("vid", "url", out, language, run)
        return srt and (os.path.basename(srt), open(srt).read())


# English video with dubs: every dub also has an -orig track, and plain `en` is a translation
assert fetch("en-US", {"en", "en-orig", "fr-orig", "es-orig"}) == ("vid.en.srt", "yt-dlp:en-orig")
# normal English video
assert fetch("en", {"en", "en-orig"}) == ("vid.en.srt", "yt-dlp:en-orig")
# Romanian video with an English dub: en-orig exists but is the dub
assert fetch("ro", {"en", "en-orig", "ro", "ro-orig"}) == ("vid.ro.srt", "yt-dlp:ro-orig")
# original track refused (429): the transcript API, never the plain `en` track
assert fetch("en-US", {"en", "es-orig"}, api={"en"}) == ("vid.en.srt", "api:en")
assert fetch("en-US", {"en", "es-orig"}) is None
# metadata unavailable: assume English
assert fetch("NA", {"en", "en-orig"}) == ("vid.en.srt", "yt-dlp:en-orig")
assert fetch("", {"en", "en-orig"}) == ("vid.en.srt", "yt-dlp:en-orig")
print("start.py: caption track choice ok")
