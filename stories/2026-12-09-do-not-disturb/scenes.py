"""Scenes for 'Do Not Disturb'. Run: python3 scenes.py (inside this folder)."""
import sys
sys.path.insert(0, "../../toolkit")
from scenekit import *

RED = "#e0322b"
AMBER = "#ffb54a"


def dnd_tag(x, y, w=150, h=330, rot=0, color="#c9b98f", text="#2a0c0c", hole=True, op=1.0):
    """A door-hanger 'Do Not Disturb' card, top-left corner at (x, y)."""
    hr = w * 0.26
    hole_svg = (f'<circle cx="{w / 2}" cy="{hr + 18}" r="{hr}" fill="#000" opacity="0.85"/>'
                f'<rect x="{w / 2 - 6}" y="0" width="12" height="{hr + 10}" fill="#000" opacity="0.85"/>') if hole else ""
    fs = w * 0.17
    return (f'<g transform="translate({x} {y}) rotate({rot})" opacity="{op}">'
            f'<rect width="{w}" height="{h}" rx="10" fill="{color}"/>'
            f'<rect x="8" y="8" width="{w - 16}" height="{h - 16}" rx="7" fill="none" stroke="#8c1c1c" stroke-width="3"/>'
            f'{hole_svg}'
            f'<g font-family="{SANS}" font-weight="bold" font-size="{fs:.0f}" fill="{text}" text-anchor="middle">'
            f'<text x="{w / 2}" y="{h * 0.52}">DO NOT</text><text x="{w / 2}" y="{h * 0.52 + fs * 1.25}">DISTURB</text></g>'
            f'<rect x="{w * .25}" y="{h * .78}" width="{w * .5}" height="4" fill="#8c1c1c"/>'
            f'</g>')


def carpet(y0, y1, base="#2a0f14", line="#3a1820"):
    pat = "".join(f'<path d="M{x} {y0} L{960 + (x - 960) * 2.2:.0f} {y1}" stroke="{line}" stroke-width="3" opacity="0.5"/>'
                  for x in range(0, 1921, 120))
    return f'<rect x="0" y="{y0}" width="{W}" height="{y1 - y0}" fill="{base}"/>{pat}'


def cart(x, base, s=1.0, color="#0b0a10", hi="#1c1a26"):
    """Housekeeping cart silhouette, front-left corner bottom at (x, base)."""
    def r(a, b, c, d, f=color): return f'<rect x="{x + a * s:.0f}" y="{base - b * s:.0f}" width="{c * s:.0f}" height="{d * s:.0f}" fill="{f}"/>'
    out = [r(0, 300, 260, 260), r(-10, 310, 280, 18, hi), r(-10, 170, 280, 14, hi), r(-10, 52, 280, 14, hi),
           # towels
           r(20, 296, 70, 40, "#3a3542"), r(100, 296, 70, 40, "#332e3b"), r(180, 296, 60, 40, "#3a3542"),
           r(20, 160, 100, 46, "#2e2a36"), r(140, 160, 100, 46, "#353040"),
           # bag
           f'<path d="M{x + 260 * s:.0f} {base - 300 * s:.0f} q{60 * s:.0f} {20 * s:.0f} {50 * s:.0f} {140 * s:.0f} q{-10 * s:.0f} {110 * s:.0f} {-50 * s:.0f} {120 * s:.0f} Z" fill="{hi}"/>',
           # handle
           f'<path d="M{x - 10 * s:.0f} {base - 300 * s:.0f} l{-40 * s:.0f} {-60 * s:.0f}" stroke="{hi}" stroke-width="{8 * s:.0f}"/>',
           f'<circle cx="{x + 30 * s:.0f}" cy="{base - 10 * s:.0f}" r="{16 * s:.0f}" fill="#050407"/>',
           f'<circle cx="{x + 230 * s:.0f}" cy="{base - 10 * s:.0f}" r="{16 * s:.0f}" fill="#050407"/>']
    return "".join(out)


