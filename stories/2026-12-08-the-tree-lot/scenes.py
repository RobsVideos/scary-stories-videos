"""Scenes for The Tree Lot."""
import sys, random
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(12)
WARM = "#ffb54a"
RED = "#c3222c"
NET = "#d9dde6"
BULBS = ["#ff4a4a", "#ffd35a", "#5ad18a", "#5aa8ff", "#ff8a3a"]

DEFS = (sky("night", "#05060d", "#0d1222", "#1a2238") + sky("dawn", "#0d1220", "#2a2f44", "#4a4a5a")
        + '<linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c3346"/><stop offset="1" stop-color="#0f121c"/></linearGradient>'
        + '<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c140f"/><stop offset="1" stop-color="#0b0807"/></linearGradient>')


def bulbs_line(x0, y0, x1, y1, sag, n=18, on=1.0):
    out = [f'<path d="M{x0} {y0} Q{(x0 + x1) / 2} {max(y0, y1) + sag} {x1} {y1}" stroke="#05050a" stroke-width="3" fill="none"/>']
    for k in range(n):
        t = (k + 0.5) / n
        cxq, cyq = (x0 + x1) / 2, max(y0, y1) + sag
        x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cxq + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cyq + t * t * y1
        c = BULBS[k % 5]
        out.append(f'<ellipse cx="{x:.0f}" cy="{y + 9:.0f}" rx="5" ry="8" fill="{c}" opacity="{0.3 + 0.7 * on:.2f}"/>')
        if on > 0.2:
            out.append(f'<circle cx="{x:.0f}" cy="{y + 9:.0f}" r="18" fill="{c}" opacity="{0.35 * on:.2f}" filter="url(#blur8)"/>')
    return "".join(out)


def pole(x, base, h=520):
    return f'<rect x="{x - 7}" y="{base - h}" width="14" height="{h}" fill="#07070c"/><rect x="{x - 30}" y="{base - h}" width="60" height="8" fill="#07070c"/>'


