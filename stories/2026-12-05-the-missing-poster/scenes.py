"""Scenes for The Missing Poster."""
import sys, random
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(23)
SKYN = sky("skn", "#04050c", "#141a30", "#2a2a42")      # night
SKYM = sky("skm", "#3a4252", "#6a7282", "#8b8f98")      # foggy morning
POSTER_DEFS = '''<linearGradient id="paper" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9d3c2"/><stop offset="1" stop-color="#b9b19c"/></linearGradient>
<linearGradient id="wood" x1="0" x2="1"><stop offset="0" stop-color="#1a120c"/><stop offset="0.5" stop-color="#2e2117"/><stop offset="1" stop-color="#140e09"/></linearGradient>
<linearGradient id="photo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8d8d8a"/><stop offset="1" stop-color="#4a4a48"/></linearGradient>'''


def mountains(y, col, seed=1):
    r = random.Random(seed)
    pts = [(0, y)]
    x = 0
    while x < W:
        x += r.randint(120, 260)
        pts.append((x, y - r.randint(60, 220)))
        x += r.randint(80, 200)
        pts.append((x, y - r.randint(0, 60)))
    d = "M0 1080 " + " ".join(f"L{px} {py}" for px, py in pts) + f" L{W} 1080 Z"
    return f'<path d="{d}" fill="{col}"/>'


def pole(x, top, base, w=22, col="#07080d", arms=True):
    out = f'<rect x="{x - w / 2}" y="{top}" width="{w}" height="{base - top}" fill="{col}"/>'
    if arms:
        out += (f'<rect x="{x - 80 * w / 22}" y="{top + 30 * w / 22}" width="{160 * w / 22}" height="{8 * w / 22}" fill="{col}"/>'
                f'<rect x="{x - 60 * w / 22}" y="{top + 70 * w / 22}" width="{120 * w / 22}" height="{7 * w / 22}" fill="{col}"/>')
    return out


def wires(xs, tops, w=22, col="#07080d", sag=30):
    out = ""
    for (x1, t1), (x2, t2) in zip(zip(xs, tops), zip(xs[1:], tops[1:])):
        for k, dy in ((-70, 30), (70, 30), (-50, 70), (50, 70)):
            s1 = w / 22
            a = (x1 + k * s1, t1 + dy * s1); b = (x2 + k * (w * 0.8) / 22, t2 + dy * (w * .8) / 22)
            mx = (a[0] + b[0]) / 2; my = (a[1] + b[1]) / 2 + sag
            out += f'<path d="M{a[0]:.0f} {a[1]:.0f} Q{mx:.0f} {my:.0f} {b[0]:.0f} {b[1]:.0f}" stroke="{col}" stroke-width="2.5" fill="none"/>'
    return out


def small_poster(x, y, w, h, op=1.0):
    return (f'<g opacity="{op}"><rect x="{x - w / 2}" y="{y}" width="{w}" height="{h}" fill="url(#paper)"/>'
            f'<rect x="{x - w * .38}" y="{y + h * .06}" width="{w * .76}" height="{h * .1}" fill="#2a2522"/>'
            f'<rect x="{x - w * .3}" y="{y + h * .22}" width="{w * .6}" height="{h * .5}" fill="#6d6d6a"/>'
            f'<circle cx="{x}" cy="{y + h * .42}" r="{w * .12}" fill="#2e2e2c"/>'
            f'<path d="M{x - w * .26} {y + h * .72} q{w * .26} -{h * .2} {w * .52} 0z" fill="#2e2e2c"/>'
            f'<rect x="{x - w * .34}" y="{y + h * .8}" width="{w * .68}" height="{h * .07}" fill="#2a2522"/></g>')


