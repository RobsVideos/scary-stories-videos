"""Scenes for The Snow Angel."""
import sys, random
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(41)
scenes = {}

SNOWSKY = sky("snowsky", "#04060e", "#141c33", "#2b3756")
DAWNSKY = sky("dawnsky", "#0a0f1d", "#2a3454", "#6b6f8a")


def pine(x, base, h, col, snow=None):
    w = h * 0.42
    out = f'<rect x="{x - h * .025:.0f}" y="{base - h * .2:.0f}" width="{h * .05:.0f}" height="{h * .2:.0f}" fill="{col}"/>'
    for i in range(5):
        t = i / 5
        top = base - h * (0.38 + 0.62 * (i + 1) / 5)
        bot = base - h * (0.12 + 0.62 * t)
        ww = w * (1 - t * 0.75) / 2
        out += f'<polygon points="{x},{top:.0f} {x + ww:.0f},{bot:.0f} {x - ww:.0f},{bot:.0f}" fill="{col}"/>'
        if snow:
            out += f'<polygon points="{x},{top:.0f} {x + ww * .55:.0f},{top + (bot - top) * .55:.0f} {x + ww * .2:.0f},{top + (bot - top) * .45:.0f} {x - ww * .3:.0f},{top + (bot - top) * .5:.0f}" fill="{snow}" opacity="0.55"/>'
    return out


def treeline(base, n, hr, col, snow=None):
    return "".join(pine(R.randint(-60, 1980), base + R.randint(-8, 8), R.randint(*hr), col, snow) for _ in range(n))


def snowfall(n, op=0.7, ymax=1080):
    return "".join(f'<circle cx="{R.randint(0, W)}" cy="{R.randint(0, ymax)}" r="{R.choice([1.5, 2, 2.5, 3, 4])}" fill="#eef2ff" opacity="{R.uniform(0.25, op):.2f}"/>' for _ in range(n))


def cabin(cx, base, s=1.0, win="#ffb54a", lit=True):
    def X(d): return cx + d * s
    def Y(d): return base - d * s
    wfill = win if lit else "#1a2033"
    o = f'''<g>
<polygon points="{X(-260)},{Y(0)} {X(-260)},{Y(200)} {X(260)},{Y(200)} {X(260)},{Y(0)}" fill="#0a0c14"/>
<polygon points="{X(-310)},{Y(190)} {X(0)},{Y(400)} {X(310)},{Y(190)}" fill="#090b12"/>
<polygon points="{X(-320)},{Y(186)} {X(0)},{Y(404)} {X(320)},{Y(186)} {X(300)},{Y(200)} {X(0)},{Y(380)} {X(-300)},{Y(200)}" fill="#c9d3ec"/>
<polygon points="{X(-300)},{Y(200)} {X(0)},{Y(380)} {X(-40)},{Y(340)} {X(-260)},{Y(205)}" fill="#dfe6f7" opacity="0.8"/>
<rect x="{X(140)}" y="{Y(400)}" width="{46 * s}" height="{110 * s}" fill="#0a0c14"/>
<rect x="{X(136)}" y="{Y(404)}" width="{54 * s}" height="{14 * s}" fill="#c9d3ec"/>
'''
    for wx in (-190, 90):
        o += f'<rect x="{X(wx)}" y="{Y(150)}" width="{100 * s}" height="{80 * s}" fill="{wfill}"/>'
        if lit:
            o += f'<rect x="{X(wx)}" y="{Y(150)}" width="{100 * s}" height="{80 * s}" fill="{win}" filter="url(#blur30)" opacity="0.8"/>'
        o += f'<line x1="{X(wx + 50)}" y1="{Y(150)}" x2="{X(wx + 50)}" y2="{Y(70)}" stroke="#0a0c14" stroke-width="{5 * s}"/>'
        o += f'<rect x="{X(wx - 6)}" y="{Y(72)}" width="{112 * s}" height="{9 * s}" fill="#c9d3ec"/>'
    o += f'<rect x="{X(-40)}" y="{Y(170)}" width="{80 * s}" height="{170 * s}" fill="#141017"/>'
    o += f'<rect x="{X(-300)}" y="{Y(12)}" width="{600 * s}" height="{24 * s}" fill="#d7def2"/></g>'
    return o


