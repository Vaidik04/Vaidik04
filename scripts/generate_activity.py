#!/usr/bin/env python3
"""Generate a self-hosted SVG summary of recent public GitHub events.

Standard-library only. The workflow commits the generated graphic to this repo.
"""
from __future__ import annotations

import json
import os
import urllib.request
from collections import Counter
from datetime import datetime, timezone, timedelta
from html import escape
from pathlib import Path

OWNER = "Vaidik04"
OUTPUT = Path("assets/dashboard/activity.svg")
URL = f"https://api.github.com/users/{OWNER}/events/public?per_page=100"


def fetch_events() -> list[dict]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Vaidik04-profile-activity",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(URL, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        data = json.loads(response.read().decode("utf-8"))
    if not isinstance(data, list):
        raise ValueError("Unexpected GitHub events response")
    return data


def main() -> None:
    now = datetime.now(timezone.utc)
    first_day = now.date() - timedelta(days=13)
    events = fetch_events()
    daily: Counter[str] = Counter()
    kinds: Counter[str] = Counter()
    recent: list[tuple[datetime, str, str]] = []
    labels = {
        "PushEvent": "PUSH",
        "CreateEvent": "CREATE",
        "PullRequestEvent": "PULL REQUEST",
        "IssuesEvent": "ISSUE",
        "IssueCommentEvent": "COMMENT",
        "ReleaseEvent": "RELEASE",
        "WatchEvent": "STAR",
        "ForkEvent": "FORK",
    }

    for event in events:
        stamp = event.get("created_at")
        if not stamp:
            continue
        try:
            dt = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        except ValueError:
            continue
        if dt.date() < first_day:
            continue
        kind = labels.get(event.get("type", ""), "OTHER")
        repo = (event.get("repo") or {}).get("name", "")
        daily[dt.date().isoformat()] += 1
        kinds[kind] += 1
        recent.append((dt, kind, repo.split("/")[-1][:22] or "GitHub"))

    recent.sort(reverse=True)
    dates = [(first_day + timedelta(days=i)).isoformat() for i in range(14)]
    counts = [daily[d] for d in dates]
    total = sum(counts)
    active = sum(1 for count in counts if count)
    max_count = max(counts, default=0) or 1
    top_kind = kinds.most_common(1)[0][0] if kinds else "NO RECENT EVENTS"

    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-labelledby="title desc">',
        '<title id="title">Recent public GitHub activity</title>',
        '<desc id="desc">Fourteen-day public event summary generated automatically.</desc>',
        '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#081522"/><stop offset="1" stop-color="#102b38"/></linearGradient><linearGradient id="bar" x1="0" y1="1" x2="0" y2="0"><stop stop-color="#0f766e"/><stop offset="1" stop-color="#5eead4"/></linearGradient></defs>',
        '<rect x="1" y="1" width="1198" height="318" rx="18" fill="url(#bg)" stroke="#1e4657" stroke-width="2"/>',
        '<g font-family="Inter,Segoe UI,Arial,sans-serif">',
        '<text x="30" y="39" font-size="11" font-weight="700" letter-spacing="2" fill="#5eead4">PROFILE ACTIVITY / LAST 14 DAYS</text>',
        f'<text x="30" y="91" font-size="35" font-weight="700" fill="#f0f9fc">{total}</text>',
        '<text x="30" y="114" font-size="11" fill="#91aebb">PUBLIC EVENTS</text>',
        f'<text x="195" y="91" font-size="35" font-weight="700" fill="#f0f9fc">{active}</text>',
        '<text x="195" y="114" font-size="11" fill="#91aebb">ACTIVE DAYS</text>',
        f'<text x="360" y="87" font-size="19" font-weight="700" fill="#f0f9fc">{escape(top_kind)}</text>',
        '<text x="360" y="114" font-size="11" fill="#91aebb">MOST COMMON EVENT</text>',
        '<text x="30" y="153" font-size="10" letter-spacing="1.5" fill="#5eead4">DAILY EVENT VOLUME</text>',
    ]
    x0, y0, width, height, gap = 30, 171, 1140, 75, 8
    bar_width = (width - 13 * gap) / 14
    for i, (day, count) in enumerate(zip(dates, counts)):
        x = x0 + i * (bar_width + gap)
        bar_height = max(3, height * count / max_count) if count else 2
        y = y0 + height - bar_height
        opacity = "1" if count else ".22"
        svg.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" '
            f'height="{bar_height:.1f}" rx="4" fill="url(#bar)" opacity="{opacity}"/>'
        )
        if i in (0, 3, 6, 9, 13):
            label = datetime.fromisoformat(day).strftime("%d %b")
            svg.append(
                f'<text x="{x + bar_width / 2:.1f}" y="264" text-anchor="middle" '
                f'font-size="10" fill="#829eac">{label}</text>'
            )
    svg.append('<path d="M30 279H1170" stroke="#244657"/>')
    if recent:
        items = []
        for dt, kind, repo in recent[:4]:
            label = f"{kind} · {repo} · {dt.strftime('%d %b')}"
            items.append(escape(label))
        for i, label in enumerate(items):
            svg.append(
                f'<text x="{30 + i * 285}" y="302" font-size="11" '
                f'fill="#b9cbd3">{label}</text>'
            )
    else:
        svg.append(
            '<text x="30" y="302" font-size="11" fill="#9fb8c4">'
            'No public events in the available recent activity window.</text>'
        )
    svg.extend(["</g>", "</svg>"])
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(svg) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT}: {total} events, {active} active days")


if __name__ == "__main__":
    main()
