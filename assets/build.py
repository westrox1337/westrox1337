"""Profile README visuals. Regenerate with: python assets/build.py

Everything is a self-contained animated SVG (no external fonts, images or services), so it renders on
GitHub forever. Animations respect prefers-reduced-motion.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent
BG, PANEL, LINE, TEXT, MUTED, ACCENT, WARN = "#070B10", "#0B1118", "#1C2733", "#E8EEF4", "#8A9BAD", "#4FD1FF", "#FF6B4A"
SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'Cascadia Code', 'SF Mono', Menlo, Consolas, monospace"
CALM = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"


def svg(w: int, h: int, body: str, css: str, label: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}">\n<title>{escape(label)}</title>\n'
            f'<style>\n.s{{font-family:{SANS}}} .m{{font-family:{MONO}}}\n{css}\n{CALM}\n</style>\n{body}\n</svg>\n')


def header() -> str:
    lines = ["building OpWork TraceX: regressions caught before release",
             "shipping open-source tools for Türkiye, with live demos",
             "FRC 2027 · Team BIOCORE · robot software"]
    rotating = "".join(
        f'<text class="m rot r{i}" x="64" y="300" font-size="19" fill="{MUTED}">'
        f'<tspan fill="{ACCENT}">&gt; </tspan>{escape(t)}</text>' for i, t in enumerate(lines))
    rings = "".join(
        f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="{ACCENT}" stroke-opacity="{o}" stroke-width="{sw}" '
        f'stroke-dasharray="{da}" class="spin{k}"/>'
        for r, o, sw, da, k in [(150, .18, 1, "2 6", 1), (122, .55, 2, "60 18 8 18", 2), (96, .25, 1, "1 4", 3),
                                (74, .8, 3, "110 40 20 40", 4), (48, .35, 1, "4 4", 1)])
    ticks = "".join(f'<line x1="0" y1="-168" x2="0" y2="-158" stroke="{ACCENT}" stroke-opacity=".5" '
                    f'transform="rotate({a})"/>' for a in range(0, 360, 15))
    css = f"""
