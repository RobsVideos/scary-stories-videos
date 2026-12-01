"""Scenes for The Carolers."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

DEFS = (sky("snowsky", "#04060e", "#141a33", "#2c3350")
        + '<linearGradient id="wallin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c120e"/><stop offset="1" stop-color="#2e1d15"/></linearGradient>'
        + '<linearGradient id="frost" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#25324a"/><stop offset="1" stop-color="#3b4660"/></linearGradient>'
        + '<filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter><filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>'
        + '<clipPath id="pane"><rect x="800" y="250" width="320" height="380" rx="150"/></clipPath>')


def snowfall(n, ymax=H, op=0.7, big=False):
    return "".join(f'<circle cx="{rnd.randint(0, W)}" cy="{rnd.randint(0, ymax)}" r="{rnd.choice([2, 2.5, 3, 4] + ([6, 8] if big else []))}" '
                   f'fill="#eef2ff" opacity="{rnd.uniform(0.25, op):.2f}"/>' for _ in range(n))


def lantern(x, y, s=1.0, color="#ffb54a", op=0.9):
    """Hand lantern hanging from (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<line x1="0" y1="0" x2="0" y2="18" stroke="#111" stroke-width="3"/>'
            f'<path d="M-14 18 h28 l-4 10 h-20z" fill="#14100c"/>'
            f'<rect x="-11" y="28" width="22" height="34" fill="{color}" opacity="{op}"/>'
            f'<rect x="-14" y="62" width="28" height="6" fill="#14100c"/></g>'
            + glow(x, y + 45 * s, 55 * s, color, 0.55 * op))


def child(cx, base, h=170, color="#0b0a12", scarf="#8c1c1c"):
    """Small caroler: bobble hat, coat, scarf, songbook."""
    r = h * 0.14
    return (f'<g><path d="M{cx - h * .2:.0f} {base} L{cx - h * .15:.0f} {base - h * .62:.0f} Q{cx:.0f} {base - h * .72:.0f} {cx + h * .15:.0f} {base - h * .62:.0f} L{cx + h * .2:.0f} {base}Z" fill="{color}"/>'
            f'<circle cx="{cx}" cy="{base - h * .76:.0f}" r="{r:.0f}" fill="{color}"/>'
            f'<path d="M{cx - r:.0f} {base - h * .8:.0f} Q{cx:.0f} {base - h * 1.02:.0f} {cx + r:.0f} {base - h * .8:.0f}Z" fill="{scarf}"/>'
            f'<circle cx="{cx}" cy="{base - h * .95:.0f}" r="{r * .35:.0f}" fill="#e8e2d6"/>'
            f'<rect x="{cx - h * .16:.0f}" y="{base - h * .64:.0f}" width="{h * .32:.0f}" height="{h * .07:.0f}" fill="{scarf}"/>'
            f'<rect x="{cx - h * .1:.0f}" y="{base - h * .5:.0f}" width="{h * .2:.0f}" height="{h * .13:.0f}" fill="#d9cfb8"/></g>')


def tall(cx, base, h=520, color="#040306", lamp=True, lamp_color="#ffb54a"):
    """Tall robed caroler holding a lantern out on a pole."""
    o = figure(cx, base, h, color)
    # hood point and long robe hem
    o += f'<path d="M{cx - h * .07:.0f} {base - h * .9:.0f} Q{cx:.0f} {base - h * 1.06:.0f} {cx + h * .07:.0f} {base - h * .9:.0f}Z" fill="{color}"/>'
    o += f'<path d="M{cx - h * .14:.0f} {base} Q{cx:.0f} {base - h * .05:.0f} {cx + h * .14:.0f} {base} L{cx + h * .11:.0f} {base - h * .5:.0f} L{cx - h * .11:.0f} {base - h * .5:.0f}Z" fill="{color}"/>'
    if lamp:
        px, py = cx + h * .3, base - h * .62
        o += f'<line x1="{cx + h * .16:.0f}" y1="{base - h * .3:.0f}" x2="{px:.0f}" y2="{py:.0f}" stroke="{color}" stroke-width="6"/>'
        o += lantern(px, py, h / 520, lamp_color)
    return o


