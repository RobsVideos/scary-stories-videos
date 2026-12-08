"""Scenes for The Mall Santa."""
import sys, random
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(31)
RED = "#b3202a"
DRED = "#6e1018"
GOLD = "#c9a24a"
WARM = "#ffb54a"
COLD = "#9fb4e8"
BULBS = ["#ff4a4a", "#ffd35a", "#5ad18a", "#5aa8ff", "#ff8a3a"]


def string_lights(y0, sag, on=1.0, x0=-40, x1=1960, n=34):
    out = [f'<path d="M{x0} {y0} Q{(x0 + x1) / 2} {y0 + sag} {x1} {y0}" stroke="#07060b" stroke-width="3" fill="none"/>']
    for k in range(n):
        t = k / (n - 1)
        x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * (x0 + x1) / 2 + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * (y0 + sag) + t * t * y0
        c = BULBS[k % len(BULBS)]
        lit = on if R.random() > 0.15 else on * 0.3
        out.append(f'<ellipse cx="{x:.0f}" cy="{y + 10:.0f}" rx="6" ry="9" fill="{c}" opacity="{0.25 + 0.75 * lit:.2f}"/>')
        if lit > 0.3:
            out.append(f'<circle cx="{x:.0f}" cy="{y + 10:.0f}" r="20" fill="{c}" opacity="{0.35 * lit:.2f}" filter="url(#blur8)"/>')
    return "".join(out)


def tree(cx, base, h=520, lit=1.0):
    w = h * 0.42
    tiers = ""
    for k in range(4):
        top = base - h + k * h * 0.2
        bot = base - h * 0.62 + k * h * 0.2
        ww = w * (0.45 + k * 0.2)
        tiers += f'<path d="M{cx} {top:.0f} L{cx + ww:.0f} {bot:.0f} Q{cx} {bot + 30:.0f} {cx - ww:.0f} {bot:.0f} Z" fill="#0d2a1e"/>'
    lights = ""
    for _ in range(46):
        yy = R.uniform(base - h * 0.85, base - 40)
        frac = (yy - (base - h)) / h
        xx = cx + R.uniform(-1, 1) * w * frac * 0.95
        c = R.choice(BULBS)
        lights += f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="5" fill="{c}" opacity="{0.2 + 0.8 * lit:.2f}"/>'
        if lit > 0.2:
            lights += f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="14" fill="{c}" opacity="{0.35 * lit:.2f}" filter="url(#blur8)"/>'
    star = (f'<polygon points="{cx},{base - h - 40} {cx + 12},{base - h - 10} {cx + 40},{base - h - 8} {cx + 16},{base - h + 10} '
            f'{cx + 26},{base - h + 40} {cx},{base - h + 22} {cx - 26},{base - h + 40} {cx - 16},{base - h + 10} {cx - 40},{base - h - 8} {cx - 12},{base - h - 10}" '
            f'fill="#ffd35a" opacity="{0.3 + 0.7 * lit:.2f}"/>' + (glow(cx, base - h, 60, "#ffd35a", 0.5 * lit) if lit > 0.2 else ""))
    return (f'<rect x="{cx - 18}" y="{base - 40}" width="36" height="40" fill="#1a0f0a"/>{tiers}{lights}{star}')


def gift(x, y, w, h, c, rib="#e9d9a0"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/><rect x="{x + w / 2 - 5}" y="{y}" width="10" height="{h}" fill="{rib}" opacity="0.8"/>'
            f'<rect x="{x}" y="{y + h / 2 - 5}" width="{w}" height="10" fill="{rib}" opacity="0.8"/>'
            f'<path d="M{x + w / 2} {y} q-24 -26 -30 -4 q10 10 30 4 q24 -26 30 -4 q-10 10 -30 4" fill="{rib}" opacity="0.85"/>')


