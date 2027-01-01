#!/usr/bin/env python3
"""
start.py — one call from URL to cleaned transcript.

    python3 start.py <url|video_id> [outdir]      # outdir defaults to cwd (use the scratchpad)

0. Fast-forwards the repo from GitHub (warns and goes on if it can't).
1. Duplicate check: exits 3 if research-data/ already holds this video id.
2. Metadata via yt-dlp --print (title|channel|date), best effort.
3. Transcript: the original language's auto-captions (never a dub or a translation), falling back to
   fetch_transcript_api.py on 429 / failure.
4. Cleans to <id>.<lang>.txt; clean_transcript.py flags sponsor-looking paragraphs and a cut-off ending.

Read the printed .txt path; nothing is deleted from it (flags are for you to skip, not removed).
"""
import glob
import os
import re
import subprocess
import sys

from enrich import lead_spots

HERE = os.path.dirname(os.path.realpath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))  # skill/undertone/scripts -> repo root


def video_id(arg):
    m = re.search(r"(?:v=|youtu\.be/|shorts/|live/)([\w-]{11})", arg) or re.fullmatch(r"([\w-]{11})", arg)
    if not m:
        sys.exit(f"error: no video id in {arg!r}")
    return m.group(1)


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def fetch_captions(vid, url, out, language, run=run):
    """Path of <vid>.<lang>.srt in the video's original language, or None.
    Plain `en` is never requested: on a dubbed video it is a dub translated back to English, and
    `en-orig` is itself a dub when the video is not in English."""
    lang = (language if language not in ("", "NA") else "en").split("-")[0]
    srt = os.path.join(out, f"{vid}.{lang}.srt")
    if os.path.exists(srt):
        return srt
    run(["yt-dlp", "--skip-download", "--write-auto-sub", "--sub-lang", f"{lang}-orig", "--convert-subs", "srt",
         "--no-warnings", url, "-o", os.path.join(out, "%(id)s.%(ext)s")])
    orig = os.path.join(out, f"{vid}.{lang}-orig.srt")
    if os.path.exists(orig):
        os.rename(orig, srt)
        return srt
    print("yt-dlp captions failed (likely 429); using transcript API")
    r = run([sys.executable, os.path.join(HERE, "fetch_transcript_api.py"), vid, lang], cwd=out)
    if os.path.exists(srt):
        return srt
    print(r.stderr.strip())
    return None


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    vid = video_id(sys.argv[1])
    out = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.getcwd()
    os.makedirs(out, exist_ok=True)

    # the scheduled memo routine pushes to main; start from its commit or the brief's push is refused
    pull = run(["git", "-C", REPO, "pull", "--ff-only", "-q"])
    if pull.returncode:
        print("warning: repo not synced with GitHub:", pull.stderr.strip().split("\n")[-1])

    hit = glob.glob(os.path.join(REPO, "research-data", "*", "*.json"))
    for f in hit:
        if vid in open(f, encoding="utf-8", errors="replace").read(4000):
            print(f"EXISTS: {os.path.dirname(f)}")
            sys.exit(3)

    url = f"https://www.youtube.com/watch?v={vid}"
    meta = run(["yt-dlp", "--skip-download", "--print", "%(id)s|%(title)s|%(channel)s|%(upload_date)s",
                "--print", "%(language)s", url])
    info, _, language = meta.stdout.strip().rpartition("\n")
    print("meta:", (info or "unavailable (yt-dlp failed; take title/channel/date from the page)"))
    print("original language:", language if language not in ("", "NA") else "unknown, assuming English")

    srt = fetch_captions(vid, url, out, language)
    if not srt:
        sys.exit("no captions in the original language. Try the local-whisper skill.")

    r = run([sys.executable, os.path.join(HERE, "clean_transcript.py"), srt, "--stats"])
    print(r.stdout.strip())
    txt = os.path.splitext(srt)[0] + ".txt"
    print("transcript:", txt)
    if os.path.exists(txt):
        for i, p in enumerate(open(txt, encoding="utf-8").read().split("\n"), 1):
            for spot in lead_spots(p):
                print(f"lead? line {i}: ...{spot}...")


if __name__ == "__main__":
    main()
