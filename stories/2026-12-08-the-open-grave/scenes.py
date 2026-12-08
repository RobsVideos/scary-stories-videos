"""Scenes for The Open Grave."""
import sys, random
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(21)
WARM = "#ffb54a"
RED = "#c3222c"

DEFS = (sky("night", "#04050c", "#111528", "#262a40")
        + sky("storm", "#05060a", "#121622", "#1f2433")
        + sky("dawn", "#1a1d2c", "#4a4556", "#8a6f72")
        + '<linearGradient id="dirt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2a1e"/><stop offset="1" stop-color="#1a110b"/></linearGradient>'
        + '<linearGradient id="hole" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0705"/><stop offset="1" stop-color="#020101"/></linearGradient>'
        + '<linearGradient id="wood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3b2516"/><stop offset="0.5" stop-color="#5a3a22"/><stop offset="1" stop-color="#3b2516"/></linearGradient>'
        + '<linearGradient id="wallin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c140f"/><stop offset="1" stop-color="#0b0807"/></linearGradient>')


def stone(x, base, w=60, h=90, col="#1a1e2b", kind=0):
    if kind == 0:
        return f'<path d="M{x - w / 2} {base} L{x - w / 2} {base - h + w / 2} A{w / 2} {w / 2} 0 0 1 {x + w / 2} {base - h + w / 2} L{x + w / 2} {base} Z" fill="{col}"/>'
    if kind == 1:
        t = w * 0.22
        return (f'<path d="M{x - t} {base} v{-h * .7} h{-w * .4} v{-t * 1.4} h{w * .4} v{-h * .3 + t * 1.4} h{t * 2} '
                f'v{h * .3 - t * 1.4} h{w * .4} v{t * 1.4} h{-w * .4} v{h * .7} Z" fill="{col}"/>')
    return f'<rect x="{x - w / 2}" y="{base - h}" width="{w}" height="{h}" fill="{col}"/>'


def hill_stones(col, n=14, seed=3):
    r = random.Random(seed); out = []
    for _ in range(n):
        x = r.randint(200, 1750)
        base = 700 + int(abs(x - 960) * 0.09) + r.randint(-10, 30)
        s = r.uniform(0.6, 1.1)
        out.append(stone(x, base, 50 * s, 80 * s, col, r.choice([0, 0, 1, 2])))
    return "".join(out)


def shovel(x, y, ang=12, col="#0a0a10", blade="#5a5f6a"):
    return (f'<g transform="rotate({ang} {x} {y})"><rect x="{x - 5}" y="{y - 330}" width="10" height="330" fill="{col}"/>'
            f'<rect x="{x - 26}" y="{y - 345}" width="52" height="14" rx="6" fill="{col}"/>'
            f'<path d="M{x - 34} {y} L{x + 34} {y} L{x + 30} {y + 70} Q{x} {y + 110} {x - 30} {y + 70} Z" fill="{blade}"/></g>')


def lantern(x, y, on=True, sway=0):
    g = (glow(x, y + 30, 120, WARM, 0.45) + f'<circle cx="{x}" cy="{y + 30}" r="16" fill="#ffd27a"/>') if on else ""
    return (f'<g transform="rotate({sway} {x} {y - 40})">{g}'
            f'<path d="M{x - 22} {y} h44 l-6 60 h-32 Z" fill="none" stroke="#0a0806" stroke-width="5"/>'
            f'<path d="M{x - 14} {y} q14 -30 28 0" fill="none" stroke="#0a0806" stroke-width="4"/>'
            f'<line x1="{x}" y1="{y - 15}" x2="{x}" y2="{y - 40}" stroke="#0a0806" stroke-width="3"/></g>')


def cottage(x, base, win=True, s=1.0):
    w, h = 260 * s, 170 * s
    out = (f'<g fill="#07060b"><rect x="{x}" y="{base - h}" width="{w}" height="{h}"/>'
           f'<polygon points="{x - 25 * s},{base - h} {x + w / 2},{base - h - 120 * s} {x + w + 25 * s},{base - h}"/>'
           f'<rect x="{x + w * .72}" y="{base - h - 110 * s}" width="{28 * s}" height="{70 * s}"/></g>')
    if win:
        out += lit_window(x + 40 * s, base - h + 50 * s, 64 * s, 64 * s, WARM)
    out += f'<rect x="{x + 160 * s}" y="{base - 110 * s}" width="{55 * s}" height="{110 * s}" fill="#120c08"/>'
    return out