def door(x, y, w, h, num="", color="#2b1d1a", frame="#120c0b", knob_glow=False, tag=False):
    out = [f'<rect x="{x - 18}" y="{y - 18}" width="{w + 36}" height="{h + 18}" fill="{frame}"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>',
           f'<rect x="{x + w * .12}" y="{y + h * .08}" width="{w * .76}" height="{h * .36}" fill="none" stroke="#1a110f" stroke-width="5"/>',
           f'<rect x="{x + w * .12}" y="{y + h * .52}" width="{w * .76}" height="{h * .38}" fill="none" stroke="#1a110f" stroke-width="5"/>',
           f'<circle cx="{x + w * .86}" cy="{y + h * .5}" r="{w * .04:.0f}" fill="#b08d4a"/>']
    if num:
        out.append(f'<text x="{x + w / 2}" y="{y + h * .05 + w * .1}" text-anchor="middle" font-family="{SERIF}" '
                   f'font-size="{w * .12:.0f}" fill="#c9a764">{num}</text>')
    if tag:
        out.append(dnd_tag(x + w * .86 - w * .09, y + h * .5 - 8, w * .18, w * .4, 4, hole=False))
    return "".join(out)


S = {}

# s1 — old highway motel at night, red neon sign
win_row = "".join(lit_window(x, 520, 70, 60, AMBER if i % 3 == 0 else "#2a2633") for i, x in enumerate(range(560, 1400, 130)))
win_row2 = "".join(lit_window(x, 680, 70, 60, AMBER if i % 4 == 1 else "#2a2633") for i, x in enumerate(range(560, 1400, 130)))
S["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>{stars(140, 420)}
{moon(1500, 170, 60)}
<path d="M0 880 L1920 860 L1920 1080 L0 1080Z" fill="#0e0d16"/>
<rect x="500" y="460" width="960" height="400" fill="#16131d"/>
<rect x="490" y="450" width="980" height="22" fill="#0a0910"/>
<rect x="490" y="620" width="980" height="14" fill="#0a0910"/>
<g stroke="#0a0910" stroke-width="5">{"".join(f'<line x1="{x}" y1="600" x2="{x}" y2="620"/>' for x in range(500, 1470, 24))}</g>
<rect x="490" y="598" width="980" height="6" fill="#0a0910"/>
{win_row}{win_row2}
<g fill="#0c0a12">{"".join(f'<rect x="{x + 85}" y="505" width="36" height="95"/><rect x="{x + 85}" y="665" width="36" height="95"/>' for x in range(560, 1400, 130))}</g>
<rect x="455" y="300" width="18" height="580" fill="#0a0910"/>
<rect x="330" y="240" width="270" height="110" rx="10" fill="#120608" stroke="#3a0d10" stroke-width="6"/>
<text x="465" y="320" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="74" fill="{RED}" letter-spacing="6">MOTEL</text>
<text x="465" y="320" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="74" fill="{RED}" letter-spacing="6" filter="url(#blur8)">MOTEL</text>
{glow(465, 300, 180, RED, 0.35)}
<rect x="350" y="362" width="230" height="44" rx="6" fill="#0d0a0f"/>
<text x="465" y="394" text-anchor="middle" font-family="{SANS}" font-size="28" fill="#4fd1a1" letter-spacing="3">VACANCY</text>
<ellipse cx="465" cy="900" rx="420" ry="60" fill="{RED}" opacity="0.12" filter="url(#blur30)"/>
<g fill="#06050a"><rect x="760" y="830" width="200" height="60" rx="14"/><rect x="790" y="800" width="130" height="40" rx="12"/>
<circle cx="800" cy="892" r="20"/><circle cx="920" cy="892" r="20"/></g>
{fog(880, op=0.12)}
<g stroke="#2a2733" stroke-width="3" opacity="0.6">{"".join(f'<line x1="{x}" y1="960" x2="{x + 60}" y2="960"/>' for x in range(0, 1920, 160))}</g>
''', sky("sk1", "#04050c", "#141530", "#3a1a2a"))

# s2 — close-up of a door handle with the hanger
S["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="#120b0b"/>
<rect x="520" y="0" width="880" height="{H}" fill="#2e1f1a"/>
<rect x="580" y="60" width="760" height="420" fill="none" stroke="#1a110f" stroke-width="10"/>
<rect x="580" y="560" width="760" height="480" fill="none" stroke="#1a110f" stroke-width="10"/>
<rect x="420" y="0" width="100" height="{H}" fill="#140d0c"/><rect x="1400" y="0" width="100" height="{H}" fill="#140d0c"/>
{glow(1150, 300, 260, AMBER, 0.22)}
<rect x="1110" y="420" width="70" height="200" rx="16" fill="#6e5428"/>
<circle cx="1145" cy="560" r="12" fill="#1a110f"/>
<path d="M1130 470 L1000 470 q-26 0 -26 24 l0 10 q0 24 26 24 L1130 528 Z" fill="#c9a764"/>
<path d="M1130 470 L1000 470 q-26 0 -26 24" stroke="#f3dca0" stroke-width="4" fill="none" opacity="0.7"/>
{dnd_tag(965, 455, 200, 440, 3)}
<rect x="965" y="455" width="200" height="440" fill="{AMBER}" opacity="0.06"/>
''')