def throne(cx, base, s=1.0, light=1.0):
    """Big red velvet Santa chair, front view; seat top at base-200*s."""
    def X(d): return cx + d * s
    def Y(d): return base - d * s
    return (f'<path d="M{X(-170)} {Y(0)} L{X(-170)} {Y(380)} C{X(-170)} {Y(520)} {X(-90)} {Y(560)} {X(0)} {Y(590)} '
            f'C{X(90)} {Y(560)} {X(170)} {Y(520)} {X(170)} {Y(380)} L{X(170)} {Y(0)} Z" fill="{GOLD}" opacity="{0.55 + 0.45 * light:.2f}"/>'
            f'<path d="M{X(-145)} {Y(200)} L{X(-145)} {Y(380)} C{X(-145)} {Y(495)} {X(-80)} {Y(530)} {X(0)} {Y(555)} '
            f'C{X(80)} {Y(530)} {X(145)} {Y(495)} {X(145)} {Y(380)} L{X(145)} {Y(200)} Z" fill="{RED}"/>'
            f'<g fill="{DRED}" opacity="0.8"><circle cx="{X(-60)}" cy="{Y(420)}" r="{7 * s}"/><circle cx="{X(60)}" cy="{Y(420)}" r="{7 * s}"/>'
            f'<circle cx="{X(0)}" cy="{Y(470)}" r="{7 * s}"/><circle cx="{X(-60)}" cy="{Y(300)}" r="{7 * s}"/><circle cx="{X(60)}" cy="{Y(300)}" r="{7 * s}"/><circle cx="{X(0)}" cy="{Y(360)}" r="{7 * s}"/></g>'
            f'<rect x="{X(-215)}" y="{Y(270)}" width="{80 * s}" height="{40 * s}" rx="{18 * s}" fill="{GOLD}"/>'
            f'<rect x="{X(135)}" y="{Y(270)}" width="{80 * s}" height="{40 * s}" rx="{18 * s}" fill="{GOLD}"/>'
            f'<rect x="{X(-200)}" y="{Y(232)}" width="{50 * s}" height="{232 * s}" fill="#8f7232"/>'
            f'<rect x="{X(150)}" y="{Y(232)}" width="{50 * s}" height="{232 * s}" fill="#8f7232"/>'
            f'<rect x="{X(-160)}" y="{Y(210)}" width="{320 * s}" height="{60 * s}" rx="{14 * s}" fill="#d12d36"/>'
            f'<rect x="{X(-160)}" y="{Y(150)}" width="{320 * s}" height="{150 * s}" fill="{DRED}"/>'
            f'<path d="M{X(-160)} {Y(150)} q{20 * s} {-20 * s} {40 * s} 0 q{20 * s} {-20 * s} {40 * s} 0 q{20 * s} {-20 * s} {40 * s} 0 q{20 * s} {-20 * s} {40 * s} 0 '
            f'q{20 * s} {-20 * s} {40 * s} 0 q{20 * s} {-20 * s} {40 * s} 0 q{20 * s} {-20 * s} {40 * s} 0 q{20 * s} {-20 * s} {40 * s} 0" stroke="{GOLD}" stroke-width="{5 * s}" fill="none"/>')


def stanchion(x, base, h=150):
    return (f'<rect x="{x - 5}" y="{base - h}" width="10" height="{h}" fill="{GOLD}"/><circle cx="{x}" cy="{base - h}" r="12" fill="{GOLD}"/>'
            f'<ellipse cx="{x}" cy="{base}" rx="34" ry="9" fill="#8f7232"/>')


def rope(x1, x2, y, sag=50):
    return f'<path d="M{x1} {y} Q{(x1 + x2) / 2} {y + sag} {x2} {y}" stroke="#7a0f1d" stroke-width="16" fill="none" stroke-linecap="round"/>'