def gate(x, base, col="#06060b"):
    bars = "".join(f'<rect x="{x + i * 26}" y="{base - 190 - (12 if i % 2 else 0)}" width="6" height="{190 + (12 if i % 2 else 0)}" fill="{col}"/>'
                   f'<polygon points="{x + i * 26 - 4},{base - 190 - (12 if i % 2 else 0)} {x + i * 26 + 3},{base - 206 - (12 if i % 2 else 0)} {x + i * 26 + 10},{base - 190 - (12 if i % 2 else 0)}" fill="{col}"/>' for i in range(9))
    return (f'<rect x="{x - 40}" y="{base - 240}" width="34" height="240" fill="{col}"/>'
            f'<rect x="{x + 236}" y="{base - 240}" width="34" height="240" fill="{col}"/>'
            f'<rect x="{x - 4}" y="{base - 170}" width="236" height="8" fill="{col}"/><rect x="{x - 4}" y="{base - 40}" width="236" height="8" fill="{col}"/>{bars}')


def rain(n, op=0.25, seed=5):
    r = random.Random(seed)
    return "".join(f'<line x1="{(x := r.randint(-100, 2000))}" y1="{(y := r.randint(-50, 1050))}" x2="{x - 18}" y2="{y + r.randint(50, 90)}" '
                   f'stroke="#9fb0cc" stroke-width="2" opacity="{r.uniform(op * .4, op):.2f}"/>' for _ in range(n))


# S1 — the cemetery on the hill, keeper's cottage by the gate
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#night)"/>
{stars(150, 520)}
{moon(1290, 220, 85)}
<path d="M0 760 C300 690 700 600 960 590 C1240 600 1600 690 1920 760 L1920 1080 L0 1080Z" fill="#161a2a"/>
{hill_stones("#232839", 16, 3)}
{dead_tree(1180, 640, 360, "#07080e", 1.0)}
{stone(960, 640, 80, 140, "#2b3044", 1)}
<path d="M0 850 C400 800 800 820 1200 830 C1500 835 1700 820 1920 830 L1920 1080 L0 1080Z" fill="#0d1019"/>
{cottage(560, 860, True, 0.9)}
{gate(900, 870)}
{lantern(1135, 640, True)}
<path d="M1020 870 C1040 800 1000 730 980 650" stroke="#2a2a33" stroke-width="18" fill="none" opacity="0.6"/>
{grass(1080, 260, "#07080d", (20, 46))}
{fog(800, "#9aa6c4", 0.15, 90)}
''', DEFS))

# S2 — the open grave, mound, shovel, boards
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="url(#night)"/>
{stars(80, 380, 0.5)}
<path d="M0 520 C500 480 1400 490 1920 520 L1920 1080 L0 1080Z" fill="#141826"/>
{''.join(stone(x, 540 + (x % 5) * 4, 46, 72, "#1f2434", k) for x, k in ((330, 0), (520, 2), (1430, 0), (1610, 1)))}
{dead_tree(1500, 540, 260, "#07080e", 0.8)}
<path d="M0 640 C600 610 1300 620 1920 640 L1920 1080 L0 1080Z" fill="#1a1d29"/>
<polygon points="720,690 1200,690 1300,900 620,900" fill="#2a1d14"/>
<polygon points="745,705 1175,705 1265,885 655,885" fill="url(#hole)"/>
<polygon points="745,705 1175,705 1160,740 760,740" fill="#24170f"/>
<path d="M1260 900 C1300 760 1420 730 1520 760 C1600 790 1640 860 1660 900 Z" fill="url(#dirt)"/>
{''.join(f'<circle cx="{R.randint(1290, 1640)}" cy="{R.randint(790, 895)}" r="{R.randint(3, 8)}" fill="#4a3626" opacity="0.7"/>' for _ in range(40))}
{shovel(1470, 760, 14)}
<g fill="#3a2c20"><rect x="360" y="840" width="300" height="22" transform="rotate(-4 510 850)"/><rect x="350" y="868" width="320" height="22" transform="rotate(2 510 880)"/></g>
{stone(960, 690, 110, 170, "#3a3f50", 0)}
<text x="960" y="620" text-anchor="middle" font-family="{SERIF}" font-size="26" fill="#1c1f29">PELL</text>
{lantern(600, 760, True)}
{fog(860, "#aab3c8", 0.16, 70)}
<ellipse cx="960" cy="800" rx="200" ry="40" fill="#c8d0e0" opacity="0.10" filter="url(#blur30)"/>
{grass(1080, 280, "#0c0e16", (16, 40))}
''', DEFS))

