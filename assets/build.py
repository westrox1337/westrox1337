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
CALM = ("@media (prefers-reduced-motion: reduce) { * { animation: none !important; } "
        ".up, .r0 { opacity: 1 !important; } }")


def svg(w: int, h: int, body: str, css: str, label: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}">\n<title>{escape(label)}</title>\n'
            f'<style>\n.s{{font-family:{SANS}}} .m{{font-family:{MONO}}}\n{css}\n{CALM}\n</style>\n{body}\n</svg>\n')


def header() -> str:
    lines = ["building OpWork PatcherX: regressions caught before release",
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
.sweep {{ animation: spin 6s linear infinite; }}
.cursor {{ animation: blink 1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
@media (max-width: 600px) {{ .hud, .line, .cursor {{ display: none; }}
  .txt {{ transform: scale(1.6); transform-origin: 60px 70px; }} }}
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
  <rect width="1300" height="480" fill="url(#g)"/>
  <rect width="1200" height="380" fill="url(#glow)"/>
  <g class="hud" transform="translate(930 190)">
    {ticks}{rings}
    <g class="sweep"><circle r="150" fill="none"/>
      <path d="M0 0 L0 -150 A150 150 0 0 1 106 -106 Z" fill="url(#beam)" opacity=".5"/></g>
    <circle cx="0" cy="0" r="16" fill="{ACCENT}"/>
    <circle cx="0" cy="0" r="7" fill="#fff"/>
  </g>
  <g class="txt"><text class="m up" x="64" y="92" font-size="15" letter-spacing="3" fill="{ACCENT}">WESTROX1337 · ISTANBUL, TR</text>
  <text class="s up d1" x="60" y="168" font-size="72" font-weight="700" fill="{TEXT}" letter-spacing="-1.5">Ahmet Melik</text>
  <text class="s up d2" x="64" y="224" font-size="28" font-weight="600" fill="{TEXT}">Co-Founder &amp; CTO
    <tspan fill="{ACCENT}">@ OpWork</tspan></text>
  <g class="up d3 line">{rotating}</g></g>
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
@media (max-width: 600px) {{ .viz, .more {{ display: none; }}
  .txt {{ transform: scale(1.6); transform-origin: 56px 30px; }} }}
"""
    body = f"""
<defs><clipPath id="c"><rect width="1200" height="260" rx="18"/></clipPath>
<linearGradient id="sc" x1="0" x2="1"><stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/>
<stop offset="1" stop-color="{ACCENT}" stop-opacity=".35"/></linearGradient></defs>
<g clip-path="url(#c)">
  <rect width="1200" height="260" fill="{PANEL}"/>
  <rect x="0" y="0" width="6" height="260" fill="{ACCENT}"/>
  <g class="txt"><text class="m" x="56" y="62" font-size="14" letter-spacing="3" fill="{ACCENT}">CO-FOUNDER &amp; CTO</text>
  <text class="s" x="54" y="112" font-size="44" font-weight="700" fill="{TEXT}" letter-spacing="-.5">OpWork</text>
  <text class="s" x="56" y="152" font-size="21" fill="{TEXT}">Catch regressions before they ship.</text>
  <g class="more"><text class="s" x="56" y="184" font-size="15" fill="{MUTED}">PatcherX runs the same checks on a baseline and a candidate build,</text>
  <text class="s" x="56" y="205" font-size="15" fill="{MUTED}">lists every regression and lets AI explain it from saved evidence.</text>
  <text class="m" x="56" y="236" font-size="15" fill="{ACCENT}">opwork.com.tr →</text></g></g>
  <g class="viz">{''.join(cells)}
  <rect class="scan" x="{xs - 60}" y="70" width="60" height="132" fill="url(#sc)"/>
  <g class="tag"><rect x="{xs + 6 * 42 - 34}" y="208" width="100" height="26" rx="13" fill="{WARN}" fill-opacity=".15"
     stroke="{WARN}"/><text class="m" x="{xs + 6 * 42 + 16}" y="226" font-size="12" text-anchor="middle"
     fill="{WARN}">regression</text></g></g>
</g>
<rect x=".5" y=".5" width="1199" height="259" rx="18" fill="none" stroke="{LINE}"/>
"""
    return svg(1200, 260, body, css, "OpWork: Co-Founder and CTO. Catch regressions before they ship. opwork.com.tr")


FEATURED = ("jarvis", "A Turkish voice assistant for Windows.",
            "Wake word, Gemini tool calling, WhatsApp, Gmail and file automation.", ["Python", "Gemini", "Playwright"])

CARDS = [
    ("tr-sayi-yazi", "Numbers and money to Turkish words.", "Python and JavaScript, always in sync.", ["Python", "JavaScript"]),
    ("tr-kimlik", "Validates TCKN, VKN and TR IBAN.", "Cross-checked on 600,000 numbers.", ["Python", "JavaScript"]),
    ("tr-is-gunu", "Business-day math for Türkiye.", "Knows every public and religious holiday.", ["Python", "JavaScript"]),
    ("tr-metin", "Turkish-correct casing (ı/İ),", "slugs and alphabetical sorting.", ["Python", "JavaScript"]),
    ("doviz-cli", "TCMB exchange rates in the terminal.", "The web demo refreshes itself daily.", ["Python", "GitHub Actions"]),
    ("klasor-duzenle", "Sorts messy folders by file type.", "Preview first, one command to undo.", ["Python", "CLI"]),
    ("tr-plaka", "Validates and formats Turkish plates.", "Knows diplomatic and other reserved series.", ["Python", "JavaScript"]),
    ("tr-adres", "81 provinces, 973 districts, 72,434 areas.", "Fixes messy input like \u201cAvcilar ist\u201d.", ["Python", "JavaScript"]),
    ("tr-vergi-hesap", "Gross-to-net pay, severance, VAT and", "withholding tax for 2025 and 2026.", ["Python", "JavaScript"]),
    ("efatura-okuyucu", "Reads e-Fatura and e-Ar\u015fiv XML invoices.", "Exports JSON, CSV and a printable page.", ["Python", "JavaScript"]),
    ("deprem-cli", "Recent Turkish earthquakes in the terminal.", "Filters, watch mode and desktop alerts.", ["Python", "CLI"], False),
    ("kap-takip", "Follows KAP disclosures for chosen stocks.", "Sends new ones to Telegram or Discord.", ["Python", "CLI"], False),
]


def chips(tags, x, y, size=13) -> str:
    out = []
    for t in tags:
        w = 20 + len(t) * size * .6
        out.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="26" rx="13" fill="{ACCENT}" fill-opacity=".08" '
                   f'stroke="{LINE}"/><text class="m" x="{x + w / 2:.0f}" y="{y + 17}" font-size="{size}" '
                   f'text-anchor="middle" fill="{MUTED}">{escape(t)}</text>')
        x += w + 8
    return "".join(out)


def card(name, line1, line2, tags, live=True) -> str:
    # At half README width the card shows ~0.7x, so body text is 18 units (~12.6px). Narrow: name only, large.
    css = """
@media (max-width: 300px) { .detail { display: none; } .name { transform: scale(2.4); transform-origin: 28px 0; } }
"""
    # LIVE: a browser demo exists. TERMINAL: command-line tool without a browser demo (hollow ring, muted).
    badge = (f'<circle cx="497" cy="38" r="4" fill="{ACCENT}"/>\n'
             f'<text class="m" x="548" y="43" font-size="13" letter-spacing="2" text-anchor="end" fill="{ACCENT}">LIVE</text>' if live else
             f'<circle cx="452" cy="38" r="3.5" fill="none" stroke="{MUTED}"/>\n'
             f'<text class="m" x="548" y="43" font-size="13" letter-spacing="2" text-anchor="end" fill="{MUTED}">TERMINAL</text>')
    body = f"""
<rect x=".5" y=".5" width="575" height="179" rx="14" fill="{PANEL}" stroke="{LINE}"/>
<text class="s name" x="28" y="46" font-size="26" font-weight="700" fill="{TEXT}">{escape(name)}</text>
<g class="detail">
{badge}
<text class="s" x="28" y="88" font-size="18" fill="{MUTED}">{escape(line1)}</text>
<text class="s" x="28" y="114" font-size="18" fill="{MUTED}">{escape(line2)}</text>
{chips(tags, 28, 134)}
</g>
"""
    return svg(576, 180, body, css, f"{name}: {line1} {line2}")


def featured(name, tagline, desc, tags) -> str:
    bars, n = [], 34
    for i in range(n):
        h = 18 + 70 * abs(((i * 7) % 11) / 10 - .5) * (1 - abs(i - n / 2) / n * 1.4)
        bars.append(f'<rect class="bar" x="{700 + i * 13}" y="{120 - h / 2:.1f}" width="6" height="{h:.1f}" rx="3" '
                    f'fill="{ACCENT}" style="animation-duration:{.9 + (i * 5 % 7) * .12:.2f}s;'
                    f'animation-delay:-{(i * 3 % 10) * .1:.1f}s"/>')
    css = f"""
.bar {{ transform-box: fill-box; transform-origin: center; animation: talk 1s ease-in-out infinite alternate; }}
@keyframes talk {{ from {{ transform: scaleY(.25); opacity: .45; }} to {{ transform: scaleY(1); opacity: 1; }} }}
@media (max-width: 600px) {{ .viz, .more {{ display: none; }}
  .txt {{ transform: scale(1.6); transform-origin: 56px 30px; }} }}
"""
    body = f"""
<defs><clipPath id="c"><rect width="1200" height="240" rx="18"/></clipPath>
<radialGradient id="glow" cx="78%" cy="50%" r="40%">
  <stop offset="0" stop-color="{ACCENT}" stop-opacity=".14"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
</radialGradient></defs>
<g clip-path="url(#c)">
  <rect width="1200" height="240" fill="{PANEL}"/>
  <rect width="1200" height="240" fill="url(#glow)"/>
  <rect x="0" y="0" width="6" height="240" fill="{WARN}"/>
  <g class="txt">
    <text class="m" x="56" y="60" font-size="14" letter-spacing="3" fill="{WARN}">FEATURED PROJECT</text>
    <text class="s" x="54" y="112" font-size="48" font-weight="700" fill="{TEXT}" letter-spacing="-.5">{escape(name)}</text>
    <text class="s" x="56" y="150" font-size="21" fill="{TEXT}">{escape(tagline)}</text>
    <g class="more">
      <text class="s" x="56" y="180" font-size="16" fill="{MUTED}">{escape(desc)}</text>
      {chips(tags, 56, 196)}
    </g>
  </g>
  <g class="viz">
    {''.join(bars)}
    <text class="m" x="917" y="204" font-size="13" letter-spacing="2" text-anchor="middle" fill="{MUTED}">WAKE WORD: “JARVIS”</text>
  </g>
</g>
<rect x=".5" y=".5" width="1199" height="239" rx="18" fill="none" stroke="{LINE}"/>
"""
    return svg(1200, 240, body, css, f"{name}: {tagline} {desc}")


def divider(title: str) -> str:
    body = f"""
<line x1="0" y1="30" x2="1200" y2="30" stroke="{LINE}"/>
<line x1="{600 - len(title) * 6.5 - 120}" y1="30" x2="{600 + len(title) * 6.5 + 120}" y2="30" stroke="{ACCENT}" stroke-opacity=".5"/>
<rect x="{600 - len(title) * 6.5 - 24}" y="14" width="{len(title) * 13 + 48}" height="32" rx="16" fill="{BG}" stroke="{LINE}"/>
<text class="m" x="600" y="35" font-size="14" letter-spacing="3" text-anchor="middle" fill="{ACCENT}">{escape(title)}</text>
"""
    return svg(1200, 60, body, "", title)


def main() -> None:
    (OUT / "cards").mkdir(exist_ok=True)
    files = {"header.svg": header(), "opwork.svg": opwork(), "featured.svg": featured(*FEATURED)}
    files.update({f"cards/{c[0]}.svg": card(*c) for c in CARDS})
    files.update({f"div-{s.lower().replace(' ', '-')}.svg": divider(s)
                  for s in ["NOW", "PROJECTS", "STACK", "ACTIVITY", "CONNECT"]})
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"{len(files)} files written to {OUT}")


if __name__ == "__main__":
    main()