def girl(cx, base, h=230, skin="#0a0810", coat=None, face=False, back=False, creepy=False):
    """A small girl silhouette in a little dress, red ribbon in her hair."""
    s = h / 230
    def P(dx, dy): return f"{cx + dx * s:.0f} {base - dy * s:.0f}"
    body = skin if coat is None else coat
    out = (f'<g fill="{skin}">'
           f'<rect x="{cx - 14 * s:.0f}" y="{base - 60 * s:.0f}" width="{9 * s:.0f}" height="{60 * s:.0f}"/>'
           f'<rect x="{cx + 5 * s:.0f}" y="{base - 60 * s:.0f}" width="{9 * s:.0f}" height="{60 * s:.0f}"/>'
           f'<ellipse cx="{cx - 11 * s:.0f}" cy="{base - 2 * s:.0f}" rx="{11 * s:.0f}" ry="{5 * s:.0f}"/>'
           f'<ellipse cx="{cx + 11 * s:.0f}" cy="{base - 2 * s:.0f}" rx="{11 * s:.0f}" ry="{5 * s:.0f}"/></g>'
           f'<path d="M{P(-18, 160)} C{P(-30, 120)} {P(-46, 80)} {P(-50, 56)} L{P(50, 56)} C{P(46, 80)} {P(30, 120)} {P(18, 160)} Z" fill="{body}"/>'
           f'<path d="M{P(-17, 150)} L{P(-28, 92)}" stroke="{body}" stroke-width="{10 * s:.0f}" stroke-linecap="round"/>'
           f'<path d="M{P(17, 150)} L{P(28, 92)}" stroke="{body}" stroke-width="{10 * s:.0f}" stroke-linecap="round"/>'
           f'<rect x="{cx - 6 * s:.0f}" y="{base - 172 * s:.0f}" width="{12 * s:.0f}" height="{16 * s:.0f}" fill="{skin}"/>'
           f'<path d="M{P(-26, 200)} C{P(-30, 170)} {P(-28, 140)} {P(-22, 132)} L{P(22, 132)} C{P(28, 140)} {P(30, 170)} {P(26, 200)} Z" fill="#050407"/>'
           f'<ellipse cx="{cx}" cy="{base - 196 * s:.0f}" rx="{25 * s:.0f}" ry="{28 * s:.0f}" fill="{skin if not back else "#050407"}"/>'
           f'<path d="M{P(-26, 200)} C{P(-26, 232)} {P(26, 232)} {P(26, 200)} C{P(12, 216)} {P(-12, 216)} {P(-26, 200)} Z" fill="#050407"/>'
           f'<path d="M{P(8, 222)} l{-16 * s:.0f} {-10 * s:.0f} l0 {22 * s:.0f} Z M{P(8, 222)} l{16 * s:.0f} {-10 * s:.0f} l0 {22 * s:.0f} Z" fill="#d1202c"/>'
           f'<circle cx="{cx + 8 * s:.0f}" cy="{base - 222 * s:.0f}" r="{4 * s:.0f}" fill="#8e101a"/>')
    if creepy:
        out += (f'<ellipse cx="{cx - 10 * s:.0f}" cy="{base - 199 * s:.0f}" rx="{7 * s:.1f}" ry="{9 * s:.1f}" fill="#000"/>'
                f'<ellipse cx="{cx + 10 * s:.0f}" cy="{base - 199 * s:.0f}" rx="{7 * s:.1f}" ry="{9 * s:.1f}" fill="#000"/>'
                f'<ellipse cx="{cx}" cy="{base - 181 * s:.0f}" rx="{4 * s:.1f}" ry="{3 * s:.1f}" fill="#1a1216"/>'
                f'<ellipse cx="{cx}" cy="{base - 196 * s:.0f}" rx="{25 * s:.0f}" ry="{28 * s:.0f}" fill="#2a3a5a" opacity="0.18"/>')
    elif face:
        out += (f'<ellipse cx="{cx - 9 * s:.0f}" cy="{base - 198 * s:.0f}" rx="{5 * s:.1f}" ry="{6 * s:.1f}" fill="#000"/>'
                f'<ellipse cx="{cx + 9 * s:.0f}" cy="{base - 198 * s:.0f}" rx="{5 * s:.1f}" ry="{6 * s:.1f}" fill="#000"/>'
                f'<path d="M{P(-8, 182)} Q{P(0, 176)} {P(8, 182)}" stroke="#3a2c30" stroke-width="{2 * s:.1f}" fill="none"/>')
    return out


