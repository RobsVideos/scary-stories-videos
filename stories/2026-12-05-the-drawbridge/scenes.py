"""Scenes for The Drawbridge."""
import sys, math, random
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(11)
DECK = 600  # road height in side views

def water(y0, col_top="#0c1420", col_bot="#03060a", ripples=60, light=None):
    out = [f'<rect x="0" y="{y0}" width="{W}" height="{H - y0}" fill="url(#wat)"/>']
    for _ in range(ripples):
        x = R.randint(0, W); y = R.randint(y0 + 10, H); w = R.randint(30, 140)
        out.append(f'<line x1="{x}" y1="{y}" x2="{x + w}" y2="{y}" stroke="#6f86a8" stroke-width="2" opacity="{R.uniform(.08, .25):.2f}"/>')
    if light:
        lx, col = light
        for i in range(14):
            y = y0 + 15 + i * 24; w = R.randint(20, 70)
            out.append(f'<line x1="{lx - w / 2}" y1="{y}" x2="{lx + w / 2}" y2="{y}" stroke="{col}" stroke-width="4" opacity="{0.55 - i * .035:.2f}"/>')
    return "".join(out)

WATDEF = '<filter id="mglow" x="-2" y="-2" width="5" height="5"><feGaussianBlur stdDeviation="50"/></filter><linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1724"/><stop offset="1" stop-color="#020407"/></linearGradient>'

def truss(x1, y1, x2, y2, h=46, col="#0a0d14"):
    """A bridge leaf: deck + truss lattice from (x1,y1) to (x2,y2), lattice drawn on the 'up' side."""
    L = math.hypot(x2 - x1, y2 - y1); ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    n = int(L // 44)
    lat = "".join(f'<line x1="{i * L / n:.0f}" y1="0" x2="{(i + 1) * L / n:.0f}" y2="{-h}" stroke="{col}" stroke-width="5"/>'
                  f'<line x1="{(i + 1) * L / n:.0f}" y1="0" x2="{(i + 1) * L / n:.0f}" y2="{-h}" stroke="{col}" stroke-width="4"/>' for i in range(n))
    return (f'<g transform="translate({x1} {y1}) rotate({ang:.1f})">'
            f'<rect x="0" y="-4" width="{L:.0f}" height="22" fill="{col}"/>'
            f'<line x1="0" y1="{-h}" x2="{L:.0f}" y2="{-h}" stroke="{col}" stroke-width="7"/>{lat}'
            f'<circle cx="{L - 10:.0f}" cy="-{h + 10}" r="5" fill="#ff3b2f"/></g>')

def pier(x, w=90, col="#080a10"):
    return (f'<rect x="{x - w / 2}" y="{DECK - 10}" width="{w}" height="{H - DECK + 10}" fill="{col}"/>'
            f'<rect x="{x - w / 2 - 14}" y="{DECK + 6}" width="{w + 28}" height="18" fill="{col}"/>')

def booth(x, y, lit="#ffb54a"):
    """Tender's booth sitting on a tower; (x,y) = floor left corner."""
    return (f'<rect x="{x - 10}" y="{y}" width="150" height="{DECK - y + 10}" fill="#07090e"/>'
            f'<polygon points="{x - 20},{y - 120} {x + 150},{y - 120} {x + 65},{y - 175}" fill="#07090e"/>'
            f'<rect x="{x - 10}" y="{y - 122}" width="150" height="124" fill="#07090e"/>'
            f'{lit_window(x + 8, y - 104, 114, 70, lit)}'
            f'<rect x="{x - 10}" y="{y - 30}" width="150" height="8" fill="#07090e"/>'
            f'<path d="M{x - 10} {y + 10} l-40 0 l-40 {DECK - y - 10}" stroke="#07090e" stroke-width="6" fill="none"/>'
            + "".join(f'<line x1="{x - 50 - i * 40 / 6:.0f}" y1="{y + 10 + i * (DECK - y - 10) / 6:.0f}" x2="{x - 10}" y2="{y + 10 + i * (DECK - y - 10) / 6:.0f}" stroke="#07090e" stroke-width="4"/>' for i in range(1, 6)))

def bridge_scene(raised, boat=None, prints=False, extra=""):
    lx, rx = 700, 1220
    if raised:
        a = math.radians(68)
        L = 255
        left = truss(lx, DECK, lx + L * math.cos(a), DECK - L * math.sin(a))
        right = truss(rx, DECK, rx - L * math.cos(a), DECK - L * math.sin(a), )
    else:
        left = truss(lx, DECK, 960, DECK); right = truss(960, DECK, rx, DECK)
    boat_svg = ""
    if boat:
        bx = boat
        boat_svg = (f'<g fill="#05070b"><path d="M{bx - 150} 720 L{bx + 150} 720 L{bx + 120} 770 L{bx - 130} 770 Z"/>'
                    f'<rect x="{bx - 40}" y="660" width="90" height="62"/><rect x="{bx}" y="620" width="22" height="42"/></g>'
                    f'{glow(bx - 15, 685, 30, "#ffd08a", .7)}<rect x="{bx - 30}" y="676" width="24" height="16" fill="#ffd08a"/>'
                    f'<circle cx="{bx - 140}" cy="712" r="6" fill="#ff3b2f"/>{glow(bx - 140, 712, 22, "#ff3b2f", .6)}'
                    f'<circle cx="{bx + 140}" cy="712" r="6" fill="#4cff8a"/>')
    fp = ""
    if prints:
        # wet footprints hanging in the empty air between the leaves, heading right toward the booth
        for i, (px, py) in enumerate([(805, 365), (850, 395), (900, 380), (950, 410), (1000, 395), (1050, 425), (1100, 410)]):
            fp += (f'<g transform="translate({px} {py}) rotate(-8)" opacity="{0.45 + i * 0.07:.2f}">'
                   f'<ellipse cx="0" cy="0" rx="20" ry="10" fill="#bfe0ff"/><ellipse cx="28" cy="0" rx="11" ry="8" fill="#bfe0ff"/></g>')
        fp = f'<g>{fp}</g><g filter="url(#blur8)" opacity="0.6">{fp}</g>'
    return svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk)"/>{stars(70, 420, .5)}<circle cx="560" cy="210" r="110" fill="#dfe6f0" opacity="0.12" filter="url(#mglow)"/><circle cx="560" cy="210" r="46" fill="#dfe6f0"/><g fill="#000" opacity="0.07"><circle cx="548" cy="200" r="11"/><circle cx="572" cy="222" r="7"/></g>
