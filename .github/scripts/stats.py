"""Builds dist/stats.svg from the GitHub API (run by .github/workflows/profile.yml).

Usage: GITHUB_TOKEN=... python .github/scripts/stats.py <user> <output.svg>
Replaces github-readme-stats, whose public instance is gone; no external service needed.
"""
import json
import os
import sys
import urllib.request
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "assets"))
from build import ACCENT, LINE, MUTED, PANEL, TEXT, svg  # noqa: E402

QUERY = """query($login: String!) { user(login: $login) {
  contributionsCollection { contributionCalendar { totalContributions } }
  repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
    totalCount
    nodes { stargazerCount languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
      edges { size node { name color } } } } } } }"""


def fetch(user: str) -> dict:
    req = urllib.request.Request("https://api.github.com/graphql",
                                 data=json.dumps({"query": QUERY, "variables": {"login": user}}).encode(),
                                 headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}",
                                          "User-Agent": "profile-stats"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise RuntimeError(data["errors"])
    return data["data"]["user"]


def readable(color: str) -> str:
    """Lighten language colors that would vanish on the dark panel (e.g. PowerShell #012456)."""
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    if 0.2126 * r + 0.7152 * g + 0.0722 * b >= 70:
        return color
    return "#" + "".join(f"{(c + 255) // 2:02X}" for c in (r, g, b))


def render(u: dict) -> str:
    repos = u["repositories"]
    langs: dict[str, list] = {}
    for n in repos["nodes"]:
        for e in n["languages"]["edges"]:
            l = langs.setdefault(e["node"]["name"], [0, readable(e["node"]["color"] or MUTED)])
            l[0] += e["size"]
    total = sum(v[0] for v in langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:6]
    metrics = [("PUBLIC REPOS", repos["totalCount"]),
               ("STARS", sum(n["stargazerCount"] for n in repos["nodes"])),
               ("CONTRIBUTIONS · 1Y", u["contributionsCollection"]["contributionCalendar"]["totalContributions"]),
               ("LANGUAGES", len(langs))]
    parts = []
    for i, (label, value) in enumerate(metrics):
        x = 48 + i * 280
        parts.append(f'<g class="up" style="animation-delay:{i * .12:.2f}s">'
                     f'<text class="s" x="{x}" y="92" font-size="46" font-weight="700" fill="{TEXT}">{value:,}</text>'
                     f'<text class="m" x="{x + 2}" y="120" font-size="12" letter-spacing="2" fill="{MUTED}">{label}</text></g>')
    # language bar
    x, bar = 48.0, []
    for name, (size, color) in top:
        w = 1104 * size / total
        bar.append(f'<rect class="grow" x="{x:.1f}" y="160" width="{w:.1f}" height="10" fill="{color}"/>')
        x += w
    legend, lx = [], 48
    for name, (size, color) in top:
        pay = 100 * size / total
        txt = f"{name} {pay:.0f}%" if pay >= 1 else f"{name} <1%"
        legend.append(f'<circle cx="{lx + 5}" cy="199" r="5" fill="{color}"/>'
                      f'<text class="m" x="{lx + 16}" y="204" font-size="13" fill="{MUTED}">{escape(txt)}</text>')
        lx += 30 + len(txt) * 8
    css = """
.up { opacity: 0; animation: up .8s cubic-bezier(.2,.7,.2,1) forwards; }
@keyframes up { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
.grow { transform-box: view-box; transform-origin: 48px 0; animation: grow 1.4s .4s cubic-bezier(.2,.7,.2,1) both; }
@keyframes grow { from { transform: scaleX(0); } }
"""
    body = f"""
<defs><clipPath id="c"><rect width="1200" height="236" rx="18"/></clipPath>
<clipPath id="bar"><rect x="48" y="160" width="1104" height="10" rx="5"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="1200" height="236" fill="{PANEL}"/>
{''.join(parts)}
<rect x="48" y="160" width="1104" height="10" rx="5" fill="{LINE}"/>
<g clip-path="url(#bar)">{''.join(bar)}</g>
{''.join(legend)}
</g>
<rect x=".5" y=".5" width="1199" height="235" rx="18" fill="none" stroke="{LINE}"/>
<rect x="0" y="0" width="6" height="236" rx="3" fill="{ACCENT}"/>
"""
    return svg(1200, 236, body, css, "GitHub stats: " + ", ".join(f"{v} {k.lower()}" for k, v in metrics))


if __name__ == "__main__":
    out = Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(fetch(sys.argv[1])), encoding="utf-8")
    print(f"wrote {out}")