# S3 — the storm hits, grave left open, running for the cottage
bolt = "M1180 0 L1140 140 L1190 150 L1120 330 L1170 335 L1090 520"
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="url(#storm)"/>
<ellipse cx="1150" cy="200" rx="600" ry="260" fill="#a8b8e0" opacity="0.18" filter="url(#blur60)"/>
<path d="{bolt}" stroke="#e8eeff" stroke-width="7" fill="none"/>
<path d="{bolt}" stroke="#b8c8ff" stroke-width="26" fill="none" opacity="0.4" filter="url(#blur8)"/>
<path d="M0 700 C400 650 900 620 1300 650 C1600 670 1800 690 1920 700 L1920 1080 L0 1080Z" fill="#141826"/>
{hill_stones("#21263a", 12, 9)}
<path d="M0 830 C500 800 1300 810 1920 830 L1920 1080 L0 1080Z" fill="#0e111b"/>
<polygon points="1050,860 1330,860 1380,950 1000,950" fill="#2a1d14"/>
<polygon points="1065,868 1315,868 1360,942 1018,942" fill="#030202"/>
<polygon points="1030,935 1350,935 1360,942 1018,942" fill="#6a7a99" opacity="0.5"/>
<path d="M1370 950 C1400 880 1480 870 1540 890 C1580 905 1600 935 1610 950Z" fill="url(#dirt)"/>
{shovel(1500, 890, 30)}
{cottage(560, 880, True, 0.8)}
<g transform="translate(860 880) scale(0.5)">
<g fill="#040306"><ellipse cx="0" cy="-330" rx="26" ry="30"/>
<path d="M-30 -300 C-60 -250 -60 -180 -40 -130 L-90 0 L-60 0 L-5 -110 L40 0 L72 -6 L20 -140 C30 -200 30 -260 20 -300 Z"/>
<path d="M-30 -280 L-110 -200" stroke="#040306" stroke-width="20" stroke-linecap="round"/>
<path d="M18 -280 L80 -330" stroke="#040306" stroke-width="20" stroke-linecap="round"/></g></g>
{rain(420, 0.35)}
{grass(1080, 240, "#07080d", (20, 46))}
{fog(900, "#8a96b4", 0.12, 80)}
''', DEFS))

# S4 — waking at 3 a.m., rain on the window
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="url(#wallin)"/>
<rect x="700" y="170" width="520" height="560" fill="#0a0d16"/>
<rect x="700" y="170" width="520" height="560" fill="#7f90b8" opacity="0.14"/>
{''.join(f'<path d="M{(x := R.randint(710, 1210))} {(y := R.randint(180, 680))} q3 20 0 {R.randint(20, 50)}" stroke="#a8b6d4" stroke-width="3" opacity="0.4" fill="none"/>' for _ in range(60))}
<rect x="690" y="160" width="540" height="580" fill="none" stroke="#120c08" stroke-width="22"/>
<line x1="960" y1="170" x2="960" y2="730" stroke="#120c08" stroke-width="16"/>
<line x1="700" y1="450" x2="1220" y2="450" stroke="#120c08" stroke-width="16"/>
<path d="M600 140 C640 400 620 600 660 800 L560 800 L560 140Z" fill="#1d1410"/>
<path d="M1320 140 C1280 400 1300 600 1260 800 L1360 800 L1360 140Z" fill="#1d1410"/>
<polygon points="700,730 1220,730 1420,1080 500,1080" fill="#7f90b8" opacity="0.05"/>
<rect x="0" y="820" width="{W}" height="260" fill="#0c0807"/>
<path d="M0 840 C300 800 700 830 860 860 L860 1080 L0 1080Z" fill="#1c1520"/>
<path d="M60 830 C200 790 400 790 520 820 C560 860 520 890 380 890 C200 890 80 880 60 830Z" fill="#2a2230"/>
<rect x="1040" y="860" width="340" height="220" fill="#140e0b"/>
<rect x="1100" y="790" width="210" height="80" rx="10" fill="#0a0707"/>
<rect x="1118" y="804" width="174" height="52" rx="4" fill="#160404"/>
<text x="1205" y="848" text-anchor="middle" font-family="{MONO}" font-size="48" font-weight="bold" fill="#ff3b2f">3:00</text>
{glow(1205, 830, 110, "#ff2a1f", 0.35)}
''', DEFS))