<path d="M0 640 L180 610 L330 625 L470 600 L560 620 L560 760 L0 760 Z" fill="#0b0f18"/>
<path d="M1360 620 L1500 600 L1660 615 L1800 595 L1920 610 L1920 760 L1360 760 Z" fill="#0b0f18"/>
{lit_window(230, 640, 22, 22)}{lit_window(1720, 630, 22, 22, "#ffcf7a")}
{water(740, light=(1300, "#ffb54a"))}
{fog(700, op=.18)}
<rect x="380" y="{DECK - 4}" width="320" height="22" fill="#0a0d14"/><rect x="1220" y="{DECK - 4}" width="340" height="22" fill="#0a0d14"/>
{pier(700)}{pier(1220)}
{left}{right}
{booth(1250, 470)}
<rect x="380" y="{DECK - 30}" width="4" height="30" fill="#0a0d14"/><circle cx="382" cy="{DECK - 34}" r="6" fill="#ff3b2f"/>{glow(382, DECK - 34, 26, "#ff3b2f", .5)}
{boat_svg}{fp}{extra}
{fog(780, op=.16, ry=80)}
''', sky("sk", "#05070d", "#141b2a", "#26314a") + WATDEF)

scenes = {}
# S1 — the drawbridge at night, lowered, booth lit
scenes["s1"] = bridge_scene(False)

# S2 — control panel with scratched rule
knobs = "".join(f'<circle cx="{x}" cy="900" r="22" fill="#1d222b" stroke="#3a4150" stroke-width="4"/>' for x in (560, 660, 760))
lamps = "".join(f'<circle cx="{x}" cy="830" r="13" fill="{c}"/>{glow(x, 830, 26, c, .5)}' for x, c in ((560, "#4cff8a"), (640, "#ffb54a"), (720, "#3a1414")))
scenes["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0b0c10"/>
<rect x="0" y="0" width="{W}" height="380" fill="#090b12"/>
<rect x="620" y="60" width="680" height="260" fill="#0e1626"/>{lit_window(620, 60, 680, 260, "#1b2a44", "#07080c")}
<path d="M300 380 L1620 380 L1780 1080 L140 1080 Z" fill="#2a2a26"/>
<path d="M300 380 L1620 380 L1640 420 L280 420 Z" fill="#3a3a33"/>
{lamps}{knobs}
<rect x="1180" y="440" width="70" height="300" rx="8" fill="#15171c"/>
<rect x="1205" y="470" width="20" height="210" fill="#050506"/>
<line x1="1215" y1="660" x2="1300" y2="470" stroke="#7c7f86" stroke-width="16" stroke-linecap="round"/>
<circle cx="1300" cy="465" r="30" fill="#b3261e"/>{glow(1300, 465, 40, "#ff3b2f", .35)}
<g font-family="{MONO}" font-size="40" fill="#cfc8b6" opacity="0.85" transform="rotate(-2 900 560)">
<text x="520" y="500">FOOTSTEPS WHILE IT'S UP?</text>
<text x="520" y="560">DON'T LOWER IT.</text>
<text x="520" y="620">WAIT TILL THEY STOP.</text></g>
<g stroke="#cfc8b6" stroke-width="2" opacity="0.35">{''.join(f'<line x1="{R.randint(480, 1100)}" y1="{R.randint(460, 650)}" x2="{R.randint(480, 1100)}" y2="{R.randint(460, 650)}"/>' for _ in range(6))}</g>
{glow(960, 300, 260, "#ffb54a", .12)}
''')

