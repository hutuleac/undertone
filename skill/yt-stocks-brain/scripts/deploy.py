#!/usr/bin/env python3
"""
deploy.py — publish the site to Cloudflare Pages (https://yt-stocks-brain.pages.dev). Run from the repo root.

    python3 deploy.py [--dry-run]

Uploads committed site files only: pages, dossiers, memos, icons and the two JSON files. Transcripts,
research-data, kb, skill and the project notes never leave the repo. Needs `wrangler login` once.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PROJECT = "yt-stocks-brain"
SITE = re.compile(r"([^/]+\.html|(dossiers|memos)/[^/]+\.html|(search-hits|library)\.json|[^/]+\.(svg|png))$")


def main():
    git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout
    if git("status", "--porcelain"):
        sys.exit("uncommitted changes: commit first, so the site matches a commit")
    files = [f for f in git("-c", "core.quotepath=off", "ls-files").splitlines() if SITE.match(f)]
    if "index.html" not in files:
        sys.exit("run from the repo root")
    print(f"{len(files)} site files")
    if "--dry-run" in sys.argv:
        print("\n".join(files))
        return
    with tempfile.TemporaryDirectory() as out:
        for f in files:
            to = Path(out, f)
            to.parent.mkdir(exist_ok=True)
            shutil.copy(f, to)
        sys.exit(subprocess.run(["npx", "--yes", "wrangler", "pages", "deploy", out, "--project-name", PROJECT, "--branch", "main",
                                 "--commit-hash", git("rev-parse", "HEAD").strip()], cwd=out).returncode)


if __name__ == "__main__":
    main()