# S5 — out the window: someone shoveling on the hill by lantern light
save("s5", svg(f'''
<rect width="{W}" height="{H}" fill="url(#storm)"/>
<path d="M0 620 C400 560 800 520 1000 520 C1300 530 1600 580 1920 620 L1920 1080 L0 1080Z" fill="#161a28"/>
{hill_stones("#222739", 14, 11)}
<g transform="translate(1040 620) scale(1.7) translate(-1040 -620)">{glow(1040, 600, 170, WARM, 0.35)}
<path d="M960 640 C990 600 1060 600 1100 615 L1110 640 Z" fill="#2a1d14"/>
<g fill="#030204">
<ellipse cx="1030" cy="508" rx="15" ry="17"/>
<path d="M1012 525 C1000 550 1002 585 1010 610 L1000 640 L1016 640 L1030 612 L1046 640 L1060 640 L1050 608 C1058 580 1056 550 1046 525 Z"/>
<path d="M1018 540 L1080 575" stroke="#030204" stroke-width="10" stroke-linecap="round"/>
<path d="M1044 538 L1090 560" stroke="#030204" stroke-width="10" stroke-linecap="round"/>
<line x1="1050" y1="540" x2="1120" y2="625" stroke="#030204" stroke-width="6"/>
<path d="M1110 615 l22 12 l-10 22 l-24 -10 Z"/></g>
{lantern(990, 590, True, 0)}</g>
{gate(300, 760, "#05050a")}
{fog(700, "#8a96b4", 0.12, 80)}
{rain(250, 0.22, 8)}
<g fill="#100a07">
<rect x="0" y="0" width="{W}" height="120"/><rect x="0" y="900" width="{W}" height="180"/>
<rect x="0" y="0" width="490" height="{H}"/><rect x="1430" y="0" width="490" height="{H}"/>
<rect x="948" y="120" width="24" height="780"/><rect x="490" y="500" width="940" height="22"/></g>
<rect x="470" y="880" width="980" height="30" fill="#1e140e"/>
<rect x="490" y="120" width="940" height="780" fill="#8fa0c8" opacity="0.05"/>
''', DEFS))

