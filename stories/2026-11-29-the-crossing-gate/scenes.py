"""Scenes for The Crossing Gate (a country railroad crossing whose bells ring for a train nobody can see)."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

RED = "#ff2a1c"
WARM = "#ffb54a"
GHOST = "#b9c8e0"

SKY = sky("nsky", "#04050c", "#141a30", "#2c2840") + \
    '<filter id="bb30" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="30"/></filter>' + \
    '<filter id="bb60" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="60"/></filter>' + \
    '<filter id="mb"><feGaussianBlur stdDeviation="14 1"/></filter>'


def rglow(cx, cy, r, color, op=0.6):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="{op}" filter="url(#bb30)"/>'


def moon(cx, cy, r, color="#f1e9d3"):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r * 1.6:.0f}" fill="{color}" opacity="0.10" filter="url(#bb30)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>'
            f'<g fill="#000" opacity="0.07"><circle cx="{cx - r * .27:.0f}" cy="{cy - r * .23:.0f}" r="{r * .24:.0f}"/>'
            f'<circle cx="{cx + r * .27:.0f}" cy="{cy + r * .27:.0f}" r="{r * .16:.0f}"/></g>')


def lamp(x, y, r, on):
    if on:
        return (rglow(x, y, r * 4.5, RED, 0.55) + f'<circle cx="{x}" cy="{y}" r="{r * 1.35:.0f}" fill="#160606"/>'
                f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED}"/><circle cx="{x - r * .25:.0f}" cy="{y - r * .25:.0f}" r="{r * .45:.0f}" fill="#ffc2a8"/>')
    return f'<circle cx="{x}" cy="{y}" r="{r * 1.35:.0f}" fill="#160606"/><circle cx="{x}" cy="{y}" r="{r}" fill="#3a1012"/>'


def signal(x, base, s=1.0, left=False, right=False, gate="up", side=1, arm_len=520, pole="#0a0a10"):
    """Crossing signal: pole, crossbuck, bell, two lamps, and a striped gate arm (up/down)."""
    h = 560 * s
    o = [f'<rect x="{x - 9 * s:.0f}" y="{base - h:.0f}" width="{18 * s:.0f}" height="{h:.0f}" fill="{pole}"/>',
         f'<rect x="{x - 40 * s:.0f}" y="{base - 30 * s:.0f}" width="{80 * s:.0f}" height="{30 * s:.0f}" fill="{pole}"/>']
    # crossbuck
    cy = base - h + 70 * s
    for ang in (32, -32):
        o.append(f'<g transform="rotate({ang} {x} {cy:.0f})"><rect x="{x - 130 * s:.0f}" y="{cy - 15 * s:.0f}" width="{260 * s:.0f}" height="{30 * s:.0f}" fill="#d9d6cc"/>'
                 f'<rect x="{x - 124 * s:.0f}" y="{cy - 10 * s:.0f}" width="{248 * s:.0f}" height="{20 * s:.0f}" fill="none" stroke="#14141a" stroke-width="{2 * s:.1f}"/></g>')
    # bell
    o.append(f'<path d="M{x - 26 * s:.0f} {base - h - 6 * s:.0f} a{26 * s:.0f} {26 * s:.0f} 0 0 1 {52 * s:.0f} 0 Z" fill="#1a1a22"/>')
    # lamp bar
    ly = base - h + 220 * s
    o.append(f'<rect x="{x - 110 * s:.0f}" y="{ly - 6 * s:.0f}" width="{220 * s:.0f}" height="{12 * s:.0f}" fill="{pole}"/>')
    for lx, on in ((x - 80 * s, left), (x + 80 * s, right)):
        o.append(f'<path d="M{lx - 46 * s:.0f} {ly - 46 * s:.0f} a{46 * s:.0f} {46 * s:.0f} 0 0 1 {92 * s:.0f} 0" fill="#07070b"/>')
        o.append(lamp(lx, ly, 30 * s, on))
    # gate
    gy = base - 150 * s
    o.append(f'<rect x="{x - 30 * s:.0f}" y="{gy - 30 * s:.0f}" width="{60 * s:.0f}" height="{60 * s:.0f}" fill="#14141c"/>')
    if gate == "down":
        L = arm_len * s; x0 = x; x1 = x + side * L
        lo, hi = min(x0, x1), max(x0, x1)
        stripes = "".join(f'<rect x="{lo + k * 60 * s:.0f}" y="{gy - 11 * s:.0f}" width="{30 * s:.0f}" height="{22 * s:.0f}" fill="#b81e1a"/>' for k in range(int(L / (60 * s))))
        o.append(f'<rect x="{lo:.0f}" y="{gy - 11 * s:.0f}" width="{L:.0f}" height="{22 * s:.0f}" fill="#e6e2d8"/>{stripes}')
        for k, on in ((0.45, left), (0.8, right)):
            o.append(lamp(x + side * L * k, gy - 22 * s, 9 * s, on))
    else:
        L = arm_len * s * 0.55
        stripes = "".join(f'<rect x="{x + 30 * s:.0f}" y="{gy - L + k * 60 * s:.0f}" width="{22 * s:.0f}" height="{30 * s:.0f}" fill="#b81e1a"/>' for k in range(int(L / (60 * s))))
        o.append(f'<rect x="{x + 30 * s:.0f}" y="{gy - L:.0f}" width="{22 * s:.0f}" height="{L:.0f}" fill="#bdb8ae"/>{stripes}')
    return "".join(o)


def fields(y0, col="#0b0c14"):
    """Rows of dead corn stalks along the horizon."""
    o = [f'<path d="M0 {y0} C400 {y0 - 20} 800 {y0 + 10} 1200 {y0 - 10} C1500 {y0 - 25} 1700 {y0} 1920 {y0 - 8} L1920 {y0 + 60} L0 {y0 + 60}Z" fill="{col}"/>']
    for _ in range(260):
        x = rnd.randint(0, W); hh = rnd.randint(30, 80); lean = rnd.randint(-10, 10)
        o.append(f'<path d="M{x} {y0 + 20} q{lean / 2} {-hh / 2} {lean} {-hh}" stroke="{col}" stroke-width="5" fill="none"/>'
                 f'<path d="M{x + lean / 2:.0f} {y0 + 20 - hh / 2:.0f} l{rnd.choice([-18, 18])} -10" stroke="{col}" stroke-width="3"/>')
    return "".join(o)


def road(vx=960, vy=610, col="#15151e"):
    o = [f'<polygon points="{vx - 10},{vy} {vx + 10},{vy} 1760,{H} 160,{H}" fill="{col}"/>']
    for k in range(8):
        t0 = (k / 8) ** 2; t1 = ((k + 0.45) / 8) ** 2
        y0 = vy + (H - vy) * t0; y1 = vy + (H - vy) * t1
        w0 = 2 + 22 * t0; w1 = 2 + 22 * t1
        o.append(f'<polygon points="{vx - w0 / 2:.0f},{y0:.0f} {vx + w0 / 2:.0f},{y0:.0f} {vx + w1 / 2:.0f},{y1:.0f} {vx - w1 / 2:.0f},{y1:.0f}" fill="#d6a23a" opacity="0.5"/>')
    return "".join(o)


def tracks(y, thick=1.0, col="#2a2630"):
    """Rails crossing horizontally in mild perspective at height y."""
    ties = "".join(f'<rect x="{x}" y="{y - 6 * thick:.0f}" width="{22 * thick:.0f}" height="{44 * thick:.0f}" fill="#120f12"/>' for x in range(-20, W, int(60 * thick)))
    return (f'<rect x="0" y="{y - 14 * thick:.0f}" width="{W}" height="{70 * thick:.0f}" fill="#1c1a22"/>{ties}'
            f'<rect x="0" y="{y:.0f}" width="{W}" height="{6 * thick:.0f}" fill="#77727e"/>'
            f'<rect x="0" y="{y + 28 * thick:.0f}" width="{W}" height="{8 * thick:.0f}" fill="#8a8592"/>')


def windshield(tint="#000", tint_op=0.0):
    """Car interior frame: A-pillars, roof, dashboard, wheel. Drawn on top of an outside view."""
    return (f'<rect width="{W}" height="{H}" fill="{tint}" opacity="{tint_op}"/>'
            '<path d="M0 0 L1920 0 L1920 120 C1500 80 420 80 0 120Z" fill="#050407"/>'
            '<polygon points="0,0 260,0 60,1080 0,1080" fill="#050407"/><polygon points="1920,0 1660,0 1860,1080 1920,1080" fill="#050407"/>'
            '<path d="M0 860 C500 800 1420 800 1920 860 L1920 1080 L0 1080Z" fill="#08070b"/>'
            '<path d="M0 860 C500 800 1420 800 1920 860" stroke="#1d1a22" stroke-width="6" fill="none"/>'
            '<path d="M480 1080 C480 900 640 840 760 840 C880 840 1040 900 1040 1080" stroke="#0e0d12" stroke-width="44" fill="none"/>'
            '<rect x="1220" y="880" width="260" height="70" rx="12" fill="#0e0c12"/><rect x="1240" y="895" width="70" height="40" rx="6" fill="#3a2a12" opacity="0.8"/>'
            '<rect x="1240" y="895" width="70" height="40" rx="6" fill="#ffb54a" opacity="0.25"/>'
            '<rect x="900" y="30" width="200" height="60" rx="14" fill="#0c0b10"/><rect x="910" y="40" width="180" height="40" rx="10" fill="#1a1824"/>')


def crossing_view(left, right, gate="down", extra="", red_op=0.12):
    """Through the windshield: road to the tracks, gates across, signals at both sides."""
    redwash = f'<rect width="{W}" height="{H}" fill="{RED}" opacity="{red_op if (left or right) else 0}"/>'
    return svg(f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>
{stars(70, 420, 0.45)}
{moon(1500, 240, 50, "#e8dfca")}
{fields(560)}
<rect x="0" y="600" width="{W}" height="480" fill="#0f0e16"/>
{road()}
{tracks(690, 1.2)}
<ellipse cx="960" cy="800" rx="520" ry="200" fill="#f4e6c0" opacity="0.10" filter="url(#bb60)"/>
{fog(650, "#a9a3b8", 0.12, 70)}
{signal(620, 770, 0.72, left, right, gate, side=1, arm_len=520)}
{signal(1300, 770, 0.72, right, left, gate, side=-1, arm_len=520)}
{extra}
{redwash}
{windshield()}
''', SKY)


# ---------- S1: the crossing at night, quiet ----------
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>
{stars(150, 520)}
{moon(1620, 200, 60)}
<g stroke="#0a0a10" stroke-width="3" fill="none" opacity="0.8">
<path d="M0 380 C300 410 500 410 760 385"/><path d="M0 400 C300 430 500 430 760 405"/>
<path d="M1160 385 C1420 410 1620 410 1920 380"/><path d="M1160 405 C1420 430 1620 430 1920 400"/>
</g>
<rect x="150" y="360" width="12" height="270" fill="#0a0a10"/><rect x="120" y="370" width="72" height="8" fill="#0a0a10"/>
<rect x="1760" y="360" width="12" height="270" fill="#0a0a10"/><rect x="1730" y="370" width="72" height="8" fill="#0a0a10"/>
{fields(600)}
<rect x="0" y="640" width="{W}" height="440" fill="#100f18"/>
{road(960, 640)}
{tracks(760, 1.4)}
{fog(740, "#b4aec4", 0.16, 90)}
{signal(600, 860, 0.9, gate="up")}
{signal(1320, 860, 0.9, gate="up")}
{grass(1080, 220, "#07070c", (20, 50))}
''', SKY))

# ---------- S2: driving home alone at one a.m. ----------
poles = "".join(f'<rect x="{x}" y="400" width="10" height="260" fill="#08080d"/><rect x="{x - 30}" y="410" width="70" height="7" fill="#08080d"/>' for x in (180, 640, 1100, 1560))
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>
{stars(170, 560)}
{moon(420, 210, 60)}
<path d="M0 425 C230 445 410 445 645 425 C870 445 1060 445 1105 425 C1330 445 1500 445 1565 425 L1920 440" stroke="#08080d" stroke-width="3" fill="none"/>
{poles}
{fields(640, "#0a0b12")}
<rect x="0" y="690" width="{W}" height="390" fill="#0e0d15"/>
<rect x="0" y="740" width="{W}" height="120" fill="#17161f"/>
<g fill="#d6a23a" opacity="0.4">{''.join(f'<rect x="{x}" y="797" width="70" height="6"/>' for x in range(0, W, 160))}</g>
<polygon points="1240,770 1920,700 1920,900 1240,800" fill="#f6e6bc" opacity="0.22" filter="url(#blur30)"/>
<polygon points="1240,775 1920,740 1920,860 1240,795" fill="#fff2cc" opacity="0.18"/>
<g transform="translate(760 0)">
<path d="M0 820 L0 760 C10 740 60 730 120 728 L190 680 C220 660 300 655 360 660 L430 668 C470 672 490 700 500 728 C540 732 560 745 565 770 L565 820Z" fill="#050407"/>
<path d="M205 686 C230 670 290 668 330 670 L340 724 L180 726Z" fill="#1c2030"/>
<path d="M352 672 L420 678 C445 682 458 702 466 724 L360 724Z" fill="#1c2030"/>
<circle cx="120" cy="824" r="42" fill="#030204"/><circle cx="120" cy="824" r="16" fill="#1a1a22"/>
<circle cx="440" cy="824" r="42" fill="#030204"/><circle cx="440" cy="824" r="16" fill="#1a1a22"/>
<rect x="545" y="752" width="22" height="16" rx="4" fill="#fff4d0"/>
<rect x="-2" y="752" width="14" height="16" rx="3" fill="{RED}"/>
{rglow(4, 760, 18, RED, 0.5)}
<rect x="250" y="700" width="40" height="18" rx="6" fill="{WARM}" opacity="0.25"/>
</g>
{rglow(1325, 760, 22, "#fff2cc", 0.6)}
<g transform="translate(1700 0)">{signal(0, 700, 0.3, gate="up")}</g>
{fog(760, "#a9a3b8", 0.1, 80)}
{grass(1080, 260, "#07070c", (16, 40))}
''', SKY))

# ---------- S3/S3b: lights flashing, gate down ----------
save("s3", crossing_view(True, False))
save("s3b", crossing_view(False, True))

# ---------- S4: something invisible rushing past ----------
streaks = "".join(
    f'<rect x="{rnd.randint(-200, W)}" y="{rnd.randint(470, 700)}" width="{rnd.randint(200, 700)}" height="{rnd.choice([3, 4, 6, 8])}" fill="{rnd.choice(["#c9c2d6", "#8f889e", "#e0d8e8"])}" opacity="{rnd.uniform(0.12, 0.4):.2f}" filter="url(#mb)"/>'
    for _ in range(90))
leaves = "".join(f'<ellipse cx="{rnd.randint(300, 1650)}" cy="{rnd.randint(500, 760)}" rx="{rnd.randint(5, 10)}" ry="3" fill="#2a2018" transform="rotate({rnd.randint(-40, 40)} 0 0)"/>' for _ in range(0))
dust = "".join(f'<circle cx="{rnd.randint(300, 1650)}" cy="{rnd.randint(520, 760)}" r="{rnd.choice([2, 3, 4])}" fill="#d8cfc0" opacity="{rnd.uniform(0.2, 0.6):.2f}"/>' for _ in range(120))
save("s4", crossing_view(True, False, extra=f'''
<ellipse cx="960" cy="610" rx="1100" ry="140" fill="#c9c2d6" opacity="0.18" filter="url(#bb60)"/>
{streaks}{dust}{leaves}
''', red_op=0.10))

# ---------- S5: the invisible train stops; a door slides open ----------
def ghost_car(x0, y_top, y_bot, door=True):
    o = [f'<rect x="{x0}" y="{y_top}" width="2600" height="{y_bot - y_top}" rx="30" fill="{GHOST}" opacity="0.07"/>',
         f'<rect x="{x0}" y="{y_top}" width="2600" height="{y_bot - y_top}" rx="30" fill="none" stroke="{GHOST}" stroke-width="4" opacity="0.35"/>',
         f'<path d="M{x0} {y_top + 20} C{x0 + 900} {y_top - 40} {x0 + 1700} {y_top - 40} {x0 + 2600} {y_top + 20}" stroke="{GHOST}" stroke-width="3" fill="none" opacity="0.3"/>']
    for wx in range(x0 + 60, x0 + 2600, 170):
        if door and 830 < wx < 1000:
            continue
        o.append(f'<rect x="{wx}" y="{y_top + 50}" width="110" height="90" rx="12" fill="#04050a" opacity="0.5" stroke="{GHOST}" stroke-width="3" stroke-opacity="0.4"/>')
    o.append(f'<rect x="{x0}" y="{y_bot - 40}" width="2600" height="10" fill="{GHOST}" opacity="0.2"/>')
    return "".join(o)

door = f'''
<rect x="850" y="380" width="200" height="300" fill="#04050a" opacity="0.85"/>
<rect x="850" y="380" width="200" height="300" fill="none" stroke="{GHOST}" stroke-width="5" opacity="0.6"/>
<rect x="1050" y="384" width="140" height="292" fill="{GHOST}" opacity="0.08" stroke="{GHOST}" stroke-width="3" stroke-opacity="0.45"/>
<rect x="870" y="400" width="160" height="280" fill="#d9c9a0" opacity="0.10" filter="url(#blur30)"/>
<polygon points="850,680 1050,680 1120,720 790,720" fill="{GHOST}" opacity="0.10"/>
'''
save("s5", crossing_view(True, False, extra=f'''
<g>{ghost_car(-340, 350, 720)}</g>
{door}
<ellipse cx="960" cy="560" rx="900" ry="220" fill="{GHOST}" opacity="0.06" filter="url(#bb60)"/>
''', red_op=0.10))

# ---------- S6: footprints in the gravel, coming toward the car ----------
def step(x, y, s, flip, op):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate({-8 if flip else 8})" opacity="{op:.2f}">'
            f'<ellipse cx="0" cy="0" rx="24" ry="46" fill="#030203"/><ellipse cx="0" cy="62" rx="20" ry="22" fill="#030203"/></g>')

prints = "".join(step(960 + (-38 if i % 2 else 38) * (0.6 + i * 0.25), 560 + i * 70, 0.45 + i * 0.18, i % 2, 0.35 + i * 0.1) for i in range(6))
gravel = "".join(f'<circle cx="{rnd.randint(0, W)}" cy="{rnd.randint(520, 1080)}" r="{rnd.choice([2, 3, 4, 5])}" fill="{rnd.choice(["#3a3440", "#4a4452", "#2a2530"])}"/>' for _ in range(900))
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="#07060a"/>
<rect x="0" y="0" width="{W}" height="470" fill="#0a0910"/>
{tracks(450, 1.0)}

<rect x="840" y="160" width="240" height="290" fill="#04050a" opacity="0.6" stroke="{GHOST}" stroke-width="3" stroke-opacity="0.35"/>
<rect x="870" y="190" width="180" height="250" fill="#d9c9a0" opacity="0.06" filter="url(#blur30)"/>
<rect x="0" y="520" width="{W}" height="560" fill="#1d1b22"/>
{gravel}
<polygon points="380,1080 1540,1080 1120,520 800,520" fill="#fff0c8" opacity="0.16" filter="url(#blur30)"/>
<polygon points="520,1080 1400,1080 1060,560 860,560" fill="#fff0c8" opacity="0.10"/>
{prints}
<rect width="{W}" height="{H}" fill="{RED}" opacity="0.14"/>
{rglow(300, 260, 120, RED, 0.6)}{rglow(1620, 260, 120, RED, 0.35)}
<path d="M0 1080 L0 980 C500 940 1420 940 1920 980 L1920 1080Z" fill="#050407"/>
<rect x="760" y="990" width="400" height="30" rx="10" fill="#0e0c12"/>
''', SKY))

# ---------- S7: gate up, the road empty ----------
save("s7", crossing_view(False, False, gate="up"))

# ---------- S8/S8b: the back seat, belt buckled across nothing ----------
def back_seat(shadow=False):
    sh = ('<path d="M820 300 C820 240 880 210 940 210 C1000 210 1060 240 1060 300 C1060 340 1040 370 1020 385 '
          'C1100 410 1150 470 1160 560 L1170 700 L710 700 L720 560 C730 470 780 410 860 385 C840 370 820 340 820 300Z" '
          'fill="#000" opacity="0.55" filter="url(#blur8)"/>') if shadow else ''
    return svg(f'''
<rect width="{W}" height="{H}" fill="#060508"/>
<rect x="420" y="70" width="1080" height="240" rx="60" fill="#0d0b14"/>
<rect x="450" y="95" width="1020" height="190" rx="48" fill="url(#rearsky)"/>
{rglow(1160, 230, 60, RED, 0.7)}<circle cx="1160" cy="232" r="9" fill="#ffb3a0"/>
{rglow(1205, 232, 40, RED, 0.25)}
<rect x="450" y="95" width="1020" height="190" rx="48" fill="{RED}" opacity="0.12"/>
<rect x="300" y="300" width="1320" height="420" rx="70" fill="#1b1720"/>
<g fill="#231e29">
<rect x="340" y="320" width="400" height="380" rx="50"/><rect x="760" y="320" width="400" height="380" rx="50"/><rect x="1180" y="320" width="400" height="380" rx="50"/>
</g>
<g fill="#16131b"><rect x="440" y="250" width="200" height="110" rx="40"/><rect x="860" y="250" width="200" height="110" rx="40"/><rect x="1280" y="250" width="200" height="110" rx="40"/></g>
<rect x="260" y="700" width="1400" height="200" rx="60" fill="#211c27"/>
<rect x="290" y="700" width="1340" height="40" rx="20" fill="#2b2533"/>
{sh}
<path d="M1150 330 C1090 420 1000 520 900 640 L850 720" stroke="#0a090d" stroke-width="58" fill="none" stroke-linecap="round"/>
<path d="M1150 330 C1090 420 1000 520 900 640 L850 720" stroke="#2f2a36" stroke-width="44" fill="none" stroke-linecap="round"/>
<path d="M1150 330 C1090 420 1000 520 900 640" stroke="#3c3646" stroke-width="4" fill="none" stroke-dasharray="14 10"/>
<path d="M850 720 L1110 720" stroke="#2f2a36" stroke-width="40" stroke-linecap="round"/>
<rect x="808" y="690" width="96" height="66" rx="12" fill="#5a5560"/><rect x="820" y="702" width="72" height="42" rx="8" fill="#8f8a96"/>
<rect x="840" y="712" width="32" height="22" rx="4" fill="{RED}" opacity="0.9"/>
{rglow(856, 723, 30, RED, 0.5)}
<rect x="1130" y="320" width="50" height="36" rx="8" fill="#121016"/>
<path d="M0 0 L300 0 L300 1080 L0 1080Z" fill="#040306"/><path d="M1920 0 L1620 0 L1620 1080 L1920 1080Z" fill="#040306"/>
<path d="M0 900 L1920 900 L1920 1080 L0 1080Z" fill="#040306"/>
<rect width="{W}" height="{H}" fill="{RED}" opacity="0.05"/>
''', '<linearGradient id="rearsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0c18"/><stop offset="1" stop-color="#241826"/></linearGradient>'
       '<filter id="bb30" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="30"/></filter>')


save("s8", back_seat(False))
save("s8b", back_seat(True))
print("ok")