def wrapped(cx, base, h=300, w=70, lean=0.0, col="#0f2a1f", net=NET, netop=0.55, human=False, boots=False, key=None):
    """A Christmas tree bundled in white netting: a tall tapered spindle."""
    r = random.Random(key if key is not None else cx * 7 + base)
    if boots:
        base = base - 40
    top = base - h
    lx = lean * h
    if human:
        # head-and-shoulders bundle: rounded top, shoulder bump, narrowing at the neck
        d = (f"M{cx - w * .55 + lx * .0:.0f} {base} C{cx - w * .75:.0f} {base - h * .45:.0f} {cx - w * .7 + lx * .5:.0f} {base - h * .72:.0f} "
             f"{cx - w * .62 + lx * .7:.0f} {base - h * .8:.0f} C{cx - w * .45 + lx:.0f} {base - h * .84:.0f} {cx - w * .2 + lx:.0f} {base - h * .84:.0f} "
             f"{cx - w * .2 + lx:.0f} {base - h * .87:.0f} C{cx - w * .34 + lx:.0f} {top + h * .02:.0f} {cx + w * .34 + lx:.0f} {top + h * .02:.0f} "
             f"{cx + w * .2 + lx:.0f} {base - h * .87:.0f} C{cx + w * .2 + lx:.0f} {base - h * .84:.0f} {cx + w * .45 + lx:.0f} {base - h * .84:.0f} "
             f"{cx + w * .62 + lx * .7:.0f} {base - h * .8:.0f} C{cx + w * .7 + lx * .5:.0f} {base - h * .72:.0f} {cx + w * .75:.0f} {base - h * .45:.0f} {cx + w * .55:.0f} {base} Z")
    else:
        d = (f"M{cx - w * .45:.0f} {base - h * .05:.0f} C{cx - w * .62:.0f} {base - h * .4:.0f} {cx - w * .5 + lx * .5:.0f} {base - h * .7:.0f} "
             f"{cx + lx:.0f} {top} C{cx + w * .5 + lx * .5:.0f} {base - h * .7:.0f} {cx + w * .62:.0f} {base - h * .4:.0f} {cx + w * .45:.0f} {base - h * .05:.0f} Z")
    cid = f"wc{r.randint(0, 10**8)}"
    out = [f'<clipPath id="{cid}"><path d="{d}"/></clipPath>']
    trunk = "" if boots else f'<rect x="{cx - 7}" y="{base - h * .06:.0f}" width="14" height="{h * .06 + 4:.0f}" fill="#1a0f0a"/>'
    out.append(trunk)
    out.append(f'<path d="{d}" fill="{col}"/>')
    # needle tufts poking through
    tufts = "".join(f'<path d="M{cx + r.uniform(-w * .6, w * .6):.0f} {base - r.uniform(.08, .9) * h:.0f} l{r.uniform(-10, 10):.0f} {r.uniform(-12, -4):.0f}" '
                    f'stroke="#1d4a34" stroke-width="3"/>' for _ in range(int(h / 6)))
    lines = ""
    step = max(14, w * .28)
    for k in range(-12, 30):
        y = top + k * step
        lines += f'<line x1="{cx - w}" y1="{y:.0f}" x2="{cx + w}" y2="{y + w * 1.1:.0f}" stroke="{net}" stroke-width="2"/>'
        lines += f'<line x1="{cx + w}" y1="{y:.0f}" x2="{cx - w}" y2="{y + w * 1.1:.0f}" stroke="{net}" stroke-width="2"/>'
    out.append(f'<g clip-path="url(#{cid})">{tufts}<g opacity="{netop}">{lines}</g>'
               f'<rect x="{cx - w}" y="{top - 20}" width="{w * .55:.0f}" height="{h + 40}" fill="#000" opacity="0.35"/></g>')
    # twine bands
    for f in (.25, .55, .8):
        yy = base - h * f
        half = w * (.55 if f < .7 else .42)
        out.append(f'<path d="M{cx - half + lx * f:.0f} {yy:.0f} Q{cx + lx * f:.0f} {yy + 8:.0f} {cx + half + lx * f:.0f} {yy:.0f}" stroke="#b89a62" stroke-width="3" fill="none" opacity="0.8"/>')
    if boots:
        b0 = base + 40
        out.insert(0, f'<g fill="#1b1c26"><rect x="{cx - 34}" y="{base - 6}" width="28" height="22"/><rect x="{cx + 6}" y="{base - 6}" width="28" height="22"/></g>'
                   f'<g fill="#4a2f1c"><path d="M{cx - 34} {b0 - 26} L{cx - 6} {b0 - 26} L{cx - 4} {b0} L{cx - 58} {b0} Q{cx - 60} {b0 - 12} {cx - 34} {b0 - 14} Z"/>'
                   f'<path d="M{cx + 6} {b0 - 26} L{cx + 34} {b0 - 26} L{cx + 34} {b0 - 14} Q{cx + 60} {b0 - 12} {cx + 58} {b0} L{cx + 4} {b0} Z"/></g>'
                   f'<g stroke="#c9a46a" stroke-width="1.5"><line x1="{cx - 30}" y1="{b0 - 20}" x2="{cx - 10}" y2="{b0 - 22}"/><line x1="{cx - 30}" y1="{b0 - 14}" x2="{cx - 10}" y2="{b0 - 16}"/>'
                   f'<line x1="{cx + 10}" y1="{b0 - 22}" x2="{cx + 30}" y2="{b0 - 20}"/><line x1="{cx + 10}" y1="{b0 - 16}" x2="{cx + 30}" y2="{b0 - 14}"/></g>'
                   f'<rect x="{cx - 58}" y="{b0 - 3}" width="54" height="3" fill="#120c08"/><rect x="{cx + 4}" y="{b0 - 3}" width="54" height="3" fill="#120c08"/>')
    if False:
        out.append(f'<g fill="#120c08"><path d="M{cx - 30} {base - 26} L{cx - 6} {base - 26} L{cx - 4} {base} L{cx - 52} {base} Q{cx - 54} {base - 12} {cx - 30} {base - 14} Z"/>'
                   f'<path d="M{cx + 6} {base - 26} L{cx + 30} {base - 26} L{cx + 32} {base - 14} Q{cx + 56} {base - 12} {cx + 54} {base} L{cx + 4} {base} Z"/></g>'
                   f'<g stroke="#3a2a1c" stroke-width="2"><line x1="{cx - 30}" y1="{base - 20}" x2="{cx - 8}" y2="{base - 20}"/><line x1="{cx + 8}" y1="{base - 20}" x2="{cx + 30}" y2="{base - 20}"/></g>')
    return "".join(out)


