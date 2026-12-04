"""Scenes for 'The Walk-In' — a highway diner, a walk-in freezer, and the goodnight rule."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *
import random

r = random.Random(11)


def snow(n, op=0.8):
    return "".join(f'<circle cx="{r.randint(0, W)}" cy="{r.randint(0, H)}" r="{r.choice([1.5, 2, 2.6, 3.4])}" '
                   f'fill="#e8eef8" opacity="{r.uniform(0.25, op):.2f}"/>' for _ in range(n))


def tiles(x0, y0, x1, y1, step=60, color="#1c2026", line="#12151a"):
    out = [f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{color}"/>']
    for x in range(x0, x1, step):
        out.append(f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="{line}" stroke-width="3"/>')
    for y in range(y0, y1, step):
        out.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{line}" stroke-width="3"/>')
    return "".join(out)


def kitchen_room(wall="#1a1e24", line="#111418", floor="#101216"):
    """Back wall of tiles, floor, steel counter at the left, shelf at the right."""
    return f'''
{tiles(0, 0, W, 820, 64, wall, line)}
<rect x="0" y="820" width="{W}" height="260" fill="{floor}"/>
<g stroke="#191c22" stroke-width="3">{''.join(f'<line x1="960" y1="820" x2="{x}" y2="1080"/>' for x in range(-900, 2900, 220))}</g>
<rect x="0" y="815" width="{W}" height="10" fill="#0a0c0f"/>
<!-- steel prep counter left -->
<rect x="80" y="600" width="420" height="22" fill="#5a636e"/>
<rect x="90" y="622" width="400" height="200" fill="#2b3037"/>
<rect x="100" y="700" width="380" height="8" fill="#3a414a"/>
<rect x="100" y="622" width="14" height="200" fill="#1a1d22"/><rect x="466" y="622" width="14" height="200" fill="#1a1d22"/>
<path d="M150 600 v-40 h60 v40" fill="#3a414a"/><rect x="250" y="575" width="110" height="25" rx="6" fill="#40474f"/>
<!-- hanging pots -->
<line x1="120" y1="300" x2="480" y2="300" stroke="#2c3138" stroke-width="8"/>
<g fill="#22262c"><path d="M160 300 v20 a40 40 0 0 0 80 0 v-20"/><path d="M290 300 v30 a50 50 0 0 0 100 0 v-30"/><circle cx="440" cy="350" r="34"/></g>
<!-- right shelving -->
<g fill="#262a31"><rect x="1460" y="380" width="380" height="12"/><rect x="1460" y="520" width="380" height="12"/><rect x="1460" y="660" width="380" height="12"/>
<rect x="1460" y="380" width="10" height="440"/><rect x="1830" y="380" width="10" height="440"/></g>
<g fill="#30353d"><rect x="1490" y="320" width="70" height="60"/><rect x="1580" y="340" width="90" height="40"/><rect x="1700" y="300" width="60" height="80"/>
<rect x="1500" y="460" width="110" height="60"/><rect x="1640" y="470" width="80" height="50"/><circle cx="1780" cy="495" r="26"/>
<rect x="1490" y="600" width="140" height="60"/><rect x="1660" y="610" width="60" height="50"/></g>'''


def freezer_door(x=760, y=250, w=400, h=570, open_=False, frost=0.3, window_faces=False, display=True):
    """Big stainless walk-in door with heavy latch and small window. open_ draws it ajar with blue light."""
    out = [f'<rect x="{x - 30}" y="{y - 30}" width="{w + 60}" height="{h + 30}" fill="#3a424c"/>',
           f'<rect x="{x - 30}" y="{y - 30}" width="{w + 60}" height="{h + 30}" fill="none" stroke="#0c0e12" stroke-width="6"/>']
    if display:
        out.append(f'<rect x="{x + w / 2 - 70}" y="{y - 110}" width="140" height="56" rx="6" fill="#0a0a0c"/>'
                   f'<text x="{x + w / 2}" y="{y - 68}" text-anchor="middle" font-family="{MONO}" font-size="38" fill="#ff3b2f">-10°</text>'
                   f'<circle cx="{x + w / 2}" cy="{y - 82}" r="70" fill="#ff3b2f" opacity="0.18" filter="url(#blur30)"/>')
    if open_:
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#bfe3ff"/>'
                   f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#9fd4ff" filter="url(#blur30)" opacity="0.9"/>'
                   f'<g fill="#7fa9c8" opacity="0.7"><rect x="{x + 40}" y="{y + 120}" width="{w - 80}" height="10"/><rect x="{x + 40}" y="{y + 260}" width="{w - 80}" height="10"/>'
                   f'<rect x="{x + 60}" y="{y + 70}" width="90" height="50"/><rect x="{x + 180}" y="{y + 80}" width="120" height="40"/>'
                   f'<rect x="{x + 70}" y="{y + 200}" width="130" height="60"/><rect x="{x + 230}" y="{y + 215}" width="80" height="45"/></g>'
                   f'<polygon points="{x + w},{y} {x + w + 260},{y - 40} {x + w + 260},{y + h + 50} {x + w},{y + h}" fill="#4f5964"/>'
                   f'<polygon points="{x + w},{y} {x + w + 260},{y - 40} {x + w + 260},{y + h + 50} {x + w},{y + h}" fill="none" stroke="#1b1f25" stroke-width="6"/>'
                   f'<rect x="{x + w + 200}" y="{y + h / 2 - 50}" width="34" height="120" rx="8" fill="#1d2127"/>'
                   f'<polygon points="{x},{y + h} {x + w},{y + h} {x + w + 380},1080 {x - 380},1080" fill="#bfe3ff" opacity="0.18"/>'
                   f'<ellipse cx="{x + w / 2}" cy="{y + h + 30}" rx="{w}" ry="70" fill="#dff1ff" opacity="0.35" filter="url(#blur30)"/>')
    else:
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#steel)"/>')
        for i in range(1, 8):
            out.append(f'<line x1="{x}" y1="{y + i * h / 8:.0f}" x2="{x + w}" y2="{y + i * h / 8:.0f}" stroke="#4a535e" stroke-width="2" opacity="0.6"/>')
        # window
        wx, wy, ww, wh = x + w / 2 - 70, y + 70, 140, 170
        out.append(f'<rect x="{wx - 8}" y="{wy - 8}" width="{ww + 16}" height="{wh + 16}" fill="#20252c"/>'
                   f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="#0c1520"/>')
        if window_faces:
            faces = [(wx + 35, wy + 55, 26), (wx + 100, wy + 50, 24), (wx + 70, wy + 105, 30), (wx + 25, wy + 135, 22), (wx + 115, wy + 130, 24)]
            for fx, fy, fr in faces:
                out.append(f'<ellipse cx="{fx}" cy="{fy}" rx="{fr * .8:.0f}" ry="{fr}" fill="#c9dbe8" opacity="0.55" filter="url(#blur8)"/>'
                           f'<ellipse cx="{fx - fr * .3:.0f}" cy="{fy - 3}" rx="4" ry="5" fill="#0c1520"/><ellipse cx="{fx + fr * .3:.0f}" cy="{fy - 3}" rx="4" ry="5" fill="#0c1520"/>'
                           f'<ellipse cx="{fx}" cy="{fy + fr * .45:.0f}" rx="5" ry="4" fill="#0c1520" opacity="0.8"/>')
            out.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="#aac8de" opacity="0.15"/>')
        out.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="#dfeffa" opacity="{frost * .6:.2f}" filter="url(#blur8)"/>')
        # latch
        lx, ly = x + w - 70, y + h / 2 - 20
        out.append(f'<rect x="{lx}" y="{ly - 40}" width="50" height="120" rx="8" fill="#1d2127"/>'
                   f'<rect x="{lx - 70}" y="{ly + 6}" width="120" height="30" rx="12" fill="#8c96a1"/>'
                   f'<rect x="{lx - 70}" y="{ly + 6}" width="120" height="8" rx="4" fill="#c4ccd4"/>')
        # hinges
        for hy in (y + 70, y + h - 120):
            out.append(f'<rect x="{x - 20}" y="{hy}" width="44" height="60" rx="6" fill="#2a3038"/>')
        # frost creeping from the bottom seam
        out.append(f'<ellipse cx="{x + w / 2}" cy="{y + h + 8}" rx="{w * .7:.0f}" ry="40" fill="#cfe8ff" opacity="{frost:.2f}" filter="url(#blur30)"/>'
                   f'<rect x="{x}" y="{y + h - 6}" width="{w}" height="8" fill="#9fd4ff" opacity="{min(1, frost * 1.6):.2f}"/>')
    return "".join(out)


DEFS = '''<linearGradient id="steel" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#4c5560"/><stop offset="0.45" stop-color="#6c7682"/><stop offset="0.55" stop-color="#5e6873"/><stop offset="1" stop-color="#3c444e"/></linearGradient>'''

# S1 — diner by the highway at night
road_lines = "".join(f'<rect x="{x}" y="955" width="90" height="10" fill="#c9b25a" opacity="0.6"/>' for x in range(0, W, 200))
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sky1)"/>
{stars(140, 520)}
{moon(1500, 200, 70)}
<path d="M0 640 C300 600 700 620 1000 610 C1300 600 1600 620 1920 600 L1920 820 L0 820Z" fill="#0d0f1c"/>
<rect x="0" y="790" width="{W}" height="290" fill="#14141c"/>
<rect x="0" y="900" width="{W}" height="120" fill="#1b1b24"/>{road_lines}
<!-- diner body -->
<rect x="560" y="520" width="840" height="290" rx="40" fill="#1c1f29"/>
<rect x="560" y="520" width="840" height="40" rx="20" fill="#2a2e3a"/>
<rect x="560" y="740" width="840" height="14" fill="#3a1418"/>
{''.join(lit_window(x, 590, 120, 110, "#ffc76a", "#1c1f29") for x in (600, 750, 900, 1170, 1270))}
<rect x="1040" y="590" width="100" height="220" fill="#ffd58a"/>
<rect x="1040" y="590" width="100" height="220" fill="#ffd58a" filter="url(#blur30)" opacity="0.7"/>
<rect x="1086" y="590" width="6" height="220" fill="#1c1f29"/>
<polygon points="1040,810 1140,810 1240,900 940,900" fill="#ffd58a" opacity="0.15"/>
<!-- neon sign -->
<rect x="905" y="300" width="14" height="220" fill="#0b0c12"/>
<rect x="760" y="300" width="320" height="120" rx="14" fill="#0b0c12" stroke="#2a0d10" stroke-width="6"/>
<text x="920" y="390" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="78" fill="#ff4a3d" letter-spacing="8">DINER</text>
<text x="920" y="390" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="78" fill="#ff4a3d" letter-spacing="8" filter="url(#blur8)" opacity="0.9">DINER</text>
{glow(920, 360, 200, "#ff3b2f", 0.35)}
<!-- car -->
<g fill="#08090d"><path d="M1260 820 l30 -50 h150 l40 50 h40 v40 h-300 v-40z"/><circle cx="1310" cy="862" r="22"/><circle cx="1470" cy="862" r="22"/></g>
<rect x="1300" y="780" width="60" height="34" fill="#2a2e38"/>
<!-- light pole -->
<rect x="400" y="430" width="10" height="390" fill="#0b0c12"/><rect x="400" y="430" width="70" height="10" fill="#0b0c12"/>
{glow(468, 445, 60, "#ffe0a0", 0.5)}
<polygon points="440,445 500,445 560,820 380,820" fill="#ffe0a0" opacity="0.07"/>
{fog(790, op=0.12)}
''', DEFS + sky("sky1", "#04050c", "#141831", "#2b2440")))

# S2 — the cook shows the rule; the walk-in stands open, breathing cold
cook = f'''<g fill="#07080b">
<ellipse cx="1360" cy="470" rx="34" ry="40"/>
<path d="M1320 430 c-10 -60 90 -60 80 0z"/><rect x="1322" y="420" width="76" height="18" rx="6"/>
<path d="M1290 820 L1300 560 C1300 520 1330 510 1360 510 C1390 510 1430 520 1430 560 L1440 820Z"/>
<path d="M1310 540 L1180 520" stroke="#07080b" stroke-width="26" stroke-linecap="round"/>
<path d="M1415 545 L1440 700" stroke="#07080b" stroke-width="24" stroke-linecap="round"/></g>
<path d="M1320 580 h80 v220 h-80z" fill="#14161b"/>'''
save("s2", svg(f'''
{kitchen_room()}
{freezer_door(640, 250, 380, 570, open_=True)}
{glow(830, 540, 260, "#9fd4ff", 0.35)}
{cook}
{glow(960, 60, 120, "#ffd58a", 0.3)}<rect x="900" y="0" width="120" height="30" fill="#2a2e36"/>
{fog(900, "#cfe8ff", 0.18, 90)}
''', DEFS))

# S3 — inside the freezer: frosted shelves, the narrator talking to boxes
shelves = []
for sx in (240, 1300):
    for i, sy in enumerate((300, 500, 700)):
        shelves.append(f'<rect x="{sx}" y="{sy}" width="420" height="14" fill="#6f8ea6"/>')
        for k in range(4):
            bw = r.randint(70, 100); bh = r.randint(60, 110)
            bx = sx + 10 + k * 102
            shelves.append(f'<rect x="{bx}" y="{sy - bh}" width="{bw}" height="{bh}" fill="#3e5a72"/>'
                           f'<rect x="{bx}" y="{sy - bh}" width="{bw}" height="8" fill="#d8ecff" opacity="0.7"/>')
    shelves.append(f'<rect x="{sx}" y="200" width="12" height="640" fill="#56748c"/><rect x="{sx + 408}" y="200" width="12" height="640" fill="#56748c"/>')
icicles = "".join(f'<path d="M{x} 120 l8 {r.randint(20, 70)} l8 -{r.randint(20, 70)}z" fill="#dff1ff" opacity="0.7"/>' for x in range(80, 1840, 46))
narr = f'''<g fill="#050608">
<ellipse cx="960" cy="590" rx="52" ry="62"/>
<path d="M860 1080 L870 760 C870 690 910 660 960 660 C1010 660 1050 690 1050 760 L1060 1080Z"/>
<path d="M880 720 L840 900" stroke="#050608" stroke-width="40" stroke-linecap="round"/>
<path d="M1040 720 L1080 900" stroke="#050608" stroke-width="40" stroke-linecap="round"/></g>'''
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="url(#ice)"/>
<rect x="0" y="0" width="{W}" height="120" fill="#2c4660"/>
{icicles}
<rect x="0" y="840" width="{W}" height="240" fill="#34506a"/>
{''.join(shelves)}
<rect x="900" y="150" width="120" height="24" rx="6" fill="#eaf6ff"/>{glow(960, 170, 160, "#eaf6ff", 0.6)}
<g fill="#ffffff" opacity="0.5">{''.join(f'<circle cx="{r.randint(300, 1600)}" cy="{r.randint(200, 900)}" r="{r.choice([1.5, 2, 3])}"/>' for _ in range(90))}</g>
<ellipse cx="960" cy="540" rx="360" ry="140" fill="#eaf6ff" opacity="0.22" filter="url(#blur60)"/>
<ellipse cx="985" cy="560" rx="60" ry="26" fill="#eaf6ff" opacity="0.4" filter="url(#blur8)"/>
{narr}
{fog(900, "#dff1ff", 0.25, 120)}
''', DEFS + sky("ice", "#2b4a66", "#4c7395", "#6a90b0")))

# S4 — the first snowy night: the back door, the car, keys in hand
walker = f'''<g fill="#050608">
<ellipse cx="1060" cy="660" rx="28" ry="34"/>
<path d="M1010 900 L1020 740 C1020 705 1040 695 1060 695 C1080 695 1100 705 1102 740 L1110 900Z"/>
<path d="M1030 900 l-12 70 h26 l10 -70z"/><path d="M1080 900 l20 70 h26 l-16 -70z"/>
<path d="M1095 730 L1150 800" stroke="#050608" stroke-width="18" stroke-linecap="round"/></g>
<circle cx="1155" cy="806" r="9" fill="#d9c27a"/>{glow(1155, 806, 22, "#ffe2a0", 0.6)}'''
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sky4)"/>
<rect x="300" y="180" width="760" height="800" fill="#16181f"/>
{tiles(300, 180, 1060, 980, 50, "#1a1c24", "#121319")}
<rect x="560" y="560" width="200" height="420" fill="#0b0c10"/>
<rect x="575" y="575" width="170" height="405" fill="#262a33"/>
<circle cx="725" cy="790" r="10" fill="#9a8a5a"/>
<rect x="610" y="470" width="100" height="30" rx="8" fill="#2a2e38"/>
{glow(660, 500, 120, "#ffd58a", 0.65)}
<polygon points="600,500 720,500 860,980 460,980" fill="#ffd58a" opacity="0.10"/>
<rect x="800" y="850" width="170" height="115" fill="#2a3140"/><rect x="795" y="840" width="180" height="16" fill="#e6edf6"/>
<rect x="0" y="960" width="{W}" height="120" fill="#cfd8e6"/>
<path d="M0 960 C400 940 900 975 1300 950 C1600 935 1800 960 1920 950 L1920 990 L0 990Z" fill="#e6edf6"/>
<g transform="translate(-130 0)"><g fill="#08090d"><path d="M1320 960 l40 -70 h220 l60 70 h60 v60 h-440 v-60z"/><circle cx="1400" cy="1020" r="30"/><circle cx="1640" cy="1020" r="30"/></g>
<path d="M1370 892 h200 l50 64 h-300z" fill="#2a3040"/>
<path d="M1320 960 l40 -70 h220 l60 70" fill="none" stroke="#e6edf6" stroke-width="10"/></g>
{walker}
{''.join(f'<ellipse cx="{x}" cy="{975 + (x % 3) * 3}" rx="14" ry="5" fill="#8f9bb0"/>' for x in range(760, 1060, 55))}
{snow(260)}
{fog(940, "#c8d4e8", 0.18)}
''', DEFS + sky("sky4", "#0a0e1a", "#2a3550", "#4a5670")))

# S5 — the closed walk-in in the dark kitchen; knocking from inside
knock_marks = "".join(f'<path d="M{960 + dx} {430 + dy} a{rr} {rr} 0 0 1 0 {rr * 2}" fill="none" stroke="#dff1ff" stroke-width="4" opacity="{op}"/>'
                      for dx, dy, rr, op in ((240, 40, 30, .5), (275, 25, 46, .35), (310, 10, 62, .2)))
save("s5", svg(f'''
{kitchen_room("#121418", "#0b0d10", "#0a0b0e")}
<rect width="{W}" height="{H}" fill="#000" opacity="0.45"/>
{freezer_door(760, 250, 400, 570, frost=0.55)}
<rect x="1280" y="120" width="130" height="50" rx="6" fill="#3a0c0c"/><text x="1345" y="157" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="32" fill="#ff5a4a">EXIT</text>
{glow(1345, 145, 90, "#ff3b2f", 0.35)}
{knock_marks}
<ellipse cx="960" cy="830" rx="420" ry="60" fill="#cfe8ff" opacity="0.18" filter="url(#blur30)"/>
''', DEFS))

# S6 — walking back to the silver door, saying it
narr6 = f'''<g fill="#040506">
<ellipse cx="900" cy="560" rx="58" ry="68"/>
<path d="M780 1080 L795 740 C795 660 840 640 900 640 C960 640 1005 660 1005 740 L1020 1080Z"/>
<path d="M800 700 L760 920" stroke="#040506" stroke-width="44" stroke-linecap="round"/>
<path d="M990 700 C1030 640 1050 590 1060 560" stroke="#040506" stroke-width="40" stroke-linecap="round"/>
<ellipse cx="1062" cy="548" rx="26" ry="32"/></g>
<ellipse cx="960" cy="520" rx="70" ry="30" fill="#dff1ff" opacity="0.25" filter="url(#blur8)"/>'''
save("s6", svg(f'''
{kitchen_room("#121418", "#0b0d10", "#0a0b0e")}
<rect width="{W}" height="{H}" fill="#000" opacity="0.4"/>
<g transform="translate(-480 -270) scale(1.5)">{freezer_door(760, 250, 400, 570, frost=0.6)}</g>
{glow(960, 900, 380, "#9fd4ff", 0.18)}
{narr6}
''', DEFS))

# S7 — the window: a crowd of pale faces pressed to the frost
save("s7", svg(f'''
<rect width="{W}" height="{H}" fill="#0a0c10"/>
<g transform="translate(-1920 -675) scale(3)">{freezer_door(760, 250, 400, 570, frost=0.4, window_faces=True, display=False)}</g>
{glow(960, 480, 300, "#9fd4ff", 0.12)}
{fog(1000, "#cfe8ff", 0.2)}
''', DEFS))

# S8 — one more voice, right behind
save("s8", svg(f'''
{kitchen_room("#0e1013", "#08090b", "#08090b")}
<rect width="{W}" height="{H}" fill="#000" opacity="0.55"/>
{freezer_door(1300, 250, 400, 570, frost=0.5)}
{glow(1080, 600, 230, "#9fd4ff", 0.28)}
<g fill="#040506">
<ellipse cx="1080" cy="520" rx="62" ry="72"/>
<path d="M950 1080 L965 720 C965 630 1015 610 1080 610 C1145 610 1195 630 1195 720 L1210 1080Z"/>
</g>
{figure(760, 1000, 760, "#020203")}
{eyes(760, 330, 30, 7, "#dff1ff")}
<ellipse cx="780" cy="390" rx="40" ry="16" fill="#dff1ff" opacity="0.25" filter="url(#blur8)"/>
''', DEFS))
