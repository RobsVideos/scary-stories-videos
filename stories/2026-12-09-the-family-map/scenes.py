"""Scenes for The Family Map."""
import sys, random, math
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(33)
WARM = "#ffb54a"
RED = "#e0313a"
BLUE = "#4aa3ff"

DEFS = (sky("night", "#04050c", "#0e1426", "#222a42")
        + sky("dusk", "#05060f", "#1b1638", "#3b2343")
        + '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1a10"/><stop offset="1" stop-color="#0d0805"/></linearGradient>'
        + '<linearGradient id="hall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a12"/><stop offset="1" stop-color="#1a1520"/></linearGradient>'
        + '<radialGradient id="screenglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#9cc8ff" stop-opacity="0.35"/><stop offset="1" stop-color="#9cc8ff" stop-opacity="0"/></radialGradient>'
        + '<radialGradient id="candle" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffcf7a" stop-opacity="0.9"/><stop offset="1" stop-color="#ff9a3a" stop-opacity="0"/></radialGradient>'
        + '<clipPath id="scr"><rect x="-170" y="-350" width="340" height="700" rx="34"/></clipPath>'
        + '<clipPath id="scrL"><rect x="-210" y="-430" width="420" height="860" rx="40"/></clipPath>')


def avatar(cx, cy, r, ring, skin="#c9a07a", hair="#2a1a12", op=1.0):
    """Round profile picture: colored ring, head and shoulders."""
    return (f'<g opacity="{op}"><circle cx="{cx}" cy="{cy}" r="{r * 1.25:.0f}" fill="{ring}" opacity="0.35" filter="url(#blur8)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ring}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * .84:.0f}" fill="#1d2433"/>'
            f'<clipPath id="av{cx}_{cy}"><circle cx="{cx}" cy="{cy}" r="{r * .84:.0f}"/></clipPath>'
            f'<g clip-path="url(#av{cx}_{cy})">'
            f'<ellipse cx="{cx}" cy="{cy + r * .95:.0f}" rx="{r * .7:.0f}" ry="{r * .55:.0f}" fill="#46506a"/>'
            f'<circle cx="{cx}" cy="{cy - r * .12:.0f}" r="{r * .36:.0f}" fill="{skin}"/>'
            f'<path d="M{cx - r * .38:.0f} {cy - r * .12:.0f} C{cx - r * .4:.0f} {cy - r * .62:.0f} {cx + r * .4:.0f} {cy - r * .62:.0f} {cx + r * .38:.0f} {cy - r * .14:.0f} C{cx + r * .2:.0f} {cy - r * .34:.0f} {cx - r * .2:.0f} {cy - r * .34:.0f} {cx - r * .38:.0f} {cy - r * .12:.0f}Z" fill="{hair}"/>'
            f'</g></g>')


def map_bg(w, h, seed=3):
    """Dark street map filling a (-w/2,-h/2) box."""
    rr = random.Random(seed)
    out = [f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#121a26"/>',
           f'<path d="M{-w / 2} {h * .18} C{-w * .2} {h * .1} {w * .1} {h * .3} {w / 2} {h * .22} L{w / 2} {h * .3} C{w * .1} {h * .38} {-w * .2} {h * .18} {-w / 2} {h * .26}Z" fill="#14304a"/>',
           f'<rect x="{-w * .42}" y="{-h * .4}" width="{w * .3}" height="{h * .16}" rx="10" fill="#15281c"/>']
    for i in range(9):
        y = -h / 2 + (i + .5) * h / 9 + rr.randint(-10, 10)
        out.append(f'<line x1="{-w / 2}" y1="{y:.0f}" x2="{w / 2}" y2="{y + rr.randint(-30, 30):.0f}" stroke="#243247" stroke-width="{rr.choice([3, 3, 6])}"/>')
    for i in range(6):
        x = -w / 2 + (i + .5) * w / 6 + rr.randint(-10, 10)
        out.append(f'<line x1="{x:.0f}" y1="{-h / 2}" x2="{x + rr.randint(-40, 40):.0f}" y2="{h / 2}" stroke="#243247" stroke-width="{rr.choice([3, 4, 8])}"/>')
    out.append(f'<path d="M{-w / 2} {-h * .05} C{-w * .1} {-h * .12} {w * .15} {h * .02} {w / 2} {-h * .08}" stroke="#3a4a62" stroke-width="10" fill="none"/>')
    return "".join(out)