# S3 — raised for a barge, fog
scenes["s3"] = bridge_scene(True, boat=960)
# S4 — raised for a tug, empty radar; footsteps
scenes["s4"] = bridge_scene(True, boat=1450)

# S5 — wet footprints crossing the empty air toward the booth
scenes["s5"] = bridge_scene(True, prints=True)

# S6 — hand on the lever
scenes["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0a0a0d"/>
<rect x="0" y="0" width="{W}" height="420" fill="#0b1220"/>{fog(300, "#7f93b8", .2)}
<path d="M200 520 L1720 520 L1920 1080 L0 1080 Z" fill="#26251f"/>
<rect x="880" y="440" width="140" height="520" rx="14" fill="#15171c"/>
<rect x="930" y="480" width="40" height="420" fill="#040405"/>
<line x1="950" y1="880" x2="1060" y2="420" stroke="#8a8d94" stroke-width="30" stroke-linecap="round"/>
<circle cx="1064" cy="400" r="52" fill="#b3261e"/>{glow(1064, 400, 70, "#ff3b2f", .4)}
<path d="M1080 330 C1150 300 1260 300 1330 320 L1500 300 L1520 420 L1330 460 C1250 470 1150 470 1110 450 Z" fill="#2b1f1a"/>
<g fill="#3a2a22"><rect x="1010" y="330" width="90" height="34" rx="16"/><rect x="1000" y="370" width="100" height="34" rx="16"/><rect x="1010" y="410" width="90" height="34" rx="16"/><rect x="1030" y="450" width="70" height="30" rx="14"/></g>
<path d="M1060 300 C1040 280 1030 310 1050 330" stroke="#3a2a22" stroke-width="26" fill="none" stroke-linecap="round"/>
<rect x="1500" y="290" width="420" height="150" fill="#1a1d26"/>
<g>{''.join(f'<circle cx="{x}" cy="640" r="12" fill="{c}"/>' for x, c in ((420, "#4cff8a"), (480, "#ffb54a"), (540, "#ff3b2f")))}</g>{glow(540, 640, 30, "#ff3b2f", .6)}
<rect x="300" y="700" width="330" height="200" rx="10" fill="#07120c"/><circle cx="465" cy="800" r="80" fill="none" stroke="#2e7a4a" stroke-width="3"/><line x1="465" y1="800" x2="530" y2="750" stroke="#4cff8a" stroke-width="3"/><circle cx="465" cy="800" r="40" fill="none" stroke="#2e7a4a" stroke-width="2"/>
''')

# S7 — inside booth, looking at the door: something stopped outside (no figure, just frost and a dark smear)
scenes["s7"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0d0c0e"/>
<rect x="0" y="0" width="{W}" height="{H}" fill="#1a1512"/>
<rect x="0" y="820" width="{W}" height="260" fill="#120e0c"/>
<rect x="760" y="180" width="400" height="660" fill="#09080a"/>
<rect x="790" y="210" width="340" height="300" fill="#16233a"/>
<rect x="790" y="210" width="340" height="300" fill="#a9c2e8" opacity="0.12"/>
<ellipse cx="960" cy="380" rx="120" ry="150" fill="#000" opacity="0.85" filter="url(#blur30)"/><ellipse cx="960" cy="300" rx="55" ry="65" fill="#000" opacity="0.7" filter="url(#blur8)"/>
<g stroke="#cfe0f5" stroke-width="2" opacity="0.25">{''.join(f'<line x1="{R.randint(790, 1130)}" y1="{R.randint(210, 510)}" x2="{R.randint(790, 1130)}" y2="{R.randint(210, 510)}"/>' for _ in range(12))}</g>
<g fill="#9fc7ee" opacity="0.5">{''.join(f'<ellipse cx="{R.randint(820, 1100)}" cy="{R.randint(260, 480)}" rx="3" ry="{R.randint(6, 14)}"/>' for _ in range(16))}</g>
<rect x="790" y="540" width="340" height="270" fill="#0e0c0d"/>
<circle cx="1110" cy="560" r="12" fill="#a7853f"/>
<polygon points="790,840 1130,840 1220,1080 700,1080" fill="#9fc7ee" opacity="0.05"/>
<rect x="770" y="830" width="380" height="14" fill="#9fc7ee" opacity="0.18" filter="url(#blur8)"/>
{glow(330, 300, 160, "#ffb54a", .25)}<rect x="300" y="250" width="60" height="90" fill="#ffb54a" opacity="0.7"/>
<rect x="1400" y="420" width="360" height="400" fill="#1f1c19"/>
<circle cx="1580" cy="400" r="12" fill="#ff3b2f"/>{glow(1580, 400, 30, "#ff3b2f", .5)}
''')

