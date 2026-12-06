"""Scenes for The Red Blaze."""
import sys, random
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(23)
scenes = {}


def pine(x, base, h, col, w=None):
    """Layered conifer silhouette."""
    w = w or h * 0.42
    out = f'<rect x="{x - h * .025:.0f}" y="{base - h * .2:.0f}" width="{h * .05:.0f}" height="{h * .2:.0f}" fill="{col}"/>'
    tiers = 5
    for i in range(tiers):
        t = i / tiers
        top = base - h * (0.38 + 0.62 * (i + 1) / tiers)
        bot = base - h * (0.12 + 0.62 * t)
        ww = w * (1 - t * 0.75) / 2
        out += f'<polygon points="{x},{top:.0f} {x + ww:.0f},{bot:.0f} {x + ww * .35:.0f},{bot - h * .03:.0f} {x - ww * .35:.0f},{bot - h * .03:.0f} {x - ww:.0f},{bot:.0f}" fill="{col}"/>'
    return out


def forest_row(base, n, hr, col, xs=None):
    xs = xs or [R.randint(-50, 1970) for _ in range(n)]
    return "".join(pine(x, base + R.randint(-10, 10), R.randint(*hr), col) for x in xs)


def trunk(x, w, col="#14161c", bark="#0b0c11", top=0, bottom=1080):
    out = f'<rect x="{x - w / 2:.0f}" y="{top}" width="{w}" height="{bottom - top}" fill="{col}"/>'
    for k in range(int(w / 14)):
        xx = x - w / 2 + 8 + k * 14 + R.randint(-3, 3)
        out += f'<path d="M{xx} {top} C{xx + 6} {top + 300} {xx - 6} {bottom - 400} {xx + 3} {bottom}" stroke="{bark}" stroke-width="{R.choice([2, 3, 4])}" fill="none" opacity="0.8"/>'
    return out


def blaze(x, y, w, h, col, glow_op=0.0):
    g = f'<rect x="{x - w}" y="{y - h * .4}" width="{w * 3}" height="{h * 1.8}" fill="{col}" opacity="{glow_op}" filter="url(#blur30)"/>' if glow_op else ""
    return g + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{col}"/>'


def hiker(cx, base, h=300, col="#050507", face=1):
    """Walking hiker with backpack, facing right (face=1) or left (-1)."""
    s = h / 300
    f = face
    def X(dx): return cx + dx * s * f
    def Y(dy): return base - dy * s
    return (f'<g fill="{col}">'
            f'<ellipse cx="{X(8):.0f}" cy="{Y(272):.0f}" rx="{18 * s:.0f}" ry="{21 * s:.0f}"/>'
            f'<path d="M{X(-22):.0f} {Y(245):.0f} L{X(30):.0f} {Y(245):.0f} L{X(26):.0f} {Y(140):.0f} L{X(-20):.0f} {Y(140):.0f} Z"/>'
            f'<rect x="{min(X(-58), X(-14)):.0f}" y="{Y(250):.0f}" width="{44 * s:.0f}" height="{100 * s:.0f}" rx="{12 * s:.0f}"/>'
            f'<path d="M{X(-12):.0f} {Y(145):.0f} L{X(-40):.0f} {Y(0):.0f}" stroke="{col}" stroke-width="{18 * s:.0f}" stroke-linecap="round"/>'
            f'<path d="M{X(18):.0f} {Y(145):.0f} L{X(42):.0f} {Y(70):.0f} L{X(38):.0f} {Y(0):.0f}" stroke="{col}" stroke-width="{18 * s:.0f}" stroke-linecap="round" fill="none"/>'
            f'<path d="M{X(20):.0f} {Y(225):.0f} L{X(55):.0f} {Y(165):.0f}" stroke="{col}" stroke-width="{12 * s:.0f}" stroke-linecap="round"/>'
            f'<path d="M{X(58):.0f} {Y(170):.0f} L{X(72):.0f} {Y(0):.0f}" stroke="{col}" stroke-width="{5 * s:.0f}" stroke-linecap="round"/>'
            f'</g>')