def house(x, base, w=420, lit=True, door_open=False, col="#08080e"):
    roof = base - 300
    out = (f'<g fill="{col}"><rect x="{x}" y="{roof}" width="{w}" height="{300}"/>'
           f'<polygon points="{x - 30},{roof + 4} {x + w / 2},{roof - 150} {x + w + 30},{roof + 4}"/>'
           f'<rect x="{x + w * .72}" y="{roof - 130}" width="36" height="90"/>'
           f'<rect x="{x - 20}" y="{base - 110}" width="{w + 40}" height="12"/></g>')
    wins = [(x + 50, roof + 60), (x + w - 150, roof + 60), (x + 50, roof + 180)]
    for wx, wy in wins:
        if lit:
            out += lit_window(wx, wy, 100, 80)
        else:
            out += f'<rect x="{wx}" y="{wy}" width="100" height="80" fill="#020205"/><rect x="{wx}" y="{wy}" width="100" height="80" fill="none" stroke="#14151d" stroke-width="5"/>'
    dx = x + w - 140
    if door_open:
        out += f'<rect x="{dx}" y="{base - 200}" width="80" height="190" fill="#000"/><polygon points="{dx},{base - 200} {dx + 30},{base - 190} {dx + 30},{base - 14} {dx},{base - 10}" fill="#1a1a22"/>'
    else:
        out += f'<rect x="{dx}" y="{base - 200}" width="80" height="190" fill="{"#1c130c" if lit else "#0a0a10"}"/>'
    return out


def snow(n, op=0.7):
    return "".join(f'<circle cx="{R.randint(0, W)}" cy="{R.randint(0, H)}" r="{R.choice([1.5, 2, 2.5, 3.5])}" fill="#e8ecf5" opacity="{R.uniform(.2, op):.2f}"/>' for _ in range(n))


def streetlamp(x, base, top, col="#07080d", light="#ffcf87", op=0.55):
    return (f'<rect x="{x - 7}" y="{top}" width="14" height="{base - top}" fill="{col}"/>'
            f'<path d="M{x} {top} q0 -30 60 -30 l30 0" stroke="{col}" stroke-width="10" fill="none"/>'
            f'<path d="M{x + 70} {top - 34} l40 0 l-8 18 l-24 0z" fill="{col}"/>'
            f'<circle cx="{x + 90}" cy="{top - 14}" r="8" fill="{light}"/>{glow(x + 90, top - 10, 60, light, op)}'
            f'<polygon points="{x + 78},{top - 14} {x + 102},{top - 14} {x + 260},{base} {x - 80},{base}" fill="{light}" opacity="0.07"/>')


def big_poster(face, name_text, red=False):
    """Close-up of a poster stapled to a wooden pole."""
    grain = "".join(f'<path d="M{x} 0 C{x + 14} 300 {x - 12} 700 {x + 6} 1080" stroke="#0e0906" stroke-width="3" fill="none" opacity="0.7"/>' for x in range(560, 1380, 46))
    old = "".join(f'<rect x="{R.randint(600, 1300)}" y="{R.randint(40, 1000)}" width="{R.randint(10, 30)}" height="{R.randint(6, 14)}" fill="#8a8170" opacity="0.4" transform="rotate({R.randint(-30, 30)} 960 540)"/>' for _ in range(16))
    staples = "".join(f'<rect x="{sx}" y="{sy}" width="18" height="5" fill="#c9ccd2"/>' for sx, sy in ((700, 150), (1200, 150), (700, 930), (1200, 930)))
    accent = "#8c1c1c" if red else "#1d1a18"
    photo = {
        "man": ('<circle cx="960" cy="470" r="88" fill="#3a3a38"/>'
                '<path d="M780 680 C800 580 880 560 960 560 C1040 560 1120 580 1140 680 Z" fill="#3a3a38"/>'
                '<g fill="#2a2a28" opacity="0.8"><rect x="915" y="455" width="26" height="8"/><rect x="980" y="455" width="26" height="8"/></g>'),
        "window": ('<rect x="760" y="330" width="400" height="350" fill="#2b2b2a"/>'
                   '<rect x="790" y="356" width="340" height="300" fill="#9e9a8a"/>'
                   '<line x1="960" y1="356" x2="960" y2="656" stroke="#2b2b2a" stroke-width="12"/>'
                   '<line x1="790" y1="506" x2="1130" y2="506" stroke="#2b2b2a" stroke-width="12"/>'
                   '<circle cx="1030" cy="440" r="44" fill="#262625"/>'
                   '<path d="M955 656 C960 560 990 520 1030 520 C1070 520 1100 560 1105 656 Z" fill="#262625"/>'
                   '<circle cx="1018" cy="436" r="4" fill="#c9c4b4"/><circle cx="1044" cy="436" r="4" fill="#c9c4b4"/>'),
    }[face]
    return svg(f'''
<rect width="{W}" height="{H}" fill="#050608"/>
<rect x="540" y="0" width="840" height="{H}" fill="url(#wood)"/>{grain}{old}
<g transform="rotate(-2 960 540)">
<rect x="660" y="128" width="600" height="830" fill="#000" opacity="0.5" filter="url(#blur8)" transform="translate(12 14)"/>
<path d="M660 130 L1260 130 L1260 940 L1230 958 L1200 944 L1170 960 L1140 946 L660 956 Z" fill="url(#paper)"/>
<text x="960" y="250" text-anchor="middle" font-family="{SANS}" font-weight="900" font-size="104" fill="{accent}" letter-spacing="8">MISSING</text>
<rect x="740" y="300" width="440" height="410" fill="url(#photo)"/>
<g clip-path="url(#ph)">{photo}</g>
<rect x="740" y="300" width="440" height="410" fill="#000" opacity="0.15"/>
{name_text}
<g fill="#4a4237" opacity="0.6"><rect x="740" y="880" width="440" height="10"/></g>
{staples}
</g>
<ellipse cx="960" cy="540" rx="520" ry="560" fill="#d8c9a0" opacity="0.06" filter="url(#blur60)"/>
''', POSTER_DEFS + '<clipPath id="ph"><rect x="740" y="300" width="440" height="410"/></clipPath>')