# s3 — long motel corridor, signs on handles, cart in foreground
corr_doors = []
for i, (xl, xr) in enumerate([(700, 760), (760, 800), (800, 830)]):
    pass
left = []
right = []
for k, d in enumerate([0.0, 0.42, 0.66, 0.8]):
    # perspective: depth fraction d along corridor
    def lx(t): return 300 + (860 - 300) * t
    def rx(t): return 1620 - (1620 - 1060) * t
    def top(t): return 180 + (420 - 180) * t
    def bot(t): return 1000 - (1000 - 700) * t
    t0, t1 = d, d + 0.12
    for side, X in (("L", lx), ("R", rx)):
        pts = f"{X(t0):.0f},{top(t0) + 60 * (1 - t0):.0f} {X(t1):.0f},{top(t1) + 60 * (1 - t1):.0f} {X(t1):.0f},{bot(t1):.0f} {X(t0):.0f},{bot(t0):.0f}"
        (left if side == "L" else right).append(f'<polygon points="{pts}" fill="#2a1b17" stroke="#120b0a" stroke-width="5"/>')
        hx = X(t1) - (X(t1) - X(t0)) * 0.15
        hy = (top(t1) + bot(t1)) / 2 + 20
        sc = 1 - t1 * 0.8
        if k in (0, 2) and side == "L" or k == 1 and side == "R":
            (left if side == "L" else right).append(f'<rect x="{hx - 14 * sc:.0f}" y="{hy:.0f}" width="{28 * sc:.0f}" height="{64 * sc:.0f}" fill="#c9b98f"/>'
                                                    f'<rect x="{hx - 14 * sc:.0f}" y="{hy + 30 * sc:.0f}" width="{28 * sc:.0f}" height="{5 * sc + 1:.0f}" fill="#8c1c1c"/>')
lamps = "".join(glow(960, 140 + 280 * t, 70 * (1 - t * .7), AMBER, 0.45) + f'<rect x="{960 - 40 * (1 - t * .7):.0f}" y="{150 + 280 * t:.0f}" width="{80 * (1 - t * .7):.0f}" height="{10 * (1 - t * .6):.0f}" fill="#ffd89a"/>' for t in (0.0, 0.42, 0.66, 0.82))
S["s3"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0d0809"/>
<polygon points="300,180 1620,180 1060,420 860,420" fill="#1a1414"/>
<polygon points="0,0 300,180 300,1000 0,{H}" fill="#2a1e1b"/><polygon points="1920,0 1620,180 1620,1000 1920,{H}" fill="#2a1e1b"/>
<polygon points="300,180 860,420 860,700 300,1000" fill="#3a2a24"/><polygon points="1620,180 1060,420 1060,700 1620,1000" fill="#33241f"/>
<polygon points="300,1000 860,700 1060,700 1620,1000 1920,{H} 0,{H}" fill="#3a1218"/>
<g stroke="#521a22" stroke-width="3" opacity="0.6">{"".join(f'<line x1="{860 + 200 * i / 8:.0f}" y1="700" x2="{-400 + 2720 * i / 8:.0f}" y2="1080"/>' for i in range(9))}</g>
<rect x="860" y="420" width="200" height="280" fill="#0a0707"/>
<rect x="920" y="560" width="80" height="140" fill="#1a1010"/>
{"".join(left)}{"".join(right)}
{lamps}
<ellipse cx="960" cy="860" rx="500" ry="120" fill="{AMBER}" opacity="0.06" filter="url(#blur60)"/>
{cart(560, 1060, 1.0, "#0a0809", "#17131a")}
''')

# s4 — door 214, card on the carpet against a shoe
S["s4"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0f0a0a"/>
<rect x="0" y="0" width="{W}" height="820" fill="#2f2420"/>
<g stroke="#3a2c27" stroke-width="2" opacity="0.6">{"".join(f'<line x1="{x}" y1="0" x2="{x}" y2="820"/>' for x in range(0, 1920, 46))}</g>
{door(760, 60, 400, 760, "214")}
<rect x="742" y="812" width="436" height="10" fill="#0a0606"/>
<rect x="760" y="814" width="400" height="6" fill="#fff2cc" opacity="0.5"/>
{carpet(820, 1080)}
{glow(960, 860, 220, AMBER, 0.15)}
{dnd_tag(1000, 905, 140, 300, 78)}
<g fill="#08060a">
<path d="M1150 720 L1290 720 L1300 960 L1140 960 Z"/>
<path d="M1300 1000 L1300 950 q0 -30 -40 -30 L1150 920 q-60 0 -100 30 q-30 26 -10 46 q20 16 70 14 Z"/>
</g>
<path d="M1150 922 q-56 2 -96 30" stroke="#2c2632" stroke-width="5" fill="none"/>
<rect x="1140" y="940" width="160" height="8" fill="#1a1620"/>
{cart(380, 1060, 0.9, "#0b090c", "#18141b")}
{glow(960, 450, 300, RED, 0.06)}
''')