def sitter(cx, base, col="#040406"):
    """Person sitting against a tree, knees up, arms around knees, facing viewer slightly right."""
    return (f'<g fill="{col}">'
            f'<ellipse cx="{cx}" cy="{base - 250}" rx="34" ry="40"/>'
            f'<path d="M{cx - 30} {base - 260} C{cx - 30} {base - 300} {cx + 30} {base - 300} {cx + 32} {base - 255} Z"/>'
            f'<path d="M{cx - 60} {base - 210} C{cx - 70} {base - 120} {cx - 60} {base - 40} {cx - 50} {base} L{cx + 60} {base} C{cx + 70} {base - 60} {cx + 70} {base - 140} {cx + 58} {base - 210} Z"/>'
            f'<path d="M{cx - 40} {base - 10} L{cx + 60} {base - 150} L{cx + 170} {base - 10} Z"/>'
            f'<rect x="{cx + 150}" y="{base - 26}" width="60" height="26" rx="10"/>'
            f'<path d="M{cx - 40} {base - 190} C{cx + 20} {base - 150} {cx + 60} {base - 150} {cx + 80} {base - 130}" stroke="{col}" stroke-width="26" fill="none" stroke-linecap="round"/>'
            f'</g>')


def ranger(cx, base, h=460, col="#07080a"):
    """Ranger silhouette with flat-brim campaign hat, holding a flashlight."""
    s = h / 460
    def P(dx, dy): return f"{cx + dx * s:.0f} {base - dy * s:.0f}"
    return (f'<g fill="{col}">'
            f'<ellipse cx="{cx:.0f}" cy="{base - 395 * s:.0f}" rx="{30 * s:.0f}" ry="{36 * s:.0f}"/>'
            f'<ellipse cx="{cx:.0f}" cy="{base - 425 * s:.0f}" rx="{72 * s:.0f}" ry="{11 * s:.0f}"/>'
            f'<path d="M{P(-30, 425)} L{P(0, 470)} L{P(30, 425)} Z"/>'
            f'<path d="M{P(-70, 350)} C{P(-80, 300)} {P(-70, 220)} {P(-55, 200)} L{P(-50, 0)} L{P(-8, 0)} L{P(0, 190)} L{P(8, 0)} L{P(50, 0)} L{P(55, 200)} C{P(70, 220)} {P(80, 300)} {P(70, 350)} C{P(50, 368)} {P(-50, 368)} {P(-70, 350)} Z"/>'
            f'<path d="M{P(-66, 340)} L{P(-92, 200)}" stroke="{col}" stroke-width="{24 * s:.0f}" stroke-linecap="round"/>'
            f'<path d="M{P(66, 340)} L{P(110, 230)} L{P(150, 220)}" stroke="{col}" stroke-width="{24 * s:.0f}" stroke-linecap="round" fill="none"/>'
            f'</g>')


# S1 — trailhead sign at dusk, trail entering the woods
sky1 = sky("sk1", "#0b0d1c", "#2a2440", "#5a3a45")
board = (
    '<rect x="760" y="560" width="22" height="300" fill="#140d0a"/><rect x="1138" y="560" width="22" height="300" fill="#140d0a"/>'
    '<polygon points="720,400 960,330 1200,400 1190,415 960,350 730,415" fill="#140d0a"/>'
    '<rect x="745" y="410" width="430" height="300" fill="#2e2118"/>'
    '<rect x="760" y="425" width="400" height="270" fill="#3a2b1f"/>'
    '<rect x="780" y="440" width="200" height="150" fill="#5e5642"/>'
    '<path d="M790 570 C820 540 850 560 870 520 C890 480 930 500 960 455" stroke="#c9c2a8" stroke-width="5" fill="none" stroke-dasharray="10 8"/>'
    '<circle cx="960" cy="455" r="8" fill="#a8302a"/>'
    '<g stroke="#4a4535" stroke-width="2" fill="none"><path d="M790 470 C840 480 880 450 970 470"/><path d="M790 510 C850 520 900 500 970 515"/></g>'
    f'<text x="1070" y="470" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="700" fill="#d8d0b8">COLD RIDGE</text>'
    f'<text x="1070" y="500" text-anchor="middle" font-family="{SANS}" font-size="18" fill="#b3a98e">TRAIL 4.2 MI</text>'
    '<rect x="790" y="608" width="340" height="72" fill="#d9d2bb"/>'
    f'<text x="960" y="637" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="700" fill="#1a1612">FOLLOW THE WHITE MARKS</text>'
    f'<text x="960" y="668" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="700" fill="#9a1d1a">RED MARK: STOP. WAIT.</text>'
)
scenes["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>
{stars(70, 300, 0.5)}
<ellipse cx="960" cy="620" rx="900" ry="160" fill="#c06a4a" opacity="0.18" filter="url(#blur60)"/>
{forest_row(700, 26, (300, 460), "#141424")}
{fog(690, "#9aa0b8", 0.14, 90)}
{forest_row(800, 18, (420, 640), "#0b0b15", [80, 200, 330, 450, 560, 1360, 1470, 1590, 1700, 1820, 1910, 20, 640, 1280])}
<path d="M0 820 C500 790 1400 790 1920 815 L1920 1080 L0 1080Z" fill="#0e0d18"/>
<path d="M900 1080 C940 950 990 880 1040 800 L1100 800 C1080 880 1080 960 1120 1080Z" fill="#2a2430"/>
{board}
{grass(1080, 320, "#07060c", (20, 50))}{grass(880, 120, "#0b0a12")}
{fog(860, "#aab3c8", 0.12, 80)}
''', sky1)

# S2 — hiker climbing a ridge at sunset
sky2 = sky("sk2", "#141530", "#6a3a48", "#d07a4a")
scenes["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk2)"/>
<circle cx="1260" cy="700" r="90" fill="#f4b46a" opacity="0.9"/>
{glow(1260, 700, 260, "#f49a5a", 0.35)}
<path d="M0 720 C300 640 600 690 900 640 C1200 600 1500 680 1920 630 L1920 1080 L0 1080Z" fill="#3a2a3e"/>
{forest_row(720, 30, (120, 220), "#2a1e30")}
<path d="M0 860 C300 820 600 760 900 720 C1100 700 1300 740 1920 820 L1920 1080 L0 1080Z" fill="#120d18"/>
{forest_row(860, 0, (0, 0), "#0a0810", [])}
{pine(380, 880, 520, "#08070c")}{pine(250, 900, 420, "#08070c")}{pine(1620, 900, 560, "#08070c")}{pine(1760, 920, 460, "#08070c")}
<path d="M600 1080 C700 900 820 780 940 725 L990 725 C900 800 840 920 820 1080Z" fill="#241c26"/>
{hiker(930, 742, 210)}
{grass(1080, 260, "#050408", (20, 46))}
''', sky2)