def house(x, base, w, h, color="#090a14", win="#ffb54a", lit=True):
    o = (f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="{color}"/>'
         f'<polygon points="{x - 20},{base - h} {x + w / 2},{base - h - w * .45} {x + w + 20},{base - h}" fill="{color}"/>'
         f'<polygon points="{x - 20},{base - h} {x + w / 2},{base - h - w * .45} {x + w + 20},{base - h} {x + w + 10},{base - h + 6} {x + w / 2},{base - h - w * .45 + 16} {x - 10},{base - h + 6}" fill="#dfe6f5" opacity="0.8"/>')
    if lit:
        o += lit_window(x + w * .18, base - h * .7, w * .22, h * .3, win)
        o += lit_window(x + w * .6, base - h * .7, w * .22, h * .3, win)
    return o


# S1 — Linden Street on Christmas Eve, children carolers with lanterns
s1 = f'''<rect width="{W}" height="{H}" fill="url(#snowsky)"/>{stars(90, 420, 0.5)}{moon(1400, 200, 70)}
{house(150, 760, 300, 230)}{house(560, 740, 260, 210, win="#ffc46a")}{house(1150, 750, 280, 220)}{house(1520, 760, 300, 240, lit=False)}
<g fill="#0b2018"><polygon points="960,430 880,640 1040,640"/><polygon points="960,470 860,720 1060,720"/></g>
{"".join(f'<circle cx="{960 + dx}" cy="{y}" r="7" fill="{c}"/>' for dx, y, c in [(-30, 560, "#ff4a3a"), (35, 600, "#ffcf5a"), (-60, 660, "#5ab0ff"), (50, 690, "#ff4a3a"), (0, 520, "#ffcf5a"), (-10, 630, "#7aff8a")])}
{glow(960, 600, 120, "#ffcf5a", 0.18)}
<path d="M0 760 C400 740 1500 750 1920 760 L1920 1080 L0 1080Z" fill="#c9d2e6"/>
<path d="M0 800 C500 790 1400 800 1920 795 L1920 1080 L0 1080Z" fill="#aeb8d0"/>
<path d="M760 1080 L900 780 L1020 780 L1160 1080Z" fill="#8c97b2" opacity="0.6"/>
{"".join(f'<rect x="{x}" y="{y}" width="{w}" height="10" rx="5" fill="#6d7894" opacity="0.6"/>' for x, y, w in [(905, 830, 20), (950, 870, 22), (920, 920, 24), (975, 970, 26)])}
{child(830, 900, 190, scarf="#8c1c1c")}{lantern(880, 740, 1.0)}
{child(950, 910, 160, scarf="#1c5a3a")}{child(1060, 900, 200, scarf="#8c1c1c")}{lantern(1115, 730, 1.0)}
{child(1160, 905, 150, scarf="#3a4a8c")}
{fog(780, "#dfe6f5", 0.12)}{snowfall(260, op=0.8)}'''
save("s1", svg(s1, DEFS))

# S2 — grandfather's porch: wreath, warm light, cocoa tray
s2 = f'''<rect width="{W}" height="{H}" fill="#0a0910"/>
<rect x="0" y="0" width="{W}" height="860" fill="#1a1620"/>
{"".join(f'<rect x="0" y="{y}" width="{W}" height="4" fill="#100d15"/>' for y in range(30, 860, 48))}
<rect x="780" y="160" width="360" height="700" fill="#3a1a14"/><rect x="760" y="140" width="400" height="20" fill="#120e14"/>
<rect x="740" y="140" width="22" height="720" fill="#120e14"/><rect x="1158" y="140" width="22" height="720" fill="#120e14"/>
<rect x="830" y="560" width="120" height="250" fill="none" stroke="#2a120e" stroke-width="6"/><rect x="970" y="560" width="120" height="250" fill="none" stroke="#2a120e" stroke-width="6"/>
<rect x="840" y="200" width="240" height="160" rx="6" fill="url(#frost)"/>
<circle cx="1100" cy="560" r="12" fill="#c9a23a"/>
<circle cx="960" cy="440" r="85" fill="none" stroke="#14301f" stroke-width="40"/>
{"".join(f'<circle cx="{960 + 85 * __import__("math").cos(a / 10 * 6.283):.0f}" cy="{440 + 85 * __import__("math").sin(a / 10 * 6.283):.0f}" r="9" fill="#b01a22"/>' for a in range(10))}
<path d="M935 520 l-25 45 l30 -12 l20 12 l-25 -45z" fill="#b01a22"/>
<rect x="1240" y="210" width="60" height="80" fill="#14100c"/>{glow(1270, 260, 120, "#ffb54a", 0.6)}<rect x="1252" y="222" width="36" height="56" fill="#ffcf7a"/>
<polygon points="1100,860 1440,860 1600,1080 940,1080" fill="#ffb54a" opacity="0.07"/>
<rect x="0" y="860" width="{W}" height="220" fill="#241a18"/>
{"".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#150f0e" stroke-width="3"/>' for y in (900, 950, 1010))}
<rect x="1220" y="720" width="360" height="30" fill="#2c1e16"/><rect x="1240" y="750" width="20" height="110" fill="#1b130e"/><rect x="1540" y="750" width="20" height="110" fill="#1b130e"/>
{"".join(f'<g><rect x="{x}" y="660" width="54" height="60" rx="6" fill="#d8cfc0"/><path d="M{x + 54} 675 q24 0 24 18 q0 18 -24 18" stroke="#d8cfc0" stroke-width="7" fill="none"/><ellipse cx="{x + 27}" cy="664" rx="22" ry="5" fill="#4a2a18"/>'
            f'<path d="M{x + 18} 650 q-12 -24 4 -44 q14 -20 0 -40" stroke="#e8e8f0" stroke-width="5" fill="none" opacity="0.3" filter="url(#blur4)"/></g>' for x in (1270, 1370, 1470))}
{snowfall(80, op=0.5)}'''
save("s2", svg(s2, DEFS))