# s5 — low view: line of light under the door with two foot shadows; s5b — the light is out
def gap_scene(lit, fingers=False):
    strip = ""
    if lit:
        strip = (f'<rect x="200" y="640" width="1520" height="34" fill="#ffd89a"/>'
                 f'<rect x="200" y="630" width="1520" height="54" fill="{AMBER}" opacity="0.7" filter="url(#blur30)"/>'
                 f'<ellipse cx="960" cy="760" rx="800" ry="120" fill="{AMBER}" opacity="0.22" filter="url(#blur60)"/>'
                 f'<g fill="#0a0606"><rect x="770" y="638" width="150" height="38" rx="8"/><rect x="1000" y="638" width="150" height="38" rx="8"/></g>'
                 f'<g fill="#0a0606" opacity="0.55" filter="url(#blur8)"><path d="M770 676 L700 1000 L940 1000 L920 676 Z"/><path d="M1000 676 L990 1000 L1230 1000 L1150 676 Z"/></g>')
    else:
        strip = f'<rect x="200" y="648" width="1520" height="20" fill="#070505"/>'
    extra = ""
    if fingers:
        extra = (f'<g fill="#c9c0b4" opacity="0.85">'
                 + "".join(f'<rect x="{x}" y="664" width="22" height="{l}" rx="11"/>' for x, l in ((890, 34), (920, 44), (950, 42), (980, 30)))
                 + '</g>' + glow(940, 700, 90, "#cfd8ff", 0.18)
                 + dnd_tag(960, 700, 130, 280, 70, op=0.9))
    return svg(f'''
<rect width="{W}" height="{H}" fill="#0b0707"/>
<rect x="200" y="0" width="1520" height="648" fill="#22160f"/>
<rect x="260" y="40" width="1400" height="560" fill="none" stroke="#150d0a" stroke-width="12"/>
<rect x="120" y="0" width="80" height="680" fill="#120c0a"/><rect x="1720" y="0" width="80" height="680" fill="#120c0a"/>
<rect x="0" y="670" width="{W}" height="410" fill="#2a0e13"/>
<g stroke="#3d1820" stroke-width="3" opacity="0.6">{"".join(f'<line x1="{960 + (x - 960) * .3:.0f}" y1="670" x2="{x}" y2="1080"/>' for x in range(-600, 2600, 140))}</g>
{strip}{extra}
''')


S["s5"] = gap_scene(True)
S["s5b"] = gap_scene(False)

# s6 — the head housekeeper in the laundry room
dryers = "".join(f'<rect x="{x}" y="560" width="190" height="230" rx="10" fill="#1c1a22"/><circle cx="{x + 95}" cy="680" r="66" fill="#0c0b10" stroke="#3a3744" stroke-width="10"/>'
                 f'<circle cx="{x + 95}" cy="680" r="50" fill="#16141c"/>' for x in (560, 770, 1180))