scenes = {}

# s1 — night street in a mountain town, poles, one poster under a lamp
xs = [180, 640, 1100, 1560, 2000]
tops = [300, 330, 300, 320, 300]
poles = "".join(pole(x, t, 900) for x, t in zip(xs, tops))
scenes["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#skn)"/>{stars(140, 520)}{moon(1500, 190, 64)}
{mountains(720, "#121528", 3)}{mountains(780, "#0c0e1c", 5)}
<g fill="#08090f"><rect x="0" y="640" width="260" height="260"/><polygon points="-20,650 130,560 280,650"/>
<rect x="1500" y="660" width="420" height="240"/><polygon points="1480,670 1700,580 1940,670"/></g>
{lit_window(1560, 720, 70, 60, "#e8a24a")}{lit_window(1780, 720, 70, 60, "#e8a24a")}
{wires(xs, tops)}{poles}
{streetlamp(900, 900, 420)}
{small_poster(1100, 560, 120, 160)}{glow(1100, 640, 120, "#ffd7a0", .18)}
<rect x="0" y="895" width="{W}" height="185" fill="#0b0c14"/>
<path d="M0 960 L{W} 960" stroke="#1c1e2a" stroke-width="6" stroke-dasharray="80 60"/>
{fog(880, op=.16)}{snow(160, .5)}
''', SKYN + POSTER_DEFS)

# s2 — aunt's small snowy house
scenes["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#skn)"/>{stars(160, 480)}
{mountains(640, "#161a30", 9)}{mountains(720, "#0e1122", 4)}
<g fill="#0a0c16">{"".join(f'<polygon points="{x},{780} {x + 40},{640 - (x % 5) * 10} {x + 80},{780}"/>' for x in range(0, 1920, 70))}</g>
<path d="M0 800 C500 770 1400 790 1920 780 L1920 1080 L0 1080Z" fill="#c9cfe0" opacity="0.18"/>
<path d="M0 820 C500 800 1400 810 1920 800 L1920 1080 L0 1080Z" fill="#1a1d2c"/>
{house(760, 880, 420, lit=True)}
<path d="M730 586 L970 432 L1210 586" stroke="#dfe5f3" stroke-width="12" fill="none" opacity="0.55"/>
{pole(1380, 380, 880)}{small_poster(1380, 610, 70, 92, .9)}
<path d="M1100 880 L1060 1080" stroke="#262a3a" stroke-width="60" opacity="0.5"/>
{fog(860, "#aab3c8", .14)}{snow(220, .7)}
''', SKYN + POSTER_DEFS)

# s3 — foggy morning, a poster on every pole down Main Street, people avoiding them
pp = [(300, 1.0), (640, .75), (880, .55), (1050, .42), (1170, .33), (1260, .26)]
row = ""
for x, s in pp:
    t = 760 - 640 * s
    row += pole(x, t, 760 + 220 * s, w=22 * s, col="#1c1f28") + small_poster(x, 760 - 260 * s, 110 * s, 150 * s)
