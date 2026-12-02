"""Scenes for The Snow Globe."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

DEFS = (sky("gsky", "#060a1a", "#18244a", "#34466e")
        + sky("nsky", "#03050c", "#0e1630", "#2a3558")
        + '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a2c18"/><stop offset="1" stop-color="#1e110a"/></linearGradient>'
        + '<linearGradient id="desk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1a10"/><stop offset="1" stop-color="#0c0705"/></linearGradient>'
        + '<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0a10"/><stop offset="1" stop-color="#1c1418"/></linearGradient>'
        + '<radialGradient id="glass" cx="0.38" cy="0.32" r="0.75"><stop offset="0" stop-color="#ffffff" stop-opacity="0.10"/><stop offset="0.7" stop-color="#9fb4e8" stop-opacity="0.04"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0.22"/></radialGradient>'
        + '<radialGradient id="redroom" cx="0.5" cy="0.5" r="0.6"><stop offset="0" stop-color="#ff5a3a"/><stop offset="1" stop-color="#5a0d0a"/></radialGradient>'
        + '<clipPath id="gclip"><circle cx="960" cy="460" r="330"/></clipPath>'
        + '<filter id="blur3"><feGaussianBlur stdDeviation="3"/></filter><filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>')


def flakes(n, x0, x1, y0, y1, r=(2, 5), op=0.85, seed=1):
    g = random.Random(seed)
    return "".join(f'<circle cx="{g.randint(x0, x1)}" cy="{g.randint(y0, y1)}" r="{g.uniform(*r):.1f}" fill="#f2f5ff" opacity="{g.uniform(0.35, op):.2f}"/>' for _ in range(n))


def swirl(n, cx, cy, rmax, seed=2, op=0.9, up=False):
    """Snow streaks on curving paths (a shaken globe)."""
    g = random.Random(seed); out = []
    for _ in range(n):
        a = g.uniform(0, 6.283); rr = g.uniform(30, rmax)
        import math
        x = cx + rr * math.cos(a); y = cy + rr * math.sin(a)
        dx = -math.sin(a) * g.uniform(10, 26); dy = math.cos(a) * g.uniform(10, 26)
        if up: dy = -abs(dy) - 12
        out.append(f'<path d="M{x:.0f} {y:.0f} q{dx/2:.0f} {dy/2 - 4:.0f} {dx:.0f} {dy:.0f}" stroke="#f2f5ff" stroke-width="{g.uniform(2.5, 5):.1f}" stroke-linecap="round" fill="none" opacity="{g.uniform(0.4, op):.2f}"/>')
    return "".join(out)


def tiny_house(x=960, base=620, s=1.0, door_open=False, upstairs=False, porch=True, body="#141826", roof="#0b0e18"):
    """Two-storey house with blue shutters and a crooked porch light. x = centre, base = ground."""
    def P(px, py): return f"{x + px * s:.0f},{base + py * s:.0f}"
    def R(px, py, w, h, fill, extra=""): return f'<rect x="{x + px*s:.0f}" y="{base + py*s:.0f}" width="{w*s:.0f}" height="{h*s:.0f}" fill="{fill}" {extra}/>'
    o = []
    o.append(f'<polygon points="{P(-150,-200)} {P(150,-200)} {P(150,0)} {P(-150,0)}" fill="{body}"/>')
    o.append(f'<polygon points="{P(-175,-195)} {P(0,-300)} {P(175,-195)}" fill="{roof}"/>')
    o.append(f'<path d="M{x-175*s:.0f} {base-195*s:.0f} L{x:.0f} {base-300*s:.0f} L{x+175*s:.0f} {base-195*s:.0f}" stroke="#e8eefc" stroke-width="{9*s:.0f}" fill="none" opacity="0.75" stroke-linecap="round"/>')
    o.append(R(80, -290, 26, 60, roof))
    # upstairs windows
    o.append(R(-110, -170, 56, 60, "#ffb54a" if not upstairs else "#2a1a1e"))
    o.append(R(-110, -170, 56, 60, "#ffb54a" if not upstairs else "#2a1a1e", 'opacity="0.5" filter="url(#blur8)"'))
    if upstairs:
        o.append(R(54, -170, 56, 60, "url(#redroom)"))
        o.append(R(54, -170, 56, 60, "#ff4a2a", 'opacity="0.5" filter="url(#blur8)"'))
        o.append(R(58, -128, 34, 10, "#2a0606"))  # bed
        o.append(R(58, -134, 10, 16, "#2a0606"))
        o.append(f'<ellipse cx="{x+96*s:.1f}" cy="{base-154*s:.1f}" rx="{5*s:.1f}" ry="{6*s:.1f}" fill="#050203"/>')
        o.append(f'<path d="M{x+90*s:.1f} {base-110*s:.1f} L{x+91*s:.1f} {base-144*s:.1f} Q{x+96*s:.1f} {base-150*s:.1f} {x+101*s:.1f} {base-144*s:.1f} L{x+102*s:.1f} {base-110*s:.1f} Z" fill="#050203"/>')
    else:
        o.append(R(54, -170, 56, 60, "#0a0c14"))
    for wx in (-110, 54):
        o.append(f'<line x1="{x+(wx+28)*s:.0f}" y1="{base-170*s:.0f}" x2="{x+(wx+28)*s:.0f}" y2="{base-110*s:.0f}" stroke="{body}" stroke-width="{4*s:.0f}"/>')
        o.append(R(wx - 16, -172, 14, 64, "#2f5fa8")); o.append(R(wx + 58, -172, 14, 64, "#2f5fa8"))
    # downstairs windows
    for wx in (-120, 64):
        o.append(R(wx, -90, 56, 56, "#ffb54a" if wx < 0 else "#0a0c14"))
        o.append(R(wx - 16, -92, 14, 60, "#2f5fa8")); o.append(R(wx + 58, -92, 14, 60, "#2f5fa8"))
    o.append(R(-120, -90, 56, 56, "#ffb54a", 'opacity="0.5" filter="url(#blur8)"'))
    # door
    if door_open:
        o.append(R(-30, -100, 60, 100, "#ffd27a", 'opacity="0.5" filter="url(#blur8)"')); o.append(R(-26, -96, 52, 96, "#000"))
        o.append(f'<polygon points="{P(-26,-96)} {P(-44,-102)} {P(-44,6)} {P(-26,0)}" fill="#3a2418"/>')
    else:
        o.append(R(-26, -96, 52, 96, "#3a2418")); o.append(f'<circle cx="{x+16*s:.0f}" cy="{base-46*s:.0f}" r="{3*s:.1f}" fill="#c9a24a"/>')
    # porch roof + crooked light
    o.append(f'<polygon points="{P(-60,-104)} {P(60,-104)} {P(48,-118)} {P(-48,-118)}" fill="{roof}"/>')
    o.append(f'<line x1="{x-44*s:.0f}" y1="{base-104*s:.0f}" x2="{x-48*s:.0f}" y2="{base:.0f}" stroke="{roof}" stroke-width="{5*s:.0f}"/>')
    o.append(f'<line x1="{x+44*s:.0f}" y1="{base-104*s:.0f}" x2="{x+48*s:.0f}" y2="{base:.0f}" stroke="{roof}" stroke-width="{5*s:.0f}"/>')
    if porch:
        o.append(f'<g transform="rotate(18 {x-38*s:.0f} {base-100*s:.0f})"><line x1="{x-38*s:.0f}" y1="{base-104*s:.0f}" x2="{x-38*s:.0f}" y2="{base-84*s:.0f}" stroke="#111" stroke-width="{2*s:.1f}"/>'
                 f'<circle cx="{x-38*s:.0f}" cy="{base-80*s:.0f}" r="{6*s:.1f}" fill="#ffd27a"/></g>'
                 f'<circle cx="{x-32*s:.0f}" cy="{base-80*s:.0f}" r="{40*s:.0f}" fill="#ffc86a" opacity="0.35" filter="url(#blur14)"/>')
    o.append(f'<rect x="{x-160*s:.0f}" y="{base-6*s:.0f}" width="{320*s:.0f}" height="{10*s:.0f}" fill="#dfe6f5" opacity="0.8"/>')
    return "".join(o)


def globe_inner(fig=None, door_open=False, upstairs=False, storm=False):
    o = ['<rect x="600" y="100" width="720" height="720" fill="url(#gsky)"/>']
    o.append(flakes(40, 640, 1280, 140, 560, (1.5, 3), 0.6, seed=4))
    # pines behind
    for px, ph in ((700, 230), (760, 180), (1180, 210), (1240, 250)):
        o.append(f'<polygon points="{px-ph*.3:.0f},640 {px+ph*.3:.0f},640 {px},{640-ph}" fill="#0a1222"/>')
        o.append(f'<path d="M{px-ph*.18:.0f} {640-ph*.45:.0f} L{px} {640-ph*.62:.0f} L{px+ph*.14:.0f} {640-ph*.5:.0f}" stroke="#d6e0f5" stroke-width="5" fill="none" opacity="0.4"/>')
    o.append('<path d="M600 640 C760 600 1160 600 1320 640 L1320 820 L600 820Z" fill="#c9d3ea"/>')
    o.append('<path d="M600 700 C800 680 1100 690 1320 700 L1320 820 L600 820Z" fill="#aeb9d4"/>')
    o.append(tiny_house(960, 632, 0.62, door_open, upstairs, porch=True))
    o.append('<polygon points="940,634 980,634 1020,790 900,790" fill="#8a96b6" opacity="0.7"/>')
    # little fence at yard edge
    o.append("".join(f'<rect x="{fx}" y="742" width="7" height="30" fill="#1b2034"/>' for fx in list(range(720, 905, 26)) + list(range(1020, 1210, 26))))
    o.append('<rect x="715" y="752" width="190" height="5" fill="#1b2034"/><rect x="1020" y="752" width="190" height="5" fill="#1b2034"/>')
    if fig == "edge": o.append(glow(962, 740, 40, "#e8eefc", 0.35) + figure(962, 790, 112, "#030205"))
    if fig == "half": o.append(glow(960, 680, 34, "#e8eefc", 0.35) + figure(960, 722, 88, "#030205"))
    if fig == "porch":
        o.append(glow(975, 600, 34, "#ffd27a", 0.55) + figure(978, 638, 70, "#030205"))
    if storm:
        o.append('<rect x="600" y="100" width="720" height="720" fill="#dfe6f8" opacity="0.18"/>')
        o.append(swirl(260, 960, 460, 320, seed=5))
        o.append(flakes(220, 640, 1280, 140, 780, (2, 5), 0.95, seed=6))
    else:
        o.append(flakes(60, 640, 1280, 150, 720, (1.5, 3.5), 0.8, seed=8))
    return "".join(o)


def globe_shell(inner, base_y=790):
    return (f'<ellipse cx="960" cy="{base_y+150}" rx="430" ry="40" fill="#000" opacity="0.6" filter="url(#blur14)"/>'
            f'<g clip-path="url(#gclip)">{inner}</g>'
            '<circle cx="960" cy="460" r="330" fill="url(#glass)"/>'
            '<circle cx="960" cy="460" r="330" fill="none" stroke="#cfe0ff" stroke-width="4" opacity="0.35"/>'
            '<path d="M760 280 A280 280 0 0 1 900 165" stroke="#fff" stroke-width="14" fill="none" opacity="0.35" stroke-linecap="round" filter="url(#blur3)"/>'
            '<path d="M740 330 A270 270 0 0 1 752 300" stroke="#fff" stroke-width="10" fill="none" opacity="0.3" stroke-linecap="round"/>'
            '<path d="M1220 620 A300 300 0 0 1 1120 720" stroke="#fff" stroke-width="6" fill="none" opacity="0.15" stroke-linecap="round"/>'
            f'<path d="M700 {base_y-20} L1220 {base_y-20} L1270 {base_y+120} L650 {base_y+120} Z" fill="url(#wood)"/>'
            f'<rect x="640" y="{base_y+110}" width="640" height="34" rx="8" fill="#170c06"/>'
            f'<path d="M705 {base_y-14} L1215 {base_y-14}" stroke="#a87a44" stroke-width="5" opacity="0.6"/>'
            f'<path d="M680 {base_y+50} L1240 {base_y+50}" stroke="#2a170c" stroke-width="3" opacity="0.7"/>')


def desk_room(lamp=True, extra=""):
    o = [f'<rect width="{W}" height="{H}" fill="url(#wall)"/>']
    o.append("".join(f'<rect x="{x}" y="0" width="40" height="880" fill="#000" opacity="0.18"/>' for x in range(0, W, 110)))
    if lamp:
        o.append(glow(560, 420, 260, "#ffb050", 0.35))
        o.append('<path d="M470 360 L650 360 L610 260 L510 260 Z" fill="#2a1a10"/><rect x="552" y="360" width="16" height="500" fill="#0b0705"/><ellipse cx="560" cy="870" rx="90" ry="16" fill="#0b0705"/>')
        o.append('<polygon points="470,360 650,360 900,880 220,880" fill="#ffb050" opacity="0.07"/>')
    o.append(f'<rect x="0" y="880" width="{W}" height="200" fill="url(#desk)"/><rect x="0" y="876" width="{W}" height="8" fill="#3a2414"/>')
    o.append(extra)
    return "".join(o)


def globe_scene(fig=None, door_open=False, upstairs=False, storm=False, lamp=True):
    inner = globe_inner(fig, door_open, upstairs, storm)
    halo = glow(960, 460, 360, "#9fb4e8", 0.12)
    return svg(desk_room(lamp) + halo + f'<g transform="translate(0 -40)">{globe_shell(inner)}</g>', DEFS)


# S1 — antique shop at night, the old woman and the globe on the counter
shelf_items = []
g = random.Random(11)
for sy in (240, 420, 600):
    shelf_items.append(f'<rect x="80" y="{sy}" width="560" height="12" fill="#1a110b"/><rect x="1300" y="{sy}" width="560" height="12" fill="#1a110b"/>')
    for sx0 in (90, 1310):
        x = sx0
        while x < sx0 + 520:
            kind = g.choice(["vase", "clock", "jar", "doll", "book"])
            if kind == "vase": shelf_items.append(f'<path d="M{x+10} {sy} Q{x-6} {sy-50} {x+14} {sy-80} L{x+30} {sy-80} Q{x+50} {sy-50} {x+34} {sy}Z" fill="#0b0809"/>'); x += 60
            elif kind == "clock": shelf_items.append(f'<rect x="{x}" y="{sy-110}" width="50" height="110" rx="6" fill="#0b0809"/><circle cx="{x+25}" cy="{sy-80}" r="16" fill="#3a3024"/>'); x += 70
            elif kind == "jar": shelf_items.append(f'<rect x="{x}" y="{sy-60}" width="40" height="60" rx="8" fill="#101016"/><rect x="{x+6}" y="{sy-70}" width="28" height="12" fill="#0b0809"/>'); x += 55
            elif kind == "doll": shelf_items.append(f'<circle cx="{x+18}" cy="{sy-70}" r="14" fill="#0b0809"/><path d="M{x} {sy} L{x+8} {sy-56} L{x+28} {sy-56} L{x+36} {sy}Z" fill="#0b0809"/>'); x += 55
            else: shelf_items.append("".join(f'<rect x="{x+i*16}" y="{sy-g.randint(60,90)}" width="14" height="90" fill="{g.choice(["#120c0a","#1a0f0c","#0c0a10"])}"/>' for i in range(4))); x += 75
small_globe = ('<circle cx="900" cy="640" r="58" fill="#18244a"/><path d="M842 650 Q900 630 958 650 L958 700 L842 700Z" fill="#c9d3ea"/>'
               + tiny_house(900, 650, 0.14) + flakes(20, 850, 950, 590, 690, (1, 2), 0.8, seed=12)
               + '<circle cx="900" cy="640" r="58" fill="url(#glass)"/><circle cx="900" cy="640" r="58" fill="none" stroke="#cfe0ff" stroke-width="2" opacity="0.4"/>'
               + '<path d="M850 694 L950 694 L962 716 L838 716Z" fill="url(#wood)"/>')
scenes = {}
scenes["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#wall)"/>
{''.join(shelf_items)}
{glow(1060, 420, 220, "#ffb050", 0.4)}
<path d="M1000 330 L1120 330 L1095 270 L1025 270Z" fill="#3a2414"/><rect x="1055" y="330" width="10" height="386" fill="#0b0705"/>
<polygon points="1000,330 1120,330 1260,716 860,716" fill="#ffb050" opacity="0.06"/>
<g fill="#060406">
<ellipse cx="1160" cy="470" rx="46" ry="54"/>
<path d="M1110 450 Q1160 380 1210 450 L1220 520 Q1160 500 1100 520Z"/>
<path d="M1060 716 L1080 560 Q1160 510 1240 560 L1260 716Z"/>
<path d="M1100 600 Q1060 650 1010 700" stroke="#060406" stroke-width="26" fill="none" stroke-linecap="round"/>
</g>
{glow(900, 640, 110, "#9fb4e8", 0.3)}
{small_globe}
<rect x="380" y="716" width="1160" height="40" fill="#2a1a10"/><rect x="400" y="756" width="1120" height="330" fill="#140b06"/>
<g stroke="#2a1a10" stroke-width="3">{''.join(f'<line x1="{x}" y1="770" x2="{x}" y2="1080"/>' for x in range(520, 1520, 200))}</g>
{fog(1000, "#8a87a8", 0.08)}
''', DEFS)

# S2 — the globe close up: the tiny house, exactly like mine
scenes["s2"] = globe_scene()
# S3 — shaken: storm of snow
scenes["s3"] = globe_scene(storm=True, lamp=False)
# S4 — settled, figure at the edge of the yard
scenes["s4"] = globe_scene(fig="edge", lamp=False)
scenes["s4b"] = globe_scene(fig="half", lamp=False)
scenes["s4c"] = globe_scene(fig="porch", lamp=False)
# S5 — porch empty, door open
scenes["s5"] = globe_scene(door_open=True, lamp=True)
# S6 — zoom into the upstairs window: a shape beside the bed
zoom_inner = globe_inner(door_open=True, upstairs=True)
scenes["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#05060c"/>
<g transform="translate(960 540) scale(5.2) translate(-1019 -517)">{zoom_inner}</g>
{glow(960, 540, 300, "#ff3b2f", 0.18)}
<path d="M500 0 A900 900 0 0 1 1500 120" stroke="#fff" stroke-width="40" fill="none" opacity="0.08" filter="url(#blur14)"/>
<path d="M300 1080 A1100 1100 0 0 1 380 300" stroke="#cfe0ff" stroke-width="18" fill="none" opacity="0.07" filter="url(#blur8)"/>
<rect width="{W}" height="{H}" fill="#9fb4e8" opacity="0.04"/>
''', DEFS)

# S7 — her desk, globe perfectly still, bedroom window behind with real snow
scenes["s7"] = svg(desk_room(lamp=True, extra='')
    + '<rect x="1240" y="140" width="420" height="560" fill="#0b0f1e"/><rect x="1240" y="140" width="420" height="560" fill="url(#nsky)" opacity="0.8"/>'
    + flakes(70, 1250, 1650, 150, 690, (2, 4), 0.8, seed=21)
    + '<rect x="1240" y="140" width="420" height="560" fill="none" stroke="#1c1210" stroke-width="22"/><line x1="1450" y1="140" x2="1450" y2="700" stroke="#1c1210" stroke-width="12"/><line x1="1240" y1="420" x2="1660" y2="420" stroke="#1c1210" stroke-width="12"/>'
    + glow(960, 460, 300, "#9fb4e8", 0.1)
    + f'<g transform="translate(960 870) scale(0.62) translate(-960 -930)">{globe_shell(globe_inner(door_open=True, upstairs=True))}</g>', DEFS)

# S8 — twist: the real house, tilted, under a vast curve of glass, snow swirling up
import math
arc = '<path d="M-200 1180 A1500 1500 0 0 1 2120 1180" stroke="#cfe0ff" stroke-width="16" fill="none" opacity="0.5"/>' \
      '<path d="M200 300 A1500 1500 0 0 1 900 -60" stroke="#fff" stroke-width="40" fill="none" opacity="0.12" filter="url(#blur14)"/>'
scenes["s8"] = svg(f'''
<rect width="{W}" height="{H}" fill="#020309"/>
<g transform="rotate(-9 960 600)">
<rect x="-300" y="-300" width="2520" height="1700" fill="url(#nsky)"/>
{eyes(960, 130, 260, 14, "#ff3b2f")}
<ellipse cx="960" cy="150" rx="520" ry="200" fill="#ff3b2f" opacity="0.06" filter="url(#blur60)"/>
<path d="M-300 820 C300 760 1500 760 2220 820 L2220 1400 L-300 1400Z" fill="#c2cde6"/>
<path d="M-300 900 C500 880 1500 880 2220 900 L2220 1400 L-300 1400Z" fill="#9aa7c6"/>
{''.join(f'<polygon points="{px-70},830 {px+70},830 {px},{830-ph}" fill="#0a1222"/>' for px, ph in ((260, 300), (380, 240), (1560, 280), (1690, 330)))}
{tiny_house(960, 830, 1.55)}
<polygon points="935,832 985,832 1080,1300 840,1300" fill="#7d8aab" opacity="0.6"/>
{arc}
{swirl(420, 960, 520, 900, seed=31, up=True)}
{flakes(200, -200, 2100, -200, 1200, (2, 6), 0.9, seed=32)}
</g>
{fog(950, "#c9d3ea", 0.1)}
''', DEFS)

for k, v in scenes.items():
    save(k, v)