def house_pin(x, y, s=1.0, color="#e9e2d0"):
    return (f'<g transform="translate({x} {y}) scale({s})"><polygon points="-26,0 0,-24 26,0 20,0 20,24 -20,24 -20,0" fill="{color}"/>'
            f'<rect x="-6" y="8" width="12" height="16" fill="#121a26"/></g>')


def phone(cx, cy, screen, big=False, tilt=0):
    w, h = (420, 860) if big else (340, 700)
    clip = "scrL" if big else "scr"
    return (f'<g transform="translate({cx} {cy}) rotate({tilt})">'
            f'<rect x="{-w / 2 - 70}" y="{-h / 2 - 70}" width="{w + 140}" height="{h + 140}" fill="url(#screenglow)"/>'
            f'<rect x="{-w / 2 - 16}" y="{-h / 2 - 16}" width="{w + 32}" height="{h + 32}" rx="{52 if big else 46}" fill="#0b0b10" stroke="#2c2f3a" stroke-width="4"/>'
            f'<g clip-path="url(#{clip})">{screen}</g>'
            f'<rect x="-40" y="{-h / 2 + 12}" width="80" height="20" rx="10" fill="#050507"/></g>')


def hand(cx, cy, s=1.0):
    """Silhouette of fingers wrapping the phone's left and right edges from below."""
    return (f'<g transform="translate({cx} {cy}) scale({s})" fill="#1a1210">'
            f'<path d="M-200 520 C-240 380 -230 260 -200 180 L-170 170 C-160 260 -150 340 -120 420 L-60 560 Z"/>'
            f'<path d="M-205 210 C-235 205 -240 175 -212 165 L-180 160 L-178 205Z"/>'
            f'<path d="M188 90 C215 85 222 110 200 122 L178 128Z"/><path d="M190 160 C220 158 225 185 200 196 L178 200Z"/>'
            f'<path d="M192 235 C222 234 226 262 200 272 L178 274Z"/>'
            f'<path d="M150 560 C190 440 200 330 190 280 L176 300 C160 400 120 480 80 560Z"/></g>')


def stairs_up(lit=True, figure_on=False):
    """View from the bottom of a staircase up to a hallway with a bathroom door."""
    steps = []
    for i in range(10):
        y = 1080 - i * 52
        x0 = 640 + i * 22; x1 = 1280 - i * 22
        steps.append(f'<rect x="{x0}" y="{y - 52}" width="{x1 - x0}" height="52" fill="{"#21160f" if i % 2 else "#2a1c13"}"/>'
                     f'<rect x="{x0}" y="{y - 52}" width="{x1 - x0}" height="7" fill="#3a2a1c"/>')
    rail = "".join(f'<rect x="{1290 + i * -0 - i * 22}" y="{1080 - i * 52 - 130}" width="9" height="130" fill="#0e0907"/>' for i in range(0, 10))
    door_light = (f'<polygon points="1010,250 1120,250 1120,520 1010,520" fill="{WARM}" opacity="0.9"/>'
                  f'<polygon points="1010,520 1120,520 1260,560 960,560" fill="{WARM}" opacity="0.35"/>'
                  + glow(1070, 380, 140, WARM, .45)
                  + "".join(f'<ellipse cx="{1060 + R.randint(-40, 60)}" cy="{R.randint(240, 420)}" rx="{R.randint(50, 110)}" ry="{R.randint(20, 40)}" fill="#e8e4dc" opacity="0.10" filter="url(#blur30)"/>' for _ in range(7))) if lit else ""
    fig = ""
    if figure_on:
        fig = (f'<g>{figure(900, 562, 340, "#030203")}</g>' + eyes(900, 562 - 306, 18, 4.5, RED))
    prints = ""
    if figure_on:
        prints = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="7" fill="#9fb4e8" opacity="0.35"/>' for x, y in ((1040, 540), (1000, 548), (960, 544), (930, 552)))
    return (f'<rect width="{W}" height="{H}" fill="url(#hall)"/>'
            f'<rect x="560" y="120" width="800" height="440" fill="#14111a"/>'
            f'<rect x="560" y="545" width="800" height="20" fill="#1e1712"/>'
            f'<rect x="1000" y="240" width="130" height="285" fill="#050407"/>'
            f'{door_light}'
            f'<rect x="1120" y="240" width="18" height="285" fill="#2a2018" transform="skewY(4)"/>'
            f'<rect x="640" y="230" width="90" height="120" fill="#1c1822" stroke="#0a080c" stroke-width="6"/>'
            f'{prints}{fig}'
            f'<polygon points="0,0 560,120 560,1080 0,1080" fill="#0d0b11"/><polygon points="1920,0 1360,120 1360,1080 1920,1080" fill="#0f0c13"/>'
            + "".join(steps) + rail +
            f'<path d="M1290 950 L1090 432" stroke="#1a110c" stroke-width="16" stroke-linecap="round"/>'
            + fog(560, "#aab3c8", .05, 60))