# S8 — dawn: wet bootprints up every step, stopping on the mat
steps = ""
for i in range(7):
    y = 1000 - i * 70; x0 = 560 + i * 40; x1 = 1360 - i * 40
    steps += f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="70" fill="{"#2a2c33" if i % 2 else "#24262d"}"/><rect x="{x0}" y="{y}" width="{x1 - x0}" height="8" fill="#3c3f48"/>'
prints = ""
for i in range(7):
    y = 1030 - i * 70; x = 900 + (30 if i % 2 else -30)
    prints += f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="20" ry="11" fill="#0a1320"/><ellipse cx="0" cy="-22" rx="14" ry="9" fill="#0a1320"/></g>'
scenes["s8"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#dawn)"/>
{fog(260, "#c8b3a6", .25)}
{steps}
<rect x="760" y="440" width="400" height="70" fill="#4a2a24"/><rect x="760" y="440" width="400" height="8" fill="#5c362e"/>
<rect x="740" y="0" width="440" height="440" fill="#0f1015"/><rect x="800" y="40" width="320" height="400" fill="#1a1b22"/>
<rect x="840" y="80" width="240" height="160" fill="#2e3a52"/>
{prints}
<g transform="translate(925 470)"><ellipse cx="0" cy="0" rx="22" ry="12" fill="#0a1320"/><ellipse cx="0" cy="-20" rx="15" ry="9" fill="#0a1320"/></g>
<g transform="translate(995 470)"><ellipse cx="0" cy="0" rx="22" ry="12" fill="#0a1320"/><ellipse cx="0" cy="-20" rx="15" ry="9" fill="#0a1320"/></g>
<g fill="#8fb6dd" opacity="0.35">{''.join(f'<circle cx="{R.randint(860, 1040)}" cy="{R.randint(460, 1060)}" r="{R.choice([2, 3, 4])}"/>' for _ in range(40))}</g>
''', '<linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2f44"/><stop offset="0.6" stop-color="#5a4a52"/><stop offset="1" stop-color="#1a1820"/></linearGradient>')

# S9 — my own boots, soaked, river water pooling
drips = "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="9" fill="#8fb6dd" opacity="0.8"/>' for x, y in ((760, 760), (1150, 790), (820, 840), (1100, 860)))
scenes["s9"] = svg(f'''
<rect width="{W}" height="{H}" fill="#120f10"/>
<rect x="0" y="700" width="{W}" height="380" fill="#1d1816"/>
<ellipse cx="960" cy="900" rx="520" ry="120" fill="#0a1626" opacity="0.9"/>
<ellipse cx="960" cy="900" rx="520" ry="120" fill="#5f86b8" opacity="0.18" filter="url(#blur30)"/>
<g transform="translate(960 880) scale(0.78) translate(-960 -880)"><g fill="#1b1512">
<path d="M640 260 L800 260 L810 700 C820 760 840 790 900 810 L900 880 L560 880 C540 840 560 800 640 760 Z"/>
<path d="M1120 260 L1280 260 L1360 760 C1440 800 1460 840 1440 880 L1100 880 L1100 810 C1080 790 1110 760 1110 700 Z"/>
</g>
<g fill="#0e1a2a" opacity="0.8"><path d="M640 520 L800 540 L810 700 C820 760 840 790 900 810 L900 880 L560 880 C540 840 560 800 640 760 Z"/>
<path d="M1120 540 L1280 520 L1360 760 C1440 800 1460 840 1440 880 L1100 880 L1100 810 C1080 790 1110 760 1110 700 Z"/></g>
<g stroke="#8fb6dd" stroke-width="3" opacity="0.4" fill="none"><path d="M650 560 q20 40 0 80"/><path d="M1260 560 q-20 40 0 80"/><path d="M700 700 q10 30 -10 60"/></g>
<path d="M600 880 q40 20 80 0 q50 -20 100 10" stroke="#3a5a3a" stroke-width="6" fill="none" opacity="0.8"/>
<path d="M1150 885 q60 18 120 -6" stroke="#3a5a3a" stroke-width="6" fill="none" opacity="0.8"/></g>
{drips}
{glow(960, 120, 260, "#ffb54a", .15)}
''')

for k, v in scenes.items():
    save(k, v)
