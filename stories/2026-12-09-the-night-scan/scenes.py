"""Scenes for 'The Night Scan'. Run: python3 scenes.py (inside this folder)."""
import sys, math
sys.path.insert(0, "../../toolkit")
from scenekit import *

BONE = "#dfe9f2"


def snow(n, x0=0, x1=W, y0=0, y1=H, op=0.7):
    return "".join(f'<circle cx="{rnd.randint(x0, x1)}" cy="{rnd.randint(y0, y1)}" r="{rnd.choice([1.5, 2, 2.6, 3.2])}" '
                   f'fill="#e8eef8" opacity="{rnd.uniform(0.25, op):.2f}"/>' for _ in range(n))


def bone(x1, y1, x2, y2, w, color=BONE, op=0.9):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w:.1f}" '
            f'stroke-linecap="round" opacity="{op}"/>'
            f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="{w * .62:.1f}" fill="{color}" opacity="{op}"/>'
            f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="{w * .62:.1f}" fill="{color}" opacity="{op}"/>')


def finger(bx, by, ang, lens, w, color=BONE, op=0.9, curl=0.0):
    """Chain of phalanges from (bx,by); ang in degrees (0 = up)."""
    out, x, y, a = [], bx, by, ang
    for i, L in enumerate(lens):
        r = math.radians(a)
        nx, ny = x + L * math.sin(r), y - L * math.cos(r)
        out.append(bone(x, y, nx, ny, w * (1 - i * 0.14), color, op))
        x, y, a = nx, ny, a + curl
    return "".join(out)


def hand(scale=1.0, long=1.0, color=BONE, op=0.9, arm=True, curl=0.0, spread=1.0):
    """X-ray hand in local coords: wrist at (0,0), fingers pointing up (-y)."""
    s = scale
    out = []
    if arm:
        out.append(bone(-34 * s, 30 * s, -40 * s, 420 * s, 40 * s, color, op * .85))
        out.append(bone(34 * s, 30 * s, 44 * s, 420 * s, 30 * s, color, op * .85))
    for cx_, cy_ in [(-36, -6), (-12, -12), (12, -12), (36, -4), (-30, -38), (-6, -42), (18, -42), (40, -34)]:
        out.append(f'<circle cx="{cx_ * s:.1f}" cy="{cy_ * s:.1f}" r="{13 * s:.1f}" fill="{color}" opacity="{op * .8}"/>')
    bases = [(-36, -58), (-12, -64), (12, -64), (36, -56)]
    tips_dx = [-30, -8, 14, 40]
    angs = [-10 * spread, -3 * spread, 4 * spread, 12 * spread]
    flen = [[52, 34, 24], [60, 38, 26], [56, 36, 25], [44, 28, 21]]
    for (bx, by), dx, a, fl in zip(bases, tips_dx, angs, flen):
        mx, my = (bx + dx * 0.3) * s, (by - 120) * s
        out.append(bone(bx * s, by * s, mx, my, 16 * s, color, op))
        out.append(finger(mx, my - 10 * s, a, [L * s * long for L in fl], 13 * s, color, op, curl))
    # thumb
    out.append(bone(-50 * s, -40 * s, -105 * s, -120 * s, 17 * s, color, op))
    out.append(finger(-112 * s, -130 * s, -38, [44 * s * long, 32 * s * long], 14 * s, color, op, curl * .5))
    return "".join(out)


def xray_glow(inner, fid="xg"):
    return (f'<g filter="url(#{fid})" opacity="0.7">{inner}</g><g>{inner}</g>')


XDEFS = '<filter id="xg"><feGaussianBlur stdDeviation="10"/></filter><filter id="xg2"><feGaussianBlur stdDeviation="4"/></filter>'

# ---------------- S1: small hospital in snow ----------------
win = []
for row, y in enumerate([330, 430, 530]):
    for i, x in enumerate(range(640, 1290, 90)):
        lit = (row * 7 + i * 3) % 5 in (0, 2)
        col = "#cfe6dc" if lit else "#141a26"
        if lit:
            win.append(f'<rect x="{x}" y="{y}" width="50" height="62" fill="{col}" opacity="0.85"/>'
                       f'<rect x="{x}" y="{y}" width="50" height="62" fill="{col}" opacity="0.5" filter="url(#blur8)"/>')
        else:
            win.append(f'<rect x="{x}" y="{y}" width="50" height="62" fill="{col}"/>')