S = {}

# s1 — hand holding phone showing the family map
screen1 = (map_bg(340, 700, 3) + house_pin(-60, 110, 1.1)
           + avatar(-60, 60, 38, BLUE) + avatar(110, -200, 34, "#ff8a3d", "#d8b08a", "#3a2a1a") + avatar(150, -150, 34, "#b06cff", "#c99a72", "#151010")
           + avatar(-110, -260, 34, "#3ddc84", "#d2a77e", "#1a120c")
           + f'<rect x="-170" y="250" width="340" height="100" fill="#0e131c"/>'
           + "".join(f'<circle cx="{-110 + i * 72}" cy="295" r="22" fill="{c}" opacity="0.85"/>' for i, c in enumerate((BLUE, "#ff8a3d", "#b06cff", "#3ddc84"))))
S["s1"] = svg(
    f'<rect width="{W}" height="{H}" fill="#07070c"/>'
    f'<rect x="0" y="760" width="{W}" height="320" fill="#120d0a"/><rect x="0" y="760" width="{W}" height="6" fill="#20160f"/>'
    + lit_window(260, 260, 180, 240, "#2a3a5a") + glow(1500, 300, 160, WARM, .12)
    + phone(960, 520, screen1, tilt=-4) + hand(960, 520, 1.0),
    DEFS)

# s2 — team bus heading north on a dark highway
bus_windows = "".join(f'<rect x="{x}" y="548" width="62" height="52" rx="6" fill="#ffd08a" opacity="0.85"/>' for x in range(760, 1240, 76))
pines = "".join(f'<polygon points="{x},{760 - h} {x - h * .22:.0f},760 {x + h * .22:.0f},760" fill="#070910"/>' for x, h in [(R.randint(0, 1920), R.randint(120, 300)) for _ in range(46)])
S["s2"] = svg(
    f'<rect width="{W}" height="{H}" fill="url(#night)"/>{stars(140, 500)}{moon(1340, 210, 70)}'
    f'<path d="M0 640 L300 420 L520 560 L780 360 L1060 580 L1320 400 L1600 560 L1920 440 L1920 760 L0 760Z" fill="#111626"/>'
    f'{pines}'
    f'<rect x="0" y="700" width="{W}" height="380" fill="#0b0c12"/>'
    f'<path d="M0 760 L1920 690" stroke="#e8e0c0" stroke-width="5" stroke-dasharray="60 50" opacity="0.5"/>'
    f'<g><rect x="700" y="520" width="620" height="190" rx="22" fill="#e0b23a"/><rect x="700" y="520" width="620" height="190" rx="22" fill="#000" opacity="0.35"/>'
    f'{bus_windows}<rect x="1260" y="548" width="50" height="90" rx="6" fill="#ffd08a" opacity="0.6"/>'
    f'<rect x="700" y="640" width="620" height="10" fill="#1a1408"/>'
    f'<circle cx="800" cy="712" r="38" fill="#08080a"/><circle cx="800" cy="712" r="14" fill="#3a3a44"/>'
    f'<circle cx="1200" cy="712" r="38" fill="#08080a"/><circle cx="1200" cy="712" r="14" fill="#3a3a44"/>'
    f'<rect x="1318" y="660" width="14" height="22" fill="#fff4c8"/></g>'
    f'<polygon points="1330,660 1920,560 1920,820 1330,690" fill="#fff4c8" opacity="0.12"/>'
    f'<rect x="690" y="660" width="12" height="22" fill="{RED}"/>{glow(696, 671, 30, RED, .6)}'
    + fog(760, "#aab3c8", .10),
    DEFS)