def mall_room(dark=0.0, extra_front="", girl_at=None):
    """Santa's village in the centre court; dark=0 open, dark=1 after closing."""
    lit = 1.0 - dark
    shops = ""
    for k, x in enumerate(range(-40, 1960, 330)):
        shut = dark > 0.5 or k in (0, 5)
        fill = "#16131f" if shut else "#3a2a2c"
        shops += f'<rect x="{x}" y="220" width="290" height="300" fill="#0c0b13"/><rect x="{x + 15}" y="250" width="260" height="260" fill="{fill}"/>'
        if shut:
            shops += "".join(f'<line x1="{x + 15}" y1="{y}" x2="{x + 275}" y2="{y}" stroke="#0b0a11" stroke-width="3"/>' for y in range(262, 510, 16))
        else:
            shops += f'<rect x="{x + 15}" y="250" width="260" height="260" fill="{WARM}" opacity="{0.18 * lit:.2f}"/>'
        shops += f'<rect x="{x + 60}" y="228" width="170" height="16" rx="4" fill="#2a2636" opacity="0.8"/>'
    spot = (f'<polygon points="900,0 1020,0 1260,900 660,900" fill="#fff3d6" opacity="{0.08 * lit + 0.02:.2f}" filter="url(#blur30)"/>' if lit > 0 else "")
    floor_shine = f'<ellipse cx="960" cy="930" rx="520" ry="60" fill="{RED}" opacity="{0.15 * lit + 0.05:.2f}" filter="url(#blur30)"/>'
    snow = "".join(f'<ellipse cx="{x}" cy="{800 + R.randint(-6, 6)}" rx="{R.randint(60, 120)}" ry="{R.randint(18, 30)}" fill="#cfd6e8" opacity="{0.35 + 0.4 * lit:.2f}"/>' for x in range(560, 1400, 90))
    canes = "".join(f'<path d="M{x} 800 L{x} 650 Q{x} 615 {x + 30} 615 Q{x + 60} 615 {x + 60} 645" stroke="#e8e2dc" stroke-width="14" fill="none" stroke-linecap="round"/>'
                    f'<path d="M{x} 800 L{x} 650 Q{x} 615 {x + 30} 615 Q{x + 60} 615 {x + 60} 645" stroke="{RED}" stroke-width="14" fill="none" stroke-dasharray="12 14" stroke-linecap="butt"/>'
                    for x in (560, 1300))
    g = girl(girl_at[0], girl_at[1], girl_at[2]) if girl_at else ""
    return f'''
<rect width="{W}" height="{H}" fill="#0b0a14"/>
<rect width="{W}" height="220" fill="#07060c"/>
{shops}
<rect x="0" y="520" width="{W}" height="40" fill="#09080f"/>
<rect x="0" y="560" width="{W}" height="520" fill="url(#mallfloor)"/>
<g stroke="#1b1826" stroke-width="2" opacity="0.6">{"".join(f'<line x1="960" y1="560" x2="{x}" y2="1080"/>' for x in range(-1200, 3200, 260))}</g>
{string_lights(60, 120, lit)}{string_lights(140, 90, lit, -100, 2020, 30)}
{spot}
<path d="M520 840 L560 760 L1360 760 L1400 840 Z" fill="#2a1e24"/>
<rect x="520" y="840" width="880" height="34" fill="#170f14"/>
{snow}
{tree(640, 790, 470, lit)}
{tree(1290, 790, 420, lit)}
{throne(960, 800, 0.95, lit)}
{gift(780, 730, 80, 70, "#2b5a8a")}{gift(1080, 740, 90, 60, "#3d7a4a")}{gift(1170, 712, 60, 88, "#8a2b55")}{gift(700, 752, 60, 48, "#a8742a")}
{canes}
{floor_shine}
{stanchion(560, 1000)}{stanchion(960, 1010)}{stanchion(1360, 1000)}
{rope(560, 960, 864)}{rope(960, 1360, 864)}
{g}
{extra_front}
<rect width="{W}" height="{H}" fill="#04030a" opacity="{0.42 * dark:.2f}"/>
'''


MALL_DEFS = '''<linearGradient id="mallfloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151320"/><stop offset="1" stop-color="#22202f"/></linearGradient>'''

# S1 — Santa's village, open
scenes = {}
scenes["s1"] = svg(mall_room(0.0), MALL_DEFS)