# S3 — alone inside: empty armchair, small tree, window with child carolers outside
s3 = f'''<rect width="{W}" height="{H}" fill="url(#wallin)"/>
{"".join(f'<rect x="{x}" y="0" width="3" height="820" fill="#24170f"/>' for x in range(0, W, 70))}
<rect x="900" y="180" width="520" height="440" fill="#0d1224"/><rect x="900" y="180" width="520" height="440" fill="url(#snowsky)" opacity="0.8"/>
<svg x="900" y="180" width="520" height="440" viewBox="700 500 700 590"><path d="M0 900 L1920 900 L1920 1100 L0 1100Z" fill="#aeb8d0"/>{child(860, 1040, 230)}{lantern(920, 860, 1.2)}{child(990, 1050, 200, scarf="#1c5a3a")}{child(1120, 1040, 240)}{lantern(1180, 850, 1.2)}{snowfall(80, 1100, 0.8)}</svg>
<rect x="890" y="170" width="540" height="20" fill="#120b08"/><rect x="890" y="610" width="540" height="24" fill="#120b08"/>
<rect x="890" y="170" width="20" height="460" fill="#120b08"/><rect x="1410" y="170" width="20" height="460" fill="#120b08"/><rect x="1150" y="170" width="16" height="460" fill="#120b08"/><rect x="890" y="390" width="540" height="14" fill="#120b08"/>
<rect x="0" y="820" width="{W}" height="260" fill="#1a100b"/>
<ellipse cx="760" cy="980" rx="420" ry="70" fill="#4a1a18" opacity="0.6"/>
<g fill="#2a1712"><path d="M500 900 L500 560 Q500 470 600 470 L760 470 Q860 470 860 560 L860 900Z"/>
<rect x="440" y="680" width="100" height="220" rx="30"/><rect x="820" y="680" width="100" height="220" rx="30"/><rect x="480" y="760" width="400" height="90" fill="#341d16"/></g>
<rect x="470" y="900" width="16" height="40" fill="#120b08"/><rect x="876" y="900" width="16" height="40" fill="#120b08"/>
<rect x="560" y="700" width="70" height="44" rx="10" fill="#6b5a44" transform="rotate(-12 595 720)"/>
<g fill="#0e2a1c"><polygon points="1620,520 1530,760 1710,760"/><polygon points="1620,580 1500,860 1740,860"/></g><rect x="1600" y="860" width="40" height="50" fill="#3a2214"/>
{"".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{c}"/>' for x, y, c in [(1600, 660, "#ffcf5a"), (1650, 720, "#ff4a3a"), (1580, 790, "#5ab0ff"), (1660, 820, "#ffcf5a"), (1625, 600, "#ff4a3a")])}
{glow(1620, 700, 160, "#ffcf5a", 0.22)}
<rect x="300" y="420" width="12" height="400" fill="#120b08"/><path d="M250 420 L362 420 L330 330 L282 330Z" fill="#c9a06a" opacity="0.8"/>{glow(306, 400, 160, "#ffb54a", 0.35)}'''
save("s3", svg(s3, DEFS))

