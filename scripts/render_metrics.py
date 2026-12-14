#!/usr/bin/env python3
"""Render a self-hosted, fork-free activity & language metrics SVG for omid511 (single GraphQL call)."""

import json
import os
import time
import urllib.request
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

USER = os.environ.get("GH_USER", "omid511")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
IGNORED = {"c", "c++", "cmake", "makefile", "html", "css", "typescript", "javascript"}

COLORS = {
    "Python": "#38bdf8",
    "Jupyter Notebook": "#f59e0b",
    "PHP": "#a78bfa",
    "PLpgSQL": "#34d399",
    "Shell": "#f472b6",
    "Dockerfile": "#60a5fa",
}


def gh_graphql(query: str):
    headers = {
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
        "User-Agent": f"{USER}-profile-metrics",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    body = json.dumps({"query": query}).encode()
    last_err = None
    for attempt in range(4):
        try:
            req = urllib.request.Request("https://api.github.com/graphql", data=body, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=25) as resp:
                return json.loads(resp.read().decode())
        except Exception as exc:
            last_err = exc
            time.sleep(1.5 * (attempt + 1))
    raise last_err


query = f"""
{{
  user(login: "{USER}") {{
    contributionsCollection {{
      restrictedContributionsCount
      contributionCalendar {{
        totalContributions
        weeks {{
          contributionDays {{
            date
            contributionCount
          }}
        }}
      }}
    }}
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {{
      nodes {{
        name
        languages(first: 10, orderBy: {{field: SIZE, direction: DESC}}) {{
          edges {{
            size
            node {{ name }}
          }}
        }}
      }}
    }}
  }}
}}
"""

data = gh_graphql(query)["data"]["user"]
cal = data["contributionsCollection"]["contributionCalendar"]
total_contribs = int(cal["totalContributions"])
days = [d for w in cal["weeks"] for d in w["contributionDays"]]
active_days = sum(1 for d in days if d["contributionCount"] > 0)
recent_30d = sum(d["contributionCount"] for d in days[-30:])

own_repos = data["repositories"]["nodes"]
totals = {}
for r in own_repos:
    for edge in r["languages"]["edges"]:
        lang = edge["node"]["name"]
        if lang.lower() in IGNORED:
            continue
        totals[lang] = totals.get(lang, 0) + int(edge["size"])

ranked = sorted(totals.items(), key=lambda kv: -kv[1])[:5]
grand = sum(v for _, v in ranked) or 1

W, H = 960, 204
bar_x, bar_y, bar_w, bar_h = 32, 118, W - 64, 14

bar_rects = []
cursor = bar_x
for i, (lang, size) in enumerate(ranked):
    frac = size / grand
    seg_w = max(6.0, frac * bar_w) if i < len(ranked) - 1 else max(6.0, (bar_x + bar_w) - cursor)
    if cursor + seg_w > bar_x + bar_w:
        seg_w = max(0.0, (bar_x + bar_w) - cursor)
    color = COLORS.get(lang, "#94a3b8")
    bar_rects.append(
        f'<rect x="{cursor:.1f}" y="{bar_y}" width="{max(0.0, seg_w - 3):.1f}" height="{bar_h}" rx="4" fill="{color}"/>'
    )
    cursor += seg_w

legend_items = []
lx = 32
for lang, size in ranked:
    pct = 100.0 * size / grand
    color = COLORS.get(lang, "#94a3b8")
    label = f"{lang} {pct:.1f}%"
    legend_items.append(
        f'<g transform="translate({lx}, 164)">'
        f'<circle cx="6" cy="-5" r="5" fill="{color}"/>'
        f'<text x="18" y="0" font-size="15" fill="#e2e8f0">{escape(label)}</text>'
        f"</g>"
    )
    lx += max(125, len(label) * 9 + 34)

stats = [
    ("CONTRIBUTIONS (12M)", f"{total_contribs:,}", "#f8fafc"),
    ("LAST 30 DAYS", f"{recent_30d:,}", "#38bdf8"),
    ("ACTIVE DAYS", f"{active_days}", "#fef3c7"),
    ("PUBLIC REPOS", f"{len(own_repos)}", "#cbd5e1"),
]

stat_blocks = []
col_w = (W - 64) / len(stats)
for idx, (label, value, color) in enumerate(stats):
    sx = 32 + idx * col_w
    stat_blocks.append(
        f'<g transform="translate({sx:.1f}, 0)">'
        f'<text x="0" y="42" font-family="ui-monospace, Menlo, monospace" font-size="13" letter-spacing="1.4" fill="#94a3b8">{escape(label)}</text>'
        f'<text x="0" y="82" font-size="34" font-weight="700" fill="{color}">{escape(value)}</text>'
        f"</g>"
    )

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="GitHub activity and language breakdown for {escape(USER)}">
  <defs>
    <linearGradient id="m-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b101b"/>
      <stop offset="100%" stop-color="#111827"/>
    </linearGradient>
    <linearGradient id="m-accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#f59e0b"/>
      <stop offset="50%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="14" fill="url(#m-bg)" stroke="#1e293b" stroke-width="1.5"/>
  <rect x="14" y="0.75" width="{W - 28}" height="2.5" rx="1.25" fill="url(#m-accent)"/>
  <g font-family="'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif">
    {''.join(stat_blocks)}
    <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4" fill="#1e293b"/>
    {''.join(bar_rects)}
    {''.join(legend_items)}
  </g>
</svg>
"""

ET.fromstring(svg)
out = Path(__file__).resolve().parent.parent / "assets" / "activity-metrics.svg"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(svg, encoding="utf-8")
print(f"Wrote {out} ({total_contribs} contribs, {recent_30d} last 30d, {active_days} active days, {len(own_repos)} repos)")
