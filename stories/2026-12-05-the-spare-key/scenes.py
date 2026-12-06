"""Scenes for The Spare Key."""
import sys, math, random
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(41)
scenes = {}

def door(x, y, w, h, col="#1b1210", panel="#120c0a", knob="#a7853f", peep=True):
    out = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>'
           f'<rect x="{x + w * .12}" y="{y + h * .08}" width="{w * .76}" height="{h * .36}" fill="none" stroke="{panel}" stroke-width="{max(3, w * .025):.0f}"/>'
           f'<rect x="{x + w * .12}" y="{y + h * .52}" width="{w * .76}" height="{h * .4}" fill="none" stroke="{panel}" stroke-width="{max(3, w * .025):.0f}"/>'
           f'<circle cx="{x + w * .86}" cy="{y + h * .5}" r="{max(4, w * .045):.0f}" fill="{knob}"/>')
    if peep:
        out += f'<circle cx="{x + w / 2}" cy="{y + h * .3}" r="{max(2, w * .02):.0f}" fill="{knob}"/>'
    return out

def old_woman(cx, base, col="#06040a"):
    """Small hunched old woman with shawl and bun, facing left, one hand on door frame."""
    return (f'<g fill="{col}">'
            f'<path d="M{cx - 70} {base} C{cx - 80} {base - 120} {cx - 70} {base - 230} {cx - 40} {base - 300} '
            f'C{cx - 20} {base - 350} {cx + 40} {base - 360} {cx + 60} {base - 320} C{cx + 80} {base - 250} {cx + 85} {base - 120} {cx + 80} {base} Z"/>'
            f'<path d="M{cx - 60} {base - 300} C{cx - 90} {base - 260} {cx - 70} {base - 200} {cx - 10} {base - 210} C{cx + 50} {base - 220} {cx + 90} {base - 270} {cx + 70} {base - 320} Z"/>'
            f'<ellipse cx="{cx - 18}" cy="{base - 365}" rx="38" ry="44"/>'
            f'<circle cx="{cx + 6}" cy="{base - 405}" r="20"/>'
            f'<path d="M{cx - 40} {base - 380} l-14 18 l12 4 z"/>'
            f'<path d="M{cx + 40} {base - 280} C{cx + 90} {base - 300} {cx + 110} {base - 330} {cx + 118} {base - 360}" stroke="{col}" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'</g>')

# S1 — apartment corridor, neighbor's door open across the hall
cl = 660; cr = 1260; ct = 330; cb = 700
side_doors = ""
for i, t in enumerate((0.08, 0.38, 0.62)):
    # left wall doors
    x1 = cl * t; x2 = cl * (t + 0.14)
    yt1 = ct * t; yb1 = 1080 - (1080 - cb) * t
    yt2 = ct * (t + .14); yb2 = 1080 - (1080 - cb) * (t + .14)
    side_doors += f'<polygon points="{x1:.0f},{yt1 + (yb1 - yt1) * .2:.0f} {x2:.0f},{yt2 + (yb2 - yt2) * .2:.0f} {x2:.0f},{yb2:.0f} {x1:.0f},{yb1:.0f}" fill="#160f12"/>'
    side_doors += f'<circle cx="{x2 - 10:.0f}" cy="{(yt2 + yb2) / 2 + 30:.0f}" r="{6 - i * 1.5:.1f}" fill="#7a5c25"/>'
lamps = "".join(glow(960, 360 + k * 0, 40, "#ffd9a0", 0.0) for k in range(1))
scenes["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0d090c"/>
<polygon points="0,0 {cl},{ct} {cl},{cb} 0,1080" fill="url(#wl1)"/>
<polygon points="1920,0 {cr},{ct} {cr},{cb} 1920,1080" fill="url(#wr1)"/>
<polygon points="0,0 1920,0 {cr},{ct} {cl},{ct}" fill="#0a0709"/>
<polygon points="0,1080 {cl},{cb} {cr},{cb} 1920,1080" fill="#2a1b1a"/>
<polygon points="300,1080 {cl + 120},{cb} {cr - 120},{cb} 1620,1080" fill="#5a1b1e" opacity="0.55"/>
<rect x="{cl}" y="{ct}" width="{cr - cl}" height="{cb - ct}" fill="#140d10"/>
{door(880, 430, 160, 270, "#1e1415", "#140c0d", "#7a5c25")}
<rect x="955" y="335" width="10" height="20" fill="#2a1e1e"/><ellipse cx="960" cy="362" rx="34" ry="10" fill="#ffe0a8"/>
{glow(960, 380, 90, "#ffcf8a", 0.35)}
{side_doors}
<!-- right wall: neighbor's open door, warm light -->
<polygon points="1440,240 1640,150 1640,1000 1440,880" fill="#ffb555"/>
<polygon points="1440,240 1640,150 1640,1000 1440,880" fill="#ffb555" filter="url(#blur30)" opacity="0.7"/>
<polygon points="1440,240 1490,226 1490,895 1440,880" fill="#3a2414"/>
<polygon points="1640,150 1700,118 1700,1040 1640,1000" fill="#0c0708"/>
<polygon points="1440,880 1640,1000 1100,1080 900,1080" fill="#ffb555" opacity="0.18"/>
{old_woman(1560, 960)}
<rect x="1480" y="520" width="12" height="40" fill="#0a0608"/>
<!-- my door on the left, near -->
<polygon points="120,150 330,240 330,880 120,1000" fill="#24171a"/>
<polygon points="140,190 310,262 310,520 140,470" fill="none" stroke="#150d0f" stroke-width="6"/>
<circle cx="300" cy="580" r="10" fill="#a7853f"/>
<rect x="150" y="990" width="170" height="40" fill="#3a2a1c" transform="skewX(-12)"/>
{fog(900, "#c8a080", 0.06)}
''', '''<linearGradient id="wl1" x1="0" x2="1"><stop offset="0" stop-color="#2b1d20"/><stop offset="1" stop-color="#181013"/></linearGradient>
<linearGradient id="wr1" x1="1" x2="0"><stop offset="0" stop-color="#2b1d20"/><stop offset="1" stop-color="#181013"/></linearGradient>''')

# S2 — fire extinguisher with a key taped behind it
scenes["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#w2)"/>
<g stroke="#1d1418" stroke-width="2" opacity="0.5">{''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(40, 900, 70))}</g>
<rect x="0" y="900" width="{W}" height="180" fill="#1a1012"/><rect x="0" y="890" width="{W}" height="14" fill="#0e080a"/>
<rect x="640" y="160" width="640" height="10" fill="#0b0709"/>
{glow(960, 200, 260, "#ffcf8a", 0.18)}
<rect x="820" y="220" width="280" height="640" rx="8" fill="#140c0e"/>
<rect x="834" y="234" width="252" height="612" rx="6" fill="#211418"/>
<!-- key taped to wall, peeking out from behind the cylinder -->
<g transform="rotate(-18 1080 610)">
<rect x="1040" y="596" width="150" height="20" rx="6" fill="#d9b25c"/>
<circle cx="1200" cy="606" r="34" fill="#d9b25c"/><circle cx="1206" cy="606" r="12" fill="#211418"/>
<path d="M1040 596 v28 h14 v-10 h12 v14 h14 v-32z" fill="#d9b25c"/>
<rect x="1110" y="580" width="56" height="54" fill="#e9e4d2" opacity="0.55"/>
</g>
{glow(1150, 600, 60, "#ffd27a", 0.35)}
<!-- extinguisher -->
<rect x="878" y="330" width="166" height="470" rx="70" fill="url(#ext)"/>
<rect x="900" y="470" width="122" height="150" rx="10" fill="#e9e1cc"/>
<rect x="915" y="490" width="92" height="16" fill="#8c1c1c"/><rect x="915" y="520" width="70" height="8" fill="#5a5048"/><rect x="915" y="540" width="80" height="8" fill="#5a5048"/><rect x="915" y="560" width="60" height="8" fill="#5a5048"/>
<rect x="930" y="290" width="62" height="50" rx="6" fill="#2a2a2e"/>
<path d="M960 290 C960 250 1010 240 1040 260 L1080 250 L1084 268 L1040 280" fill="#3a3a40"/>
<path d="M940 300 C880 300 860 360 870 420 C880 520 860 600 880 700" stroke="#141416" stroke-width="16" fill="none"/>
<rect x="890" y="340" width="20" height="440" rx="10" fill="#fff" opacity="0.16"/>
<rect x="866" y="780" width="190" height="20" rx="4" fill="#0b0709"/>
''', '''<linearGradient id="w2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1215"/><stop offset="1" stop-color="#2c1d20"/></linearGradient>
<linearGradient id="ext" x1="0" x2="1"><stop offset="0" stop-color="#6e0f12"/><stop offset="0.35" stop-color="#c22a24"/><stop offset="1" stop-color="#4a0a0c"/></linearGradient>''')

# S3 — shoes lined up neatly by the door, toes pointing into the apartment (toward the viewer)
def shoe_pair(cx, base, s=1.0, col="#0c0a0e", hi="#3a3440", lace="#cfc6b0"):
    out = ""
    for dx in (-70 * s, 70 * s):
        x = cx + dx
        out += (f'<path d="M{x - 52 * s} {base} C{x - 60 * s} {base - 90 * s} {x - 44 * s} {base - 230 * s} {x} {base - 240 * s} '
                f'C{x + 44 * s} {base - 230 * s} {x + 60 * s} {base - 90 * s} {x + 52 * s} {base} C{x + 30 * s} {base + 22 * s} {x - 30 * s} {base + 22 * s} {x - 52 * s} {base} Z" fill="{col}"/>'
                f'<path d="M{x - 40 * s} {base - 160 * s} C{x - 30 * s} {base - 226 * s} {x + 30 * s} {base - 226 * s} {x + 40 * s} {base - 160 * s}" fill="none" stroke="{hi}" stroke-width="{5 * s:.1f}"/>'
                + "".join(f'<line x1="{x - 22 * s}" y1="{base - (150 - k * 22) * s}" x2="{x + 22 * s}" y2="{base - (150 - k * 22) * s}" stroke="{lace}" stroke-width="{4 * s:.1f}" opacity="0.7"/>' for k in range(4))
                + f'<path d="M{x - 54 * s} {base - 8 * s} C{x - 30 * s} {base + 16 * s} {x + 30 * s} {base + 16 * s} {x + 54 * s} {base - 8 * s} L{x + 52 * s} {base + 4 * s} C{x + 30 * s} {base + 28 * s} {x - 30 * s} {base + 28 * s} {x - 52 * s} {base + 4 * s} Z" fill="#cfc6b0" opacity="0.8"/>'
                + f'<path d="M{x - 30 * s} {base - 40 * s} C{x - 20 * s} {base - 70 * s} {x + 20 * s} {base - 70 * s} {x + 30 * s} {base - 40 * s}" stroke="{hi}" stroke-width="{4 * s:.1f}" fill="none"/>'
                + f'<ellipse cx="{x}" cy="{base + 20 * s}" rx="{62 * s}" ry="{12 * s}" fill="#000" opacity="0.5"/>')
    return out
scenes["s3"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0b0809"/>
{door(560, -40, 800, 760, "#22161a", "#170e11", "#a7853f")}
<rect x="540" y="-40" width="20" height="760" fill="#0a0607"/><rect x="1360" y="-40" width="20" height="760" fill="#0a0607"/>
<rect x="560" y="712" width="800" height="10" fill="#ffcf8a" opacity="0.8"/><rect x="560" y="712" width="800" height="10" fill="#ffcf8a" filter="url(#blur8)"/>
<polygon points="0,720 1920,720 1920,1080 0,1080" fill="url(#fl3)"/>
<g stroke="#1a100c" stroke-width="3">{''.join(f'<line x1="{960 + (x - 960) * 0.35:.0f}" y1="720" x2="{x}" y2="1080"/>' for x in range(-400, 2400, 170))}</g>
<rect x="460" y="760" width="1000" height="260" fill="#3b1416" opacity="0.7"/>
{shoe_pair(660, 990, 0.95)}{shoe_pair(960, 990, 0.95, "#1a1012", "#4a3030")}{shoe_pair(1260, 990, 0.95, "#100c12", "#3a3a4a")}
<polygon points="560,722 1360,722 1500,1080 420,1080" fill="#ffcf8a" opacity="0.05"/>
{glow(1600, 200, 200, "#9fb4e8", 0.08)}
''', '''<linearGradient id="fl3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1a13"/><stop offset="1" stop-color="#140c09"/></linearGradient>''')

# S4 — warm cup of tea on the kitchen table, moonlit window
steam = "".join(f'<path d="M{930 + k * 30} 560 C{900 + k * 30} 500 {960 + k * 30} 470 {930 + k * 30} 400 C{905 + k * 30} 350 {950 + k * 30} 320 {935 + k * 30} 270" stroke="#e8e6f0" stroke-width="{10 - k * 2}" fill="none" opacity="{0.35 - k * 0.08:.2f}" filter="url(#blur8)" stroke-linecap="round"/>' for k in range(3))
scenes["s4"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0e0d14"/>
<rect x="1180" y="120" width="420" height="440" fill="#0c1020"/>
<rect x="1200" y="140" width="380" height="400" fill="url(#win4)"/>
{moon(1460, 250, 50, "#e8ecf8")}
<rect x="1384" y="140" width="12" height="400" fill="#0c0b10"/><rect x="1200" y="334" width="380" height="12" fill="#0c0b10"/>
<rect x="1160" y="540" width="460" height="24" fill="#16141c"/>
<polygon points="1200,540 1580,540 1300,1080 300,1080" fill="#b8c4e8" opacity="0.06"/>
<g fill="#121018"><rect x="200" y="220" width="420" height="160" rx="6"/><rect x="200" y="400" width="420" height="20"/></g>
<rect x="220" y="240" width="380" height="120" fill="#1a1722"/>
<!-- table -->
<path d="M240 640 L1680 640 L1820 760 L100 760 Z" fill="url(#tab)"/>
<rect x="100" y="760" width="1720" height="34" fill="#1d120d"/>
<rect x="190" y="794" width="40" height="290" fill="#160e0a"/><rect x="1690" y="794" width="40" height="290" fill="#160e0a"/>
<!-- chair pulled out -->
<g fill="#0b0809"><rect x="520" y="420" width="20" height="660"/><rect x="740" y="420" width="20" height="230"/><rect x="520" y="430" width="240" height="20"/><rect x="520" y="500" width="240" height="14"/></g>
<!-- mug -->
<ellipse cx="960" cy="712" rx="120" ry="20" fill="#000" opacity="0.5"/>
<path d="M870 560 L870 690 C870 720 1050 720 1050 690 L1050 560 Z" fill="url(#mug)"/>
<ellipse cx="960" cy="560" rx="90" ry="20" fill="#2a1a10"/>
<ellipse cx="960" cy="562" rx="80" ry="15" fill="#7a4a1e"/>
<path d="M1050 590 C1110 590 1110 670 1050 670" stroke="#c9c0ae" stroke-width="18" fill="none"/>
<rect x="1000" y="600" width="4" height="60" fill="#e9e1cc"/>
{steam}
{glow(960, 600, 160, "#ffcf8a", 0.12)}
''', '''<linearGradient id="win4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1022"/><stop offset="1" stop-color="#2a3250"/></linearGradient>
<linearGradient id="tab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1a12"/><stop offset="1" stop-color="#3a2618"/></linearGradient>
<linearGradient id="mug" x1="0" x2="1"><stop offset="0" stop-color="#9d958a"/><stop offset="0.4" stop-color="#e5ddcc"/><stop offset="1" stop-color="#6e675d"/></linearGradient>''')

# S5 — new deadbolt from inside, door chain hanging loose (unhooked)
def chain(x1, y1, x2, y2, sag, n=14, col="#c9b07a", w=10):
    out = ""
    for i in range(n):
        t = (i + .5) / n
        x = x1 + (x2 - x1) * t; y = y1 + (y2 - y1) * t + sag * 4 * t * (1 - t)
        ang = math.degrees(math.atan2((y2 - y1) + sag * 4 * (1 - 2 * t), x2 - x1))
        rx, ry = (22, 11) if i % 2 == 0 else (22, 5)
        out += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" transform="rotate({ang:.1f} {x:.1f} {y:.1f})" fill="none" stroke="{col}" stroke-width="{w * .6:.1f}"/>'
    return out
scenes["s5"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#d5)"/>
<g stroke="#120b09" stroke-width="3" opacity="0.5">{''.join(f'<path d="M{x} 0 C{x + 20} 300 {x - 20} 700 {x + 10} 1080" fill="none"/>' for x in range(60, 1920, 160))}</g>
<rect x="1330" y="0" width="120" height="1080" fill="#0f0907"/>
<rect x="1310" y="0" width="22" height="1080" fill="#2a1a12"/>
<!-- new deadbolt -->
<rect x="1100" y="240" width="190" height="190" rx="20" fill="url(#brass5)"/>
<circle cx="1195" cy="335" r="62" fill="#9a7a30"/>
<rect x="1180" y="270" width="30" height="130" rx="12" fill="url(#brass5)"/>
<path d="M1120 250 l40 0" stroke="#fff6d0" stroke-width="6" opacity="0.7"/>
<!-- knob -->
<circle cx="1195" cy="640" r="80" fill="url(#brass5)"/><circle cx="1195" cy="640" r="40" fill="#b08c3e"/>
<!-- chain track and loose chain -->
<rect x="1360" y="470" width="70" height="26" rx="8" fill="#b8a070"/>
<rect x="900" y="470" width="80" height="40" rx="8" fill="#b8a070"/>
{chain(950, 490, 1000, 820, 0, 12)}
<circle cx="1000" cy="830" r="16" fill="#c9b07a"/>
<!-- old lock on the floor -->
<rect x="0" y="960" width="{W}" height="120" fill="#140c09"/>
<g transform="rotate(14 600 990)"><rect x="520" y="960" width="150" height="60" rx="10" fill="#5e4a2a"/><circle cx="560" cy="990" r="18" fill="#2a2016"/></g>
{glow(1195, 335, 220, "#ffd88a", 0.15)}
''', '''<linearGradient id="d5" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a100d"/><stop offset="1" stop-color="#36221a"/></linearGradient>
<linearGradient id="brass5" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2d68e"/><stop offset="0.5" stop-color="#bf9a48"/><stop offset="1" stop-color="#6a4c1c"/></linearGradient>''')

# S6 — bedroom, red clock 3:00, light under the bedroom door
scenes["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#08070c"/>
<rect x="0" y="0" width="{W}" height="760" fill="url(#bw6)"/>
<rect x="1180" y="160" width="300" height="600" fill="#0d0b12"/>
<rect x="1196" y="176" width="268" height="584" fill="#151220"/>
<rect x="1180" y="752" width="300" height="10" fill="#b8c4e8" opacity="0.35"/>
<circle cx="1440" cy="470" r="9" fill="#5a4a2a"/>
<rect x="0" y="760" width="{W}" height="320" fill="#100c10"/>
<!-- bed -->
<rect x="210" y="420" width="40" height="440" fill="#0b0809"/>
<path d="M170 600 L1000 600 L1040 820 L170 820 Z" fill="#1d1b2a"/>
<path d="M170 600 C300 540 520 560 640 590 C760 610 900 560 1000 600 L1040 820 L170 820 Z" fill="#2b2a40"/>
<ellipse cx="300" cy="590" rx="110" ry="36" fill="#3a3a52"/>
<path d="M420 600 C500 520 700 520 800 600" fill="#22213a"/>
<ellipse cx="330" cy="575" rx="58" ry="30" fill="#0f0d14"/>
<rect x="170" y="820" width="870" height="40" fill="#0b0809"/>
<!-- nightstand + clock -->
<rect x="0" y="680" width="200" height="200" fill="#0e0b0e"/>
<rect x="20" y="590" width="170" height="86" rx="10" fill="#050405"/>
<text x="105" y="652" text-anchor="middle" font-family="{MONO}" font-size="60" font-weight="bold" fill="#ff2b2b">3:00</text>
{glow(105, 635, 100, "#ff2b2b", 0.4)}
{glow(1330, 760, 120, "#b8c4e8", 0.15)}
''', '''<linearGradient id="bw6" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c0b14"/><stop offset="1" stop-color="#1a1726"/></linearGradient>''')

# S7 — inside of front door: the deadbolt thumb-turn turning by itself
arcs = "".join(f'<path d="M{960 + 170 * math.cos(math.radians(a)):.0f} {470 + 170 * math.sin(math.radians(a)):.0f} A170 170 0 0 1 {960 + 170 * math.cos(math.radians(a + 40)):.0f} {470 + 170 * math.sin(math.radians(a + 40)):.0f}" stroke="#ffd88a" stroke-width="5" fill="none" opacity="{op}"/>' for a, op in ((-110, .6), (70, .6)))
scenes["s7"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#d7)"/>
<g stroke="#0f0806" stroke-width="3" opacity="0.5">{''.join(f'<path d="M{x} 0 C{x + 20} 300 {x - 20} 700 {x + 10} 1080" fill="none"/>' for x in range(60, 1920, 160))}</g>
<rect x="1360" y="0" width="560" height="1080" fill="#070404"/>
<rect x="1340" y="0" width="24" height="1080" fill="#2a1a12"/>
<rect x="840" y="350" width="240" height="240" rx="26" fill="url(#brass7)"/>
<circle cx="960" cy="470" r="82" fill="#9a7a30"/>
<rect x="940" y="390" width="40" height="160" rx="16" fill="url(#brass7)" transform="rotate(-50 960 470)"/>
<rect x="940" y="390" width="40" height="160" rx="16" fill="#ffe8b0" opacity="0.18" transform="rotate(-25 960 470)"/>
{arcs}
<!-- bolt sliding back -->
<rect x="1080" y="450" width="260" height="40" fill="#1a110c"/><rect x="1080" y="452" width="150" height="36" rx="4" fill="#c9a85a"/>
<!-- thin line of hall light around the door edge -->
<rect x="1362" y="0" width="8" height="1080" fill="#ffcf8a" opacity="0.6"/><rect x="1362" y="0" width="8" height="1080" fill="#ffcf8a" filter="url(#blur8)"/>
{glow(960, 470, 260, "#ffd88a", 0.15)}
<rect width="{W}" height="{H}" fill="#3a0808" opacity="0.18"/>
''', '''<linearGradient id="d7" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#160d0b"/><stop offset="1" stop-color="#2c1a14"/></linearGradient>
<linearGradient id="brass7" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8c97e"/><stop offset="0.5" stop-color="#a8853c"/><stop offset="1" stop-color="#5a3e16"/></linearGradient>''')

# S8 — door open two inches, caught on the taut chain; pale fingers in the gap
scenes["s8"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0a0607"/>
<rect x="1120" y="0" width="70" height="1080" fill="#000"/>
<rect x="1120" y="0" width="70" height="1080" fill="#3a1416" opacity="0.25"/>
<!-- door (opened toward us, angled) -->
<polygon points="380,0 1120,0 1120,1080 380,1080" fill="url(#d8)"/>
<polygon points="1100,0 1124,0 1124,1080 1100,1080" fill="#3a2418"/>
<rect x="1190" y="0" width="730" height="1080" fill="#120b0b"/>
<rect x="1190" y="0" width="22" height="1080" fill="#2a1a14"/>
<!-- chain taut across the gap -->
<rect x="980" y="380" width="80" height="36" rx="8" fill="#b8a070"/>
<rect x="1240" y="380" width="90" height="36" rx="8" fill="#b8a070"/>
{chain(1050, 398, 1260, 398, 0, 8)}
<circle cx="1266" cy="398" r="15" fill="#d6be88"/>
<!-- fingers curling around the door edge -->
<g fill="#cfc7bd">
<path d="M1130 520 C1150 516 1186 520 1200 528 C1210 534 1200 546 1186 544 L1130 542 Z"/>
<path d="M1130 556 C1150 552 1194 556 1208 564 C1218 570 1208 582 1192 580 L1130 578 Z"/>
<path d="M1130 592 C1150 588 1188 592 1202 600 C1212 606 1202 618 1188 616 L1130 614 Z"/>
<path d="M1130 628 C1150 626 1176 628 1188 634 C1196 640 1188 650 1176 648 L1130 646 Z"/>
</g>
<g fill="#6e5a5a" opacity="0.6">{''.join(f'<rect x="1196" y="{y}" width="8" height="8" rx="3"/>' for y in (528, 564, 600))}</g>
{eyes(1155, 300, 22, 5, "#ff3b2f")}
<rect x="380" y="0" width="740" height="1080" fill="#000" opacity="0.25"/>
<circle cx="1150" cy="560" r="170" fill="#cfc7bd" opacity="0.06" filter="url(#blur60)"/>
''', '''<linearGradient id="d8" x1="0" x2="1"><stop offset="0" stop-color="#140b09"/><stop offset="1" stop-color="#32201a"/></linearGradient>''')

# S9 — view from inside the apartment: chain hooked, a tall figure standing in the dark kitchen behind me
scenes["s9"] = svg(f'''
<rect width="{W}" height="{H}" fill="#07060a"/>
<!-- far kitchen doorway -->
<rect x="800" y="230" width="360" height="620" fill="#0f0e18"/>
<rect x="820" y="250" width="320" height="600" fill="url(#k9)"/>
<rect x="1000" y="300" width="110" height="150" fill="#2a3250" opacity="0.7"/>
{figure(960, 850, 560, "#030205")}
{eyes(960, 350, 22, 5)}
<!-- the cup still on the counter -->
<rect x="1060" y="640" width="80" height="16" fill="#1a1620"/>
<path d="M1075 600 v36 c0 10 40 10 40 0 v-36 z" fill="#5a544c"/>
<polygon points="0,0 800,230 800,850 0,1080" fill="#0d0b10"/>
<polygon points="1920,0 1160,230 1160,850 1920,1080" fill="#0d0b10"/>
<polygon points="0,1080 800,850 1160,850 1920,1080" fill="#140f12"/>
<!-- front door edge (near, right) with chain hooked from inside -->
<rect x="1300" y="0" width="620" height="1080" fill="url(#d9)"/>
<rect x="1300" y="0" width="16" height="1080" fill="#3a2418"/>
<rect x="1520" y="400" width="90" height="34" rx="8" fill="#b8a070"/>
<rect x="1320" y="400" width="70" height="34" rx="8" fill="#b8a070"/>
{chain(1380, 417, 1540, 417, 24, 8)}
<circle cx="1544" cy="417" r="14" fill="#d6be88"/>
{glow(1460, 430, 120, "#ffd88a", 0.12)}
{fog(860, "#7a8aa8", 0.08)}
''', '''<linearGradient id="k9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121426"/><stop offset="1" stop-color="#1c1a2c"/></linearGradient>
<linearGradient id="d9" x1="0" x2="1"><stop offset="0" stop-color="#2a1a14"/><stop offset="1" stop-color="#120b09"/></linearGradient>''')

for name, s in scenes.items():
    save(name, s)
print("drew", ", ".join(scenes))