# S4 — grandfather clock at midnight in the dark hall
import math
def hand(cx, cy, ang, ln, w):
    a = math.radians(ang - 90)
    return f'<line x1="{cx}" y1="{cy}" x2="{cx + ln * math.cos(a):.0f}" y2="{cy + ln * math.sin(a):.0f}" stroke="#14100c" stroke-width="{w}" stroke-linecap="round"/>'
ticks = "".join(f'<line x1="{960 + 92 * math.cos(math.radians(i * 30)):.0f}" y1="{330 + 92 * math.sin(math.radians(i * 30)):.0f}" x2="{960 + 108 * math.cos(math.radians(i * 30)):.0f}" y2="{330 + 108 * math.sin(math.radians(i * 30)):.0f}" stroke="#2a2018" stroke-width="7"/>' for i in range(12))
s4 = f'''<rect width="{W}" height="{H}" fill="#0a0708"/>
{"".join(f'<rect x="{x}" y="0" width="3" height="900" fill="#140d0c"/>' for x in range(0, W, 70))}
<polygon points="1350,0 1700,0 1500,1080 1100,1080" fill="#9fb4e8" opacity="0.05"/>
<path d="M820 980 L820 360 Q820 170 960 170 Q1100 170 1100 360 L1100 980Z" fill="#2a160f"/>
<path d="M840 980 L840 360 Q840 190 960 190 Q1080 190 1080 360 L1080 980Z" fill="#1c0f0b"/>
<circle cx="960" cy="330" r="125" fill="#c8baa0"/><circle cx="960" cy="330" r="125" fill="none" stroke="#7a5a2a" stroke-width="10"/>
{ticks}{hand(960, 330, 0, 70, 12)}{hand(960, 330, 2, 98, 7)}<circle cx="960" cy="330" r="10" fill="#14100c"/>
<rect x="880" y="490" width="160" height="380" rx="10" fill="#0c0606"/>
<line x1="960" y1="500" x2="975" y2="780" stroke="#a7853f" stroke-width="5"/><circle cx="976" cy="800" r="34" fill="#c9a23a"/>{glow(976, 800, 50, "#ffcf7a", 0.3)}
<rect x="0" y="980" width="{W}" height="100" fill="#120b08"/>
{glow(960, 330, 220, "#ffb54a", 0.12)}'''
save("s4", svg(s4, DEFS))

S5 = [(600, 770, 430), (745, 790, 470), (875, 760, 450), (1020, 780, 490), (1160, 765, 440), (1300, 785, 470)]
# S5 — outside: six tall dark carolers with lanterns, snow on the path perfectly smooth
s5 = f'''<rect width="{W}" height="{H}" fill="url(#snowsky)"/>{stars(60, 380, 0.4)}
{dead_tree(380, 760, 420)}{dead_tree(1560, 760, 380)}
<path d="M0 740 C500 720 1400 730 1920 740 L1920 1080 L0 1080Z" fill="#c4cde2"/>
<path d="M800 1080 L910 740 L1010 740 L1120 1080Z" fill="#dbe2f2"/>
{"".join(tall(x, b, h, lamp=False) for x, b, h in S5)}
{"".join(f'<line x1="{x + h * .1:.0f}" y1="{b - h * .45:.0f}" x2="{x + h * .1:.0f}" y2="{b - h * .38:.0f}" stroke="#040306" stroke-width="6"/>' + lantern(x + h * .1, b - h * .38, h / 560, "#ffb54a" if i % 2 else "#ff9a3a") for i, (x, b, h) in enumerate(S5))}
{fog(800, "#dfe6f5", 0.18, 140)}{snowfall(220, op=0.7)}'''
save("s5", svg(s5, DEFS))

# S6 — front door from inside: lantern glow and tall shadows on the frosted glass
def door_inside(glass):
    return f'''<rect width="{W}" height="{H}" fill="#0b0708"/>
{"".join(f'<rect x="{x}" y="0" width="3" height="900" fill="#150d0c"/>' for x in range(0, W, 70))}
<rect x="740" y="150" width="440" height="840" fill="#1e100c"/><rect x="770" y="180" width="380" height="810" fill="#2c1610"/>
<rect x="800" y="250" width="320" height="380" rx="150" fill="#0c1020"/>
<g clip-path="url(#pane)">{glass}</g>
<rect x="800" y="250" width="320" height="380" rx="150" fill="none" stroke="#1a0d0a" stroke-width="14"/>
<rect x="820" y="680" width="130" height="270" fill="none" stroke="#1d0f0b" stroke-width="6"/><rect x="970" y="680" width="130" height="270" fill="none" stroke="#1d0f0b" stroke-width="6"/>
<circle cx="1110" cy="660" r="14" fill="#b08a3e"/><rect x="1090" y="560" width="40" height="20" fill="#5a4a2a"/>
<rect x="0" y="990" width="{W}" height="90" fill="#140c08"/><rect x="770" y="986" width="380" height="8" fill="#ffb54a" opacity="0.7"/>{glow(960, 995, 120, "#ffb54a", 0.3)}'''