# S2 — the suit on a hook, the old Santa's note
scenes["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="#120e12"/>
<rect x="0" y="0" width="{W}" height="840" fill="url(#bwall)"/>
<g stroke="#0d0a0d" stroke-width="3" opacity="0.6">{"".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(60, 840, 70))}</g>
<rect x="0" y="840" width="{W}" height="240" fill="#0d0a0c"/>
<line x1="960" y1="0" x2="960" y2="120" stroke="#050405" stroke-width="4"/>
<path d="M940 120 h40 v30 h-40z" fill="#1a1416"/>
<ellipse cx="960" cy="172" rx="24" ry="30" fill="#ffe2a8"/>
{glow(960, 172, 120, WARM, 0.55)}
<polygon points="960,170 520,1080 1400,1080" fill="{WARM}" opacity="0.05"/>
<rect x="900" y="250" width="120" height="16" fill="#2a2024"/>
<circle cx="960" cy="258" r="9" fill="#6d5a4a"/>
<path d="M960 262 q0 24 -16 30" stroke="#8a8a90" stroke-width="5" fill="none"/>
<path d="M960 296 L800 360 L1120 360 Z" fill="none" stroke="#6d6a70" stroke-width="6"/>
<path d="M820 360 C790 420 770 560 780 720 L1140 720 C1150 560 1130 420 1100 360 Q960 330 820 360Z" fill="{RED}"/>
<path d="M820 360 C790 420 770 560 780 720 L840 720 C830 560 840 420 860 360 Z" fill="{DRED}" opacity="0.7"/>
<path d="M940 360 L960 720 L980 360 Z" fill="#e8e2dc" opacity="0.9"/>
<rect x="780" y="580" width="360" height="40" fill="#0a0809"/>
<rect x="935" y="576" width="50" height="48" fill="none" stroke="{GOLD}" stroke-width="6"/>
<rect x="780" y="700" width="360" height="30" rx="8" fill="#e8e2dc"/>
<path d="M820 360 C770 380 740 460 730 560 L770 600 C780 500 800 430 830 400Z" fill="{RED}"/>
<path d="M1100 360 C1150 380 1180 460 1190 560 L1150 600 C1140 500 1120 430 1090 400Z" fill="{RED}"/>
<path d="M880 200 C900 120 1010 120 1050 180 C1090 210 1110 240 1130 280 L1110 300 C1080 270 1060 250 1040 240 L880 250 Z" fill="{RED}" transform="translate(-40 -10)"/>
<circle cx="1100" cy="300" r="20" fill="#e8e2dc" transform="translate(-40 -10)"/>
<rect x="830" y="236" width="190" height="26" rx="12" fill="#e8e2dc" transform="translate(-40 -10)"/>
<g transform="rotate(-6 1040 470)">
<rect x="975" y="420" width="140" height="100" fill="#e6dcc2"/>
<rect x="975" y="420" width="140" height="100" fill="{WARM}" opacity="0.12"/>
<circle cx="1045" cy="428" r="6" fill="#7a1a1a"/>
<text x="1045" y="465" text-anchor="middle" font-family="{SERIF}" font-size="24" fill="#2a1a14">NEVER</text>
<text x="1045" y="498" text-anchor="middle" font-family="{SERIF}" font-size="24" fill="#2a1a14">ASK.</text>
</g>
<g fill="#050405">
<path d="M860 840 L860 760 Q860 740 880 740 L930 740 L930 820 L990 830 L990 850 L860 850Z"/>
<path d="M1000 840 L1000 760 Q1000 740 1020 740 L1070 740 L1070 820 L1130 830 L1130 850 L1000 850Z"/>
</g>
{fog(900, "#8a7f8f", 0.08, 70)}
''', '''<linearGradient id="bwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0a0c"/><stop offset="1" stop-color="#241a1e"/></linearGradient>''')

# S3 — after closing; a girl at the velvet rope
scenes["s3"] = svg(mall_room(0.85, girl_at=(960, 850, 300)) +
                   glow(960, 830, 160, COLD, 0.10) +
                   '<g fill="#cfd8ec" opacity="0.55"><ellipse cx="942" cy="852" rx="9" ry="3"/><ellipse cx="980" cy="851" rx="8" ry="3"/></g>', MALL_DEFS)


# Santa, seated, front view
def santa(cx, base, s=1.0, flash=0.0):
    def X(d): return cx + d * s
    def Y(d): return base - d * s
    return (f'<path d="M{X(-150)} {Y(0)} L{X(-130)} {Y(110)} L{X(130)} {Y(110)} L{X(150)} {Y(0)} Z" fill="#0a0708"/>'  # boots/legs
            f'<path d="M{X(-170)} {Y(130)} C{X(-180)} {Y(260)} {X(-170)} {Y(380)} {X(-110)} {Y(430)} L{X(110)} {Y(430)} C{X(170)} {Y(380)} {X(180)} {Y(260)} {X(170)} {Y(130)} Z" fill="{RED}"/>'
            f'<path d="M{X(-180)} {Y(150)} L{X(180)} {Y(150)} L{X(170)} {Y(100)} L{X(-170)} {Y(100)} Z" fill="#8e1820"/>'
            f'<rect x="{X(-172)}" y="{Y(260)}" width="{344 * s}" height="{34 * s}" fill="#0a0708"/>'
            f'<rect x="{X(-22)}" y="{Y(264)}" width="{44 * s}" height="{42 * s}" fill="none" stroke="{GOLD}" stroke-width="{6 * s}"/>'
            f'<path d="M{X(-110)} {Y(420)} C{X(-200)} {Y(380)} {X(-220)} {Y(260)} {X(-200)} {Y(200)} L{X(-160)} {Y(200)} C{X(-170)} {Y(270)} {X(-150)} {Y(340)} {X(-100)} {Y(370)} Z" fill="#a01c25"/>'
            f'<path d="M{X(110)} {Y(420)} C{X(200)} {Y(380)} {X(220)} {Y(260)} {X(200)} {Y(200)} L{X(160)} {Y(200)} C{X(170)} {Y(270)} {X(150)} {Y(340)} {X(100)} {Y(370)} Z" fill="#a01c25"/>'
            f'<ellipse cx="{X(-180)}" cy="{Y(195)}" rx="{30 * s}" ry="{22 * s}" fill="#e8e2dc"/><ellipse cx="{X(180)}" cy="{Y(195)}" rx="{30 * s}" ry="{22 * s}" fill="#e8e2dc"/>'
            f'<ellipse cx="{X(0)}" cy="{Y(500)}" rx="{62 * s}" ry="{70 * s}" fill="#d9a88c"/>'
            f'<path d="M{X(-72)} {Y(500)} C{X(-90)} {Y(400)} {X(-60)} {Y(320)} {X(0)} {Y(300)} C{X(60)} {Y(320)} {X(90)} {Y(400)} {X(72)} {Y(500)} '
            f'C{X(50)} {Y(470)} {X(20)} {Y(470)} {X(0)} {Y(480)} C{X(-20)} {Y(470)} {X(-50)} {Y(470)} {X(-72)} {Y(500)} Z" fill="#ece6e0"/>'
            f'<path d="M{X(-40)} {Y(490)} q{20 * s} {12 * s} {40 * s} 0 q{20 * s} {12 * s} {40 * s} 0" stroke="#ece6e0" stroke-width="{16 * s}" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{X(-24)}" cy="{Y(520)}" r="{6 * s}" fill="#1a1012"/><circle cx="{X(24)}" cy="{Y(520)}" r="{6 * s}" fill="#1a1012"/>'
            f'<path d="M{X(-40)} {Y(538)} q{14 * s} {-8 * s} {28 * s} 0 M{X(12)} {Y(538)} q{14 * s} {-8 * s} {28 * s} 0" stroke="#ece6e0" stroke-width="{7 * s}" fill="none"/>'
            f'<path d="M{X(-70)} {Y(560)} C{X(-60)} {Y(640)} {X(40)} {Y(680)} {X(110)} {Y(640)} C{X(140)} {Y(620)} {X(160)} {Y(580)} {X(170)} {Y(540)} L{X(140)} {Y(530)} C{X(110)} {Y(580)} {X(80)} {Y(590)} {X(70)} {Y(560)} Z" fill="{RED}"/>'
            f'<circle cx="{X(160)}" cy="{Y(525)}" r="{22 * s}" fill="#ece6e0"/>'
            f'<rect x="{X(-80)}" y="{Y(578)}" width="{160 * s}" height="{30 * s}" rx="{14 * s}" fill="#ece6e0"/>')


# S4 — the photo: Santa with the girl on his knee, flash
scenes["s4"] = svg(f'''
<rect width="{W}" height="{H}" fill="#08070d"/>
{string_lights(40, 80, 0.25)}
{tree(560, 860, 560, 0.25)}{tree(1360, 860, 520, 0.25)}
{throne(960, 900, 1.25, 0.4)}
{santa(960, 880, 1.0)}
{girl(1050, 708, 250, skin="#cdd3e2", coat="#2a3346", face=True)}
<rect width="{W}" height="{H}" fill="#ffffff" opacity="0.10"/>
{glow(960, 560, 520, "#ffffff", 0.18)}
<rect x="0" y="880" width="{W}" height="200" fill="#0b0a12"/>
<path d="M560 920 Q960 980 1360 920" stroke="#7a0f1d" stroke-width="16" fill="none"/>
''', "")

# S5 — close: her cold breath, Santa's beard edge
mist = "".join(f'<path d="M{1020 - k * 50} {395 - k * 4} q-30 -30 -60 0 q-30 30 -60 0" stroke="#dfe6f5" stroke-width="{14 - k * 2}" fill="none" opacity="{0.35 - k * 0.05:.2f}" filter="url(#blur8)"/>' for k in range(5))
scenes["s5"] = svg(f'''
<rect width="{W}" height="{H}" fill="#06050b"/>
{glow(1100, 520, 380, COLD, 0.10)}
<path d="M520 0 C640 200 600 420 660 640 C700 820 640 980 600 1080 L0 1080 L0 0 Z" fill="#ece6e0" opacity="0.85"/>
<path d="M520 0 C640 200 600 420 660 640 C700 820 640 980 600 1080" stroke="#c9c2bc" stroke-width="20" fill="none" opacity="0.6"/>
{"".join(f'<path d="M{560 + R.randint(-60, 60)} {y} q30 40 0 80" stroke="#bdb5ae" stroke-width="5" fill="none" opacity="0.6"/>' for y in range(40, 1040, 70))}
<path d="M0 0 L460 0 C540 200 520 500 560 1080 L0 1080 Z" fill="{RED}" opacity="0.0"/>
<g transform="translate(1080 1100) scale(3.4)">
{girl(0, 0, 260, skin="#c4cadb", coat="#1c2333", creepy=True)}
</g>
{mist}
<circle cx="1050" cy="315" r="4" fill="#ffffff" opacity="0.8"/><circle cx="1128" cy="315" r="4" fill="#ffffff" opacity="0.8"/>
{fog(1000, "#8e96b8", 0.10, 90)}
''', "")

# S6 — she walks off into the dark between the stores
gates = ""
for k in range(5):
    t = k / 5
    xl, xr = 0 + t * 700, 1920 - t * 700
    top, bot = 120 + t * 260, 1020 - t * 400
    w = 140 * (1 - t) + 20
    gates += (f'<polygon points="{xl:.0f},{top:.0f} {xl + w:.0f},{top + 30 * (1 - t) + 10:.0f} {xl + w:.0f},{bot - 20 * (1 - t) - 5:.0f} {xl:.0f},{bot:.0f}" fill="#16131f"/>'
              f'<polygon points="{xr:.0f},{top:.0f} {xr - w:.0f},{top + 30 * (1 - t) + 10:.0f} {xr - w:.0f},{bot - 20 * (1 - t) - 5:.0f} {xr:.0f},{bot:.0f}" fill="#16131f"/>')
    gates += "".join(f'<line x1="{xl:.0f}" y1="{top + (bot - top) * j / 12:.0f}" x2="{xl + w:.0f}" y2="{top + (bot - top) * j / 12 + 6:.0f}" stroke="#0c0a12" stroke-width="2"/>'
                     f'<line x1="{xr:.0f}" y1="{top + (bot - top) * j / 12:.0f}" x2="{xr - w:.0f}" y2="{top + (bot - top) * j / 12 + 6:.0f}" stroke="#0c0a12" stroke-width="2"/>' for j in range(1, 12))
puddles = "".join(f'<ellipse cx="{960 + (12 if j % 2 else -12) * (1 - j / 8):.0f}" cy="{1040 - j * 52:.0f}" rx="{14 - j:.0f}" ry="{5 - j * 0.4:.1f}" fill="#b9c6e6" opacity="{0.55 - j * 0.05:.2f}"/>' for j in range(8))
scenes["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#07060c"/>
<polygon points="0,0 1920,0 1220,380 700,380" fill="#050409"/>
<polygon points="0,1080 700,620 1220,620 1920,1080" fill="#14121d"/>
<polygon points="0,0 700,380 700,620 0,1080" fill="#0d0b15"/>
<polygon points="1920,0 1220,380 1220,620 1920,1080" fill="#0d0b15"/>
{gates}
<rect x="700" y="380" width="520" height="240" fill="#020205"/>
{"".join(f'<rect x="{960 - 30 + k * 0}" y="{20 + k * 70}" width="60" height="10" fill="#cfd8ec" opacity="{0.05 + 0.02 * k:.2f}"/>' for k in range(1, 5))}
<rect x="1155" y="400" width="44" height="18" fill="#2b8a4a" opacity="0.7"/>
{glow(1177, 409, 40, "#2b8a4a", 0.4)}
<polygon points="860,1080 940,620 980,620 1060,1080" fill="#b9c6e6" opacity="0.04"/>
{puddles}
{glow(965, 620, 150, COLD, 0.16)}
{girl(965, 780, 230, back=True, skin="#030207")}
{fog(640, "#8e96b8", 0.10, 70)}
''', "")