def trailer(x, base, w=420, h=230, lit=1.0):
    win = lit_window(x + 60, base - h + 60, 110, 70, WARM) if lit > 0 else f'<rect x="{x + 60}" y="{base - h + 60}" width="110" height="70" fill="#1a1a22"/>'
    return (f'<rect x="{x - 60}" y="{base - 40}" width="80" height="10" fill="#08080d"/>'
            f'<path d="M{x} {base - 30} L{x} {base - h + 30} Q{x} {base - h} {x + 30} {base - h} L{x + w - 30} {base - h} Q{x + w} {base - h} {x + w} {base - h + 30} L{x + w} {base - 30} Z" fill="#10121b"/>'
            f'<rect x="{x}" y="{base - h + 30}" width="{w}" height="6" fill="#2a2f40"/>'
            f'{win}'
            f'<rect x="{x + w - 140}" y="{base - h + 50}" width="70" height="{h - 80}" fill="#0a0b12" stroke="#252a38" stroke-width="3"/>'
            f'<circle cx="{x + w - 82}" cy="{base - h / 2 + 10}" r="4" fill="#59607a"/>'
            f'<circle cx="{x + 120}" cy="{base - 22}" r="30" fill="#050508"/><circle cx="{x + w - 110}" cy="{base - 22}" r="30" fill="#050508"/>'
            f'<rect x="{x + w - 150}" y="{base - 30}" width="90" height="12" fill="#1a1d28"/>'
            f'{glow(x + 115, base - h + 95, 160, WARM, 0.18 * lit)}')


def fence(y, x0=-20, x1=1940, col="#0a0a10"):
    posts = "".join(f'<rect x="{x}" y="{y - 120}" width="12" height="130" fill="{col}"/>' for x in range(x0, x1, 130))
    return posts + f'<rect x="{x0}" y="{y - 105}" width="{x1 - x0}" height="8" fill="{col}"/><rect x="{x0}" y="{y - 50}" width="{x1 - x0}" height="8" fill="{col}"/>'


def ground(y=820, col="url(#snowg)"):
    return f'<path d="M0 {y} C500 {y - 20} 1300 {y + 15} 1920 {y - 10} L1920 1080 L0 1080 Z" fill="{col}"/>'


def snowfall(n=120, op=0.5):
    return "".join(f'<circle cx="{R.randint(0, W)}" cy="{R.randint(0, H)}" r="{R.choice([1.5, 2, 2.5, 3])}" fill="#e6ebf5" opacity="{R.uniform(.2, op):.2f}"/>' for _ in range(n))


def lot_row(base, xs, h=(230, 290), w=60, lean=0.04, op=0.55):
    return "".join(wrapped(x, base + R.randint(-6, 6), R.randint(*h), w, lean * R.choice([-1, 1]), netop=op) for x in xs)


scenes = {}

# S1 - the lot at night, trailer by the road
scenes["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#night)"/>
{stars(150, 500)}
{moon(1500, 180, 60)}
<path d="M0 640 C400 600 900 630 1300 610 C1600 600 1800 620 1920 610 L1920 820 L0 820 Z" fill="#0b0e18"/>
{"".join(dead_tree(x, 650, 200, "#090b12", .6) for x in (180, 1700))}
<g transform="translate(960 820) scale(1.35) translate(-960 -820)">
{ground(800)}
<rect x="0" y="930" width="{W}" height="150" fill="#08090e"/>
<g stroke="#c9b36a" stroke-width="5" stroke-dasharray="40 40" opacity="0.5"><line x1="0" y1="1010" x2="{W}" y2="1010"/></g>
{fence(800)}
{pole(560, 820)}{pole(1360, 820)}
{bulbs_line(560, 310, 1360, 310, 70)}
{bulbs_line(40, 330, 560, 310, 60, 10)}{bulbs_line(1360, 310, 1900, 330, 60, 10)}
{glow(960, 560, 380, "#ffd35a", 0.10)}
{lot_row(790, range(600, 1000, 70), (220, 280), 58)}
{trailer(1040, 860, 380, 220)}
{lot_row(880, range(560, 1000, 80), (240, 300), 64)}
<rect x="700" y="580" width="220" height="60" fill="#14100c"/><rect x="805" y="640" width="10" height="160" fill="#14100c"/>
<text x="810" y="625" text-anchor="middle" font-family="{SERIF}" font-size="34" fill="{RED}" letter-spacing="4">TREES</text>
</g>
{fog(900, "#9aa4c0", 0.08, 90)}
{snowfall(140)}
''', DEFS)

# S2 - the rule, handwritten on cardboard nailed to a post, with twine and shears
scenes["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#wall)"/>
{"".join(f'<rect x="0" y="{y}" width="{W}" height="4" fill="#000" opacity="0.4"/>' for y in range(40, 1080, 90))}
{glow(960, 470, 420, WARM, 0.22)}
<g transform="rotate(-2 960 470)">
<rect x="640" y="230" width="640" height="440" fill="#000" opacity="0.5" filter="url(#blur30)"/>
<rect x="630" y="215" width="660" height="450" fill="#a8875a"/>
<rect x="630" y="215" width="660" height="450" fill="#000" opacity="0.15"/>
<circle cx="660" cy="245" r="9" fill="#555"/><circle cx="1260" cy="245" r="9" fill="#555"/>
<text x="960" y="330" text-anchor="middle" font-family="{SERIF}" font-size="52" font-style="italic" fill="#1a120c">Count them every night.</text>
<text x="960" y="430" text-anchor="middle" font-family="{SERIF}" font-size="52" font-style="italic" fill="#1a120c">One extra in the morning?</text>
<text x="960" y="560" text-anchor="middle" font-family="{SERIF}" font-size="46" font-style="italic" font-weight="bold" fill="#8a141c">DON'T CUT THE TWINE.</text>
</g>
<path d="M500 900 C640 860 760 960 900 900 C1000 860 1100 940 1240 890" stroke="#b89a62" stroke-width="7" fill="none"/>
<ellipse cx="1360" cy="910" rx="110" ry="60" fill="none" stroke="#b89a62" stroke-width="7"/>
<ellipse cx="1360" cy="910" rx="70" ry="36" fill="none" stroke="#b89a62" stroke-width="6"/>
<g transform="rotate(-20 760 860)"><rect x="620" y="850" width="230" height="18" rx="4" fill="#8d97a8"/>
<ellipse cx="600" cy="840" rx="36" ry="22" fill="none" stroke="{RED}" stroke-width="12"/><ellipse cx="600" cy="880" rx="36" ry="22" fill="none" stroke="{RED}" stroke-width="12"/></g>
''', DEFS)