def angel(cx, cy, s=1.0, ky=0.45, op=1.0, col="#53638c", rim="#eef2ff", wet=False):
    """A snow-angel impression seen from a low angle (ky squashes it into perspective)."""
    shape = ('<circle cx="0" cy="-118" r="34"/>'
             '<path d="M-18 -86 C-110 -170 -215 -110 -200 0 C-150 -6 -80 -30 -24 -34 Z"/>'
             '<path d="M18 -86 C110 -170 215 -110 200 0 C150 -6 80 -30 24 -34 Z"/>'
             '<path d="M-38 -84 L38 -84 L44 -30 L120 150 C50 180 -50 180 -120 150 L-44 -30 Z"/>')
    inner = f'<g fill="{col}" opacity="0.9">{shape}</g>'
    shadow = f'<g fill="#1d2640" opacity="0.55" transform="translate(0 -10)">{shape}</g>'
    rimg = f'<g fill="none" stroke="{rim}" stroke-width="7" opacity="0.55" transform="translate(0 8)">{shape}</g>'
    glint = ""
    if wet:
        glint = "".join(f'<circle cx="{R.randint(-170, 170)}" cy="{R.randint(-140, 150)}" r="{R.choice([2, 3, 4])}" fill="#ffffff" opacity="{R.uniform(.3, .8):.2f}"/>' for _ in range(40))
    return f'<g transform="translate({cx} {cy}) scale({s} {s * ky})" opacity="{op}">{rimg}{inner}{shadow}{glint}</g>'


def prints(x0, y0, x1, y1, n, s=1.0):
    out = ""
    for i in range(n):
        t = i / max(n - 1, 1)
        x = x0 + (x1 - x0) * t + (14 if i % 2 else -14) * s
        y = y0 + (y1 - y0) * t
        out += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{13 * s:.0f}" ry="{6 * s:.0f}" fill="#3e4a6b" opacity="0.8"/>'
    return out


def snowground(y, col="#9aa7c8", col2="#7a87ab"):
    return (f'<path d="M0 {y} C400 {y - 30} 900 {y + 20} 1300 {y - 10} C1600 {y - 30} 1800 {y} 1920 {y - 10} L1920 1080 L0 1080Z" fill="url(#snowg)"/>')


SNOWG = '<linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7d8bb0"/><stop offset="1" stop-color="#3a4566"/></linearGradient>'

# S1 — the cabin in the snow
scenes["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#snowsky)"/>
{stars(90, 380, 0.5)}
{moon(1350, 210, 70)}
{treeline(700, 40, (260, 420), "#0d1222", "#5d6a90")}
{fog(690, "#aab6d8", 0.16)}
{snowground(760)}
{cabin(960, 790, 1.0)}
<ellipse cx="960" cy="830" rx="420" ry="40" fill="#ffb54a" opacity="0.10" filter="url(#blur30)"/>
{"".join(pine(x, 1030, h, "#070912") for x, h in [(80, 560), (260, 470), (430, 400), (1500, 420), (1680, 540), (1860, 470)])}
{snowfall(220)}
''', SNOWSKY + SNOWG)

# S2 — the card by the door
scenes["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="#1a120e"/>
{''.join(f'<rect x="0" y="{y}" width="{W}" height="58" fill="{c}"/><line x1="0" y1="{y + 58}" x2="{W}" y2="{y + 58}" stroke="#0b0705" stroke-width="6"/>' for y, c in zip(range(0, 1080, 64), ["#2a1b13", "#24170f", "#2e1d14", "#22150e"] * 5))}
<rect x="380" y="0" width="120" height="1080" fill="#120c09"/>
<rect x="395" y="0" width="90" height="1080" fill="#1f150f"/>
<circle cx="1080" cy="330" r="420" fill="#ffb54a" opacity="0.18" filter="url(#blur60)"/>
<g transform="rotate(-3 1000 520)">
<rect x="700" y="300" width="620" height="430" fill="#000" opacity="0.45" filter="url(#blur30)" transform="translate(20 30)"/>
<rect x="700" y="300" width="620" height="430" fill="#e6dcc3"/>
<rect x="720" y="320" width="580" height="390" fill="none" stroke="#b8a986" stroke-width="3"/>
<circle cx="1010" cy="330" r="13" fill="#8c1c1c"/>
<text x="1010" y="430" text-anchor="middle" font-family="{SERIF}" font-size="44" fill="#2a2118" font-style="italic">House Rule</text>
<line x1="880" y1="460" x2="1140" y2="460" stroke="#8c1c1c" stroke-width="3"/>
<text x="1010" y="550" text-anchor="middle" font-family="{SERIF}" font-size="50" fill="#1e1712">NO SNOW ANGELS</text>
<text x="1010" y="625" text-anchor="middle" font-family="{SERIF}" font-size="50" fill="#1e1712">IN THE YARD.</text>
</g>
<g transform="translate(1440 520)">
<rect x="-14" y="-200" width="28" height="140" fill="#a7853f"/>
<path d="M-70 -60 L70 -60 L50 120 L-50 120Z" fill="#0d0907"/>
</g>
''')