# S7 — the camera's memory card, laptop in the dark office
thumbs = ""
for r in range(3):
    for c in range(4):
        x, y = 770 + c * 96, 380 + r * 70
        hl = (r, c) == (2, 3)
        thumbs += f'<rect x="{x}" y="{y}" width="84" height="58" fill="{"#d9dfee" if hl else "#3a4258"}"/>'
        thumbs += f'<rect x="{x + 30}" y="{y + 12}" width="26" height="40" rx="6" fill="{RED}" opacity="{0.9 if hl else 0.5}"/>'
        if hl:
            thumbs += f'<rect x="{x - 5}" y="{y - 5}" width="94" height="68" fill="none" stroke="#ff4a4a" stroke-width="4"/>'
scenes["s7"] = svg(f'''
<rect width="{W}" height="{H}" fill="#07060b"/>
{glow(960, 470, 420, COLD, 0.22)}
<polygon points="740,320 1180,320 1200,620 720,620" fill="#0d0c12"/>
<rect x="745" y="335" width="430" height="270" fill="#1b2232"/>
<rect x="745" y="335" width="430" height="270" fill="{COLD}" opacity="0.15"/>
{thumbs}
<polygon points="700,620 1220,620 1320,700 600,700" fill="#14131b"/>
<polygon points="770,640 1150,640 1190,680 730,680" fill="#0b0a10"/>
<polygon points="600,700 1320,700 1920,1080 0,1080" fill="#1a1412"/>
<polygon points="700,700 1220,700 1500,1080 420,1080" fill="{COLD}" opacity="0.06"/>
<g transform="translate(1260 800) rotate(-14)">
<rect x="0" y="0" width="80" height="100" rx="6" fill="#2a2a34"/><rect x="0" y="0" width="80" height="100" rx="6" fill="none" stroke="#4a4a58" stroke-width="3"/>
{"".join(f'<rect x="{10 + k * 14}" y="76" width="8" height="18" fill="{GOLD}"/>' for k in range(5))}
<rect x="12" y="14" width="56" height="34" fill="#3c3c4a"/>
</g>
<g transform="translate(470 760) rotate(10)" fill="#0a0910">
<rect x="0" y="0" width="230" height="140" rx="20"/><circle cx="150" cy="70" r="50" fill="#14131b"/><circle cx="150" cy="70" r="30" fill="#05050a"/><circle cx="140" cy="60" r="8" fill="{COLD}" opacity="0.4"/>
<rect x="20" y="-20" width="60" height="24" rx="6"/>
</g>
{fog(1000, "#8e96b8", 0.06, 80)}
''', "")


