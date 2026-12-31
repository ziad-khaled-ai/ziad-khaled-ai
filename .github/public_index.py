"""Render public repository names and dates only, using the public users endpoint."""
from pathlib import Path
import datetime
import json
import re
import sys
import os
import urllib.request

OWNER = "ziad-khaled-ai"


def fetch():
    rows = []
    for page in range(1, 101):
        url = f"https://api.github.com/users/{OWNER}/repos?type=owner&per_page=100&page={page}"
        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": f"{OWNER}-profile-index",
            },
        )
        if os.getenv("GH_TOKEN"):
            request.add_unredirected_header("Authorization", "Bearer " + os.environ["GH_TOKEN"])
        with urllib.request.urlopen(request, timeout=20) as response:
            batch = json.load(response)
        for repo in batch:
            name = repo["name"]
            if (repo.get("private") is not False or repo.get("visibility") != "public"
                    or repo["owner"]["login"] != OWNER or not repo.get("pushed_at")
                    or name in (".", "..") or not re.fullmatch(r"[A-Za-z0-9_.-]+", name)):
                continue
            ts = datetime.datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00"))
            rows.append((ts, name))
        if len(batch) < 100:
            break
    if not rows:
        raise ValueError("No public repositories returned")
    return sorted(rows, key=lambda r: (-r[0].timestamp(), r[1].lower()))


def render(text, key, rows):
    if key not in ("repos", "activity"):
        raise ValueError(key)
    start, end = (f"<!--{side}_SECTION:{key}-->" for side in ("START", "END"))
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError("Expected one marker pair")
    before, rest = text.split(start)
    _, after = rest.split(end)
    links = [(ts.date().isoformat(), f"[{name}](https://github.com/{OWNER}/{name})")
             for ts, name in rows if key == "repos" or name != OWNER]
    if key == "repos":
        lines = ["| Repository | Last push (UTC) |", "| --- | --- |"]
        lines.extend(f"| {link} | {date} |" for date, link in links)
    else:
        lines = [f"- {date} &middot; Updated {link}" for date, link in links[:4]]
    return before + start + "\n\n" + "\n".join(lines) + "\n\n" + end + after


if __name__ == "__main__":
    path = Path("README.md")
    path.write_text(render(path.read_text(encoding="utf8"), sys.argv[1], fetch()), encoding="utf8")