# S3 — my snow angel, first morning (blue twilight)
scenes["s3"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#dawnsky)"/>
{treeline(560, 40, (220, 360), "#141a2c", "#6a769a")}
{fog(560, "#c2cbe6", 0.2)}
<path d="M0 560 C500 540 1400 570 1920 550 L1920 1080 L0 1080Z" fill="url(#snowg2)"/>
{cabin(1580, 600, 0.55, lit=False)}
{prints(1500, 640, 990, 720, 9, 0.8)}
{angel(960, 800, 1.2, 0.6)}
{snowfall(80, 0.5)}
''', DAWNSKY + '<linearGradient id="snowg2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9aa6c6"/><stop offset="1" stop-color="#55628a"/></linearGradient>')

# S4 — a second angel beside mine, no footprints
scenes["s4"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#dawnsky)"/>
{treeline(540, 40, (220, 360), "#141a2c", "#6a769a")}
{fog(540, "#c2cbe6", 0.2)}
<path d="M0 540 C500 520 1400 550 1920 530 L1920 1080 L0 1080Z" fill="url(#snowg2)"/>
{prints(1700, 600, 800, 690, 12, 0.8)}
{angel(745, 790, 0.95, 0.6)}
{angel(1175, 790, 0.95, 0.6, col="#3c4a72")}
<ellipse cx="1170" cy="800" rx="260" ry="110" fill="#9fb4ff" opacity="0.10" filter="url(#blur30)"/>
{snowfall(70, 0.5)}
''', DAWNSKY + '<linearGradient id="snowg2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9aa6c6"/><stop offset="1" stop-color="#55628a"/></linearGradient>')

# S5 — a line of angels approaching the cabin, seen from the porch
def yard(extra_angels, dawn=False):
    skyid = "dawnsky" if dawn else "snowsky"
    return svg(f'''
<rect width="{W}" height="{H}" fill="url(#{skyid})"/>
{stars(0 if dawn else 60, 300, 0.4)}
{treeline(430, 44, (160, 280), "#0f1426", "#56628a")}
{fog(430, "#b5c0e0", 0.18)}
<path d="M0 430 C500 415 1400 440 1920 425 L1920 1080 L0 1080Z" fill="url(#snowg)"/>
{angel(870, 470, 0.36, 0.5)}{angel(1030, 475, 0.36, 0.5)}
{extra_angels}
<g fill="#0a0c14">
<rect x="0" y="930" width="{W}" height="150"/>
<rect x="180" y="300" width="40" height="660"/><rect x="1700" y="300" width="40" height="660"/>
{''.join(f'<rect x="{x}" y="860" width="16" height="80"/>' for x in range(240, 1700, 70))}
<rect x="220" y="850" width="1480" height="16"/>
</g>
<rect x="220" y="844" width="1480" height="8" fill="#c9d3ec"/>
<rect x="0" y="922" width="{W}" height="10" fill="#c9d3ec"/>
<polygon points="760,940 1160,940 1180,1080 740,1080" fill="#ffb54a" opacity="0.07"/>
{snowfall(160, 0.6)}
''', SNOWSKY + DAWNSKY + SNOWG)

mid = angel(950, 590, 0.7, 0.52, col="#3c4a72")
steps = angel(960, 770, 1.05, 0.5, col="#323e63")
scenes["s5"] = yard(mid)
scenes["s5b"] = yard(mid + steps)

# S6 — bedroom, curtains shut, lights on, something under the window
def bedroom(shadow=True):
    return svg(f'''
<rect width="{W}" height="{H}" fill="#1c130f"/>
<rect x="0" y="820" width="{W}" height="260" fill="#120c09"/>
{''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#0a0705" stroke-width="3"/>' for y in (870, 930, 1000))}
<rect x="640" y="140" width="640" height="560" fill="#0d1428"/>
<g>{''.join(f'<path d="M{x} 130 C{x + 14} 300 {x - 14} 520 {x + 6} 720" stroke="#3a1f1f" stroke-width="58" fill="none"/>' for x in range(660, 1280, 56))}</g>
<g>{''.join(f'<path d="M{x} 130 C{x + 14} 300 {x - 14} 520 {x + 6} 720" stroke="#2a1414" stroke-width="6" fill="none"/>' for x in range(688, 1280, 56))}</g>
<rect x="610" y="112" width="700" height="24" rx="10" fill="#0c0806"/>
<rect x="640" y="700" width="640" height="24" fill="#d0d8ee" opacity="0.18"/>
{'<rect x="640" y="700" width="640" height="24" fill="#000" opacity="0.7"/><ellipse cx="960" cy="640" rx="200" ry="90" fill="#000" opacity="0.6" filter="url(#blur30)"/><path d="M780 700 C840 640 900 630 960 650 C1020 630 1080 640 1140 700Z" fill="#000" opacity="0.5" filter="url(#blur8)"/>' if shadow else ''}
<g transform="translate(330 560)">
<rect x="-90" y="120" width="180" height="200" fill="#0c0806"/>
<path d="M-70 -40 L70 -40 L95 60 L-95 60Z" fill="#e9b66a"/>
<rect x="-6" y="60" width="12" height="60" fill="#3b2a1a"/>
</g>
{glow(330, 560, 160, "#ffb54a", 0.45)}
<circle cx="330" cy="560" r="520" fill="#ffb54a" opacity="0.10" filter="url(#blur60)"/>
<g transform="translate(1600 640)"><rect x="-200" y="0" width="420" height="200" fill="#0e0907"/><rect x="-210" y="-20" width="440" height="40" rx="10" fill="#2b2424"/></g>
''')
scenes["s6"] = bedroom(False)
scenes["s6b"] = bedroom(True)