# s3 — the family house, almost dark, empty driveway
S["s3"] = svg(
    f'<rect width="{W}" height="{H}" fill="url(#dusk)"/>{stars(120, 520)}'
    f'<path d="M0 760 C500 740 1400 750 1920 740 L1920 1080 L0 1080Z" fill="#141022"/>'
    f'<g fill="#08070d"><polygon points="640,780 640,470 960,300 1280,470 1280,780"/>'
    f'<polygon points="600,480 960,280 1320,480 1300,490 960,305 620,490"/>'
    f'<rect x="1140" y="320" width="50" height="110"/></g>'
    + lit_window(720, 520, 110, 120, "#1a2236") + lit_window(1090, 520, 110, 120, "#1a2236")
    + lit_window(905, 400, 110, 110, "#7fb2ff")
    + f'<rect x="880" y="620" width="80" height="160" fill="#1a1208"/><circle cx="946" cy="700" r="5" fill="#a7853f"/>'
    + glow(920, 610, 26, WARM, .7) + f'<circle cx="920" cy="606" r="7" fill="#ffd590"/>'
    + f'<polygon points="1000,780 1260,780 1500,1080 1060,1080" fill="#1c1828"/>'
    + dead_tree(380, 790, 380) + dead_tree(1560, 790, 300, s=.8)
    + grass(1080, 220, "#07060d", (20, 46)) + fog(800, "#8a87a8", .10, 70),
    DEFS)

# s4 — the map: brother's face on top of mine at home
screen4 = (map_bg(420, 860, 5)
           + f'<circle cx="0" cy="40" r="170" fill="{RED}" opacity="0.18" filter="url(#blur30)"/>'
           + f'<circle cx="0" cy="40" r="120" fill="none" stroke="{RED}" stroke-width="3" opacity="0.5"/>'
           + house_pin(0, 170, 1.6)
           + avatar(-22, 50, 62, BLUE) + avatar(34, 20, 62, "#3ddc84", "#d2a77e", "#1a120c")
           + f'<rect x="-210" y="300" width="420" height="140" fill="#0e131c"/>'
           + f'<circle cx="-130" cy="360" r="30" fill="#3ddc84"/><rect x="-80" y="345" width="200" height="14" rx="7" fill="#3a4658"/><rect x="-80" y="370" width="130" height="12" rx="6" fill="#2a3444"/>')
S["s4"] = svg(
    f'<rect width="{W}" height="{H}" fill="#050508"/>' + glow(960, 540, 420, "#2a0a10", .5)
    + phone(960, 540, screen4, big=True),
    DEFS)

# s5 — looking up the stairs, the bathroom light on, steam
S["s5"] = svg(stairs_up(True, False), DEFS)

# s6 — the text: "Where are you?" and a photo from the dark bus
bus_photo = ('<rect x="-150" y="-80" width="260" height="300" rx="18" fill="#0c0f18"/>'
             '<rect x="-150" y="-80" width="260" height="300" rx="18" fill="none" stroke="#2a3344" stroke-width="3"/>'
             + "".join(f'<g fill="#1b2130"><rect x="{x - 30}" y="{y}" width="60" height="70" rx="12"/><circle cx="{x}" cy="{y - 10}" r="18" fill="#141924"/></g>'
                       for x, y in ((-90, 40), (40, 40), (-90, 130), (40, 130)))
             + '<rect x="-140" y="-70" width="240" height="70" rx="10" fill="#1a2a44" opacity="0.6"/>'
             + '<circle cx="-20" cy="10" r="34" fill="#c9a07a"/><path d="M-54 6 C-54 -34 14 -34 14 4 C0 -12 -40 -12 -54 6Z" fill="#1a120c"/>'
             '<ellipse cx="-20" cy="80" rx="58" ry="40" fill="#2c6b46"/>')
screen6 = (f'<rect x="-170" y="-350" width="340" height="700" fill="#0f1218"/>'
           f'<rect x="-170" y="-350" width="340" height="80" fill="#171b24"/>'
           + avatar(-110, -310, 22, "#3ddc84", "#d2a77e", "#1a120c")
           + f'<rect x="-40" y="-240" width="196" height="56" rx="26" fill="{BLUE}"/>'
           f'<text x="58" y="-204" text-anchor="middle" font-family="{SANS}" font-size="22" fill="#fff">Where are you?</text>'
           f'<g transform="translate(-10 0)">{bus_photo}</g>')
S["s6"] = svg(
    f'<rect width="{W}" height="{H}" fill="#06060a"/>'
    f'<rect x="0" y="780" width="{W}" height="300" fill="#100c0a"/>'
    + phone(960, 520, screen6, tilt=3) + hand(960, 520, 1.0),
    DEFS)