# S3 — fog in the woods, white stripe on the near tree
sky3 = sky("sk3", "#1b2028", "#2d343e", "#3a414a")
far = "".join(f'<rect x="{x}" y="0" width="{w}" height="1080" fill="#4a525c" opacity="{op}"/>' for x, w, op in
              [(150, 30, .35), (380, 22, .3), (610, 40, .4), (1290, 34, .35), (1520, 26, .3), (1720, 44, .4)])
mid = "".join(f'<rect x="{x}" y="0" width="{w}" height="1080" fill="#23282f" opacity="{op}"/>' for x, w, op in
              [(260, 60, .8), (520, 50, .75), (1430, 64, .8), (1640, 52, .7)])
scenes["s3"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk3)"/>
{far}
{fog(500, "#c6ccd4", 0.35, 300)}
{mid}
{fog(700, "#c6ccd4", 0.28, 200)}
<path d="M0 860 C500 830 1400 840 1920 850 L1920 1080 L0 1080Z" fill="#14171c"/>
<path d="M880 860 C900 800 930 760 960 730 L990 730 C1000 770 1040 820 1080 860Z" fill="#30353c" opacity="0.7"/>
{trunk(1060, 150, "#121418", "#07080a")}
{blaze(1025, 420, 80, 160, "#e8e6dc", 0.25)}
{trunk(640, 110, "#15171c", "#08090b")}
{fog(900, "#c6ccd4", 0.18, 120)}
{grass(1080, 300, "#090a0d", (20, 50))}
''', sky3)

# S4 — close on the tree: red stripe
scenes["s4"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0e1014"/>
{fog(540, "#8a929c", 0.25, 400)}
<rect x="300" y="0" width="40" height="1080" fill="#22262c" opacity="0.6"/>
<rect x="1560" y="0" width="56" height="1080" fill="#22262c" opacity="0.6"/>
{trunk(960, 420, "#1a1c20", "#0a0b0d")}
<rect x="750" y="0" width="60" height="1080" fill="#000" opacity="0.35"/>
<rect x="1110" y="0" width="60" height="1080" fill="#000" opacity="0.35"/>
{blaze(900, 360, 120, 260, "#b3201b", 0.55)}
<rect x="900" y="360" width="120" height="30" fill="#d23a2f" opacity="0.6"/>
{fog(980, "#9aa2ac", 0.22, 140)}
''')

# S5 — me sitting against the tree, red stripe above, dark
scenes["s5"] = svg(f'''
<rect width="{W}" height="{H}" fill="#07080c"/>
{forest_row(820, 22, (380, 600), "#11131a")}
{fog(700, "#7a8290", 0.22, 220)}
<path d="M0 880 C500 860 1400 860 1920 880 L1920 1080 L0 1080Z" fill="#0b0c10"/>
{trunk(930, 190, "#15171b", "#08090b", 0, 900)}
<path d="M820 900 C860 870 1000 870 1040 900Z" fill="#15171b"/>
{blaze(895, 300, 70, 150, "#a81d18", 0.5)}
{sitter(910, 905)}
{fog(940, "#8a929c", 0.16, 110)}
{grass(1080, 300, "#050508", (20, 50))}
''')

