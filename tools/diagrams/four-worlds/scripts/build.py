W, H = 1200, 790
ink, body, quiet, line = "#161616", "#2f2f2f", "#6b6b6b", "#e4e4e0"
STATO, CAPITO, NONE = "#3d6fd6", "#8a4fd1", "#9a9a9a"
cards = [
  dict(k="A", x=236, y=196, c="#d13c3c", title="Capitalist interstate system",
       chips=[("Interstate race", STATO, 146), ("Market race", CAPITO, 124)],
       desc=["Both races, coupled by the national growth race:", "firm lead → growth lead → military lead"],
       note="The actually-existing world", risk="Highest", level=4),
  dict(k="B", x=700, y=196, c="#e39a12", title="Capitalist world-empire",
       chips=[("Market race", CAPITO, 124)],
       desc=["Firms still race for monopoly;", "a single regulator may be captured"],
       note="Unstable in Wallerstein’s typology", risk="Reduced, not removed", level=2),
  dict(k="C", x=236, y=480, c="#e39a12", title="Non-capitalist interstate system",
       chips=[("Interstate race", STATO, 146)],
       desc=["The security dilemma still drives", "arms races between states"],
       note="Cf. Cold War weapons races", risk="Reduced, not removed", level=2),
  dict(k="D", x=700, y=480, c="#2a9d4b", title="Non-capitalist world-government",
       chips=[("Neither race", NONE, 124)],
       desc=["Coordination and restraint", "become possible"],
       note="Residual: technical failure, lock-in", risk="Lowest, not zero", level=1),
]
CW, CH = 440, 260
o = []
a = o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter Tight">')
a(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
a('<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#8c8c8c"/></marker>')
for c in cards:
    a(f'<clipPath id="clip{c["k"]}"><rect x="{c["x"]}" y="{c["y"]}" width="{CW}" height="{CH}" rx="14"/></clipPath>')
a('</defs>')
a(f'<text x="56" y="66" font-size="27" font-weight="700" fill="{ink}" letter-spacing="-0.2">Removing either race lowers AI risk; removing both is the passable route</text>')
a(f'<text x="56" y="98" font-size="16" fill="{quiet}">Four possible worlds, by political structure and economic logic</text>')
# column headers
for cx, name, sub in [(456, "Many states", "Interstate system"), (920, "One authority", "World-empire or world-government")]:
    a(f'<text x="{cx}" y="156" text-anchor="middle" font-size="17" font-weight="700" fill="{ink}">{name}</text>')
    a(f'<text x="{cx}" y="177" text-anchor="middle" font-size="13.5" fill="{quiet}">{sub}</text>')
a(f'<line x1="604" x2="770" y1="150" y2="150" stroke="#8c8c8c" stroke-width="1.5" marker-end="url(#ar)"/>')
a(f'<text x="688" y="139" text-anchor="middle" font-size="12" fill="{STATO}" font-weight="600">removes statogenic driver</text>')
# row labels
for cy, name, sub in [(330, "Capitalist", "Endless accumulation"), (614, "Non-capitalist", "No endless accumulation")]:
    a(f'<text x="90" y="{cy}" font-size="17" font-weight="700" fill="{ink}">{name}</text>')
    a(f'<text x="90" y="{cy+20}" font-size="12" fill="{quiet}">{sub}</text>')
a(f'<line x1="72" x2="72" y1="372" y2="572" stroke="#8c8c8c" stroke-width="1.5" marker-end="url(#ar)"/>')
a(f'<text transform="translate(62 472) rotate(-90)" text-anchor="middle" font-size="12" fill="{CAPITO}" font-weight="600">removes capitalogenic driver</text>')
for c in cards:
    x, y, col = c["x"], c["y"], c["c"]
    a(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="14" fill="#ffffff" stroke="{line}" stroke-width="1.5"/>')
    a(f'<rect x="{x}" y="{y}" width="7" height="{CH}" fill="{col}" clip-path="url(#clip{c["k"]})"/>')
    a(f'<circle cx="{x+50}" cy="{y+46}" r="18" fill="{col}"/>')
    a(f'<text x="{x+50}" y="{y+52}" text-anchor="middle" font-size="17" font-weight="700" fill="#ffffff">{c["k"]}</text>')
    a(f'<text x="{x+80}" y="{y+53}" font-size="19.5" font-weight="700" fill="{ink}" letter-spacing="-0.1">{c["title"]}</text>')
    cx = x + 32
    for label, dot, w in c["chips"]:
        a(f'<rect x="{cx}" y="{y+80}" width="{w}" height="28" rx="14" fill="#f3f3f0"/>')
        a(f'<circle cx="{cx+16}" cy="{y+94}" r="4.5" fill="{dot}"/>')
        a(f'<text x="{cx+28}" y="{y+99}" font-size="13.5" font-weight="600" fill="{body}">{label}</text>')
        cx += w + 10
    for i, t in enumerate(c["desc"]):
        a(f'<text x="{x+32}" y="{y+142+22*i}" font-size="15" fill="{body}">{t}</text>')
    a(f'<text x="{x+32}" y="{y+194}" font-size="13.5" fill="{quiet}" font-style="italic">{c["note"]}</text>')
    a(f'<line x1="{x+32}" x2="{x+CW-32}" y1="{y+210}" y2="{y+210}" stroke="{line}"/>')
    a(f'<text x="{x+32}" y="{y+238}" font-size="11.5" font-weight="700" fill="{quiet}" letter-spacing="1.2">RISK</text>')
    a(f'<text x="{x+74}" y="{y+238}" font-size="15" font-weight="700" fill="{ink}">{c["risk"]}</text>')
    for i in range(4):
        bx = x + CW - 32 - (4 - i) * 30 + 4
        a(f'<rect x="{bx}" y="{y+229}" width="26" height="9" rx="4.5" fill="{col if i < c["level"] else "#e7e7e3"}"/>')
a(f'<text x="56" y="772" font-size="13" fill="{quiet}">Moving right removes the statogenic driver (the interstate race); moving down removes the capitalogenic driver (the market race).</text>')
a('</svg>')
open("/home/claude/fourworlds/four-worlds.svg", "w").write("\n".join(o))
