"""Refresh the self-updating parts of the profile README.

Standard library only, so the workflow needs no install step.

* Latest writing from agarwal.systems/feed.xml, between the WRITING markers.
* A 52-week activity card (assets/activity-light.svg and activity-dark.svg) and a one-line
  summary between the ACTIVITY markers, from the GitHub GraphQL contribution calendar.
  Private contributions are included when the token has read:user and the profile setting
  "Include private contributions on my profile" is on. Counts only, never repository names.

Run locally with fixtures: python scripts/update_readme.py --fixture scripts/fixture.json
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
ASSETS = ROOT / "assets"
USER = "Shreyas-Agarwal"
FEED = "https://agarwal.systems/feed.xml"
POSTS = 4
# Chapters of a series ("3. SameSite Cookies — ...") are listed under their series, not here.
CHAPTER = re.compile(r"^\d+\.\s|^\d{2}\s")

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""

THEMES = {
    "light": {"bg": "#f6f8fa", "grid": "#d0d7de", "ink": "#1f2328", "muted": "#59636e", "bar": "#0b7a75", "peak": "#d4720b"},
    "dark": {"bg": "#0d1117", "grid": "#30363d", "ink": "#e6edf3", "muted": "#9198a1", "bar": "#3fb9ae", "peak": "#f0a04b"},
}


def fetch(url: str, data: bytes | None = None, headers: dict[str, str] | None = None) -> bytes:
    req = urllib.request.Request(url, data=data, headers={"User-Agent": USER, **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def latest_posts(xml: bytes) -> list[dict[str, str]]:
    posts = []
    for item in ET.fromstring(xml).iter("item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        if not title or not link or CHAPTER.match(title):
            continue
        date = item.findtext("pubDate")
        when = parsedate_to_datetime(date).strftime("%b %Y") if date else ""
        posts.append({"title": title, "link": link, "when": when})
    return posts[:POSTS]


def contributions(token: str) -> dict:
    body = json.dumps({"query": QUERY, "variables": {"login": USER}}).encode()
    raw = fetch("https://api.github.com/graphql", body, {"Authorization": f"bearer {token}"})
    payload = json.loads(raw)
    if "errors" in payload:
        raise SystemExit(f"GraphQL errors: {payload['errors']}")
    return payload["data"]["user"]["contributionsCollection"]


def weekly(collection: dict) -> list[tuple[str, int]]:
    weeks = collection["contributionCalendar"]["weeks"]
    return [(w["contributionDays"][0]["date"], sum(d["contributionCount"] for d in w["contributionDays"])) for w in weeks]


def longest_streak(collection: dict) -> int:
    best = run = 0
    for week in collection["contributionCalendar"]["weeks"]:
        for day in week["contributionDays"]:
            run = run + 1 if day["contributionCount"] else 0
            best = max(best, run)
    return best


def card(weeks: list[tuple[str, int]], total: int, theme: str) -> str:
    t = THEMES[theme]
    w, h, left, right, top, base = 800, 170, 24, 24, 44, 138
    n = len(weeks)
    step = (w - left - right) / n
    peak = max((c for _, c in weeks), default=0) or 1
    peak_i = max(range(n), key=lambda i: weeks[i][1]) if n else 0
    bars = []
    for i, (_, count) in enumerate(weeks):
        bh = (base - top) * count / peak
        x = left + i * step + step * 0.18
        colour = t["peak"] if i == peak_i and count else t["bar"]
        if count:
            bars.append(f'<rect x="{x:.1f}" y="{base - bh:.1f}" width="{step * 0.64:.1f}" height="{bh:.1f}" rx="1.5" fill="{colour}"/>')
        else:
            bars.append(f'<rect x="{x:.1f}" y="{base - 1.5:.1f}" width="{step * 0.64:.1f}" height="1.5" fill="{t["grid"]}"/>')
    grid = "".join(
        f'<line x1="{left}" x2="{w - right}" y1="{top + (base - top) * k / 4:.1f}" y2="{top + (base - top) * k / 4:.1f}" stroke="{t["grid"]}" stroke-dasharray="2 4"/>'
        for k in range(4)
    )
    first = dt.date.fromisoformat(weeks[0][0]).strftime("%b %Y") if weeks else ""
    peak_label = dt.date.fromisoformat(weeks[peak_i][0]).strftime("%d %b") if weeks else ""
    font = "font-family=\"ui-monospace,SFMono-Regular,Menlo,Consolas,monospace\""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{total} contributions in the last 52 weeks, by week">
<rect width="{w}" height="{h}" rx="8" fill="{t["bg"]}" stroke="{t["grid"]}"/>
<text x="{left}" y="26" {font} font-size="12" fill="{t["muted"]}">SHEET A-01 · ACTIVITY · 52 WEEKS · PUBLIC + PRIVATE</text>
<text x="{w - right}" y="26" {font} font-size="12" fill="{t["ink"]}" text-anchor="end">{total:,} contributions</text>
{grid}
<line x1="{left}" x2="{w - right}" y1="{base}" y2="{base}" stroke="{t["muted"]}"/>
{"".join(bars)}
<text x="{left}" y="{base + 20}" {font} font-size="11" fill="{t["muted"]}">{first}</text>
<text x="{w - right}" y="{base + 20}" {font} font-size="11" fill="{t["muted"]}" text-anchor="end">this week</text>
<text x="{w / 2}" y="{base + 20}" {font} font-size="11" fill="{t["peak"]}" text-anchor="middle">peak week {peak_label} · {peak} contributions</text>
</svg>
"""


def replace(text: str, tag: str, body: str) -> str:
    pattern = re.compile(rf"(<!-- {tag}:START -->)(.*?)(<!-- {tag}:END -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"README has no {tag} markers")
    return pattern.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(3)}", text)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fixture", help="JSON with 'feed' (path to XML) and 'collection' (GraphQL result)")
    args = parser.parse_args()

    if args.fixture:
        fx = json.loads(Path(args.fixture).read_text())
        xml = Path(fx["feed"]).read_bytes()
        collection = fx["collection"]
    else:
        token = os.environ.get("STATS_TOKEN") or os.environ.get("GITHUB_TOKEN")
        if not token:
            raise SystemExit("Set STATS_TOKEN (read:user) to include private contributions")
        xml = fetch(FEED)
        collection = contributions(token)

    text = README.read_text(encoding="utf-8")

    posts = latest_posts(xml)
    if posts:
        text = replace(text, "WRITING", "\n".join(f"- [{p['title']}]({p['link']}) · {p['when']}" for p in posts))

    weeks = weekly(collection)
    total = collection["contributionCalendar"]["totalContributions"]
    ASSETS.mkdir(exist_ok=True)
    for theme in THEMES:
        (ASSETS / f"activity-{theme}.svg").write_text(card(weeks, total, theme), encoding="utf-8")
    c = collection
    summary = (
        f"<sub>Last 52 weeks: {c['totalCommitContributions'] + c['restrictedContributionsCount']:,} commits and private "
        f"contributions · {c['totalPullRequestContributions']:,} pull requests · "
        f"{c['totalPullRequestReviewContributions']:,} reviews · longest streak {longest_streak(c)} days · "
        f"updated {dt.date.today():%d %b %Y}</sub>"
    )
    text = replace(text, "ACTIVITY", summary)

    README.write_text(text, encoding="utf-8")
    print(f"{len(posts)} posts, {total} contributions", file=sys.stderr)


if __name__ == "__main__":
    main()