# S6 — flashlights and voices in the fog
BL = '<filter id="bl" x="-3" y="-3" width="7" height="7"><feGaussianBlur stdDeviation="22"/></filter>'
beams = ""
for (fx, fb, fh) in [(650, 900, 360), (1290, 870, 340), (1130, 920, 330)]:
    hx = fx + (1 if fx < 960 else -1) * fh * .165; hy = fb - fh * .3
    tx = 960 + (hx - 960) * 0.35
    beams += (f'<polygon points="{hx:.0f},{hy:.0f} {tx - 160:.0f},1080 {tx + 160:.0f},1080" fill="#e9e4c8" opacity="0.16" filter="url(#blur30)"/>'
              f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="34" fill="#fff2c8" opacity="0.7" filter="url(#bl)"/>'
              f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="9" fill="#fff8e4"/>')
scenes["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0a0c10"/>
{forest_row(800, 20, (420, 700), "#14171d")}
{fog(560, "#9aa2ae", 0.3, 300)}
{figure(650, 900, 360, "#0b0c10")}{figure(1290, 870, 340, "#0b0c10")}{figure(1130, 920, 330, "#0b0c10")}
{fog(800, "#aab2bc", 0.22, 200)}
<path d="M0 940 C500 910 1400 920 1920 935 L1920 1080 L0 1080Z" fill="#07080b"/>
{beams}
{trunk(960, 120, "#0d0e12", "#060608", 0, 1080)}
<rect x="935" y="380" width="50" height="110" fill="#a81d18" opacity="0.5" filter="url(#bl)"/>
<rect x="935" y="380" width="50" height="110" rx="3" fill="#a81d18"/>
{grass(1080, 300, "#040406", (20, 50))}
''', BL)

# S7 — dawn, ranger finds me
sky7 = sky("sk7", "#3a4656", "#7a8494", "#b8a99a")
scenes["s7"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk7)"/>
{glow(1300, 520, 380, "#ffd9b0", 0.35)}
{forest_row(760, 24, (340, 520), "#4a5260")}
{fog(640, "#dfe2e6", 0.35, 240)}
{forest_row(860, 12, (520, 760), "#262b34", [60, 210, 360, 1560, 1720, 1880])}
<path d="M0 860 C500 840 1400 850 1920 860 L1920 1080 L0 1080Z" fill="#1c2028"/>
{trunk(760, 170, "#1a1d22", "#0c0d10", 0, 880)}
{blaze(728, 300, 64, 140, "#a81d18", 0.3)}
{sitter(745, 885, "#0c0d12")}
{ranger(1160, 900, 520, "#0f1116")}
{fog(900, "#dfe2e6", 0.18, 110)}
{grass(1080, 300, "#0e1014", (20, 50))}
''', sky7)

# S8 — the red paint is still wet
drips = ""
for i in range(9):
    x = 862 + i * 24 + R.randint(-6, 6); L = R.randint(60, 260)
    drips += f'<path d="M{x} 600 L{x} {600 + L} " stroke="#a01812" stroke-width="{R.choice([6, 8, 10])}" stroke-linecap="round"/>'
    drips += f'<circle cx="{x}" cy="{600 + L + 6}" r="8" fill="#b31f17"/>'
scenes["s8"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0a0b0e"/>
{fog(540, "#7a828e", 0.2, 380)}
{trunk(960, 560, "#1b1d22", "#0b0c0e")}
<rect x="680" y="0" width="80" height="1080" fill="#000" opacity="0.35"/>
<rect x="1160" y="0" width="80" height="1080" fill="#000" opacity="0.35"/>
{glow(960, 480, 200, "#c22a22", 0.35)}
<rect x="850" y="320" width="220" height="290" rx="4" fill="#9e1a14"/>
{drips}
<path d="M870 340 L1050 340" stroke="#ff7a6a" stroke-width="6" opacity="0.5" stroke-linecap="round"/>
<path d="M880 360 C920 400 900 480 920 560" stroke="#ff8a7a" stroke-width="5" opacity="0.35" fill="none"/>
<ellipse cx="1000" cy="420" rx="18" ry="40" fill="#ffb0a0" opacity="0.25"/>
''')

for name, s in scenes.items():
    save(name, s)
print("drew", ", ".join(scenes))