# S3 - counting the rows by flashlight
beam = '<polygon points="760,1000 600,520 1280,520 1040,1000" fill="#fff4d0" opacity="0.10" filter="url(#blur30)"/>'
scenes["s3"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#night)"/>
{stars(120, 420)}
{ground(700)}
{fence(700)}
{bulbs_line(-40, 240, 1960, 240, 90, 34, 0.8)}
{lot_row(690, range(80, 1900, 82), (200, 250), 46, op=0.45)}
{lot_row(820, range(40, 1920, 104), (260, 320), 62, op=0.55)}
{beam}
{glow(960, 650, 240, "#fff4d0", 0.12)}
{fog(860, "#9aa4c0", 0.08, 80)}
{snowfall(110)}
''', DEFS)

# S4 - the new one at the back: taller, wrapped like a person standing still
scenes["s4"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#dawn)"/>
{ground(760, "#1e2333")}
{fence(760, col="#08080c")}
{lot_row(760, list(range(560, 860, 70)) + list(range(1080, 1400, 70)), (210, 250), 48, op=0.45)}
{glow(960, 560, 260, "#c9d0e6", 0.10)}
{wrapped(965, 780, 470, 120, 0.0, col="#0c2018", net="#e6e9f0", netop=0.7, human=True, key=4)}
{fog(800, "#b4bccf", 0.16, 120)}
{fog(620, "#b4bccf", 0.06, 200)}
{snowfall(80, 0.4)}
''', DEFS)

# S5 - every morning one more, each closer to the trailer
ring = "".join(wrapped(x, b, h, w, 0, col="#0c2018", net="#dfe3ec", netop=.65, human=True, key=x)
               for x, b, h, w in [(560, 700, 260, 64), (700, 740, 300, 74), (1260, 720, 290, 70), (1400, 690, 250, 62), (640, 880, 380, 96), (1300, 870, 370, 92)])