shops = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{900 - y}" fill="#2a2e38" opacity="{o}"/>'
                for x, y, w, o in ((1300, 520, 200, .7), (1500, 470, 160, .8), (1660, 540, 260, .9), (0, 500, 180, .9), (180, 560, 120, .8)))
scenes["s3"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#skm)"/>
{mountains(560, "#5b6272", 2)}
{shops}
<polygon points="300,1080 1240,720 1300,720 1920,1080" fill="#3b3f48"/>
<polygon points="0,1080 0,960 1240,720 300,1080" fill="#2f333c"/>
{fog(700, "#c7ccd6", .35, 200)}
{row}
{figure(1240, 1000, 330, "#15171d")}{figure(1360, 1010, 300, "#15171d")}

{fog(980, "#c7ccd6", .2, 120)}
''', SKYM + POSTER_DEFS)

# s4 — the first poster up close: ELI MARSH
scenes["s4"] = big_poster("man", f'<text x="960" y="820" text-anchor="middle" font-family="{SERIF}" font-weight="bold" font-size="76" fill="#1d1a18" letter-spacing="6">ELI MARSH</text>')

# s5 / s5b — the house next door, lights on, then every light out
def neighbor(lit, door_open):
    return svg(f'''
<rect width="{W}" height="{H}" fill="url(#skn)"/>{stars(120, 460)}
{mountains(660, "#141830", 7)}
<path d="M0 820 C500 800 1400 810 1920 800 L1920 1080 L0 1080Z" fill="#171a28"/>
{house(760, 880, 440, lit=lit, door_open=door_open)}
<g opacity="0.85">{house(-40, 900, 380, lit=True)}</g>
<rect x="400" y="830" width="300" height="10" fill="#06070c"/>{"".join(f'<rect x="{x}" y="790" width="10" height="50" fill="#06070c"/>' for x in range(400, 700, 40))}
{pole(1400, 360, 900)}{small_poster(1400, 600, 70, 92, .9)}
{fog(880, op=.15)}{snow(140, .5)}
''', SKYN + POSTER_DEFS)
scenes["s5"] = neighbor(True, False)
scenes["s5b"] = neighbor(False, True)

# s6 — kitchen: aunt at the table, "What family?"
scenes["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#1c130e"/>
<rect x="0" y="0" width="{W}" height="700" fill="url(#wall6)"/>
<g stroke="#2a1c14" stroke-width="2" opacity=".5">{"".join(f'<line x1="{x}" y1="0" x2="{x}" y2="700"/>' for x in range(0, 1920, 60))}</g>
<rect x="1180" y="180" width="360" height="300" fill="#0a0d1a"/>{stars(0, 0)}
<rect x="1180" y="180" width="360" height="300" fill="none" stroke="#2c1d13" stroke-width="16"/>
<line x1="1360" y1="180" x2="1360" y2="480" stroke="#2c1d13" stroke-width="10"/><line x1="1180" y1="330" x2="1540" y2="330" stroke="#2c1d13" stroke-width="10"/>
<rect x="1400" y="210" width="110" height="100" fill="#000"/>{lit_window(1420, 250, 40, 34, "#3a3a46")}
<line x1="760" y1="0" x2="760" y2="200" stroke="#0c0806" stroke-width="4"/>
<path d="M690 200 L830 200 L800 150 L720 150 Z" fill="#0c0806"/>{glow(760, 230, 160, "#ffb860", .5)}
<rect x="0" y="700" width="{W}" height="380" fill="#120c08"/>
<polygon points="300,700 1500,700 1700,840 120,840" fill="#3a2516"/>
<rect x="120" y="840" width="1580" height="30" fill="#24170e"/>
<g fill="#07050a">
<ellipse cx="900" cy="430" rx="66" ry="80"/><circle cx="900" cy="335" r="44"/>
<path d="M780 720 C780 560 820 500 900 500 C980 500 1020 560 1020 720 Z"/>
<rect x="760" y="560" width="290" height="160" rx="40"/>
</g>
<path d="M900 345 m-45 0 a45 45 0 0 1 90 0" fill="#3a2a1e" opacity=".5"/>
<rect x="1080" y="640" width="70" height="80" rx="10" fill="#d9d3c2"/><path d="M1150 660 q30 10 0 40" stroke="#d9d3c2" stroke-width="10" fill="none"/>
<path d="M1100 620 q10 -30 -5 -60 M1125 620 q10 -30 -5 -60" stroke="#e9e2d0" stroke-width="4" opacity=".35" fill="none"/>
{glow(760, 700, 500, "#ffb860", .12)}
''', '<linearGradient id="wall6" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1a12"/><stop offset="1" stop-color="#3b2619"/></linearGradient>')