# S7 — under the blanket, waiting for the sun
scenes["s7"] = svg(f'''
<rect width="{W}" height="{H}" fill="#07070c"/>
<rect x="340" y="140" width="1240" height="140" rx="20" fill="#120c09"/>
<rect x="360" y="270" width="1200" height="760" rx="24" fill="#2a2f45"/>
<rect x="420" y="300" width="300" height="150" rx="60" fill="#c8cde0" opacity="0.85"/>
<rect x="1200" y="300" width="300" height="150" rx="60" fill="#c8cde0" opacity="0.85"/>
<path d="M360 480 C700 460 1000 470 1560 480 L1560 1030 L360 1030Z" fill="#3a4262"/>
<path d="M1000 470 C1080 360 1360 340 1460 450 C1520 560 1500 760 1440 900 C1300 980 1080 960 1020 880 C980 760 960 560 1000 470Z" fill="#4a5378"/>
<path d="M1060 520 C1160 470 1320 470 1420 560" stroke="#2a3048" stroke-width="10" fill="none" opacity="0.8"/>
<path d="M1040 700 C1160 660 1320 660 1460 720" stroke="#2a3048" stroke-width="10" fill="none" opacity="0.8"/>
<g transform="translate(160 520)"><rect x="-100" y="0" width="200" height="300" fill="#0d0907"/>
<rect x="-70" y="-60" width="140" height="62" rx="8" fill="#111"/>
<text x="0" y="-15" text-anchor="middle" font-family="{MONO}" font-size="44" fill="#ff3b2f">3:12</text></g>
{glow(160, 490, 90, "#ff3b2f", 0.35)}
<rect width="{W}" height="{H}" fill="#0a1030" opacity="0.35"/>
''')

# S8 — morning: no new angel outside
scenes["s8"] = yard(mid + steps, dawn=True)

# S9 — the wet wing shape in the sheets beside me
scenes["s9"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0b0d16"/>
<rect x="240" y="60" width="1440" height="150" rx="20" fill="#16100c"/>
<rect x="260" y="200" width="1400" height="880" rx="24" fill="#b9c0d6"/>
<rect x="260" y="200" width="1400" height="880" fill="url(#sheet)"/>
<rect x="1220" y="230" width="320" height="160" rx="60" fill="#e1e5f0"/>
<path d="M1150 440 C1300 400 1560 420 1660 460 L1660 1080 L1120 1080 C1100 900 1100 600 1150 440Z" fill="#5a6488"/>
<path d="M1160 620 C1300 590 1500 600 1660 640" stroke="#414a6a" stroke-width="10" fill="none"/>
{angel(700, 640, 1.55, 0.92, col="#6f7ba3", rim="#e8ecf8", wet=True)}
<g transform="translate(700 640) scale(1.55 1.43)">
<circle cx="0" cy="-118" r="34" fill="#9fb4ff" opacity="0.12" filter="url(#blur8)"/>
</g>
<ellipse cx="700" cy="640" rx="380" ry="320" fill="#9fb4ff" opacity="0.10" filter="url(#blur60)"/>
<g fill="#c2d2ff" opacity="0.7">{''.join(f'<path d="M{x} {y} l6 -14 l6 14 l-6 14z"/>' for x, y in [(R.randint(380, 1020), R.randint(300, 1000)) for _ in range(26)])}</g>
<rect x="0" y="0" width="240" height="{H}" fill="#06070c"/><rect x="1680" y="0" width="240" height="{H}" fill="#06070c"/>
{glow(140, 300, 120, "#ff3b2f", 0.25)}
''', '<linearGradient id="sheet" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a0f22" stop-opacity="0.55"/></linearGradient>')

for k, v in scenes.items():
    save(k, v)
print("drew", ", ".join(scenes))