S["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0e0d12"/>
<rect x="0" y="0" width="{W}" height="800" fill="#1d1b22"/>
<g stroke="#26232c" stroke-width="3">{"".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(40, 800, 60))}</g>
<line x1="960" y1="0" x2="960" y2="120" stroke="#050407" stroke-width="4"/>
<path d="M920 120 L1000 120 L980 150 L940 150 Z" fill="#0a090c"/>
{glow(960, 170, 260, AMBER, 0.55)}<circle cx="960" cy="160" r="16" fill="#ffe6b0"/>
<polygon points="935,150 985,150 1320,800 600,800" fill="{AMBER}" opacity="0.07"/>
<rect x="540" y="420" width="840" height="16" fill="#0c0b10"/>
<g>{"".join(f'<rect x="{x}" y="{380 - (x % 5) * 3}" width="{60 + x % 30}" height="{40 + x % 7}" fill="{c}"/>' for x, c in ((570, "#4a4553"), (660, "#3d3946"), (760, "#4f4a58"), (1120, "#3a3643"), (1220, "#47424f")))}</g>
{dryers}
<rect x="0" y="800" width="{W}" height="280" fill="#141218"/>
{dnd_tag(600, 470, 50, 110, -4, hole=False)}
<g fill="#060508">
<ellipse cx="1030" cy="430" rx="44" ry="54"/>
<path d="M1000 410 q30 -50 70 -10 q6 -40 -40 -46 q-40 0 -50 40 Z"/>
<circle cx="1066" cy="372" r="22"/>
<path d="M960 1000 L975 560 C970 500 1000 480 1030 480 C1070 480 1100 500 1096 560 L1110 1000 Z"/>
<path d="M975 540 L940 760" stroke="#060508" stroke-width="30" stroke-linecap="round"/>
<path d="M1094 540 L1130 760" stroke="#060508" stroke-width="30" stroke-linecap="round"/>
</g>
<path d="M1030 480 C1070 480 1100 500 1096 560" stroke="{AMBER}" stroke-width="4" fill="none" opacity="0.5"/>
<ellipse cx="1030" cy="388" rx="40" ry="10" fill="{AMBER}" opacity="0.25" filter="url(#blur8)"/>
{fog(900, op=0.06)}
''')

# s7 — the card in my hand, in front of the dark door; s7b — fingers push another card out
def hand_scene(fingers):
    hand = f'''
<g fill="#0a0709">
<path d="M1480 1080 C1420 980 1360 940 1300 900 L1180 820 q-30 -20 -10 -46 q20 -20 50 0 L1280 800 L1250 700 q-10 -30 20 -36 q26 -4 34 24 L1330 760 Z"/>
</g>'''
    return svg(f'''
<rect width="{W}" height="{H}" fill="#0b0707"/>
<rect x="420" y="0" width="1080" height="700" fill="#1a110d"/>
<rect x="470" y="40" width="980" height="300" fill="none" stroke="#0e0907" stroke-width="10"/>
<rect x="470" y="400" width="980" height="260" fill="none" stroke="#0e0907" stroke-width="10"/>
<text x="960" y="110" text-anchor="middle" font-family="{SERIF}" font-size="56" fill="#8a7143">214</text>
<rect x="420" y="696" width="1080" height="12" fill="#030202"/>
<rect x="0" y="708" width="{W}" height="372" fill="#240c10"/>
{glow(900, 620, 300, RED, 0.18)}
{dnd_tag(800, 360, 220, 480, -8)}
<rect x="800" y="360" width="220" height="480" fill="{RED}" opacity="0.08" transform="rotate(-8 800 360)"/>
<g fill="#0a0709">
<path d="M1240 1080 C1180 980 1100 900 1010 840 L930 790 q-24 -18 -6 -40 q18 -18 44 -2 L1040 790 L1000 700 q-10 -28 16 -36 q26 -6 36 20 L1110 760 C1160 820 1260 900 1360 1080 Z"/>
</g>
{(''.join(f'<rect x="{x}" y="700" width="30" height="{l}" rx="15" fill="#d8cfc2" opacity="0.9"/>' for x, l in ((600, 50), (640, 66), (680, 62), (720, 46))) + glow(670, 740, 120, "#cfd8ff", 0.25) + dnd_tag(690, 760, 130, 270, 64, op=0.95)) if fingers else ''}
''')


S["s7"] = hand_scene(False)
S["s7b"] = hand_scene(True)

for k, v in S.items():
    save(k, v)
print("ok", list(S))