# s7 — bedroom window at night, pole with flapping poster outside
scenes["s7"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0b0809"/>
<rect x="560" y="140" width="800" height="720" fill="url(#skn)"/>{''.join(f'<circle cx="{R.randint(580, 1340)}" cy="{R.randint(160, 500)}" r="1.6" fill="#dfe3f5" opacity=".6"/>' for _ in range(50))}
<g clip-path="url(#win)">
{mountains(700, "#141830", 11)}
<path d="M520 760 L1400 740 L1400 900 L520 900Z" fill="#141624"/>
{pole(1080, 200, 880, w=30)}
<g transform="rotate(8 1080 520)">{small_poster(1080, 470, 130, 175)}</g>
<path d="M1016 470 l-30 -18 l10 30z" fill="#d9d3c2"/>
{streetlamp(760, 860, 420, light="#ffcf87", op=.4)}
{snow(90, .6)}
</g>
<rect x="560" y="140" width="800" height="720" fill="none" stroke="#21160f" stroke-width="30"/>
<line x1="960" y1="140" x2="960" y2="860" stroke="#21160f" stroke-width="18"/><line x1="560" y1="500" x2="1360" y2="500" stroke="#21160f" stroke-width="18"/>
<rect x="520" y="860" width="880" height="40" fill="#2a1b12"/>
<path d="M460 100 C520 400 500 700 540 940 L380 940 L380 100Z" fill="#3a1414" opacity=".85"/>
<path d="M1460 100 C1400 400 1420 700 1380 940 L1540 940 L1540 100Z" fill="#3a1414" opacity=".85"/>
<g transform="translate(300 640)"><rect x="-6" y="0" width="12" height="260" fill="#0a0605"/><path d="M-70 0 L70 0 L45 -100 L-45 -100Z" fill="#d79a52"/></g>
{glow(300, 600, 200, "#ffb860", .45)}
<rect x="0" y="900" width="{W}" height="180" fill="#120c09"/>
<ellipse cx="960" cy="500" rx="300" ry="300" fill="#ffb860" opacity=".05" filter="url(#blur60)"/>
''', SKYN + POSTER_DEFS + '<clipPath id="win"><rect x="560" y="140" width="800" height="720"/></clipPath>')

# s8 — the new poster: a photo of me at my window, name blurred
scenes["s8"] = big_poster("window", '<rect x="760" y="770" width="400" height="58" fill="#1d1a18" opacity=".8" filter="url(#blur8)"/>', red=True)

# s9 — the aunt stops at the pole and reads my name; my lit window behind
scenes["s9"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#skn)"/>{stars(90, 400, .5)}
{mountains(640, "#1a1020", 6)}
{house(1080, 860, 420, lit=False)}
{lit_window(1130, 560, 100, 80, "#ffb54a")}
<g fill="#050407"><circle cx="1180" cy="590" r="15"/><rect x="1166" y="604" width="28" height="36"/></g>
<rect x="0" y="860" width="{W}" height="220" fill="#0d0a12"/>
{streetlamp(420, 880, 360, light="#ff5040", op=.5)}
{glow(800, 560, 260, "#ff3b2f", .22)}
{pole(860, 260, 900, w=30)}{small_poster(860, 470, 150, 200)}
<g fill="#050306">
<circle cx="720" cy="530" r="30"/><circle cx="706" cy="500" r="17"/>
<path d="M670 880 L684 600 C690 572 750 572 758 600 L782 880 Z"/>
<path d="M752 610 L800 650" stroke="#050306" stroke-width="16" stroke-linecap="round"/>
</g>
<path d="M684 600 C690 572 750 572 758 600 L782 880" stroke="#ff5a48" stroke-width="3" fill="none" opacity=".55"/>
<path d="M745 512 a30 30 0 0 1 0 38" stroke="#ff5a48" stroke-width="3" fill="none" opacity=".6"/>
{fog(860, "#a07a88", .15)}{snow(120, .5)}
''', SKYN + POSTER_DEFS)

for name, s in scenes.items():
    save(name, s)
print("drew", ", ".join(scenes))
