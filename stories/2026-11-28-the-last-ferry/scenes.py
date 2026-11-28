"""Scenes for The Last Ferry (a night ferry on Black Pine Lake, a passenger count that comes out wrong)."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

WARM = "#ffb54a"
RED = "#ff3b2f"
GREEN = "#7fe0c2"

DEFS = (sky("night", "#03050c", "#101a30", "#23314a") + sky("fogsky", "#1a2230", "#3b4656", "#56606e") +
        sky("water", "#0e1626", "#070b14", "#03050a") +
        '<filter id="bb30" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="30"/></filter>'
        '<filter id="bb12" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="12"/></filter>'
        '<filter id="bb4" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>')


def g(cx, cy, r, color, op=0.6, f="bb30"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="{op}" filter="url(#{f})"/>'


def pines(y, n, color, hmin=90, hmax=220, x0=0, x1=W):
    out = []
    for _ in range(n):
        x = rnd.randint(x0, x1); h = rnd.randint(hmin, hmax); w = h * 0.32
        out.append(f'<polygon points="{x},{y - h} {x - w:.0f},{y} {x + w:.0f},{y}" fill="{color}"/>')
    return "".join(out)


def ripples(y0, y1, color="#3a4a6a", op=0.35, n=60):
    out = []
    for _ in range(n):
        y = rnd.randint(y0, y1); x = rnd.randint(0, W); w = rnd.randint(40, 180) * (0.5 + (y - y0) / max(1, y1 - y0))
        out.append(f'<line x1="{x}" y1="{y}" x2="{x + w:.0f}" y2="{y}" stroke="{color}" stroke-width="2" opacity="{rnd.uniform(.1, op):.2f}"/>')
    return "".join(out)


def ferry(cx, base, s=1.0, lit=True, col="#070910", wincol=WARM, lamp=True):
    """Small passenger ferry silhouette, waterline at base, centred on cx."""
    def X(v): return cx + v * s
    def Y(v): return base + v * s
    o = [f'<path d="M{X(-420)} {Y(-70)} L{X(400)} {Y(-70)} L{X(460)} {Y(-120)} L{X(470)} {Y(-110)} L{X(380)} {Y(0)} L{X(-380)} {Y(0)} L{X(-440)} {Y(-90)} Z" fill="{col}"/>',
         f'<rect x="{X(-300)}" y="{Y(-200)}" width="{560 * s}" height="{132 * s}" fill="{col}"/>',
         f'<rect x="{X(-120)}" y="{Y(-290)}" width="{200 * s}" height="{92 * s}" fill="{col}"/>',
         f'<rect x="{X(-140)}" y="{Y(-300)}" width="{240 * s}" height="{14 * s}" fill="{col}"/>',
         f'<rect x="{X(40)}" y="{Y(-420)}" width="{8 * s}" height="{130 * s}" fill="{col}"/>']
    # railing on the bow
    o.append(f'<line x1="{X(260)}" y1="{Y(-110)}" x2="{X(440)}" y2="{Y(-110)}" stroke="{col}" stroke-width="{5 * s}"/>')
    o += [f'<line x1="{X(x)}" y1="{Y(-110)}" x2="{X(x)}" y2="{Y(-70)}" stroke="{col}" stroke-width="{4 * s}"/>' for x in range(270, 440, 34)]
    for i in range(6):
        wx = -280 + i * 90
        if lit:
            o.append(f'<rect x="{X(wx)}" y="{Y(-178)}" width="{62 * s}" height="{60 * s}" rx="{8 * s}" fill="{wincol}"/>')
            o.append(f'<rect x="{X(wx)}" y="{Y(-178)}" width="{62 * s}" height="{60 * s}" rx="{8 * s}" fill="{wincol}" opacity="0.7" filter="url(#bb12)"/>')
        else:
            o.append(f'<rect x="{X(wx)}" y="{Y(-178)}" width="{62 * s}" height="{60 * s}" rx="{8 * s}" fill="#141a28"/>')
    o.append(f'<rect x="{X(-100)}" y="{Y(-275)}" width="{160 * s}" height="{50 * s}" fill="{"#c9d6e8" if lit else "#141a28"}" opacity="{0.55 if lit else 1}"/>')
    if lamp:
        o.append(f'<circle cx="{X(44)}" cy="{Y(-428)}" r="{10 * s}" fill="#fff1c9"/>' + g(X(44), Y(-428), 50 * s, "#ffe2a0", 0.7))
    # reflection
    if lit:
        o.append(f'<g opacity="0.35" filter="url(#bb12)">' + "".join(
            f'<rect x="{X(-280 + i * 90)}" y="{Y(12 + (i % 2) * 8)}" width="{62 * s}" height="{70 * s}" fill="{wincol}"/>' for i in range(6)) + '</g>')
    return "".join(o)


def person(cx, base, h=200, color="#05060b", hat=False, bag=False):
    hw = h * 0.13
    o = [f'<ellipse cx="{cx}" cy="{base - h * .88:.0f}" rx="{h * .075:.0f}" ry="{h * .09:.0f}" fill="{color}"/>',
         f'<path d="M{cx - hw:.0f} {base} L{cx - hw * .9:.0f} {base - h * .5:.0f} C{cx - hw * 1.3:.0f} {base - h * .7:.0f} {cx - hw:.0f} {base - h * .78:.0f} {cx:.0f} {base - h * .79:.0f} '
         f'C{cx + hw:.0f} {base - h * .78:.0f} {cx + hw * 1.3:.0f} {base - h * .7:.0f} {cx + hw * .9:.0f} {base - h * .5:.0f} L{cx + hw:.0f} {base} Z" fill="{color}"/>']
    if hat:
        o.append(f'<rect x="{cx - h * .12:.0f}" y="{base - h * .97:.0f}" width="{h * .24:.0f}" height="{h * .04:.0f}" fill="{color}"/>'
                 f'<rect x="{cx - h * .07:.0f}" y="{base - h * 1.04:.0f}" width="{h * .14:.0f}" height="{h * .08:.0f}" fill="{color}"/>')
    if bag:
        o.append(f'<rect x="{cx + hw * .6:.0f}" y="{base - h * .72:.0f}" width="{h * .14:.0f}" height="{h * .26:.0f}" rx="6" fill="{color}"/>')
    return "".join(o)


# S1 — the ferry at its dock, lantern lit, pines across the lake
dock = ('<rect x="1180" y="700" width="760" height="26" fill="#0b0d15"/>' +
        "".join(f'<rect x="{x}" y="700" width="16" height="130" fill="#090b12"/>' for x in range(1200, 1920, 110)) +
        '<rect x="1360" y="560" width="10" height="140" fill="#090b12"/><circle cx="1365" cy="555" r="12" fill="#ffd08a"/>' + g(1365, 555, 70, WARM, 0.8))
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#night)"/>
{stars(170, 520)}
{moon(560, 230, 70)}
<path d="M0 640 C300 610 700 600 1000 620 C1300 640 1600 600 1920 625 L1920 690 L0 690Z" fill="#0b111d"/>
{pines(690, 70, "#070b14", 80, 200)}
<rect x="0" y="690" width="{W}" height="390" fill="url(#water)"/>
<ellipse cx="560" cy="760" rx="40" ry="140" fill="#f1e9d3" opacity="0.10" filter="url(#bb30)"/>
{ripples(700, 1080)}
{fog(690, "#8f9bb5", 0.14, 70)}
{ferry(900, 830, 0.95)}
{dock}
{fog(900, "#8f9bb5", 0.08, 90)}
''', DEFS))

# S2 / S2b — the brass tally counter in a hand, by lantern light
def counter(num, numcol="#1b1610", glow_red=False):
    digits = f"{num:04d}"
    dg = "".join(f'<rect x="{850 + i * 58}" y="470" width="50" height="78" rx="4" fill="#ece4d0"/>'
                 f'<text x="{875 + i * 58}" y="534" text-anchor="middle" font-family="{MONO}" font-size="62" font-weight="bold" fill="{(RED if (glow_red and i == 3) else numcol)}">{d}</text>'
                 for i, d in enumerate(digits))
    red = g(1049, 510, 60, RED, 0.45) if glow_red else ""
    return svg(f'''
<rect width="{W}" height="{H}" fill="#07070b"/>
{g(1300, 200, 200, WARM, 0.12)}
<g stroke="#120f0c" stroke-width="3" opacity="0.7">{''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y + 40}"/>' for y in range(640, 1080, 70))}</g>
<rect x="0" y="640" width="{W}" height="440" fill="#1a130d" opacity="0.6"/>
<circle cx="960" cy="510" r="190" fill="url(#brassC)"/>
<circle cx="960" cy="510" r="190" fill="none" stroke="#4a3412" stroke-width="10"/>
<circle cx="960" cy="510" r="160" fill="#2a2016"/>
<rect x="830" y="450" width="260" height="118" rx="10" fill="#0e0b08"/>
{dg}
{red}
<rect x="930" y="270" width="60" height="60" rx="8" fill="url(#brassC)"/>
<rect x="915" y="240" width="90" height="34" rx="12" fill="url(#brassC)"/>
<path d="M1110 540 C1150 520 1180 560 1160 600" stroke="url(#brassC)" stroke-width="16" fill="none"/>
<g fill="#100a08">
<path d="M560 820 C620 720 720 690 820 700 C880 712 900 760 870 800 L790 900 C740 960 640 980 560 950 Z"/>
<rect x="800" y="690" width="230" height="56" rx="28" transform="rotate(-8 800 700)"/>
<rect x="790" y="750" width="230" height="54" rx="27"/>
<rect x="780" y="806" width="210" height="50" rx="25"/>
<path d="M400 1080 L560 860 L800 900 L700 1080 Z"/>
</g>
<circle cx="960" cy="510" r="320" fill="#ffd28a" opacity="0.06" filter="url(#bb30)"/>
''', DEFS + '<linearGradient id="brassC" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8c97e"/><stop offset="0.5" stop-color="#a7853f"/><stop offset="1" stop-color="#5a4016"/></linearGradient>')

save("s2", counter(0))
save("s2b", counter(6))
save("s7", counter(7, glow_red=True))

# S3 — calm summer crossing, passengers at the rail, stars
pax = "".join([person(1110, 814, 150, "#04050a", hat=True), person(1180, 814, 140, "#04050a", bag=True),
               person(1250, 814, 110, "#04050a", bag=True), person(1060, 814, 100, "#04050a")])
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="url(#night)"/>
{stars(260, 600, 0.9)}
<path d="M0 650 C400 630 800 640 1200 630 C1500 625 1700 640 1920 635 L1920 700 L0 700Z" fill="#0b111d"/>
{pines(700, 50, "#070b14", 60, 150)}
<rect x="0" y="700" width="{W}" height="380" fill="url(#water)"/>
{ripples(705, 1080, "#4a5a80", 0.4, 80)}
{ferry(760, 900, 1.25, lamp=True)}
<g transform="translate(0 0)">{pax}</g>

{fog(700, "#8f9bb5", 0.10, 60)}
''', DEFS))

# S4 — thick fog, six figures walking up the ramp, one dock lamp
six = "".join(person(x, 820 - i * 12, 190 - i * 8, "#06080c", hat=(i == 2), bag=(i in (1, 4))) for i, x in enumerate((640, 740, 850, 960, 1070, 1180)))
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="url(#fogsky)"/>
<rect x="0" y="600" width="{W}" height="480" fill="#2a323e"/>
<polygon points="520,860 1340,860 1300,700 560,700" fill="#141a22"/>
<g stroke="#0e1218" stroke-width="3">{''.join(f'<line x1="{540 + i * 0}" y1="{860 - i * 32}" x2="{1320}" y2="{860 - i * 32}"/>' for i in range(1, 5))}</g>
<line x1="520" y1="860" x2="560" y2="640" stroke="#0e1218" stroke-width="8"/><line x1="1340" y1="860" x2="1300" y2="640" stroke="#0e1218" stroke-width="8"/>
<line x1="560" y1="660" x2="1300" y2="660" stroke="#0e1218" stroke-width="6"/>
{six}
<rect x="1420" y="380" width="12" height="520" fill="#0e1218"/><circle cx="1426" cy="372" r="16" fill="#ffe0a0"/>
{g(1426, 372, 160, WARM, 0.55)}
<polygon points="1426,380 1200,900 1660,900" fill="#ffd08a" opacity="0.07"/>
<ellipse cx="960" cy="460" rx="1200" ry="220" fill="#9aa4b4" opacity="0.30" filter="url(#blur60)"/>
<ellipse cx="960" cy="940" rx="1300" ry="200" fill="#9aa4b4" opacity="0.30" filter="url(#blur60)"/>
{g(960, 560, 300, "#c0c8d4", 0.12)}
''', DEFS))

# S5 — engine dead, the ferry drifting in black water and fog, all lights dim
save("s5", svg(f'''
<rect width="{W}" height="{H}" fill="#05070c"/>
<rect x="0" y="560" width="{W}" height="520" fill="#03050a"/>
{ripples(570, 1080, "#2a3650", 0.25, 70)}
{ferry(960, 760, 0.95, lit=False, col="#0c1018", lamp=False)}
<circle cx="1002" cy="355" r="7" fill="#ff6a3a" opacity="0.8"/>{g(1002, 355, 40, "#ff6a3a", 0.4)}
<g fill="none" stroke="#3a4a6a" stroke-width="2" opacity="0.35">
<ellipse cx="960" cy="780" rx="520" ry="34"/><ellipse cx="960" cy="790" rx="650" ry="52"/><ellipse cx="960" cy="802" rx="800" ry="74"/></g>
<ellipse cx="960" cy="600" rx="1300" ry="160" fill="#5d6779" opacity="0.30" filter="url(#blur60)"/>
<ellipse cx="960" cy="380" rx="1200" ry="200" fill="#3b4454" opacity="0.30" filter="url(#blur60)"/>
<g opacity="0.35">{"".join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="5" fill="#9fb4d8" filter="url(#bb4)"/>' for x, y in ((610, 880), (1340, 900), (780, 960), (1180, 990)))}</g>
''', DEFS))

# S6 — the far dock: figures walking off into the fog, the ferry lit behind
walkers = "".join(person(x, b, h, c) for x, b, h, c in (
    (880, 690, 90, "#3a424e"), (930, 715, 110, "#2c333e"), (1010, 745, 130, "#1f252e"),
    (860, 780, 155, "#151a22"), (1080, 820, 180, "#0d1117"), (780, 870, 210, "#080a0e"), (1150, 930, 250, "#040507")))
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="url(#fogsky)"/>
<rect x="0" y="640" width="{W}" height="440" fill="#262d38"/>
<polygon points="300,1080 1700,1080 1080,650 840,650" fill="#151a22"/>
<g stroke="#0d1117" stroke-width="3">{''.join(f'<line x1="{840 - (y - 650) * 1.3:.0f}" y1="{y}" x2="{1080 + (y - 650) * 1.45:.0f}" y2="{y}"/>' for y in range(680, 1080, 46))}</g>
{''.join(f'<rect x="{x}" y="{y}" width="14" height="{h}" fill="#0d1117"/>' for x, y, h in ((830, 610, 60), (1086, 610, 60), (560, 840, 160), (1420, 840, 160)))}
{walkers}
<ellipse cx="960" cy="560" rx="1300" ry="200" fill="#a3adbd" opacity="0.35" filter="url(#blur60)"/>
<ellipse cx="960" cy="640" rx="500" ry="100" fill="#b7c0cc" opacity="0.25" filter="url(#blur60)"/>

''', DEFS))

# S8 — inside the cabin: six passengers sitting perfectly still, soaked, water pooling
def sitter(cx, base, h):
    c = "#030506"
    return (f'<ellipse cx="{cx}" cy="{base - h * .95:.0f}" rx="{h * .11:.0f}" ry="{h * .13:.0f}" fill="{c}"/>'
            f'<path d="M{cx - h * .2:.0f} {base - h * .25:.0f} L{cx - h * .18:.0f} {base - h * .7:.0f} C{cx - h * .17:.0f} {base - h * .82:.0f} {cx + h * .17:.0f} {base - h * .82:.0f} {cx + h * .18:.0f} {base - h * .7:.0f} L{cx + h * .2:.0f} {base - h * .25:.0f} Z" fill="{c}"/>'
            + "".join(f'<line x1="{cx + dx}" y1="{base - h * .3:.0f}" x2="{cx + dx}" y2="{base + 40 + abs(dx) % 30}" stroke="#9fd6e6" stroke-width="3" stroke-dasharray="6 16" opacity="0.8"/>' for dx in (-h * .16, -h * .05, h * .08, h * .17))
            + f'<ellipse cx="{cx}" cy="{base + 70}" rx="{h * .5:.0f}" ry="18" fill="#7fb8cc" opacity="0.4"/>')
people = "".join(sitter(x, 760, 330) for x in (240, 520, 800, 1080, 1360, 1640))
save("s8", svg(f'''
<rect width="{W}" height="{H}" fill="#13232a"/>
<rect x="0" y="0" width="{W}" height="200" fill="#060a0c"/>
<rect x="760" y="40" width="400" height="22" rx="10" fill="#d8f5e8"/>{g(960, 60, 200, GREEN, 0.35)}
{''.join(f'<rect x="{x}" y="230" width="160" height="150" rx="18" fill="#141e24"/><rect x="{x + 10}" y="240" width="140" height="130" rx="14" fill="#1d2c33" opacity="0.8"/>' for x in range(160, 1800, 240))}
<rect x="0" y="560" width="{W}" height="40" fill="#162026"/>
{''.join(f'<rect x="{x - 130}" y="420" width="260" height="340" rx="16" fill="#2a3e46"/>' for x in (240, 520, 800, 1080, 1360, 1640))}
{people}
<rect x="0" y="790" width="{W}" height="290" fill="#0c1417"/>
<ellipse cx="960" cy="880" rx="900" ry="60" fill="#5c96a8" opacity="0.18" filter="url(#blur30)"/>
{g(960, 450, 600, GREEN, 0.14)}
<rect width="{W}" height="{H}" fill="#3a7a7a" opacity="0.06"/>
''', DEFS))
print("ok")
