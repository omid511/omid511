#!/usr/bin/env python3
"""Render a self-hosted, fork-free language & engineering metrics SVG for omid511."""

import json
import os
import urllib.request
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

USER = os.environ.get("GH_USER", "omid511")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
IGNORED = {"c", "c++", "cmake", "makefile", "html", "css", "typescript", "javascript"}

COLORS = {
    "Python": "#4fbcff",
    "Jupyter Notebook": "#fed782",
    "PHP": "#a78bfa",
    "PLpgSQL": "#34d399",
    "Shell": "#f472b6",
    "Dockerfile": "#38bdf8",
}

def gh_get(url: str):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": f"{USER}-profile-metrics"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode())

repos = gh_get(f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100")
own_repos = [r for r in repos if not r.get("fork")]

totals = {}
total_stars = sum(r.get("stargazers_count", 0) for r in own_repos)
for r in own_repos:
    langs = gh_get(r["languages_url"])
    for lang, size in langs.items():
        if lang.lower() in IGNORED:
            continue
        totals[lang] = totals.get(lang, 0) + size

ranked = sorted(totals.items(), key=lambda kv: -kv[1])[:6]
grand = sum(v for _, v in ranked) or 1

W, H = 960, 176
bar_x, bar_y, bar_w, bar_h = 28, 86, W - 56, 14

bar_rects = []
cursor = bar_x
for i, (lang, size) in enumerate(ranked):
    frac = size / grand
    seg_w = max(4.0, frac * bar_w) if i < len(ranked) - 1 else max(4.0, (bar_x + bar_w) - cursor)
    if cursor + seg_w > bar_x + bar_w:
        seg_w = max(0.0, (bar_x + bar_w) - cursor)
    color = COLORS.get(lang, "#94a3b8")
    bar_rects.append(f'<rect x="{cursor:.1f}" y="{bar_y}" width="{max(0.0, seg_w - 2):.1f}" height="{bar_h}" rx="4" fill="{color}"/>')
    cursor += seg_w

legend_items = []
col_w = (W - 56) / 3
for idx, (lang, size) in enumerate(ranked):
    col = idx % 3
    row = idx // 3
    lx = 28 + col * col_w
    ly = 126 + row * 24
    pct = 100.0 * size / grand
    color = COLORS.get(lang, "#94a3b8")
    kb = size / 1024.0
    legend_items.append(
        f'<circle cx="{lx + 5:.1f}" cy="{ly - 4:.1f}" r="4.5" fill="{color}"/>'
        f'<text x="{lx + 16:.1f}" y="{ly:.1f}" fill="#e6edf3" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,sans-serif" font-size="12.5" font-weight="600">{escape(lang)}</text>'
        f'<text x="{lx + col_w - 24:.1f}" y="{ly:.1f}" text-anchor="end" fill="#8b949e" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="11.5">{pct:.1f}% ({kb:.0f} KB)</text>'
    )

top_lang = ranked[0][0] if ranked else "Python"
top_pct = (100.0 * ranked[0][1] / grand) if ranked else 100.0

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <radialGradient id="mg" cx="92%" cy="8%" r="60%">
      <stop offset="0%" stop-color="#4fbcff" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#0b101b" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="#0b101b" stroke="#263144" stroke-width="1.5"/>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="url(#mg)"/>
  <rect x="28" y="1" width="120" height="2.5" rx="1.2" fill="#4fbcff"/>
  <text x="28" y="34" fill="#4fbcff" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="11" font-weight="700" letter-spacing="1.2">OWN REPOSITORIES · FORKS EXCLUDED</text>
  <text x="{W - 28}" y="34" text-anchor="end" fill="#94a3b8" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="11">{len(own_repos)} owned repos · {total_stars} stars · primary: {escape(top_lang)} ({top_pct:.1f}%)</text>
  <text x="28" y="66" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,sans-serif" font-size="21" font-weight="700">Language Distribution</text>
  {"".join(bar_rects)}
  {"".join(legend_items)}
</svg>'''

ET.fromstring(svg)
out = Path(__file__).resolve().parent.parent / "assets" / "metrics.svg"
out.write_text(svg)
print(f"Wrote {out} ({top_lang} {top_pct:.1f}%, {len(own_repos)} owned repos)")
