"""Scenes for The Party Line."""
import sys, math, random
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(23)

def snowfall(n, op=0.7, ymax=H):
    return "".join(f'<circle cx="{R.randint(0, W)}" cy="{R.randint(0, ymax)}" r="{R.choice([1.5, 2, 2.6, 3.4])}" fill="#eef2ff" opacity="{R.uniform(0.25, op):.2f}"/>' for _ in range(n))

def wall_phone(x, y, s=1.0, body="#0b0a0c", hi="#2b2830", receiver=True):
    """Old rotary wall phone; (x,y) = top-left of base plate."""
    holes = "".join(f'<circle cx="{x + 90 * s + 46 * s * math.cos(math.radians(a)):.1f}" cy="{y + 150 * s + 46 * s * math.sin(math.radians(a)):.1f}" r="{9 * s:.1f}" fill="#d9cfb8" opacity="0.85"/>'
                    for a in range(-60, 240, 30))
    rec = ""
    if receiver:
        rec = (f'<path d="M{x - 10 * s} {y + 30 * s} q-20 {40 * s} 0 {80 * s} l0 {80 * s} q-20 {40 * s} 0 {80 * s} l40 {0} l0 {-240 * s} z" fill="{body}"/>'
               f'<rect x="{x - 26 * s}" y="{y + 20 * s}" width="{40 * s}" height="{260 * s}" rx="{18 * s}" fill="{body}"/>'
               f'<rect x="{x - 22 * s}" y="{y + 30 * s}" width="{8 * s}" height="{240 * s}" rx="{4 * s}" fill="{hi}"/>')
    return (f'<rect x="{x}" y="{y}" width="{180 * s}" height="{300 * s}" rx="{26 * s}" fill="{body}"/>'
            f'<rect x="{x + 8 * s}" y="{y + 8 * s}" width="{10 * s}" height="{284 * s}" rx="{5 * s}" fill="{hi}"/>'
            f'<circle cx="{x + 90 * s}" cy="{y + 150 * s}" r="{66 * s}" fill="#1a1719"/>'
            f'{holes}<circle cx="{x + 90 * s}" cy="{y + 150 * s}" r="{22 * s}" fill="#e8dfc9"/>'
            f'<path d="M{x + 140 * s} {y + 108 * s} q24 {-8 * s} 26 {18 * s}" stroke="#bcb3a0" stroke-width="{4 * s}" fill="none"/>'
            f'{rec}')