# S8 / S8b — the last photo
def photo(doll=False):
    inner = (f'<rect x="700" y="230" width="520" height="560" fill="#1a1016"/>'
             f'<rect x="700" y="230" width="520" height="560" fill="#ffffff" opacity="0.05"/>'
             f'<g clip-path="url(#ph)">'
             f'{glow(960, 470, 300, "#ffffff", 0.12)}'
             f'{throne(960, 800, 0.82, 0.8)}'
             f'{girl(960, 708, 300, skin="#cdd3e2", coat="#2a3346", face=not doll, creepy=doll)}')
    if doll:
        # a tiny limp Santa sitting on her knee, like a doll
        d = (f'<g transform="translate(985 640) scale(1.7)">'
             f'<path d="M-26 0 C-30 -30 -26 -52 -16 -60 L16 -60 C26 -52 30 -30 26 0 Z" fill="{RED}"/>'
             f'<rect x="-27" y="-30" width="54" height="7" fill="#0a0708"/>'
             f'<path d="M-24 0 L-30 30 L-18 32 L-12 2 Z M24 0 L30 30 L18 32 L12 2 Z" fill="#0a0708"/>'
             f'<path d="M-20 -50 L-34 -14 M20 -50 L34 -14" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>'
             f'<ellipse cx="0" cy="-74" rx="15" ry="16" fill="#d9a88c"/>'
             f'<path d="M-16 -74 C-18 -54 -8 -44 0 -42 C8 -44 18 -54 16 -74 C8 -66 -8 -66 -16 -74Z" fill="#ece6e0"/>'
             f'<circle cx="-6" cy="-78" r="2.6" fill="#000"/><circle cx="6" cy="-78" r="2.6" fill="#000"/>'
             f'<path d="M-16 -86 C-12 -104 10 -110 22 -96 L30 -82 L16 -86 Z" fill="{RED}"/><circle cx="30" cy="-82" r="5" fill="#ece6e0"/>'
             f'<rect x="-18" y="-90" width="34" height="7" rx="3" fill="#ece6e0"/>'
             f'</g>'
             f'<path d="M930 560 C950 600 975 590 1010 575" stroke="#cdd3e2" stroke-width="10" fill="none" stroke-linecap="round"/>')
        inner += d
    inner += '</g>'
    return f'''
<rect width="{W}" height="{H}" fill="#0a0809"/>
<rect x="0" y="0" width="{W}" height="{H}" fill="url(#desk)"/>
{glow(960, 520, 520, WARM, 0.10)}
<g transform="rotate(-3 960 540)">
<rect x="668" y="200" width="584" height="720" fill="#000" opacity="0.5" filter="url(#blur30)"/>
<rect x="660" y="190" width="600" height="720" fill="#e4dccb"/>
{inner}
<rect x="700" y="230" width="520" height="560" fill="none" stroke="#bfb6a2" stroke-width="2"/>
<text x="960" y="865" text-anchor="middle" font-family="{SERIF}" font-size="30" fill="#4a3a30" letter-spacing="3">DEC 2025</text>
</g>
'''


PH_DEFS = '''<clipPath id="ph"><rect x="700" y="230" width="520" height="560"/></clipPath>
<linearGradient id="desk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a110c"/><stop offset="1" stop-color="#0a0605"/></linearGradient>'''
scenes["s8"] = svg(photo(False), PH_DEFS)
scenes["s8b"] = svg(photo(True), PH_DEFS)

for k, v in scenes.items():
    save(k, v)
print("ok", list(scenes))