glass6 = (f'<rect x="800" y="250" width="320" height="380" fill="#3a2c30"/>'
          + "".join(glow(x, y, 70, "#ffc46a", 1) for x, y in [(830, 470), (910, 560), (1010, 480), (1090, 560), (960, 300), (870, 330)])
          + f'<g filter="url(#blur4)" fill="#050305" opacity="0.92">'
          + "".join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="44"/><rect x="{x - 50}" y="{y + 30}" width="100" height="400"/>' for x, y in [(860, 330), (960, 300), (1060, 340)])
          + '</g>')
s6 = door_inside(glass6) + glow(960, 440, 260, "#ffb54a", 0.15)
save("s6", svg(s6, DEFS))

# S7 — old photo on the wall: grandfather singing with the child, candle light
s7 = f'''<rect width="{W}" height="{H}" fill="#120b09"/>
{"".join(f'<rect x="{x}" y="0" width="3" height="{H}" fill="#1a110d"/>' for x in range(0, W, 70))}
<rect x="700" y="170" width="520" height="620" fill="#4a2e18"/><rect x="725" y="195" width="470" height="570" fill="#c2b08c"/>
<rect x="750" y="220" width="420" height="440" fill="#5e5040"/>
<g fill="#2a2018">
<circle cx="880" cy="380" r="60"/><path d="M790 660 L800 470 Q880 430 960 470 L970 660Z"/>
<path d="M840 350 Q880 300 920 350 Q880 330 840 350Z" fill="#d8d0c0"/>
<circle cx="1060" cy="500" r="42"/><path d="M1000 660 L1010 560 Q1060 530 1110 560 L1120 660Z"/>
<path d="M1030 470 Q1060 420 1090 470Z" fill="#8c1c1c"/>
<rect x="930" y="520" width="110" height="70" fill="#e8dcc0"/></g>
<ellipse cx="895" cy="410" rx="14" ry="10" fill="#1a120c"/>
<text x="960" y="720" text-anchor="middle" font-family="{SERIF}" font-size="34" fill="#4a3a28" font-style="italic">Christmas Eve</text>
<rect x="660" y="880" width="760" height="200" fill="#1e120c"/>
<rect x="1300" y="760" width="40" height="120" fill="#e8e0d0"/><path d="M1320 700 q-16 30 0 55 q16 -25 0 -55z" fill="#ffcf5a"/>{glow(1320, 730, 160, "#ffb54a", 0.45)}
{glow(960, 480, 420, "#ffb54a", 0.12)}'''
save("s7", svg(s7, DEFS))

# S8 — the door wide open, snow blowing in, the lanterns waiting on the step
s8 = f'''<rect width="{W}" height="{H}" fill="#0a0708"/>
{"".join(f'<rect x="{x}" y="0" width="3" height="900" fill="#150d0c"/>' for x in range(0, W, 70))}
<rect x="740" y="150" width="440" height="840" fill="#1e100c"/>
<rect x="770" y="180" width="380" height="810" fill="url(#snowsky)"/>
<svg x="770" y="180" width="380" height="810" viewBox="560 120 800 1700">
<path d="M0 1300 L1920 1300 L1920 1800 L0 1800Z" fill="#c4cde2"/>
{tall(700, 1400, 1100)}{tall(960, 1500, 1300, lamp_color="#ff9a3a")}{tall(1220, 1420, 1150)}
{eyes(960, 380, 60, 10)}
</svg>
<polygon points="770,180 600,120 600,1050 770,990" fill="#2c1610"/><polygon points="600,120 590,125 590,1045 600,1050" fill="#1a0d0a"/>
<polygon points="770,990 1150,990 1500,1080 420,1080" fill="#aeb8d0" opacity="0.5"/>
<rect x="0" y="990" width="{W}" height="90" fill="#140c08" opacity="0.6"/>
{snowfall(260, op=0.85, big=True)}{fog(1000, "#dfe6f5", 0.18)}'''
save("s8", svg(s8, DEFS))
