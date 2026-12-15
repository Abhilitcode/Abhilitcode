#!/usr/bin/env python3
"""
Renders a themed contribution-activity graph (last 31 days) as an SVG.

Runs inside GitHub Actions (see .github/workflows/profile-graphics.yml):
    GITHUB_TOKEN=... USERNAME=Abhilitcode python scripts/activity_graph.py

Uses only the standard library. Output: assets/generated/activity-graph.svg
For a local preview without a token:  python scripts/activity_graph.py --demo
"""
import datetime as dt
import json
import os
import random
import sys
import urllib.request

DAYS = 31
W, H = 1200, 380
PAD_L, PAD_R, PAD_T, PAD_B = 70, 36, 86, 58

BG, LINE, GRID, TEXT, MUTED = "#0D1117", "#232838", "#1A1F2B", "#F0F6FC", "#8B949E"
PURPLE, BLUE, CYAN = "#8B5CF6", "#3B82F6", "#22D3EE"
SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Inter, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace"

QUERY = """query($login:String!,$from:DateTime!,$to:DateTime!){
  user(login:$login){contributionsCollection(from:$from,to:$to){
    contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""


def fetch(user, token):
    to = dt.datetime.now(dt.timezone.utc)
    frm = to - dt.timedelta(days=DAYS + 1)
    body = json.dumps({"query": QUERY, "variables": {
        "login": user, "from": frm.isoformat(), "to": to.isoformat()}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Authorization": f"bearer {token}", "Content-Type": "application/json",
        "User-Agent": "profile-activity-graph"})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    if "errors" in data:
        raise SystemExit(data["errors"])
    days = [d for w in data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
            for d in w["contributionDays"]]
    days.sort(key=lambda d: d["date"])
    return [(d["date"], d["contributionCount"]) for d in days][-DAYS:]


def demo():
    today = dt.date.today()
    return [((today - dt.timedelta(days=DAYS - 1 - i)).isoformat(), random.choice([0, 0, 1, 2, 3, 5, 8, 4, 2]))
            for i in range(DAYS)]


def nice_max(v):
    for step in (4, 8, 12, 16, 20, 40, 60, 80, 100, 200, 400, 800):
        if v <= step:
            return step
    return v


def render(days, user):
    counts = [c for _, c in days]
    top = nice_max(max(counts + [1]))
    pw, ph = W - PAD_L - PAD_R, H - PAD_T - PAD_B
    xs = [PAD_L + i * pw / (len(days) - 1) for i in range(len(days))]
    ys = [PAD_T + ph - c / top * ph for c in counts]

    # smooth path (Catmull-Rom -> cubic Bezier), clamped to the plot area
    def path(points):
        d = f"M{points[0][0]:.1f},{points[0][1]:.1f}"
        for i in range(len(points) - 1):
            p0 = points[max(i - 1, 0)]
            p1, p2 = points[i], points[i + 1]
            p3 = points[min(i + 2, len(points) - 1)]
            c1 = (p1[0] + (p2[0] - p0[0]) / 6, min(PAD_T + ph, p1[1] + (p2[1] - p0[1]) / 6))
            c2 = (p2[0] - (p3[0] - p1[0]) / 6, min(PAD_T + ph, p2[1] - (p3[1] - p1[1]) / 6))
            d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
        return d

    pts = list(zip(xs, ys))
    line = path(pts)
    area = line + f" L{xs[-1]:.1f},{PAD_T + ph} L{xs[0]:.1f},{PAD_T + ph} Z"
    total = sum(counts)
    active = sum(1 for c in counts if c)

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="{user} contributions over the last {DAYS} days: {total}">']
    o.append(f'''<defs>
<linearGradient id="ln" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PURPLE}"/><stop offset=".5" stop-color="{BLUE}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".35"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></linearGradient>
<style>.draw{{stroke-dasharray:1;stroke-dashoffset:1;animation:d 2.4s ease-out forwards}}@keyframes d{{to{{stroke-dashoffset:0}}}}
.fade{{opacity:0;animation:f 1.2s ease-out .6s forwards}}@keyframes f{{to{{opacity:1}}}}
@media (prefers-reduced-motion: reduce){{.draw{{animation:none;stroke-dashoffset:0}}.fade{{animation:none;opacity:1}}}}</style>
</defs>''')
    o.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="{BG}" stroke="{LINE}"/>')
    o.append(f'<text x="{PAD_L}" y="44" font-family="{SANS}" font-size="22" font-weight="700" fill="{TEXT}">Contribution activity</text>')
    o.append(f'<text x="{PAD_L}" y="66" font-family="{MONO}" font-size="13" fill="{MUTED}">last {DAYS} days</text>')
    o.append(f'<text x="{W - PAD_R}" y="44" text-anchor="end" font-family="{MONO}" font-size="15" fill="{CYAN}">'
             f'{total} contributions</text>')
    o.append(f'<text x="{W - PAD_R}" y="66" text-anchor="end" font-family="{MONO}" font-size="13" fill="{MUTED}">'
             f'{active}/{DAYS} active days</text>')
    for k in range(5):
        v = top * k / 4
        y = PAD_T + ph - ph * k / 4
        o.append(f'<line x1="{PAD_L}" y1="{y:.1f}" x2="{W - PAD_R}" y2="{y:.1f}" stroke="{GRID}"/>')
        o.append(f'<text x="{PAD_L - 14}" y="{y + 4:.1f}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">{v:g}</text>')
    for i, (date, _) in enumerate(days):
        if i % 5 == 0 or i == len(days) - 1:
            label = dt.date.fromisoformat(date).strftime("%d %b")
            anchor = "end" if i == len(days) - 1 else "middle"
            o.append(f'<text x="{xs[i]:.1f}" y="{H - 26}" text-anchor="{anchor}" font-family="{MONO}" font-size="12" fill="{MUTED}">{label}</text>')
    o.append(f'<path class="fade" d="{area}" fill="url(#ar)"/>')
    o.append(f'<path class="draw" pathLength="1" d="{line}" fill="none" stroke="url(#ln)" stroke-width="3" stroke-linecap="round"/>')
    for x, y, c in zip(xs, ys, counts):
        o.append(f'<circle class="fade" cx="{x:.1f}" cy="{y:.1f}" r="{4 if c else 2.5}" fill="{BG}" '
                 f'stroke="{CYAN if c else MUTED}" stroke-width="2"/>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    user = os.environ.get("USERNAME", "Abhilitcode")
    days = demo() if "--demo" in sys.argv else fetch(user, os.environ["GITHUB_TOKEN"])
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "generated")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "activity-graph.svg"), "w", encoding="utf-8") as f:
        f.write(render(days, user))
    print("wrote", os.path.join(out, "activity-graph.svg"), "total", sum(c for _, c in days))
