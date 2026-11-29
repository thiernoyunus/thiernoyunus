"""Draws road.svg, the animated course map on the profile page.

When you finish a module: move NOW to the next stop below, then run
    python3 make_map.py
and commit the new road.svg.
"""
import base64
import re
from pathlib import Path

HERE = Path(__file__).parent
NOW = "EXPRESS"      # the stop you're on right now
PERCENT = 53         # "% completed" from the Scrimba path page

STOPS = [  # (label, icon file) in course order
    ("HTML", "html5"), ("CSS", "css"), ("JAVASCRIPT", "javascript"), ("GIT", "git"),
    ("ACCESSIBILITY", "a11y"), ("RESPONSIVE", "responsive"), ("APIS", "api"), ("AI", "openai"),
    ("NODE.JS", "nodedotjs"), ("SQL", "sql"), ("EXPRESS", "express"), ("REACT", "react"),
    ("TESTING", "testing"), ("TYPESCRIPT", "typescript"), ("NEXT.JS", "nextdotjs"), ("FULL-STACK", "flag"),
]

W, TOP = 840, 170                      # picture width, where the map starts
XS, YS = [110, 315, 525, 730], [90, 240, 390, 540]


def icon(name, x, y, size, locked):
    svg = (HERE / "assets/icons" / f"{name}.svg").read_text().strip()
    if locked:
        svg = re.sub(r'(fill|stroke)="#[0-9A-Fa-f]{6}"', r'\1="#6e7681"', svg)
    return svg.replace("<svg ", f'<svg x="{x}" y="{y}" width="{size}" height="{size}" ', 1)


def main():
    now = [s[0] for s in STOPS].index(NOW)
    pts = []
    for i in range(len(STOPS)):
        row, col = divmod(i, 4)
        pts.append((XS[col if row % 2 == 0 else 3 - col], TOP + YS[row]))
    line = lambda p: " ".join(f"{x},{y}" for x, y in p)

    parts = []
    for i, ((label, name), (x, y)) in enumerate(zip(STOPS, pts)):
        state = "done" if i < now else "now" if i == now else "lock"
        ring = {"done": "#2ea043", "now": "#ffd866", "lock": "#30363d"}[state]
        text = "#6e7681" if state == "lock" else "#ffffff"
        cls = ' class="now"' if state == "now" else ""
        tw = len(label) * 9 + 12
        parts.append(
            f'<circle{cls} cx="{x}" cy="{y}" r="29" fill="#000" stroke="{ring}" stroke-width="4"/>'
            + icon(name, x - 15, y - 15, 30, state == "lock" and name != "flag")  # the goal stays gold
            + f'<rect x="{x - tw / 2}" y="{y + 38}" width="{tw}" height="20" rx="4" fill="#000" fill-opacity=".65"/>'
            + f'<text x="{x}" y="{y + 53}" fill="{text}" font-size="9" text-anchor="middle">{label}</text>'
        )

    px, py = pts[now]
    font = base64.b64encode((HERE / "assets/ps2p.woff2").read_bytes()).decode()
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{TOP + 640}" viewBox="0 0 {W} {TOP + 640}" role="img" aria-label="Yunus's road to full-stack: {PERCENT}% done, now learning {NOW.title()}">
<style>
@font-face{{font-family:P;src:url(data:font/woff2;base64,{font}) format("woff2")}}
text{{font-family:P,monospace}}
@keyframes march{{to{{stroke-dashoffset:-28}}}}
.march{{animation:march 1.2s linear infinite}}
@keyframes bob{{50%{{transform:translateY(-8px)}}}}
.pin{{animation:bob 1.2s ease-in-out infinite}}
@keyframes glow{{50%{{stroke-opacity:.25}}}}
.now{{animation:glow 1.2s ease-in-out infinite}}
@keyframes grow{{from{{width:0}}}}
.bar{{animation:grow 2s ease-out}}
</style>
<rect width="{W}" height="{TOP + 640}" rx="14" fill="#0d1117"/>
<text x="{W / 2}" y="48" fill="#e6edf3" font-size="24" text-anchor="middle">YUNUS'S ROAD TO</text>
<text x="{W / 2}" y="104" fill="#7ee787" font-size="36" text-anchor="middle">FULL-STACK</text>
<rect x="3" y="{TOP}" width="{W - 6}" height="634" rx="12" fill="#13241a" stroke="#e6edf3" stroke-width="3"/>
<polyline points="{line(pts)}" fill="none" stroke="#3a4a3f" stroke-width="26" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 18"/>
<polyline points="{line(pts[:now + 1])}" fill="none" stroke="#c9b27a" stroke-width="26" stroke-linejoin="round" stroke-linecap="round"/>
<polyline class="march" points="{line(pts[:now + 1])}" fill="none" stroke="#f5e6b8" stroke-width="3" stroke-dasharray="14 14" stroke-linecap="round"/>
{"".join(parts)}
<g class="pin"><rect x="{px - 62}" y="{py - 78}" width="124" height="26" fill="#ffd866"/>
<text x="{px}" y="{py - 60}" fill="#1f2328" font-size="9" text-anchor="middle">YOU ARE HERE</text>
<path d="M{px - 8} {py - 52}h16l-8 10z" fill="#ffd866"/></g>
<rect x="{W / 2 - 200}" y="130" width="230" height="14" fill="#30363d"/>
<rect class="bar" x="{W / 2 - 200}" y="130" width="{230 * PERCENT / 100}" height="14" fill="#7ee787"/>
<text x="{W / 2 + 44}" y="143" fill="#e6edf3" font-size="12">{PERCENT}% EXPLORED</text>
</svg>'''
    (HERE / "road.svg").write_text(svg)
    print(f"road.svg written: on {NOW}, {PERCENT}%")


if __name__ == "__main__":
    main()