s1 = f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>
{stars(90, 300, 0.6)}
{moon(1240, 170, 46)}
<rect x="560" y="270" width="800" height="560" fill="#0d121c"/>
<rect x="560" y="262" width="800" height="14" fill="#1b2230"/>
<rect x="840" y="200" width="240" height="80" fill="#0b0f18"/>
{"".join(win)}
<!-- entrance canopy -->
<rect x="780" y="640" width="360" height="26" fill="#1c2330"/>
<rect x="800" y="666" width="14" height="170" fill="#151b26"/><rect x="1106" y="666" width="14" height="170" fill="#151b26"/>
<rect x="870" y="680" width="180" height="150" fill="#bfe0d4" opacity="0.75"/>
<rect x="870" y="680" width="180" height="150" fill="#bfe0d4" opacity="0.5" filter="url(#blur30)"/>
<line x1="960" y1="680" x2="960" y2="830" stroke="#0b0f18" stroke-width="6"/>
<!-- red emergency sign -->
{glow(960, 612, 150, "#ff2a1f", 0.45)}
<rect x="800" y="588" width="320" height="48" rx="6" fill="#2a0707"/>
<text x="960" y="624" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="34" letter-spacing="6" fill="#ff4a3a">EMERGENCY</text>
<!-- snow ground -->
<path d="M0 830 Q480 800 960 826 T1920 818 L1920 1080 L0 1080 Z" fill="#c9d3e3" opacity="0.92"/>
<path d="M0 860 Q600 840 1100 870 T1920 860 L1920 1080 L0 1080 Z" fill="#a9b6ca"/>
<ellipse cx="960" cy="880" rx="260" ry="40" fill="#bfe0d4" opacity="0.35" filter="url(#blur30)"/>
<!-- lamp post -->
<rect x="600" y="560" width="10" height="300" fill="#07090e"/>
<path d="M590 560 L620 560 L612 545 L598 545 Z" fill="#07090e"/>
{glow(605, 575, 60, "#ffcf8a", 0.5)}
<path d="M560 575 L650 575 L700 880 L510 880 Z" fill="#ffd9a0" opacity="0.07"/>
{dead_tree(1410, 860, 330, "#06080d", 0.9)}
{fog(800, "#b9c4d8", 0.16)}
{snow(260)}
'''
save("s1", svg(s1, sky("sk1", "#04060c", "#0e1626", "#1d2840")))

# ---------------- S2: lead apron closet with taped note ----------------
def apron(x, col):
    return (f'<path d="M{x - 18} 300 Q{x} 286 {x + 18} 300" stroke="#8a8f98" stroke-width="6" fill="none"/>'
            f'<path d="M{x - 95} 330 Q{x - 60} 300 {x - 30} 320 Q{x} 340 {x + 30} 320 Q{x + 60} 300 {x + 95} 330 '
            f'L{x + 105} 800 Q{x} 830 {x - 105} 800 Z" fill="{col}"/>'
            f'<path d="M{x - 95} 330 Q{x - 60} 300 {x - 30} 320 Q{x} 340 {x + 30} 320 Q{x + 60} 300 {x + 95} 330" '
            f'stroke="#000" stroke-opacity="0.4" stroke-width="10" fill="none"/>'
            f'<path d="M{x - 30} 320 Q{x} 360 {x + 30} 320" fill="#06070a"/>'
            f'<rect x="{x - 60}" y="560" width="120" height="16" rx="4" fill="#000" opacity="0.25"/>')

s2 = f'''
<rect width="{W}" height="{H}" fill="#0c0b0d"/>
<rect x="520" y="140" width="880" height="860" fill="#17151a"/>
<rect x="520" y="140" width="880" height="860" fill="url(#bulb2)"/>
<rect x="540" y="270" width="840" height="14" fill="#3a3530"/>
{apron(680, "#2a3247")}{apron(880, "#3a2a33")}
<!-- note taped to inside of door, right -->
<g transform="rotate(4 1180 520)">
<rect x="1060" y="380" width="240" height="300" fill="#e6dcc0"/>
<rect x="1060" y="380" width="240" height="300" fill="#fff3cf" opacity="0.25" filter="url(#blur8)"/>
<rect x="1130" y="364" width="100" height="34" fill="#cfc9b8" opacity="0.75"/>
<g stroke="#3a2c22" stroke-width="5" stroke-linecap="round" opacity="0.8">
<path d="M1090 430 q20 -6 40 0 t40 0 t40 0 t40 0"/>
<path d="M1090 470 q20 -6 40 0 t40 0 t40 0"/>
<path d="M1090 510 q20 -6 40 0 t40 0 t40 0 t40 0"/>
<path d="M1090 550 q20 -6 40 0 t40 0"/>
</g>
<path d="M1100 600 q30 -40 60 0 q20 20 50 -6" stroke="#9a1a14" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M1090 620 L1270 620" stroke="#9a1a14" stroke-width="5"/>
</g>
<!-- bulb -->
<line x1="960" y1="140" x2="960" y2="190" stroke="#222" stroke-width="4"/>
<circle cx="960" cy="200" r="14" fill="#ffd38a"/>
{glow(960, 200, 70, "#ffc76a", 0.7)}
<rect x="400" y="140" width="130" height="900" fill="#0a090b"/>
<rect x="1390" y="140" width="130" height="900" fill="#0a090b"/>
<rect x="520" y="980" width="880" height="100" fill="#0a090b"/>
'''
save("s2", svg(s2, '<radialGradient id="bulb2" cx="960" cy="220" r="700" gradientUnits="userSpaceOnUse">'
                   '<stop offset="0" stop-color="#ffcf8a" stop-opacity="0.35"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'))

# ---------------- S3: man on the x-ray table, seen through the control-room glass ----------------
man = (f'<g fill="#040507">'
       f'<ellipse cx="1010" cy="470" rx="44" ry="54"/>'
       f'<path d="M940 540 Q1010 510 1080 540 L1110 700 L1100 740 L930 740 L915 700 Z"/>'
       f'<path d="M1080 545 Q1120 600 1110 690" stroke="#040507" stroke-width="40" fill="none" stroke-linecap="round"/>'
       f'<path d="M945 740 L930 860" stroke="#040507" stroke-width="44" stroke-linecap="round"/>'
       f'<path d="M1060 740 L1080 860" stroke="#040507" stroke-width="44" stroke-linecap="round"/></g>')
s3 = f'''
<rect width="{W}" height="{H}" fill="#06080a"/>
<!-- room beyond glass -->
<rect x="560" y="160" width="800" height="700" fill="url(#room3)"/>
<rect x="600" y="740" width="720" height="40" rx="8" fill="#2a3a3c"/>
<rect x="640" y="780" width="30" height="80" fill="#1a2426"/><rect x="1250" y="780" width="30" height="80" fill="#1a2426"/>
<!-- tube arm -->
<rect x="790" y="160" width="26" height="250" fill="#1d2729"/>
<rect x="730" y="400" width="150" height="90" rx="10" fill="#2c3a3d"/>
<path d="M760 490 L850 490 L880 620 L730 620 Z" fill="#bff2e6" opacity="0.10"/>
{glow(805, 495, 40, "#bff2e6", 0.5)}
{man}
<!-- glass reflections and frame -->
<path d="M600 160 L760 160 L560 520 L560 380 Z" fill="#ffffff" opacity="0.05"/>
<path d="M1150 160 L1200 160 L960 860 L910 860 Z" fill="#ffffff" opacity="0.035"/>
<rect x="540" y="140" width="840" height="740" fill="none" stroke="#14181b" stroke-width="40"/>
<!-- control desk -->
<rect x="420" y="880" width="1080" height="200" fill="#0b0d10"/>
<rect x="420" y="878" width="1080" height="8" fill="#1d2228"/>
<rect x="1160" y="900" width="200" height="40" rx="4" fill="#111418"/>
<circle cx="1390" cy="920" r="9" fill="#ff3b2f"/>{glow(1390, 920, 22, "#ff3b2f", 0.6)}
<!-- red X-RAY in-use lamp -->
<rect x="860" y="70" width="200" height="54" rx="6" fill="#2a0707"/>
<text x="960" y="108" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="32" letter-spacing="6" fill="#ff4a3a">X-RAY</text>
{glow(960, 97, 120, "#ff2a1f", 0.35)}
'''
save("s3", svg(s3, '<radialGradient id="room3" cx="900" cy="450" r="600" gradientUnits="userSpaceOnUse">'
                   '<stop offset="0" stop-color="#3f6662"/><stop offset="1" stop-color="#0d1616"/></radialGradient>' + XDEFS))

# ---------------- S4: the film: shoulder + five long fingers ----------------
def shoulder(color=BONE, op=0.85):
    o = []
    # humerus
    o.append(f'<path d="M1060 1000 L1050 640 Q1050 560 1000 540 Q960 520 950 470 Q980 420 1050 430 Q1130 440 1140 520 '
             f'Q1140 580 1110 640 L1110 1000 Z" fill="{color}" opacity="{op * .75}"/>')
    # scapula (faint)
    o.append(f'<path d="M940 450 L760 520 L900 900 L980 700 Z" fill="{color}" opacity="{op * .28}"/>')
    # clavicle
    o.append(f'<path d="M640 400 Q760 360 860 400 T1020 420" stroke="{color}" stroke-width="30" fill="none" '
             f'stroke-linecap="round" opacity="{op}"/>')
    # ribs
    for i in range(6):
        y = 470 + i * 85
        o.append(f'<path d="M620 {y} Q760 {y - 40} 860 {y + 40} Q900 {y + 70} 930 {y + 110}" stroke="{color}" '
                 f'stroke-width="16" fill="none" opacity="{op * .45}"/>')
    # spine edge
    o.append(f'<rect x="580" y="300" width="60" height="760" fill="{color}" opacity="{op * .3}"/>')
    return "".join(o)

def ghost_fingers(color="#ffffff"):
    o = []
    # five long thin fingers draped over the top of the shoulder from above
    starts = [(830, 70, 168), (910, 45, 174), (990, 40, 180), (1070, 50, 186), (1150, 85, 194)]
    for (x, y, a) in starts:
        o.append(finger(x, y, a, [150, 120, 95, 70], 13, color, 0.95, curl=8 if a <= 180 else 10))
    return "".join(o)

screen4 = shoulder()
fing4 = ghost_fingers()
s4 = f'''
<rect width="{W}" height="{H}" fill="#050608"/>
<rect x="520" y="90" width="880" height="860" rx="20" fill="#14171b"/>
<rect x="550" y="120" width="820" height="800" fill="#05090d"/>
<g clip-path="url(#scr4)">
<rect x="550" y="120" width="820" height="800" fill="url(#xb4)"/>
{xray_glow(screen4)}
<g filter="url(#xg)" opacity="0.9">{fing4}</g>{fing4}
{glow(990, 380, 200, "#ff2a1f", 0.12)}
</g>
<rect x="550" y="120" width="820" height="800" fill="none" stroke="#000" stroke-width="6"/>
<rect x="890" y="950" width="140" height="60" fill="#0e1013"/><rect x="800" y="1005" width="320" height="30" fill="#0e1013"/>
{glow(960, 520, 520, "#8fb7d6", 0.08)}
'''
save("s4", svg(s4, XDEFS + '<clipPath id="scr4"><rect x="550" y="120" width="820" height="800"/></clipPath>'
                   '<radialGradient id="xb4" cx="960" cy="520" r="600" gradientUnits="userSpaceOnUse">'
                   '<stop offset="0" stop-color="#1b2a38"/><stop offset="1" stop-color="#03060a"/></radialGradient>'))

# ---------------- S5: the man smiling through the window ----------------
s5 = f'''
<rect width="{W}" height="{H}" fill="#06080a"/>
<rect x="540" y="140" width="840" height="740" fill="url(#room5)"/>
<g fill="#030405">
<ellipse cx="960" cy="470" rx="150" ry="190"/>
<path d="M700 1080 Q720 720 960 690 Q1200 720 1220 1080 Z"/>
<rect x="900" y="620" width="120" height="100"/>
</g>
<!-- dim eyes and a wide pale smile -->
<ellipse cx="905" cy="450" rx="16" ry="7" fill="#9fb6b3" opacity="0.55"/>
<ellipse cx="1015" cy="450" rx="16" ry="7" fill="#9fb6b3" opacity="0.55"/>
<path d="M870 545 Q960 610 1050 545 Q960 585 870 545 Z" fill="#e7efe9"/>
<g stroke="#030405" stroke-width="3">{"".join(f'<line x1="{x}" y1="545" x2="{x}" y2="600"/>' for x in range(890, 1050, 18))}</g>
<path d="M870 545 Q960 610 1050 545" stroke="#e7efe9" stroke-width="3" fill="none" filter="url(#blur8)" opacity="0.7"/>
<!-- reflections and frame -->
<path d="M600 140 L760 140 L540 540 L540 380 Z" fill="#ffffff" opacity="0.06"/>
<path d="M1220 140 L1270 140 L1050 880 L1000 880 Z" fill="#ffffff" opacity="0.04"/>
<rect x="520" y="120" width="880" height="780" fill="none" stroke="#14181b" stroke-width="40"/>
<rect x="420" y="900" width="1080" height="180" fill="#0b0d10"/>
{glow(1390, 930, 40, "#ff3b2f", 0.45)}
{glow(960, 160, 260, "#ff2a1f", 0.18)}
'''
save("s5", svg(s5, '<radialGradient id="room5" cx="960" cy="420" r="520" gradientUnits="userSpaceOnUse">'
                   '<stop offset="0" stop-color="#4f7a74"/><stop offset="1" stop-color="#0b1414"/></radialGradient>'))

# ---------------- S6: corridor to the morgue, covered gurney ----------------
s6 = f'''
<rect width="{W}" height="{H}" fill="#06090a"/>
<!-- perspective corridor -->
<path d="M360 0 L880 380 L1040 380 L1560 0 Z" fill="#141c1c"/>
<path d="M360 1080 L880 640 L1040 640 L1560 1080 Z" fill="#1a2222"/>
<path d="M360 0 L880 380 L880 640 L360 1080 Z" fill="#0f1515"/>
<path d="M1560 0 L1040 380 L1040 640 L1560 1080 Z" fill="#0d1313"/>
<!-- ceiling lights -->
{"".join(f'<rect x="{960 - w / 2}" y="{y}" width="{w}" height="{h}" fill="#cfeee2" opacity="{o}"/>' for (w, h, y, o) in [(260, 26, 60, 0.85), (170, 16, 200, 0.75), (110, 10, 290, 0.5), (70, 6, 345, 0.3)])}
{glow(960, 80, 160, "#bff2e6", 0.25)}
<!-- double doors at the end -->
<rect x="895" y="450" width="130" height="190" fill="#1f2a2a"/>
<line x1="960" y1="450" x2="960" y2="640" stroke="#0b1010" stroke-width="4"/>
<rect x="912" y="480" width="34" height="40" fill="#8fb3a8" opacity="0.5"/><rect x="974" y="480" width="34" height="40" fill="#8fb3a8" opacity="0.5"/>
<rect x="915" y="410" width="90" height="28" fill="#0c1212"/>
<text x="960" y="431" text-anchor="middle" font-family="{SANS}" font-size="19" letter-spacing="2" fill="#bcd6cf">MORGUE</text>
<!-- covered gurney -->
<rect x="700" y="820" width="520" height="16" fill="#3a4242"/>
<line x1="740" y1="836" x2="740" y2="960" stroke="#2a3030" stroke-width="10"/><line x1="1180" y1="836" x2="1180" y2="960" stroke="#2a3030" stroke-width="10"/>
<circle cx="740" cy="970" r="14" fill="#151a1a"/><circle cx="1180" cy="970" r="14" fill="#151a1a"/>
<path d="M690 825 Q700 760 760 750 Q800 700 860 735 Q980 760 1100 755 Q1200 750 1230 825 L1240 860 L680 860 Z" fill="#d7e2df"/>
<path d="M690 825 Q700 760 760 750 Q800 700 860 735 Q980 760 1100 755 Q1200 750 1230 825" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.5"/>
<path d="M760 760 Q800 790 860 740" stroke="#9aaaa6" stroke-width="4" fill="none"/>
<!-- toe tag -->
<line x1="1215" y1="830" x2="1250" y2="880" stroke="#9aaaa6" stroke-width="3"/>
<rect x="1235" y="875" width="40" height="26" fill="#e6dcc0" transform="rotate(20 1255 888)"/>
{glow(960, 800, 260, "#bff2e6", 0.12)}
{fog(980, "#8fb3a8", 0.08)}
'''
save("s6", svg(s6))

# ---------------- S7: alone, my hand on the plate ----------------
s7 = f'''
<rect width="{W}" height="{H}" fill="#050708"/>
<rect x="0" y="0" width="{W}" height="{H}" fill="url(#room7)"/>
<!-- tube head -->
<rect x="930" y="0" width="40" height="260" fill="#1a2224"/>
<rect x="850" y="250" width="200" height="120" rx="14" fill="#263235"/>
<rect x="900" y="370" width="100" height="20" fill="#11181a"/>
<path d="M900 390 L1000 390 L1140 760 L760 760 Z" fill="#cfeee2" opacity="0.09"/>
{glow(950, 390, 50, "#cfeee2", 0.6)}
<!-- table + plate -->
<path d="M420 760 L1500 760 L1620 1080 L300 1080 Z" fill="#1d2729"/>
<rect x="760" y="720" width="380" height="80" rx="6" fill="#2f3d40"/>
<rect x="780" y="730" width="340" height="60" fill="#3d4d50"/>
<!-- my forearm + hand (silhouette, lit from above) -->
<path d="M420 1080 L560 860 Q620 780 700 770 L880 750 Q920 742 940 752 L1060 735 Q1090 733 1088 750 Q1086 762 1060 766
         L960 778 L1080 772 Q1104 772 1102 788 Q1098 800 1074 800 L960 804 L1060 808 Q1082 810 1078 826 Q1072 838 1050 836 L930 826
         Q880 860 820 860 L700 870 Q640 900 600 1080 Z" fill="#0a0c0d"/>