# S6 — dawn: the grave filled in, smooth mound, shovel standing in it
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="url(#dawn)"/>
<ellipse cx="960" cy="640" rx="900" ry="160" fill="#e0a890" opacity="0.18" filter="url(#blur60)"/>
<path d="M0 620 C500 580 1400 590 1920 620 L1920 1080 L0 1080Z" fill="#2a2a36"/>
{''.join(stone(x, 640 + (x % 7) * 3, 50, 78, "#3a3b4a", k) for x, k in ((260, 0), (470, 1), (700, 2), (1250, 0), (1480, 2), (1680, 0)))}
{dead_tree(1560, 640, 300, "#151520", 0.85)}
<path d="M0 760 C600 730 1300 740 1920 760 L1920 1080 L0 1080Z" fill="#22222c"/>
{stone(960, 780, 120, 190, "#4a4c5c", 0)}
<text x="960" y="700" text-anchor="middle" font-family="{SERIF}" font-size="28" fill="#2a2b35">PELL</text>
<path d="M640 960 C680 850 820 820 960 820 C1100 820 1240 850 1280 960 Z" fill="url(#dirt)"/>
<path d="M700 900 C800 860 1120 860 1220 900" stroke="#4a3626" stroke-width="4" fill="none" opacity="0.6"/>
{shovel(1180, 780, -6, "#101018", "#6a6f7a")}
<g fill="#2a1d14" opacity="0.9">{''.join(f'<ellipse cx="{1250 + i * 70}" cy="{975 + (i % 2) * 18}" rx="16" ry="8"/>' for i in range(6))}</g>
{fog(880, "#c8b8c0", 0.18, 90)}
{grass(1080, 240, "#15151d", (16, 40))}
''', DEFS))


# S7 — looking down into the hole: shovel blade on a wooden lid
def hole_down(variant):
    seam = ""
    if variant:
        seam = (f'<rect x="780" y="575" width="360" height="10" fill="{RED}"/>'
                f'<rect x="760" y="560" width="400" height="40" fill="{RED}" opacity="0.5" filter="url(#blur8)"/>'
                f'{glow(960, 580, 220, RED, 0.35)}'
                + "".join(f'<circle cx="{R.randint(800, 1120)}" cy="{R.randint(500, 560)}" r="{R.randint(3, 6)}" fill="#4a3626"/>' for _ in range(16)))
    return svg(f'''
<rect width="{W}" height="{H}" fill="#120c08"/>
<polygon points="380,0 1540,0 1180,330 740,330" fill="#2c1f15"/>
<polygon points="380,0 740,330 740,860 380,1080" fill="#22170f"/>
<polygon points="1540,0 1180,330 1180,860 1540,1080" fill="#2a1c12"/>
<polygon points="380,1080 740,860 1180,860 1540,1080" fill="#1a110b"/>
{''.join(f'<path d="M{(x := R.randint(400, 1520))} {(y := R.randint(20, 1060))} l{R.randint(-30, 30)} {R.randint(10, 30)}" stroke="#3e2c1e" stroke-width="3" opacity="0.6"/>' for _ in range(90))}
{''.join(f'<path d="M{R.randint(420, 720)} {R.randint(100, 900)} q20 10 40 {R.randint(-10, 20)}" stroke="#4a3626" stroke-width="4" fill="none" opacity="0.7"/>' for _ in range(10))}
<clipPath id="cof"><polygon points="820,350 1100,350 1160,470 1120,840 800,840 760,470"/></clipPath><polygon points="820,350 1100,350 1160,470 1120,840 800,840 760,470" fill="url(#wood)"/>
<g clip-path="url(#cof)">
{''.join(f'<line x1="{x}" y1="352" x2="{x + 4}" y2="838" stroke="#2c1b10" stroke-width="3" opacity="0.7"/>' for x in range(800, 1160, 45))}</g>
<polygon points="820,350 1100,350 1160,470 1120,840 800,840 760,470" fill="none" stroke="#1e130b" stroke-width="10"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#8a7a5a"/>' for x, y in ((830, 380), (1090, 380), (790, 480), (1130, 480), (815, 810), (1105, 810)))}
<g fill="#3a2a1c" opacity="0.85">{''.join(f'<ellipse cx="{R.randint(770, 1150)}" cy="{R.randint(360, 830)}" rx="{R.randint(14, 40)}" ry="{R.randint(6, 14)}"/>' for _ in range(14))}</g>
{seam}
<g transform="rotate(-18 1080 480)">
<rect x="1072" y="-200" width="16" height="560" fill="#0b0b10"/>
<path d="M1030 360 L1130 360 L1124 450 Q1080 500 1036 450 Z" fill="#6a6f7a"/>
<path d="M1030 360 L1130 360 L1128 380 L1032 380 Z" fill="#8a8f9a"/></g>
<ellipse cx="960" cy="40" rx="700" ry="140" fill="#aab3c8" opacity="0.10" filter="url(#blur60)"/>
''', DEFS)


save("s7", hole_down(False))
save("s7b", hole_down(True))
print("ok")