scenes["s5"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#dawn)"/>
{ground(660, "#1e2333")}
{fence(660, col="#08080c")}
{trailer(770, 760, 380, 220, 0.6)}
{ring}
{fog(900, "#b4bccf", 0.12, 110)}
{snowfall(80, 0.4)}
''', DEFS)

# S6 - 3 a.m., netting pressed against the trailer window
inside = f'''
<rect width="{W}" height="{H}" fill="#0b0909"/>
<rect x="0" y="0" width="{W}" height="{H}" fill="url(#wall)"/>
<rect x="640" y="200" width="640" height="520" fill="#0d1424"/>
<clipPath id="win"><rect x="640" y="200" width="640" height="520"/></clipPath>
<g clip-path="url(#win)">
<rect x="640" y="200" width="640" height="520" fill="#121a2c"/>
{"".join(f'<circle cx="{R.randint(640, 1280)}" cy="{R.randint(200, 720)}" r="2" fill="#e6ebf5" opacity="0.5"/>' for _ in range(40))}
{wrapped(960, 1000, 900, 300, 0, col="#0a1a14", net="#e8ebf2", netop=0.75, human=True, key=99)}
<rect x="640" y="200" width="640" height="520" fill="#b8c4e0" opacity="0.06"/>
</g>
<rect x="630" y="190" width="660" height="540" fill="none" stroke="#1d1612" stroke-width="22"/>
<line x1="960" y1="200" x2="960" y2="720" stroke="#1d1612" stroke-width="14"/>
<rect x="600" y="730" width="720" height="30" fill="#2a1f18"/>
<rect x="420" y="760" width="1080" height="320" fill="#120d0a"/>
<path d="M520 780 C600 760 760 790 820 770 L840 840 L500 860 Z" fill="#3a3436"/>
{glow(560, 820, 120, WARM, 0.12)}
<rect x="1300" y="660" width="40" height="70" rx="6" fill="#1a1410"/>
'''
scenes["s6"] = svg(inside, DEFS)

# S7 - the old owner's count book
counts = ["212", "213", "214", "215", "216", "217"]
rows = "".join(f'<text x="{620}" y="{330 + 62 * k}" font-family="{SERIF}" font-style="italic" font-size="42" fill="#2a1d14">Nov {12 + k} . . . {c}</text>' for k, c in enumerate(counts))
scenes["s7"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0a0706"/>
{glow(960, 520, 560, WARM, 0.14)}
<g transform="rotate(-2 960 540)">
<rect x="560" y="200" width="820" height="700" fill="#000" opacity="0.55" filter="url(#blur30)"/>
<rect x="540" y="180" width="420" height="700" fill="#d9cdb0"/>
<rect x="960" y="180" width="420" height="700" fill="#e2d7bc"/>
<rect x="955" y="180" width="10" height="700" fill="#000" opacity="0.25"/>
{"".join(f'<line x1="570" y1="{y}" x2="940" y2="{y}" stroke="#9fb0c8" stroke-width="1.5"/><line x1="985" y1="{y}" x2="1350" y2="{y}" stroke="#9fb0c8" stroke-width="1.5"/>' for y in range(282, 880, 62))}
{rows}
<text x="1170" y="460" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="44" fill="#6e1018" transform="rotate(-4 1170 460)">I cut the twine.</text>
<text x="1170" y="560" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="38" fill="#6e1018" transform="rotate(-4 1170 560)">I had to know.</text>
<path d="M1040 640 q60 30 130 0 q60 -30 120 6" stroke="#6e1018" stroke-width="3" fill="none" opacity="0.7"/>
</g>
<rect x="1480" y="620" width="16" height="380" fill="#26201a" transform="rotate(30 1488 810)"/>
''', DEFS)

# S8 - the first tall one, by the fence; S8b - close on its bottom: his boots
def tall_by_fence(close=False):
    if not close:
        return f'''
<rect width="{W}" height="{H}" fill="url(#dawn)"/>
{ground(780, "#1e2333")}
{fence(780, col="#08080c")}
{lot_row(780, list(range(520, 820, 80)) + list(range(1120, 1420, 80)), (210, 240), 48, op=0.45)}
{wrapped(965, 820, 520, 130, 0, col="#0c2018", net="#e6e9f0", netop=0.7, human=True, boots=True, key=4)}
{fog(860, "#b4bccf", 0.10, 110)}
{snowfall(60, 0.4)}
'''
    return f'''
<rect width="{W}" height="{H}" fill="#1e2333"/>
<rect x="0" y="0" width="{W}" height="560" fill="#262b3c"/>
{"".join(f'<rect x="{x}" y="0" width="22" height="560" fill="#0b0b10"/>' for x in range(300, 1700, 300))}
<rect x="0" y="250" width="{W}" height="14" fill="#0b0b10"/>
{glow(960, 860, 320, "#c9d0e6", 0.10)}
<g transform="translate(960 900) scale(3.2) translate(-960 -900)">
{wrapped(960, 900, 520, 130, 0, col="#0c2018", net="#e6e9f0", netop=0.7, human=True, boots=True, key=4)}
</g>
<ellipse cx="960" cy="915" rx="260" ry="26" fill="#000" opacity="0.4" filter="url(#blur8)"/>
<rect x="0" y="900" width="{W}" height="180" fill="#2c3346" opacity="0.9"/>
{"".join(f'<ellipse cx="{x}" cy="{905 + R.randint(-4, 4)}" rx="{R.randint(40, 90)}" ry="10" fill="#3a4258"/>' for x in range(0, 1920, 120))}
{glow(960, 880, 200, WARM, 0.18)}
{snowfall(50, 0.4)}
'''


scenes["s8"] = svg(tall_by_fence(False), DEFS)
scenes["s8b"] = svg(tall_by_fence(True), DEFS)

for k, v in scenes.items():
    save(k, v)
print("ok", list(scenes))