<path d="M700 770 L880 750 Q920 742 940 752 L1060 735" stroke="#9fc7bd" stroke-width="4" fill="none" opacity="0.6"/>
<!-- red exposure light -->
<circle cx="1050" cy="290" r="10" fill="#ff3b2f"/>{glow(1050, 290, 28, "#ff3b2f", 0.7)}
<!-- dark doorway, empty -->
<rect x="1280" y="300" width="160" height="380" fill="#020303"/>
{fog(1000, "#8fb3a8", 0.06)}
'''
save("s7", svg(s7, '<radialGradient id="room7" cx="950" cy="560" r="760" gradientUnits="userSpaceOnUse">'
                   '<stop offset="0" stop-color="#2b3f3f"/><stop offset="1" stop-color="#050708"/></radialGradient>'))

# ---------------- S8 / S8b: my wrist film; then someone holding my hand ----------------
my_hand = f'<g transform="translate(900 700) rotate(8) scale(1.35)">{hand()}</g>'
other = (f'<g transform="translate(1070 150) rotate(198) scale(1.3)">'
         f'{hand(long=1.75, color="#ffffff", op=0.95, arm=True, curl=-16, spread=1.3)}</g>')

def film(extra=""):
    return f'''
<rect width="{W}" height="{H}" fill="#040507"/>
<rect x="520" y="40" width="880" height="1000" rx="18" fill="#121519"/>
<rect x="545" y="65" width="830" height="950" fill="url(#xb8)"/>
<g clip-path="url(#scr8)">
{xray_glow(my_hand)}
{extra}
</g>
<rect x="545" y="65" width="830" height="950" fill="none" stroke="#000" stroke-width="6"/>
<text x="575" y="110" font-family="{MONO}" font-size="24" fill="#8fb7d6" opacity="0.7">L</text>
'''

D8 = XDEFS + ('<clipPath id="scr8"><rect x="545" y="65" width="830" height="950"/></clipPath>'
              '<radialGradient id="xb8" cx="960" cy="540" r="620" gradientUnits="userSpaceOnUse">'
              '<stop offset="0" stop-color="#1b2a38"/><stop offset="1" stop-color="#03060a"/></radialGradient>')
save("s8", svg(film(), D8))
save("s8b", svg(film(f'<g filter="url(#xg)">{other}</g>{other}' + glow(1000, 380, 260, "#ff2a1f", 0.16)), D8))