# s7 — wet footsteps stop at the top of the stairs
S["s7"] = svg(stairs_up(True, True), DEFS)

# s8 — phone buzzing on the dark table: a text from Mom
screen8 = (f'<rect x="-170" y="-350" width="340" height="700" fill="#0b0d14"/>'
           f'<text x="0" y="-170" text-anchor="middle" font-family="{SANS}" font-size="84" fill="#dfe6f5" font-weight="300">10:42</text>'
           f'<rect x="-150" y="-60" width="300" height="130" rx="24" fill="#202634"/>'
           + avatar(-100, 5, 32, "#ff8a3d", "#d8b08a", "#3a2a1a")
           + f'<text x="-50" y="-8" font-family="{SANS}" font-size="26" fill="#fff" font-weight="700">Mom</text>'
           f'<rect x="-50" y="12" width="170" height="12" rx="6" fill="#4a5468"/><rect x="-50" y="34" width="120" height="12" rx="6" fill="#3a4456"/>')
S["s8"] = svg(
    f'<rect width="{W}" height="{H}" fill="#050508"/>'
    f'<polygon points="0,640 1920,640 1920,1080 0,1080" fill="url(#wood)"/>'
    + glow(960, 560, 300, "#6a8ad0", .18)
    + f'<g transform="translate(960 600) scale(1 0.62)">{phone(0, 0, screen8)}</g>'
    + "".join(f'<path d="M{760 - i * 26} {420 - i * 10} q-16 40 0 80" stroke="#9cc8ff" stroke-width="4" fill="none" opacity="{.5 - i * .15:.2f}"/>'
              f'<path d="M{1160 + i * 26} {420 - i * 10} q16 40 0 80" stroke="#9cc8ff" stroke-width="4" fill="none" opacity="{.5 - i * .15:.2f}"/>' for i in range(3)),
    DEFS)

# s9 — across town: the dinner party, parents... and "me" sitting between them
def person(cx, base, s=1.0, col="#0a0607"):
    return (f'<g fill="{col}" transform="translate({cx} {base}) scale({s})">'
            f'<circle cx="0" cy="-230" r="42"/><path d="M-80 0 C-90 -120 -70 -170 0 -180 C70 -170 90 -120 80 0Z"/></g>')
S["s9"] = svg(
    f'<rect width="{W}" height="{H}" fill="#0a0608"/>'
    f'<rect x="520" y="160" width="880" height="700" fill="#3a1e10"/>'
    + glow(960, 520, 380, "#ff9a3a", .45)
    + f'<rect x="520" y="160" width="880" height="700" fill="url(#candle)" opacity="0.5"/>'
    + f'<rect x="560" y="200" width="160" height="200" fill="#4a2a16" stroke="#2a160a" stroke-width="8"/>'
    + person(700, 640, 1.0) + person(1220, 640, 1.05) + person(960, 650, 0.92, "#050304")
    + eyes(960, 650 - 0.92 * 232, 20, 4.5, RED)
    + f'<rect x="560" y="620" width="800" height="40" fill="#e8dcc0"/><rect x="560" y="660" width="800" height="200" fill="#2a170c"/>'
    + "".join(f'<rect x="{x}" y="560" width="12" height="60" fill="#f0e6d0"/>' + glow(x + 6, 552, 30, "#ffcf7a", .9) + f'<ellipse cx="{x + 6}" cy="552" rx="6" ry="12" fill="#fff0c0"/>' for x in (820, 1090))
    + "".join(f'<ellipse cx="{x}" cy="628" rx="46" ry="10" fill="#cfc6b4"/>' for x in (700, 960, 1220))
    + f'<g fill="#07050a"><rect x="0" y="0" width="520" height="1080"/><rect x="1400" y="0" width="520" height="1080"/>'
    f'<rect x="0" y="0" width="{W}" height="160"/><rect x="0" y="860" width="{W}" height="220"/>'
    f'<rect x="520" y="300" width="880" height="14"/></g>'
    + f'<g opacity="0.5">' + "".join(f'<circle cx="{R.randint(520, 1400)}" cy="{R.randint(160, 860)}" r="{R.uniform(1.5, 4):.1f}" fill="#cfd6e6"/>' for _ in range(60)) + '</g>'
    + f'<rect x="0" y="860" width="{W}" height="220" fill="#0d0b12"/>' + grass(1080, 200, "#050408", (20, 50)),
    DEFS)

for k, v in S.items():
    save(k, v)
print("ok", list(S))
