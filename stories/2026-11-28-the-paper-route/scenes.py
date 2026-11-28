"""Scenes for The Paper Route (a pre-dawn newspaper route and the empty blue house at the end of Birch Lane)."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

WARM = "#ffb54a"
PORCH = "#ffc46a"
RED = "#ff3b2f"
HAND = "Comic Relief, DejaVu Sans, sans-serif"

DEFS = sky("dawn", "#04060f", "#152040", "#2f3a5c") + \
    '<filter id="bb30" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="30"/></filter>' + \
    '<filter id="bb60" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="60"/></filter>' + \
    '<filter id="bb12" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="12"/></filter>'


def g(cx, cy, r, color, op=0.6, f="bb30"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="{op}" filter="url(#{f})"/>'


def house(x, base, w=420, h=260, col="#0a0c16", wins=(), porch_light=False, porch=True, chair=False, roofcol=None):
    """Simple two-storey suburban house; x is left edge."""
    rc = roofcol or col
    o = [f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="{col}"/>',
         f'<polygon points="{x - 30},{base - h} {x + w / 2},{base - h - w * .38:.0f} {x + w + 30},{base - h}" fill="{rc}"/>',
         f'<rect x="{x + w * .72:.0f}" y="{base - h - w * .38 - 10:.0f}" width="34" height="90" fill="{rc}"/>']
    for (wx, wy, lit) in wins:
        if lit:
            o.append(lit_window(x + wx, base - h + wy, 56, 70, WARM, col))
        else:
            o.append(f'<rect x="{x + wx}" y="{base - h + wy}" width="56" height="70" fill="#141a2c"/>'
                     f'<line x1="{x + wx + 28}" y1="{base - h + wy}" x2="{x + wx + 28}" y2="{base - h + wy + 70}" stroke="{col}" stroke-width="5"/>')
    if porch:
        px, pw = x + w * .18, w * .64
        o.append(f'<rect x="{px:.0f}" y="{base - 110}" width="{pw:.0f}" height="12" fill="{rc}"/>')
        o.append(f'<polygon points="{px - 20:.0f},{base - 110} {px + pw / 2:.0f},{base - 150} {px + pw + 20:.0f},{base - 110}" fill="{rc}"/>')
        for k in range(4):
            o.append(f'<rect x="{px + k * (pw - 10) / 3:.0f}" y="{base - 100}" width="10" height="100" fill="{rc}"/>')
        o.append(f'<rect x="{x + w / 2 - 34:.0f}" y="{base - 96}" width="68" height="96" fill="#05060b"/>')
        o.append(f'<rect x="{px - 30:.0f}" y="{base - 6}" width="{pw + 60:.0f}" height="12" fill="{rc}"/>')
        if porch_light:
            lx = x + w / 2 + 52
            o.append(g(lx, base - 80, 90, PORCH, 0.55) + g(lx, base - 80, 30, "#ffe2a8", 0.9, "bb12"))
            o.append(f'<circle cx="{lx:.0f}" cy="{base - 80}" r="8" fill="#fff1cf"/>')
            o.append(f'<polygon points="{px:.0f},{base} {px + pw:.0f},{base} {px + pw + 80:.0f},{base + 90} {px - 80:.0f},{base + 90}" fill="{PORCH}" opacity="0.12"/>')
        if chair:
            cx0 = x + w / 2 - 110
            o.append(rocker(cx0, base - 4, 0.75, "#030306"))
    return "".join(o)


def rocker(cx, base, s=1.0, col="#030306"):
    return (f'<g transform="translate({cx} {base}) scale({s})" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round">'
            f'<path d="M-80 0 Q0 22 80 0"/><path d="M-50 8 L-50 -70 M50 8 L50 -70 M-50 -70 L50 -70"/>'
            f'<path d="M45 -70 L60 -190 M-55 -70 L-40 -190 M-40 -190 L60 -190 M-45 -150 L55 -150"/></g>')


def streetlamp(x, base, h=520, lit=True):
    o = [f'<rect x="{x - 7}" y="{base - h}" width="14" height="{h}" fill="#05060b"/>',
         f'<path d="M{x} {base - h} q0 -30 60 -30 h30" stroke="#05060b" stroke-width="12" fill="none"/>',
         f'<path d="M{x + 70} {base - h - 36} h50 l12 22 h-74z" fill="#05060b"/>']
    if lit:
        o.append(g(x + 96, base - h - 8, 120, "#9fb6e0", 0.35, "bb60") + g(x + 96, base - h - 10, 26, "#dfe8ff", 0.9, "bb12"))
        o.append(f'<polygon points="{x + 70},{base - h - 14} {x + 122},{base - h - 14} {x + 300},{base} {x - 110},{base}" fill="#b8c8f0" opacity="0.07"/>')
    return "".join(o)


def bike_kid(cx, base, s=1.0, col="#020205", facing=1, bag_papers=6, eyes_on=False, lean=0):
    """Kid on a bike, side view, with canvas bag on handlebars. facing=1 right."""
    f = facing
    pap = "".join(f'<rect x="{-6 + k * 9}" y="-14" width="9" height="30" rx="4" fill="#cfc6ae" transform="rotate({-10 + k * 6})"/>' for k in range(bag_papers))
    o = (f'<g transform="translate({cx} {base}) scale({s * f} {s}) rotate({lean})">'
         f'<g stroke="{col}" fill="none" stroke-width="9">'
         f'<circle cx="-110" cy="-70" r="70"/><circle cx="110" cy="-70" r="70"/></g>'
         f'<g stroke="#1b2138" fill="none" stroke-width="2" opacity="0.8">'
         + "".join(f'<line x1="{c}" y1="-70" x2="{c + 66 * __import__("math").cos(a / 6 * 3.14159):.0f}" y2="{-70 + 66 * __import__("math").sin(a / 6 * 3.14159):.0f}"/>' for c in (-110, 110) for a in range(12)) +
         f'</g><g stroke="{col}" fill="none" stroke-width="12" stroke-linecap="round" stroke-linejoin="round">'
         f'<path d="M-110 -70 L-30 -70 L60 -165 L-55 -165 Z M-30 -70 L-60 -185 M110 -70 L80 -200 L60 -215"/>'
         f'<path d="M-80 -190 h40"/></g>'
         # bag on handlebars
         f'<g transform="translate(95 -175)"><path d="M-40 -10 h70 l-6 80 h-58z" fill="#3a3326"/>'
         f'<g transform="translate(-24 -6)">{pap}</g><path d="M-40 -10 h70" stroke="#241f17" stroke-width="6"/></g>'
         # kid
         f'<g fill="{col}" stroke="{col}" stroke-linecap="round">'
         f'<path d="M-60 -190 L-30 -320" stroke-width="40"/>'
         f'<circle cx="-22" cy="-362" r="34"/>'
         f'<path d="M-50 -385 q30 -30 62 -4 l28 6" stroke-width="12" fill="none"/>'
         f'<path d="M-30 -300 L30 -240 L70 -210" stroke-width="16" fill="none"/>'
         f'<path d="M-55 -195 L10 -150 L-5 -80" stroke-width="20" fill="none"/>'
         f'<path d="M-60 -190 L-50 -120 L-20 -60" stroke-width="18" fill="none" opacity="0.85"/></g>')
    if eyes_on:
        o += f'<g fill="{RED}"><circle cx="-6" cy="-366" r="5"/></g><circle cx="-6" cy="-366" r="14" fill="{RED}" opacity="0.6" filter="url(#blur8)"/>'
    return o + '</g>'


def ground(y=820, col="#0b0d18"):
    return (f'<rect x="0" y="{y}" width="{W}" height="{H - y}" fill="{col}"/>'
            f'<rect x="0" y="{y + 80}" width="{W}" height="{H - y - 80}" fill="#11142a"/>'
            f'<rect x="0" y="{y + 70}" width="{W}" height="10" fill="#05060b"/>'
            + "".join(f'<rect x="{x}" y="{y + 160}" width="90" height="8" fill="#5c6380" opacity="0.35"/>' for x in range(-20, W, 220)))


def rolled_paper(x, y, ang=0, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
            f'<rect x="-120" y="-34" width="240" height="68" rx="34" fill="#d8cfb6"/>'
            f'<rect x="-120" y="-34" width="240" height="68" rx="34" fill="url(#ppr)"/>'
            f'<ellipse cx="120" cy="0" rx="16" ry="34" fill="#efe7d0"/><path d="M120 -24 a10 24 0 0 1 0 48" stroke="#a69c84" stroke-width="3" fill="none"/>'
            f'<rect x="-40" y="-36" width="14" height="72" fill="#7a2a20"/>'
            f'<g stroke="#8e8670" stroke-width="3" opacity="0.6"><line x1="-100" y1="-12" x2="-55" y2="-12"/><line x1="-100" y1="2" x2="-60" y2="2"/><line x1="0" y1="-12" x2="90" y2="-12"/><line x1="0" y1="2" x2="80" y2="2"/><line x1="0" y1="16" x2="95" y2="16"/></g></g>')


PPR = '<linearGradient id="ppr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.25"/><stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.35"/></linearGradient>'

# S1 — kid on bike riding down a sleeping street before dawn
scenes = {}
row = (house(80, 820, 380, 240, "#0a0c17", wins=((60, 40, False), (260, 40, False)))
       + house(560, 820, 360, 230, "#0c0e1b", wins=((50, 40, False), (250, 40, True)))
       + house(1360, 820, 400, 250, "#0a0c17", wins=((70, 40, False), (270, 40, False))))
scenes["s1"] = svg(f'''<rect width="{W}" height="{H}" fill="url(#dawn)"/>{stars(120, 450, 0.6)}{moon(1500, 190, 60)}
<path d="M0 600 C400 560 900 590 1300 570 C1600 560 1800 580 1920 575 L1920 820 L0 820Z" fill="#0f1426"/>
{''.join(dead_tree(x, 640, 220, "#0b0f1e", 0.6) for x in (300, 1050, 1700))}
{row}{streetlamp(1000, 830)}{ground()}{fog(800, op=0.16)}
{bike_kid(900, 990, 0.95)}
{fog(1000, op=0.1, ry=80)}''', DEFS)

# S2 — the bag of rolled papers with "41" on its tag, under the lamplight
papers = "".join(rolled_paper(680 + k * 52, 470 + (k % 3) * 14, -78 - (k % 4) * 8 + k * 1.5, 0.62) for k in range(12))
scenes["s2"] = svg(f'''<rect width="{W}" height="{H}" fill="#070910"/>
{g(960, 300, 420, "#9fb6e0", 0.18, "bb60")}
<rect x="0" y="820" width="{W}" height="260" fill="#10131f"/>
<g stroke="#05060b" stroke-width="4" opacity="0.7">{''.join(f'<line x1="{x}" y1="820" x2="{x + 120}" y2="1080"/>' for x in range(-100, W, 240))}</g>
<path d="M640 520 C700 250 1220 250 1280 520" stroke="#241f17" stroke-width="26" fill="none"/>
{papers}
<path d="M600 520 C600 500 1320 500 1320 520 L1360 900 C1360 940 560 940 560 900 Z" fill="#3a3326"/>
<path d="M600 520 C600 500 1320 500 1320 520 L1360 900 C1360 940 560 940 560 900 Z" fill="url(#ppr)" opacity="0.6"/>
<path d="M600 600 C800 640 1120 640 1320 600" stroke="#2a241a" stroke-width="10" fill="none"/>
<g transform="translate(1180 700) rotate(8)"><rect x="-70" y="-50" width="140" height="100" rx="8" fill="#e8dfc4"/>
<circle cx="-48" cy="-28" r="8" fill="#3a3326"/>
<text x="10" y="30" text-anchor="middle" font-family="{HAND}" font-size="70" fill="#1a1814">41</text></g>
<path d="M1110 650 C1130 620 1110 600 1132 680" stroke="#cfc6ae" stroke-width="3" fill="none"/>
{fog(980, op=0.12, ry=70)}''', DEFS + PPR + '<clipPath id="bagtop"><rect x="560" y="300" width="800" height="330"/></clipPath>')


# S3 / S5 — the blue house at the end of Birch Lane
def blue_house(light, chair_fig=False):
    weeds = grass(830, 200, "#070910", (20, 70))
    return svg(f'''<rect width="{W}" height="{H}" fill="url(#dawn)"/>{stars(80, 380, 0.5)}
<path d="M0 640 C500 600 1400 620 1920 610 L1920 830 L0 830Z" fill="#0d1224"/>
{''.join(dead_tree(x, 700, 300, "#080b16", 0.8) for x in (420, 1560))}
{house(660, 830, 600, 360, "#14203f", wins=((90, 60, False), (450, 60, False)), porch_light=light, chair=True, roofcol="#0b1126")}
<g stroke="#070910" stroke-width="4">{''.join(f'<line x1="{x}" y1="820" x2="{x - 8}" y2="740"/>' for x in range(560, 1360, 26))}</g>
<rect x="550" y="758" width="820" height="6" fill="#070910"/>
<rect x="1340" y="560" width="10" height="270" fill="#05060b"/>
<g transform="translate(1345 560) rotate(45)"><rect x="-50" y="-50" width="100" height="100" fill="#8a6a1e"/><rect x="-44" y="-44" width="88" height="88" fill="none" stroke="#05060b" stroke-width="4"/></g>
<text x="1345" y="555" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="700" fill="#05060b">DEAD</text>
<text x="1345" y="582" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="700" fill="#05060b">END</text>
{weeds}{ground(830, "#0a0c16")}{fog(840, op=0.14, ry=90)}{fog(980, op=0.12, ry=90)}''', DEFS)


scenes["s3"] = blue_house(False)
scenes["s5"] = blue_house(True)

# S4 — one paper left in the bag
scenes["s4"] = svg(f'''<rect width="{W}" height="{H}" fill="#06080e"/>
{g(960, 380, 380, "#7b8db8", 0.14, "bb60")}
<path d="M560 420 C560 380 1360 380 1360 420 L1400 960 C1400 1010 520 1010 520 960 Z" fill="#3a3326"/>
<path d="M560 420 C560 380 1360 380 1360 420 L1400 960 C1400 1010 520 1010 520 960 Z" fill="url(#ppr)" opacity="0.6"/>
<path d="M600 430 C640 560 1280 560 1320 430" fill="#120f0a"/>
<g clip-path="url(#bt4)">{rolled_paper(980, 470, -32, 0.9)}</g>
<path d="M600 430 C640 600 1280 600 1320 430" stroke="#241f17" stroke-width="14" fill="none"/>
<path d="M600 430 C700 150 1220 150 1320 430" stroke="#241f17" stroke-width="30" fill="none"/>
{fog(300, op=0.18, ry=160)}{fog(1000, op=0.15, ry=90)}''', DEFS + PPR + '<clipPath id="bt4"><path d="M500 0 H1420 V520 C1280 600 640 600 500 520Z"/></clipPath>')

# S6 — the figure in the rocking chair, hand held out
scenes["s6"] = svg(f'''<rect width="{W}" height="{H}" fill="#070a14"/>
<rect x="420" y="0" width="1080" height="820" fill="#111a33"/>
<g stroke="#0b1226" stroke-width="3">{''.join(f'<line x1="420" y1="{y}" x2="1500" y2="{y}"/>' for y in range(40, 820, 44))}</g>
<rect x="560" y="200" width="200" height="260" fill="#05070d"/><rect x="560" y="200" width="200" height="260" fill="none" stroke="#0b1226" stroke-width="14"/>
<line x1="660" y1="200" x2="660" y2="460" stroke="#0b1226" stroke-width="8"/>
<rect x="1180" y="260" width="200" height="560" fill="#04050a"/>
{g(1120, 230, 260, PORCH, 0.45)}{g(1120, 230, 60, "#ffe2a8", 0.9, "bb12")}<circle cx="1120" cy="230" r="16" fill="#fff1cf"/>
<rect x="380" y="820" width="1160" height="260" fill="#1c1813"/>
<g stroke="#0f0c09" stroke-width="4">{''.join(f'<line x1="380" y1="{y}" x2="1540" y2="{y}"/>' for y in (870, 930, 1000))}</g>
<polygon points="900,820 1340,820 1600,1080 700,1080" fill="{PORCH}" opacity="0.08"/>
<rect x="380" y="0" width="40" height="1080" fill="#04050a"/><rect x="1500" y="0" width="40" height="1080" fill="#04050a"/>
<g transform="translate(860 860)">
<g stroke="#020203" stroke-width="16" fill="none" stroke-linecap="round">
<path d="M-170 0 Q0 40 170 0"/><path d="M-110 14 L-110 -150 M110 14 L110 -150 M-120 -150 L120 -150"/>
<path d="M-110 -150 L-90 -470 M110 -150 L120 -470 M-90 -470 L120 -470 M-100 -390 L118 -390"/></g>
<g fill="#020203">
<ellipse cx="10" cy="-520" rx="48" ry="62"/>
<path d="M-70 -440 C-80 -300 -60 -200 -50 -150 L90 -150 C100 -220 100 -330 80 -440 C40 -470 -30 -470 -70 -440Z"/>
<path d="M-40 -150 L160 -150 L170 0 L130 0 L120 -110 L-40 -110Z"/>
<path d="M70 -400 C160 -360 260 -330 380 -320" stroke="#020203" stroke-width="26" fill="none" stroke-linecap="round"/>
<path d="M372 -334 l52 -6 m-48 16 l56 4 m-56 8 l46 14 m-56 -50 l30 -24" stroke="#020203" stroke-width="9" stroke-linecap="round"/>
</g>
{eyes(10, -528, 30, 5)}
</g>
{fog(1040, op=0.14, ry=80)}''', DEFS)

# S7 — pedalling away as fast as possible, the porch light behind in the fog
streaks = "".join(f'<line x1="{x}" y1="{y}" x2="{x + 200}" y2="{y}" stroke="#aab3c8" stroke-width="3" opacity="0.25"/>' for x, y in ((540, 640), (500, 720), (580, 800), (520, 880), (600, 560)))
scenes["s7"] = svg(f'''<rect width="{W}" height="{H}" fill="url(#dawn)"/>{stars(70, 380, 0.5)}
<path d="M0 640 C500 610 1400 620 1920 615 L1920 830 L0 830Z" fill="#0d1224"/>
<g opacity="0.55">{house(1300, 770, 240, 150, "#121b35", wins=(), porch_light=True, porch=True, roofcol="#0b1126")}</g>
{house(0, 820, 380, 240, "#0a0c17", wins=((60, 40, False),), porch=False)}
{''.join(dead_tree(x, 720, 260, "#080b16", 0.7) for x in (560, 1700))}
{ground()}{fog(780, op=0.22, ry=130)}{streaks}
{bike_kid(870, 1000, 1.0, lean=-6)}
{fog(1010, op=0.1, ry=70)}''', DEFS)


# S8 / S8b — mom on our porch reading a newspaper; then the paper boy in the fog
def home(boy):
    mom = ('<g fill="#030306" transform="translate(830 830)">'
           '<circle cx="0" cy="-330" r="36"/><path d="M-22 -360 C-50 -370 -56 -320 -40 -300" stroke="#030306" stroke-width="14" fill="none"/>'
           '<path d="M-60 -290 C-80 -150 -90 -60 -100 0 L80 0 C70 -60 60 -150 50 -290 C20 -310 -30 -310 -60 -290Z"/></g>'
           '<g transform="translate(900 610) rotate(-4)"><rect x="-10" y="-80" width="190" height="150" fill="#e6dcc0"/>'
           '<rect x="-10" y="-80" width="190" height="150" fill="url(#ppr)" opacity="0.5"/><line x1="85" y1="-80" x2="85" y2="70" stroke="#a69c84" stroke-width="3"/>'
           '<g stroke="#6e6754" stroke-width="5"><line x1="0" y1="-58" x2="75" y2="-58"/><line x1="98" y1="-58" x2="170" y2="-58"/></g>'
           '<g stroke="#9a927c" stroke-width="3">' + "".join(f'<line x1="2" y1="{y}" x2="72" y2="{y}"/><line x1="98" y1="{y}" x2="168" y2="{y}"/>' for y in range(-40, 60, 14)) + '</g></g>'
           '<path d="M800 560 C840 600 880 610 900 600" stroke="#030306" stroke-width="22" fill="none" stroke-linecap="round"/>')
    kid = bike_kid(1270, 1000, 0.62, col="#020205", facing=-1, bag_papers=0, eyes_on=True) if boy else ""
    return svg(f'''<rect width="{W}" height="{H}" fill="url(#dawn)"/>{stars(60, 360, 0.5)}
<path d="M0 640 C500 610 1400 620 1920 615 L1920 830 L0 830Z" fill="#0d1224"/>
<rect x="420" y="300" width="760" height="520" fill="#1a1520"/>
<polygon points="380,300 800,80 1220,300" fill="#0f0c14"/>
{lit_window(480, 380, 110, 140, WARM, "#1a1520")}{lit_window(1020, 380, 110, 140, WARM, "#1a1520")}
<rect x="440" y="500" width="720" height="16" fill="#0f0c14"/>
{''.join(f'<rect x="{x}" y="516" width="16" height="304" fill="#0f0c14"/>' for x in (450, 690, 930, 1140))}
<rect x="700" y="600" width="110" height="220" fill="{WARM}" opacity="0.85"/>{g(755, 700, 150, WARM, 0.45)}
{g(990, 560, 70, PORCH, 0.6)}<circle cx="990" cy="560" r="9" fill="#fff1cf"/>
{mom}
<rect x="400" y="810" width="800" height="20" fill="#0f0c14"/>
{ground(830)}<polygon points="560,830 1100,830 1250,1000 420,1000" fill="{PORCH}" opacity="0.07"/>
{fog(900, op=0.22, ry=120)}{kid}{fog(1000, op=0.14, ry=80)}''', DEFS + PPR)


scenes["s8"] = home(False)
scenes["s8b"] = home(True)

for n, m in scenes.items():
    save(n, m)
print("drew", ", ".join(scenes))