def coil(x1, y1, x2, y2, n=22, amp=14, col="#0b0a0c", w=5):
    pts = []
    for i in range(n * 6 + 1):
        t = i / (n * 6)
        bx = x1 + (x2 - x1) * t; by = y1 + (y2 - y1) * t + math.sin(t * math.pi) * 60
        pts.append(f"{bx + amp * math.cos(t * n * 2 * math.pi):.1f},{by + amp * 0.5 * math.sin(t * n * 2 * math.pi):.1f}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="{w}"/>'

def person_on_phone(cx, base, col="#06050a", sweater=None):
    """Side-view woman standing, holding receiver to her right ear (facing left)."""
    sw = sweater or col
    return (f'<g>'
            f'<path d="M{cx - 70} {base} L{cx - 60} {base - 300} C{cx - 70} {base - 420} {cx - 60} {base - 500} {cx} {base - 520} '
            f'C{cx + 60} {base - 500} {cx + 75} {base - 420} {cx + 62} {base - 300} L{cx + 70} {base} Z" fill="{sw}"/>'
            f'<rect x="{cx - 64}" y="{base - 320}" width="128" height="320" fill="{col}" opacity="{0 if sweater else 1}"/>'
            f'<path d="M{cx - 58} {base - 300} L{cx - 50} {base} L{cx + 50} {base} L{cx + 58} {base - 300} Z" fill="{col}"/>'
            f'<rect x="{cx - 14}" y="{base - 560}" width="28" height="50" fill="{col}"/>'
            f'<ellipse cx="{cx - 6}" cy="{base - 600}" rx="48" ry="58" fill="{col}"/>'
            f'<path d="M{cx - 40} {base - 640} C{cx + 10} {base - 690} {cx + 80} {base - 640} {cx + 70} {base - 520} C{cx + 60} {base - 560} {cx + 30} {base - 590} {cx + 20} {base - 620} Z" fill="{col}"/>'
            f'<path d="M{cx - 40} {base - 480} C{cx - 90} {base - 440} {cx - 90} {base - 560} {cx - 40} {base - 600}" stroke="{sw}" stroke-width="40" fill="none" stroke-linecap="round"/>'
            f'<rect x="{cx - 66}" y="{base - 650}" width="26" height="110" rx="12" fill="{col}" transform="rotate(-12 {cx - 53} {base - 595})"/>'
            f'</g>')

def pole(x, base, h, col="#07080d", s=1.0):
    return (f'<rect x="{x - 6 * s}" y="{base - h}" width="{12 * s}" height="{h}" fill="{col}"/>'
            f'<rect x="{x - 50 * s}" y="{base - h + 18 * s}" width="{100 * s}" height="{9 * s}" fill="{col}"/>'
            f'<circle cx="{x - 40 * s}" cy="{base - h + 14 * s}" r="{5 * s}" fill="{col}"/><circle cx="{x + 40 * s}" cy="{base - h + 14 * s}" r="{5 * s}" fill="{col}"/>')

def house(x, base, w, h, col, lit=None):
    out = (f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="{col}"/>'
           f'<polygon points="{x - 20},{base - h} {x + w / 2},{base - h - w * 0.45} {x + w + 20},{base - h}" fill="{col}"/>'
           f'<polygon points="{x - 20},{base - h} {x + w / 2},{base - h - w * 0.45} {x + w + 20},{base - h} {x + w / 2},{base - h - w * 0.45 + 10}" fill="#dfe6f5" opacity="0.35"/>')
    if lit:
        out += lit_window(x + w * 0.3, base - h * 0.7, w * 0.22, h * 0.34, lit)
    return out

scenes = {}

# S1 — house in the snowy hills, telephone wire along the empty road
poles = [(1500, 900, 360, 1.0), (1220, 760, 230, .7), (1030, 690, 150, .5), (900, 650, 100, .35), (810, 625, 70, .25), (740, 608, 50, .18)]
wires = ""
for k in (-40, 40):
    for (x1, b1, h1, s1), (x2, b2, h2, s2) in zip(poles, poles[1:]):
        ya = b1 - h1 + 14 * s1; yb = b2 - h2 + 14 * s2
        wires += f'<path d="M{x1 + k * s1} {ya} Q{(x1 + x2) / 2} {max(ya, yb) + 30 * s1} {x2 + k * s2} {yb}" stroke="#05060a" stroke-width="{2.5 * s1 + 1:.1f}" fill="none"/>'
scenes["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>
{stars(120, 500)}
{moon(560, 200, 70, "#e9edf8")}
<path d="M0 640 C300 520 520 560 760 600 C980 640 1200 520 1500 560 C1700 590 1820 560 1920 580 L1920 1080 L0 1080Z" fill="#2a3048"/>
<path d="M0 700 C260 650 520 660 700 640 L1920 690 L1920 1080 L0 1080Z" fill="#cdd5ea" opacity="0.18"/>
{house(140, 650, 70, 50, "#141626")}{house(1180, 590, 60, 44, "#161829")}{house(1460, 610, 56, 40, "#161829")}
<g fill="#0c0e18">{''.join(f'<polygon points="{x},{y} {x - 24},{y + 70} {x + 24},{y + 70}"/>' for x, y in ((260, 600), (300, 590), (1580, 560), (1620, 575), (1550, 585), (480, 610)))}</g>
<path d="M700 600 C760 640 900 700 1100 790 C1300 880 1600 980 1800 1080 L1400 1080 C1250 960 1000 840 870 740 C790 680 730 630 700 600Z" fill="#9aa5c2" opacity="0.35"/>
<path d="M0 760 C300 700 600 720 800 760 L800 1080 L0 1080Z" fill="#dfe6f5" opacity="0.12"/>
<g transform="translate(-330 20)">
<rect x="720" y="560" width="330" height="230" fill="#0a0b14"/>
<polygon points="690,565 885,410 1080,565" fill="#0a0b14"/>
<polygon points="690,565 885,410 1080,565 885,430" fill="#e8eefc" opacity="0.55"/>
<rect x="960" y="440" width="36" height="90" fill="#0a0b14"/><rect x="956" y="434" width="44" height="12" fill="#e8eefc" opacity="0.5"/>
{lit_window(780, 620, 70, 84)}
{lit_window(920, 620, 70, 84, "#3a3550")}
<rect x="868" y="700" width="40" height="90" fill="#06060b"/>
<rect x="700" y="782" width="370" height="16" fill="#e8eefc" opacity="0.35"/>
<polygon points="780,704 850,704 900,900 700,900" fill="#ffb54a" opacity="0.08"/>
</g>
{''.join(pole(*p) for p in poles)}
{wires}
<path d="M1460 {900 - 360 + 14} Q900 640 720 640" stroke="#05060a" stroke-width="3" fill="none"/>
{fog(760, "#c4cde4", 0.16, 120)}
{snowfall(260)}
<path d="M0 960 C500 920 1300 940 1920 920 L1920 1080 L0 1080Z" fill="#cdd5ea" opacity="0.22"/>
''', sky("sk1", "#04060e", "#172040", "#33395a"))

# S2 — the wall phone in grandma's hallway
paper = "".join(f'<path d="M{x} {y} q12 -18 24 0 q-12 18 -24 0z" fill="#5a3a2a" opacity="0.35"/>' for x in range(420, 1520, 90) for y in range(60, 800, 110))
scenes["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="#2b1a14"/>
{paper}
<rect x="0" y="0" width="{W}" height="{H}" fill="url(#lampL)"/>
<rect x="0" y="790" width="{W}" height="30" fill="#140c08"/>
<rect x="0" y="820" width="{W}" height="260" fill="#1a110c"/>
<g stroke="#0f0906" stroke-width="3">{''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in (870, 940, 1020))}</g>
<g transform="translate(560 170)">
<rect x="-14" y="-14" width="210" height="270" fill="#120b07"/><rect x="0" y="0" width="182" height="242" fill="#3a2e28"/>
<ellipse cx="91" cy="100" rx="40" ry="50" fill="#1e1612"/><path d="M30 242 C40 170 140 170 152 242Z" fill="#1e1612"/>
</g>
{wall_phone(880, 250, 1.2)}
{coil(870, 560, 1050, 640, 18, 12)}
<path d="M1050 640 C1080 700 1060 760 1100 790" stroke="#0b0a0c" stroke-width="5" fill="none"/>
<g transform="translate(1320 520)">
<rect x="-110" y="0" width="220" height="20" fill="#120b07"/><rect x="-96" y="20" width="14" height="270" fill="#120b07"/><rect x="82" y="20" width="14" height="270" fill="#120b07"/>
<rect x="-14" y="-170" width="28" height="170" fill="#120b07"/>
<path d="M-80 -170 L80 -170 L50 -260 L-50 -260 Z" fill="#e9b56b"/>
<path d="M-80 -170 L80 -170 L50 -260 L-50 -260 Z" fill="#ffc77a" filter="url(#blur30)" opacity="0.8"/>
<rect x="-70" y="-28" width="90" height="28" fill="#3a2818"/><rect x="-66" y="-46" width="80" height="18" fill="#4a1f1a"/>
</g>
{glow(1320, 300, 220, "#ffb24a", 0.25)}
''', '<radialGradient id="lampL" cx="1320" cy="300" r="900" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffb24a" stop-opacity="0.22"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>')

# S3 — dark kitchen, picking up the phone, snow at the window
scenes["s3"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0e1018"/>
<rect x="1180" y="180" width="420" height="420" fill="#1b2a4a"/>
<g>{snowfall(90, 0.8)}</g>
<rect x="0" y="0" width="1180" height="{H}" fill="url(#wall3)"/><rect x="1600" y="0" width="320" height="{H}" fill="#1c2032"/>
<rect x="1180" y="0" width="420" height="180" fill="#1c2032"/><rect x="1180" y="600" width="420" height="480" fill="#1c2032"/>
<rect x="1170" y="170" width="440" height="440" fill="none" stroke="#06070c" stroke-width="22"/>
<line x1="1390" y1="180" x2="1390" y2="600" stroke="#06070c" stroke-width="14"/><line x1="1180" y1="390" x2="1600" y2="390" stroke="#06070c" stroke-width="14"/>
<path d="M1180 600 L1600 600 L1600 570 C1500 560 1300 575 1180 585Z" fill="#dfe6f5" opacity="0.5"/>
<polygon points="1180,610 1600,610 1900,1080 1000,1080" fill="#7f96c8" opacity="0.12"/>
<rect x="1140" y="610" width="500" height="26" fill="#07080d"/>
<rect x="1120" y="636" width="800" height="444" fill="#0a0b11"/>
<g fill="#07080d"><rect x="1700" y="520" width="40" height="90" rx="6"/><path d="M1270 590 c0 -40 50 -40 50 0z"/><rect x="1450" y="560" width="70" height="50" rx="8"/></g>
<g stroke="#05060a" stroke-width="3">{''.join(f'<line x1="{x}" y1="650" x2="{x}" y2="1080"/>' for x in (1300, 1500, 1700))}</g>
{wall_phone(540, 300, 0.95, receiver=False)}
<rect x="540" y="300" width="171" height="285" rx="24" fill="#9fb4e8" opacity="0.05"/>
{person_on_phone(820, 1010)}
{coil(560, 400, 760, 450, 14, 9)}
<rect x="0" y="1010" width="{W}" height="70" fill="#07080d"/>
''', '<radialGradient id="wall3" cx="1200" cy="400" r="1100" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#2a3250"/><stop offset="1" stop-color="#0c0e16"/></radialGradient>')

# S4 — close-up of the receiver; something breathing on the line
holes = "".join(f'<circle cx="{960 + r * math.cos(math.radians(a)):.0f}" cy="{540 + r * math.sin(math.radians(a)):.0f}" r="14" fill="#020203"/>' for r, n in ((0, 1), (48, 6), (96, 12)) for a in range(0, 360, 360 // n))
scenes["s4"] = svg(f'''
<rect width="{W}" height="{H}" fill="#070508"/>
{glow(960, 540, 420, "#8c1c1c", 0.35)}
<g transform="rotate(-18 960 540)">
<rect x="840" y="-80" width="240" height="1240" rx="110" fill="#0d0c0f"/>
<rect x="858" y="-60" width="24" height="1200" rx="12" fill="#2c2830"/>
</g>
<circle cx="960" cy="540" r="190" fill="#141217"/>
<circle cx="960" cy="540" r="170" fill="#1c191f"/>
<circle cx="960" cy="540" r="170" fill="none" stroke="#2f2a33" stroke-width="6"/>
{holes}
<ellipse cx="960" cy="540" rx="230" ry="200" fill="#c9d3e8" opacity="0.10" filter="url(#blur30)"/>
<ellipse cx="900" cy="500" rx="120" ry="90" fill="#dfe6f5" opacity="0.08" filter="url(#blur30)"/>
{coil(1180, 860, 1500, 1100, 12, 22, "#0d0c0f", 8)}
''')

# S5 — the kitchen window from outside, in the snow
scenes["s5"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk5)"/>
{stars(40, 200, 0.4)}
<rect x="380" y="140" width="1160" height="760" fill="#0b0c14"/>
<g stroke="#070810" stroke-width="3">{''.join(f'<line x1="380" y1="{y}" x2="1540" y2="{y}"/>' for y in range(160, 900, 34))}</g>
<rect x="760" y="300" width="400" height="360" fill="#ffb54a"/>
<rect x="760" y="300" width="400" height="360" fill="#ffc977" filter="url(#blur30)" opacity="0.6"/>
<g fill="#5a3a22" opacity="0.6"><rect x="760" y="560" width="400" height="100"/></g>
<rect x="800" y="380" width="60" height="100" rx="10" fill="#2b2125"/>
<path d="M860 420 C900 470 900 520 920 560" stroke="#2b2125" stroke-width="4" fill="none"/>
<g transform="translate(960 300) scale(0.55) translate(-960 -300)">
{person_on_phone(1010, 980, "#1a1420", "#2f4f9a")}
</g>
<rect x="750" y="290" width="420" height="380" fill="none" stroke="#090a10" stroke-width="22"/>
<line x1="960" y1="300" x2="960" y2="660" stroke="#090a10" stroke-width="12"/><line x1="760" y1="480" x2="1160" y2="480" stroke="#090a10" stroke-width="12"/>
<path d="M740 670 L1180 670 L1180 650 C1080 640 880 645 740 655Z" fill="#e8eefc" opacity="0.7"/>
<polygon points="760,690 1160,690 1400,1080 520,1080" fill="#ffb54a" opacity="0.10"/>
<path d="M0 880 C400 850 1000 870 1920 860 L1920 1080 L0 1080Z" fill="#c9d2ea" opacity="0.35"/>
<path d="M0 940 C500 920 1300 940 1920 925 L1920 1080 L0 1080Z" fill="#9aa6c6" opacity="0.3"/>
{pole(1660, 1000, 900, "#05060a", 1.3)}
<path d="M1600 125 Q1450 200 1380 250" stroke="#05060a" stroke-width="4" fill="none"/>
<rect x="1360" y="240" width="40" height="30" fill="#05060a"/>
{dead_tree(250, 1000, 600, "#05060a", 1.2)}
{fog(950, "#c4cde4", 0.15)}
{snowfall(300, 0.8)}
''', sky("sk5", "#03050b", "#0e1428", "#1e2440"))

# S6 — grandma knitting in her chair, not looking up
scenes["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#1d120d"/>
<rect width="{W}" height="{H}" fill="url(#lamp6)"/>
<rect x="0" y="820" width="{W}" height="260" fill="#120a07"/>
<ellipse cx="960" cy="900" rx="560" ry="90" fill="#3a1a14" opacity="0.8"/>
<g transform="translate(1290 360)">
<rect x="-12" y="0" width="24" height="460" fill="#0c0705"/><rect x="-70" y="450" width="140" height="18" rx="8" fill="#0c0705"/>
<path d="M-110 0 L110 0 L70 -120 L-70 -120 Z" fill="#f0c07a"/>
<path d="M-110 0 L110 0 L70 -120 L-70 -120 Z" fill="#ffc77a" filter="url(#blur30)"/>
</g>
{glow(1290, 300, 300, "#ffb24a", 0.3)}
<g fill="#0b0605">
<path d="M640 860 L640 520 C640 400 700 360 820 360 L1060 360 C1180 360 1220 400 1220 520 L1220 860 Z"/>
<rect x="600" y="600" width="110" height="260" rx="40"/><rect x="1150" y="600" width="110" height="260" rx="40"/>
<rect x="620" y="860" width="20" height="40"/><rect x="1220" y="860" width="20" height="40"/>
</g>
<g fill="#050303">
<ellipse cx="930" cy="440" rx="62" ry="74"/>
<circle cx="930" cy="360" r="40"/>
<path d="M820 860 L800 640 C800 560 840 520 930 515 C1020 520 1060 560 1060 640 L1080 860 Z"/>
<path d="M830 640 C860 700 930 700 990 680" stroke="#050303" stroke-width="44" stroke-linecap="round" fill="none"/>
</g>
<path d="M930 690 L1020 600" stroke="#d6c7a8" stroke-width="5"/><path d="M940 700 L1050 650" stroke="#d6c7a8" stroke-width="5"/>
<path d="M900 690 C930 740 1010 740 1030 700 L1010 680 C980 710 940 705 920 680Z" fill="#7a2a2a"/>
<circle cx="1120" cy="900" r="38" fill="#7a2a2a"/>
<path d="M1030 705 C1080 760 1090 860 1110 880" stroke="#7a2a2a" stroke-width="4" fill="none"/>
<path d="M968 425 l10 4" stroke="#f0c07a" stroke-width="4" opacity="0.8"/>
<g transform="translate(260 180)">
<rect x="0" y="0" width="300" height="380" fill="#0f1526"/>{"".join(f'<circle cx="{R.randint(10,290)}" cy="{R.randint(10,370)}" r="{R.choice([2,3,4])}" fill="#eef2ff" opacity="0.6"/>' for _ in range(40))}<path d="M0 380 L300 380 L300 350 C200 340 100 355 0 345Z" fill="#dfe6f5" opacity="0.6"/>
<rect x="0" y="0" width="300" height="380" fill="none" stroke="#0b0605" stroke-width="18"/><line x1="150" y1="0" x2="150" y2="380" stroke="#0b0605" stroke-width="10"/>
</g>
''', '<radialGradient id="lamp6" cx="1290" cy="300" r="1000" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffb24a" stop-opacity="0.25"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>')

# S7 — the stairs up to the dark upstairs hallway and the other phone
steps = "".join(f'<polygon points="{700 + i * 22},{1080 - i * 62} {1220 - i * 22},{1080 - i * 62} {1220 - (i + 1) * 22},{1080 - (i + 1) * 62} {700 + (i + 1) * 22},{1080 - (i + 1) * 62}" fill="{"#1a120e" if i % 2 else "#140d0a"}"/>'
                f'<line x1="{700 + i * 22}" y1="{1080 - i * 62}" x2="{1220 - i * 22}" y2="{1080 - i * 62}" stroke="#2a1d16" stroke-width="3"/>' for i in range(9))
def stairs(eyes_on=False):
    return svg(f'''
<rect width="{W}" height="{H}" fill="#0a0708"/>
<polygon points="0,0 700,0 700,1080 0,1080" fill="#130d0c"/>
<polygon points="1920,0 1220,0 1220,1080 1920,1080" fill="#130d0c"/>
{steps}

<g stroke="#0a0607" stroke-width="12">{''.join(f'<line x1="{1240 - i * 8}" y1="{1080 - i * 62}" x2="{1240 - i * 8}" y2="{1000 - i * 62}"/>' for i in range(9))}</g>
<path d="M1240 1000 L1170 450" stroke="#0a0607" stroke-width="16"/>
<rect x="680" y="0" width="560" height="524" fill="#0c0809"/>
<rect x="760" y="120" width="140" height="404" fill="#060405"/><rect x="915" y="150" width="140" height="220" fill="#2b3554"/><line x1="985" y1="150" x2="985" y2="370" stroke="#0c0809" stroke-width="8"/><line x1="915" y1="260" x2="1055" y2="260" stroke="#0c0809" stroke-width="8"/><polygon points="915,370 1055,370 1120,524 850,524" fill="#2b3554" opacity="0.35"/>
<rect x="1060" y="300" width="120" height="224" fill="#060405"/>
<rect x="1080" y="300" width="80" height="14" fill="#0e0a0b"/>
<g transform="translate(1090 240) scale(0.3)">{wall_phone(0, 0, 1, "#0a0809", "#1c181b", receiver=True)}</g>
<rect x="1100" y="320" width="60" height="200" fill="#060405"/>
{figure(985, 524, 360, "#020102")}
{eyes(985, 228, 18, 4.5) if eyes_on else ""}
<polygon points="700,1080 1220,1080 1160,700 760,700" fill="#ffb54a" opacity="0.07"/>
<rect x="760" y="1040" width="400" height="40" fill="#ffb54a" opacity="0.12" filter="url(#blur8)"/>
''')
scenes["s7"] = stairs()
scenes["s7b"] = stairs(True)

for name, s in scenes.items():
    save(name, s)
print("drew", ", ".join(scenes))
