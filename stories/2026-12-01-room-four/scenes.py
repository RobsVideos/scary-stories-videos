"""Scenes for Room Four."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

DEFS = '''
<pattern id="scan" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="3" fill="#000" opacity="0.35"/></pattern>
<linearGradient id="cctv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1512"/><stop offset="1" stop-color="#1d2a24"/></linearGradient>
<linearGradient id="wallc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1a2420"/><stop offset="0.5" stop-color="#2b3a33"/><stop offset="1" stop-color="#16201c"/></linearGradient>
<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05060f"/><stop offset="0.6" stop-color="#151530"/><stop offset="1" stop-color="#2a1c33"/></linearGradient>
<linearGradient id="hall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0a0e"/><stop offset="1" stop-color="#1c1418"/></linearGradient>
<linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5468"/><stop offset="1" stop-color="#232837"/></linearGradient>
<radialGradient id="screenglow" cx="0.5" cy="0.5" r="0.6"><stop offset="0" stop-color="#3f6a58"/><stop offset="1" stop-color="#0f1a16"/></radialGradient>
'''


def overlay_cctv(cam="CAM 4", t="12:01:07"):
    return (f'<rect width="{W}" height="{H}" fill="url(#scan)"/>'
            + "".join(f'<rect x="{rnd.randint(0, W)}" y="{rnd.randint(0, H)}" width="{rnd.randint(2, 6)}" height="2" fill="#cfe8dc" opacity="{rnd.uniform(.05, .25):.2f}"/>' for _ in range(500))
            + f'<circle cx="600" cy="120" r="14" fill="#ff2a2a"/><text x="626" y="133" font-family="{MONO}" font-size="38" fill="#d6e6dc">REC</text>'
            + f'<text x="1320" y="133" text-anchor="end" font-family="{MONO}" font-size="38" fill="#d6e6dc">{cam}</text>'
            + f'<text x="1320" y="980" text-anchor="end" font-family="{MONO}" font-size="36" fill="#d6e6dc" opacity="0.9">{t}</text>')


def room_bg():
    """CCTV view of the escape room: back wall, floor, bookshelf left, safe and trunk."""
    o = [f'<rect width="{W}" height="{H}" fill="url(#cctv)"/>',
         '<polygon points="300,160 1620,160 1620,720 300,720" fill="url(#wallc)"/>',
         '<polygon points="0,1080 300,720 1620,720 1920,1080" fill="#121a16"/>',
         '<polygon points="0,0 300,160 300,720 0,1080" fill="#101714"/>',
         '<polygon points="1920,0 1620,160 1620,720 1920,1080" fill="#101714"/>',
         # ceiling lamp glow
         glow(960, 200, 260, "#cfe8dc", 0.12)]
    return "".join(o)


def bookshelf(x, open_=False):
    o = [f'<rect x="{x}" y="260" width="300" height="470" fill="#0b100e"/>']
    for r in range(4):
        y = 300 + r * 105
        o.append(f'<rect x="{x + 14}" y="{y + 80}" width="272" height="10" fill="#26332d"/>')
        bx = x + 20
        for k in range(9):
            w = 18 + (k * 7 + r * 5) % 14; h = 50 + (k * 11 + r) % 26
            o.append(f'<rect x="{bx}" y="{y + 80 - h}" width="{w}" height="{h}" fill="{["#3a4a42", "#2c3b34", "#4a5c52"][k % 3]}"/>')
            bx += w + 4
    if open_:
        o.insert(0, f'<rect x="{x + 300}" y="260" width="60" height="470" fill="#000"/>')
    return "".join(o)


def safe(x, y, open_=True):
    o = [f'<rect x="{x}" y="{y}" width="170" height="170" fill="#26332d"/><rect x="{x + 12}" y="{y + 12}" width="146" height="146" fill="#0a0f0d"/>']
    if open_:
        o.append(f'<polygon points="{x + 170},{y} {x + 240},{y + 20} {x + 240},{y + 150} {x + 170},{y + 170}" fill="#3a4a42"/>')
    return "".join(o)


def trunk(x, y, open_=True):
    o = [f'<rect x="{x}" y="{y}" width="260" height="120" fill="#2c3b34"/><rect x="{x}" y="{y + 50}" width="260" height="10" fill="#1a2420"/>']
    if open_:
        o.append(f'<polygon points="{x},{y} {x + 260},{y} {x + 240},{y - 90} {x + 20},{y - 90}" fill="#3a4a42"/>')
    return "".join(o)


def woman(cx, base, h=520, facing=False, paper=False):
    """Woman in a long gray coat; seen from behind unless facing."""
    hw = h * 0.13
    o = [f'<g>',
         # coat
         f'<path d="M{cx - hw * 1.3:.0f} {base} L{cx - hw:.0f} {base - h * .6:.0f} C{cx - hw * 1.2:.0f} {base - h * .74:.0f} {cx - hw * .8:.0f} {base - h * .8:.0f} {cx:.0f} {base - h * .8:.0f} '
         f'C{cx + hw * .8:.0f} {base - h * .8:.0f} {cx + hw * 1.2:.0f} {base - h * .74:.0f} {cx + hw:.0f} {base - h * .6:.0f} L{cx + hw * 1.3:.0f} {base} Z" fill="#7d8a84"/>',
         f'<path d="M{cx} {base - h * .78:.0f} L{cx} {base}" stroke="#5a6660" stroke-width="4"/>',
         # legs
         f'<rect x="{cx - hw * .6:.0f}" y="{base}" width="{hw * .35:.0f}" height="{h * .08:.0f}" fill="#1a2420"/>',
         f'<rect x="{cx + hw * .25:.0f}" y="{base}" width="{hw * .35:.0f}" height="{h * .08:.0f}" fill="#1a2420"/>',
         # head + hair
         f'<ellipse cx="{cx}" cy="{base - h * .88:.0f}" rx="{h * .075:.0f}" ry="{h * .09:.0f}" fill="#141c18"/>']
    if facing:
        o.append(f'<ellipse cx="{cx}" cy="{base - h * .87:.0f}" rx="{h * .05:.0f}" ry="{h * .07:.0f}" fill="#b9c8c0"/>')
        o.append(f'<path d="M{cx - h * .075:.0f} {base - h * .88:.0f} C{cx - h * .07:.0f} {base - h * .97:.0f} {cx + h * .07:.0f} {base - h * .97:.0f} {cx + h * .075:.0f} {base - h * .88:.0f} L{cx + h * .08:.0f} {base - h * .75:.0f} L{cx + h * .04:.0f} {base - h * .8:.0f} L{cx + h * .03:.0f} {base - h * .9:.0f} L{cx - h * .03:.0f} {base - h * .9:.0f} L{cx - h * .04:.0f} {base - h * .8:.0f} L{cx - h * .08:.0f} {base - h * .75:.0f}Z" fill="#141c18"/>')
        o.append(f'<g fill="#0a0f0d"><ellipse cx="{cx - h * .018:.0f}" cy="{base - h * .87:.0f}" rx="{h * .01:.0f}" ry="{h * .013:.0f}"/><ellipse cx="{cx + h * .018:.0f}" cy="{base - h * .87:.0f}" rx="{h * .01:.0f}" ry="{h * .013:.0f}"/></g>')
    else:
        o.append(f'<path d="M{cx - h * .075:.0f} {base - h * .88:.0f} L{cx - h * .08:.0f} {base - h * .74:.0f} L{cx + h * .08:.0f} {base - h * .74:.0f} L{cx + h * .075:.0f} {base - h * .88:.0f}Z" fill="#141c18"/>')
    if paper:
        px, py, pw, ph = cx - 210, base - h * .7, 420, 230
        o.append(f'<rect x="{px:.0f}" y="{py:.0f}" width="{pw}" height="{ph}" fill="#e6efe9" transform="rotate(-3 {cx} {py + ph / 2:.0f})"/>')
        o.append(f'<g transform="rotate(-3 {cx} {py + ph / 2:.0f})" font-family="{SANS}" font-weight="700" fill="#1a1a1a" text-anchor="middle">'
                 f'<text x="{cx}" y="{py + 95:.0f}" font-size="60">PLEASE</text><text x="{cx}" y="{py + 180:.0f}" font-size="60">ONE HINT</text></g>')
        for sx in (-1, 1):
            o.append(f'<ellipse cx="{cx + sx * 190:.0f}" cy="{py + ph / 2 + 20:.0f}" rx="22" ry="30" fill="#b9c8c0"/>')
    o.append('</g>')
    return "".join(o)


def timer(cx, cy, text, lit=True, scale=1.0):
    w, h = 300 * scale, 110 * scale
    col = "#ff2a2a" if lit else "#4a1414"
    o = [f'<rect x="{cx - w / 2 - 10:.0f}" y="{cy - h / 2 - 10:.0f}" width="{w + 20:.0f}" height="{h + 20:.0f}" rx="8" fill="#050505" stroke="#2a2a2a" stroke-width="4"/>']
    if lit:
        o.append(glow(cx, cy, 200 * scale, "#ff1a1a", 0.45))
    o.append(f'<text x="{cx}" y="{cy + 32 * scale:.0f}" text-anchor="middle" font-family="{MONO}" font-weight="700" font-size="{92 * scale:.0f}" fill="{col}">{text}</text>')
    return "".join(o)


# S1 — strip-mall escape room at night
lot = "".join(f'<line x1="{x}" y1="900" x2="{x - 120}" y2="1080" stroke="#c9c3a8" stroke-width="5" opacity="0.25"/>' for x in range(200, 1900, 260))
s1 = f'''<rect width="{W}" height="{H}" fill="url(#night)"/>{stars(90, 380, 0.5)}{moon(1500, 180, 70)}
<rect x="380" y="330" width="1160" height="490" fill="#0b0a10"/>
<rect x="360" y="310" width="1200" height="40" fill="#07060a"/>
<rect x="560" y="380" width="800" height="110" rx="10" fill="#120709"/>
{glow(960, 435, 380, "#ff2a3a", 0.35)}
<text x="960" y="462" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="78" letter-spacing="10" fill="#ff4a55">ESCAPE ROOMS</text>
<text x="960" y="462" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="78" letter-spacing="10" fill="#ff4a55" filter="url(#blur8)" opacity="0.8">ESCAPE ROOMS</text>
<rect x="560" y="540" width="520" height="280" fill="#1a2a26"/>
<rect x="560" y="540" width="520" height="280" fill="#7fc0a8" opacity="0.18" filter="url(#blur30)"/>
<rect x="640" y="640" width="190" height="120" fill="#2e5a4c"/><rect x="852" y="650" width="150" height="110" fill="#264a40"/>
{glow(740, 700, 160, "#6fe0b8", 0.35)}
<g fill="#05060a"><ellipse cx="720" cy="740" rx="46" ry="54"/><path d="M640 820 C640 770 670 760 720 760 C770 760 800 770 800 820Z"/></g>
<rect x="700" y="770" width="260" height="20" fill="#0a0d0c"/>
<line x1="820" y1="540" x2="820" y2="820" stroke="#0b0a10" stroke-width="8"/>
<rect x="1140" y="560" width="170" height="260" fill="#090810"/><circle cx="1290" cy="700" r="6" fill="#555"/>
<rect x="1350" y="560" width="150" height="200" fill="#090810"/>
<path d="M0 820 L1920 820 L1920 1080 L0 1080Z" fill="#100e16"/>{lot}
<rect x="250" y="300" width="12" height="520" fill="#07060a"/><path d="M256 300 q60 -20 110 10" stroke="#07060a" stroke-width="10" fill="none"/>
{glow(360, 320, 120, "#ffcf8a", 0.3)}
{fog(860, op=0.12)}'''
save("s1", svg(s1, DEFS))

# S2 / S2b — Room Four door with timer above
def door_scene(lit):
    t = timer(960, 230, "59:59" if lit else "60:00", lit)
    red = glow(960, 600, 420, "#ff1a1a", 0.12) if lit else ""
    return f'''<rect width="{W}" height="{H}" fill="url(#hall)"/>
<polygon points="0,0 560,180 560,860 0,1080" fill="#130d10"/><polygon points="1920,0 1360,180 1360,860 1920,1080" fill="#130d10"/>
<polygon points="0,1080 560,860 1360,860 1920,1080" fill="#1a1215"/>
<rect x="560" y="180" width="800" height="680" fill="#1f171b"/>
<rect x="700" y="340" width="520" height="520" fill="#0d090b"/>
<rect x="720" y="360" width="480" height="500" fill="#2a1d20"/>
<rect x="750" y="390" width="420" height="200" fill="none" stroke="#1a1012" stroke-width="6"/>
<rect x="750" y="620" width="420" height="210" fill="none" stroke="#1a1012" stroke-width="6"/>
<rect x="890" y="420" width="140" height="130" rx="8" fill="#b5a27a"/>
<text x="960" y="520" text-anchor="middle" font-family="{SERIF}" font-weight="700" font-size="100" fill="#2a1d20">4</text>
<rect x="1110" y="600" width="18" height="70" rx="6" fill="#8a7a5a"/>
<path d="M1060 660 q0 -55 40 -55 q40 0 40 55" stroke="#9a9aa0" stroke-width="12" fill="none"/>
<rect x="1040" y="650" width="120" height="100" rx="12" fill="#6a6a72"/><circle cx="1100" cy="695" r="12" fill="#222"/>
{t}{red}
<polygon points="720,860 1200,860 1300,1080 620,1080" fill="#ff3030" opacity="{0.08 if lit else 0.02}"/>
{fog(900, "#806070", 0.08, 80)}'''
save("s2", svg(door_scene(False), DEFS))
save("s2b", svg(door_scene(True), DEFS))

# S3 — CCTV: woman solving puzzles, bookshelf swung, safe open, trunk open
s3 = room_bg() + bookshelf(420, True) + safe(1180, 520) + trunk(1180, 760) + woman(900, 860, 520) + overlay_cctv(t="12:01:07")
save("s3", svg(s3, DEFS))

# S4 — CCTV: the last lock, she stops
s4 = (room_bg() + bookshelf(320, True) + safe(1350, 520) +
      '<rect x="760" y="240" width="420" height="480" fill="#0b100e"/><rect x="780" y="260" width="380" height="460" fill="#26332d"/>'
      '<path d="M940 480 q0 -60 40 -60 q40 0 40 60" stroke="#9fb0a8" stroke-width="14" fill="none"/>'
      '<rect x="910" y="470" width="140" height="120" rx="14" fill="#8a9a92"/><rect x="950" y="510" width="60" height="30" fill="#1a2420"/>'
      + glow(980, 530, 120, "#cfe8dc", 0.25) + woman(980, 900, 500) + overlay_cctv(t="12:47:52"))
save("s4", svg(s4, DEFS))

# S5 — CCTV: facing the camera holding the paper
s5 = (room_bg() + '<rect x="760" y="240" width="420" height="480" fill="#0b100e"/><rect x="780" y="260" width="380" height="460" fill="#26332d"/>'
      + woman(960, 1180, 1000, facing=True, paper=True) + overlay_cctv(t="12:52:30"))
save("s5", svg(s5, DEFS))

# S6 / S6b — the control desk, my silhouette, timer at zero; then the empty room
def desk(view, tt, tlit=True):
    return f'''<rect width="{W}" height="{H}" fill="#07070a"/>
<rect x="560" y="170" width="800" height="520" rx="16" fill="#111"/>
<svg x="590" y="200" width="740" height="460" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice">{view}</svg>
{glow(960, 430, 520, "#6fe0b8", 0.18)}
<rect x="900" y="690" width="120" height="70" fill="#0e0e10"/><rect x="800" y="750" width="320" height="18" fill="#0e0e10"/>
{timer(1230, 105, tt, tlit, 0.6)}
<rect x="300" y="830" width="1320" height="250" fill="#141210"/>
<rect x="760" y="860" width="420" height="70" rx="8" fill="#26262a"/>
{"".join(f'<rect x="{780 + i * 34}" y="{872 + r * 20}" width="26" height="14" rx="3" fill="#3a3a40"/>' for i in range(12) for r in range(3))}
<g fill="#030304"><ellipse cx="680" cy="620" rx="85" ry="104"/>
<path d="M460 1080 C460 830 550 735 680 735 C810 735 900 830 900 1080Z"/></g>
<path d="M600 730 Q700 690 760 600" stroke="#6fe0b8" stroke-width="4" fill="none" opacity="0.25"/>'''
s6_view = room_bg() + '<rect x="760" y="240" width="420" height="480" fill="#0b100e"/><rect x="780" y="260" width="380" height="460" fill="#26332d"/>' + woman(960, 1180, 1000, facing=True, paper=True) + overlay_cctv(t="12:59:59")
s6b_view = '<rect width="1920" height="1080" fill="#050807"/>' + room_bg().replace('fill="url(#cctv)"', 'fill="#050807"') + '<rect x="760" y="240" width="420" height="480" fill="#0b100e"/><rect x="780" y="260" width="380" height="460" fill="#26332d"/>' + overlay_cctv(t="01:00:03")
save("s6", svg(desk(s6_view, "00:01"), DEFS))
save("s6b", svg(desk(s6b_view, "00:00"), DEFS))

# S7 — morning, owner in the back office, not looking up
s7 = f'''<rect width="{W}" height="{H}" fill="#14161d"/>
<rect x="1080" y="160" width="420" height="380" fill="url(#dawn)"/>
<line x1="1290" y1="160" x2="1290" y2="540" stroke="#0d0e13" stroke-width="10"/><line x1="1080" y1="350" x2="1500" y2="350" stroke="#0d0e13" stroke-width="10"/>
{"".join(f'<rect x="1080" y="{170 + i * 36}" width="420" height="10" fill="#0d0e13" opacity="0.5"/>' for i in range(10))}
<polygon points="1080,540 1500,540 1700,1080 760,1080" fill="#6a7690" opacity="0.08"/>
<rect x="420" y="220" width="280" height="200" fill="#1e1f26"/>{"".join(f'<rect x="{440 + (i % 4) * 64}" y="{240 + (i // 4) * 84}" width="52" height="64" fill="#3a3d48"/>' for i in range(8))}
<rect x="400" y="700" width="1100" height="30" fill="#0a0b0f"/><rect x="440" y="730" width="30" height="350" fill="#0a0b0f"/><rect x="1430" y="730" width="30" height="350" fill="#0a0b0f"/>
<rect x="820" y="660" width="260" height="40" fill="#cfcab8" transform="rotate(-4 950 680)"/>
<g fill="#06070a"><ellipse cx="900" cy="470" rx="80" ry="96"/><path d="M700 720 C700 580 780 560 900 560 C1020 560 1100 580 1100 720Z"/>
<path d="M760 640 L860 690 L900 700" stroke="#06070a" stroke-width="40" stroke-linecap="round"/></g>
<rect x="1150" y="610" width="70" height="90" rx="6" fill="#2a2420"/>{glow(1185, 600, 50, "#d9d2c0", 0.15)}
{fog(700, "#8090b0", 0.06, 120)}'''
save("s7", svg(s7, DEFS))

# S8 — the staff board: her photo in the gray coat, NIGHTS
pins = ""
s8 = f'''<rect width="{W}" height="{H}" fill="#0c0a0a"/>
<rect x="470" y="150" width="980" height="780" fill="#4a3426"/><rect x="490" y="170" width="940" height="740" fill="#6b4a34"/>
{"".join(f'<circle cx="{rnd.randint(500, 1420)}" cy="{rnd.randint(180, 900)}" r="2" fill="#3a281c"/>' for _ in range(300))}
<g transform="rotate(-5 640 380)"><rect x="530" y="230" width="220" height="260" fill="#d8d2c4"/><rect x="545" y="245" width="190" height="180" fill="#3a3f48"/></g>
<g transform="rotate(4 1300 380)"><rect x="1190" y="240" width="220" height="260" fill="#d8d2c4"/><rect x="1205" y="255" width="190" height="180" fill="#40382f"/></g>
<g transform="rotate(-2 960 560)">
<rect x="780" y="300" width="360" height="460" fill="#e6e0d2"/>
<rect x="805" y="325" width="310" height="320" fill="#2d3a34"/>
<svg x="805" y="325" width="310" height="320" viewBox="700 300 520 540">{woman(960, 980, 640, facing=True)}</svg>
<text x="960" y="720" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="40" fill="#2a2420">NIGHTS</text>
<circle cx="960" cy="318" r="12" fill="#c0202a"/></g>
<circle cx="640" cy="240" r="10" fill="#c9a23a"/><circle cx="1300" cy="250" r="10" fill="#c9a23a"/>
{glow(960, 520, 300, "#ffb54a", 0.12)}
<rect x="820" y="790" width="300" height="70" fill="#f0e8c8" transform="rotate(3 970 825)"/>
<text x="970" y="840" text-anchor="middle" font-family="{SANS}" font-size="34" font-weight="700" fill="#b01a22" transform="rotate(3 970 825)">LAST WINTER</text>'''
save("s8", svg(s8, DEFS))