.grid {{ animation: drift 14s linear infinite; }}
@keyframes drift {{ to {{ transform: translate(-48px, -48px); }} }}
.up {{ opacity: 0; animation: up .9s cubic-bezier(.2,.7,.2,1) forwards; }}
.d1 {{ animation-delay: .15s; }} .d2 {{ animation-delay: .35s; }} .d3 {{ animation-delay: .55s; }} .d4 {{ animation-delay: .8s; }}
@keyframes up {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
.rot {{ opacity: 0; animation: rot 12s infinite; }}
.r1 {{ animation-delay: 4s; }} .r2 {{ animation-delay: 8s; }}
@keyframes rot {{ 0% {{ opacity: 0; transform: translateY(8px); }} 4%, 30% {{ opacity: 1; transform: none; }}
                  34%, 100% {{ opacity: 0; transform: translateY(-8px); }} }}
[class^="spin"], .sweep {{ transform-box: fill-box; transform-origin: center; }}
.spin1 {{ animation: spin 40s linear infinite; }} .spin2 {{ animation: spin 18s linear infinite reverse; }}
.spin3 {{ animation: spin 60s linear infinite; }} .spin4 {{ animation: spin 9s linear infinite; }}
@keyframes spin {{ to {{ transform: rotate(360deg); }} }}
.core {{ animation: pulse 2.4s ease-in-out infinite; transform-origin: center; transform-box: fill-box; }}
@keyframes pulse {{ 50% {{ opacity: .55; transform: scale(.82); }} }}
.sweep {{ animation: spin 6s linear infinite; }}
.cursor {{ animation: blink 1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
"""
    body = f"""
<defs>
  <pattern id="g" width="48" height="48" patternUnits="userSpaceOnUse">
    <path d="M48 0H0V48" fill="none" stroke="{ACCENT}" stroke-opacity=".07"/>
  </pattern>
  <radialGradient id="glow" cx="78%" cy="50%" r="45%">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".16"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/><stop offset="1" stop-color="{ACCENT}" stop-opacity=".45"/>
  </linearGradient>
  <clipPath id="c"><rect width="1200" height="380" rx="18"/></clipPath>
</defs>
<g clip-path="url(#c)">
  <rect width="1200" height="380" fill="{BG}"/>
  <rect class="grid" width="1300" height="480" fill="url(#g)"/>
  <rect width="1200" height="380" fill="url(#glow)"/>
  <g transform="translate(930 190)">
    {ticks}{rings}
    <g class="sweep"><circle r="150" fill="none"/>
      <path d="M0 0 L0 -150 A150 150 0 0 1 106 -106 Z" fill="url(#beam)" opacity=".5"/></g>
    <circle class="core" cx="0" cy="0" r="16" fill="{ACCENT}"/>
    <circle cx="0" cy="0" r="7" fill="#fff"/>
  </g>
  <text class="m up" x="64" y="92" font-size="15" letter-spacing="3" fill="{ACCENT}">WESTROX1337 · ISTANBUL, TR</text>
  <text class="s up d1" x="60" y="168" font-size="72" font-weight="700" fill="{TEXT}" letter-spacing="-1.5">Ahmet Melik</text>
  <text class="s up d2" x="64" y="224" font-size="28" font-weight="600" fill="{TEXT}">Co-Founder &amp; CTO
    <tspan fill="{ACCENT}">@ OpWork</tspan></text>
  <g class="up d3">{rotating}</g>
  <rect class="cursor" x="64" y="322" width="11" height="3" fill="{ACCENT}"/>
</g>
<rect x=".5" y=".5" width="1199" height="379" rx="18" fill="none" stroke="{LINE}"/>
"""
    return svg(1200, 380, body, css, "Ahmet Melik, Co-Founder and CTO at OpWork")


def opwork() -> str:
    cols, xs = 9, 760
    cells = []
    for row, (y, name) in enumerate([(92, "baseline"), (164, "candidate")]):
        cells.append(f'<text class="m" x="{xs}" y="{y - 14}" font-size="12" letter-spacing="2" fill="{MUTED}">'
                     f'{name.upper()}</text>')
        for c in range(cols):
            bad = row == 1 and c == 6
            cells.append(f'<rect x="{xs + c * 42}" y="{y}" width="32" height="32" rx="6" '
                         f'fill="{WARN if bad else ACCENT}" fill-opacity="{1 if bad else .16}" '
                         f'stroke="{WARN if bad else ACCENT}" stroke-opacity="{1 if bad else .5}" '
                         f'class="{"bad" if bad else "ok"}" style="animation-delay:{c * .25:.2f}s"/>')
    css = f"""
.ok {{ animation: lit 4.5s infinite; }}
@keyframes lit {{ 0%, 8% {{ fill-opacity: .16; }} 14%, 100% {{ fill-opacity: .5; }} }}
.bad {{ animation: alarm 4.5s infinite; animation-delay: 1.5s !important; transform-box: fill-box; transform-origin: center; }}
@keyframes alarm {{ 0%, 30% {{ fill-opacity: .2; }} 36% {{ fill-opacity: 1; transform: scale(1.18); }} 44%, 100% {{ fill-opacity: 1; transform: none; }} }}
.scan {{ animation: scan 4.5s cubic-bezier(.6,0,.4,1) infinite; }}
@keyframes scan {{ from {{ transform: translateX(0); }} to {{ transform: translateX(380px); }} }}
.tag {{ animation: tag 4.5s infinite; }}
@keyframes tag {{ 0%, 34% {{ opacity: 0; }} 40%, 92% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
.arrow {{ animation: nudge 1.6s ease-in-out infinite; }}
@keyframes nudge {{ 50% {{ transform: translateX(6px); }} }}
"""
    body = f"""
<defs><clipPath id="c"><rect width="1200" height="260" rx="18"/></clipPath>
<linearGradient id="sc" x1="0" x2="1"><stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/>
<stop offset="1" stop-color="{ACCENT}" stop-opacity=".35"/></linearGradient></defs>
<g clip-path="url(#c)">
  <rect width="1200" height="260" fill="{PANEL}"/>
  <rect x="0" y="0" width="6" height="260" fill="{ACCENT}"/>
  <text class="m" x="56" y="62" font-size="14" letter-spacing="3" fill="{ACCENT}">CO-FOUNDER &amp; CTO</text>
  <text class="s" x="54" y="112" font-size="44" font-weight="700" fill="{TEXT}" letter-spacing="-.5">OpWork</text>
  <text class="s" x="56" y="152" font-size="21" fill="{TEXT}">Catch regressions before they ship.</text>
  <text class="s" x="56" y="184" font-size="15" fill="{MUTED}">TraceX runs the same checks on a baseline and a candidate build,</text>
  <text class="s" x="56" y="205" font-size="15" fill="{MUTED}">lists every regression and lets AI explain it from saved evidence.</text>
  <text class="m" x="56" y="236" font-size="15" fill="{ACCENT}">opwork.com.tr <tspan class="arrow">→</tspan></text>
  {''.join(cells)}
  <rect class="scan" x="{xs - 60}" y="70" width="60" height="132" fill="url(#sc)"/>
  <g class="tag"><rect x="{xs + 6 * 42 - 34}" y="208" width="100" height="26" rx="13" fill="{WARN}" fill-opacity=".15"
     stroke="{WARN}"/><text class="m" x="{xs + 6 * 42 + 16}" y="226" font-size="12" text-anchor="middle"
     fill="{WARN}">regression</text></g>
</g>
<rect x=".5" y=".5" width="1199" height="259" rx="18" fill="none" stroke="{LINE}"/>
"""
    return svg(1200, 260, body, css, "OpWork: Co-Founder and CTO. Catch regressions before they ship. opwork.com.tr")


CARDS = [
    ("jarvis", "Turkish voice assistant for Windows. Wake word, Gemini tool", "calling, WhatsApp, Gmail and file automation.",
     ["Python", "Gemini", "Playwright"], "FEATURED"),
    ("tr-sayi-yazi", "Numbers and money to Turkish words for invoices", "and cheques. Python and JS stay in sync.",
     ["Python", "JavaScript"], "LIVE"),
    ("tr-kimlik", "Validates TCKN, VKN and TR IBAN. Cross-checked", "against python-stdnum on 600,000 numbers.",
     ["Python", "JavaScript"], "LIVE"),
    ("tr-is-gunu", "Business-day math that knows every Turkish", "public and religious holiday.",
     ["Python", "JavaScript"], "LIVE"),
    ("tr-metin", "Turkish-correct casing (ı/İ), slugs and", "alphabetical sorting.",
     ["Python", "JavaScript"], "LIVE"),
    ("doviz-cli", "Central Bank (TCMB) exchange rates in the terminal,", "plus a web demo that updates itself daily.",
     ["Python", "GitHub Actions"], "LIVE"),
    ("klasor-duzenle", "Sorts messy folders by file type. Preview first,", "never overwrites, one command to undo.",
     ["Python", "CLI"], "LIVE"),
    ("frc-drivetrain-core", "WPILib Java drivetrain baseline for FRC:", "kinematics and motor controller mapping.",
     ["Java", "WPILib"], None),
]


def card(name, line1, line2, tags, badge) -> str:
    chips, x = [], 28
    for t in tags:
        w = 18 + len(t) * 7.6
        chips.append(f'<rect x="{x}" y="132" width="{w:.0f}" height="24" rx="12" fill="{ACCENT}" fill-opacity=".08" '
                     f'stroke="{LINE}"/><text class="m" x="{x + w / 2:.0f}" y="148" font-size="12" text-anchor="middle" '
                     f'fill="{MUTED}">{escape(t)}</text>')
        x += w + 8
    badge_svg = ""
    if badge:
        col = ACCENT if badge == "LIVE" else WARN
        badge_svg = (f'<circle class="dot" cx="{540 - len(badge) * 8.4 - 14}" cy="36" r="4" fill="{col}"/>'
                     f'<text class="m" x="548" y="41" font-size="12" letter-spacing="2" text-anchor="end" '
                     f'fill="{col}">{badge}</text>')
    css = """
.dot { animation: dot 1.8s ease-in-out infinite; }
@keyframes dot { 50% { opacity: .25; } }
.edge { stroke-dasharray: 90 1400; animation: edge 7s linear infinite; }
@keyframes edge { to { stroke-dashoffset: -1490; } }
"""
    body = f"""
<rect x=".5" y=".5" width="575" height="179" rx="14" fill="{PANEL}" stroke="{LINE}"/>
<rect class="edge" x=".5" y=".5" width="575" height="179" rx="14" fill="none" stroke="{ACCENT}" stroke-opacity=".7"/>
<text class="s" x="28" y="44" font-size="22" font-weight="700" fill="{TEXT}">{escape(name)}</text>
{badge_svg}
<text class="s" x="28" y="84" font-size="15" fill="{MUTED}">{escape(line1)}</text>
<text class="s" x="28" y="106" font-size="15" fill="{MUTED}">{escape(line2)}</text>
{''.join(chips)}
"""
    return svg(576, 180, body, css, f"{name}: {line1} {line2}")


def divider(title: str) -> str:
    css = """
.run { stroke-dasharray: 40 900; animation: run 5s linear infinite; }
@keyframes run { to { stroke-dashoffset: -940; } }
"""
    body = f"""
<line x1="0" y1="30" x2="1200" y2="30" stroke="{LINE}"/>
<line class="run" x1="0" y1="30" x2="1200" y2="30" stroke="{ACCENT}" stroke-width="2"/>
<rect x="{600 - len(title) * 6.5 - 24}" y="14" width="{len(title) * 13 + 48}" height="32" rx="16" fill="{BG}" stroke="{LINE}"/>
<text class="m" x="600" y="35" font-size="14" letter-spacing="3" text-anchor="middle" fill="{ACCENT}">{escape(title)}</text>
"""
    return svg(1200, 60, body, css, title)


def main() -> None:
    (OUT / "cards").mkdir(exist_ok=True)
    files = {"header.svg": header(), "opwork.svg": opwork()}
    files.update({f"cards/{c[0]}.svg": card(*c) for c in CARDS})
    files.update({f"div-{s.lower().replace(' ', '-')}.svg": divider(s)
                  for s in ["NOW", "PROJECTS", "STACK", "ACTIVITY", "CONNECT"]})
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"{len(files)} files written to {OUT}")


if __name__ == "__main__":
    main()
