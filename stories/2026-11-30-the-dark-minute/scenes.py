"""Scenes for The Dark Minute — a cave tour, one minute of perfect dark."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

DEFS = (sky("rockg", "#0a0807", "#1d1714", "#2a211b")
        + sky("rockdark", "#020203", "#060506", "#0a0909")
        + '<radialGradient id="warm" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffcf7a" stop-opacity="0.55"/>'
          '<stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></radialGradient>'
          '<filter id="soft" x="-2" y="-2" width="5" height="5"><feGaussianBlur stdDeviation="30"/></filter>'
        + '<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a4a3a"/><stop offset="1" stop-color="#4a3328"/></linearGradient>'
        + '<linearGradient id="pale" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9d6dc"/><stop offset="1" stop-color="#7f939d"/></linearGradient>'
        + '<linearGradient id="pool" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2a2c"/><stop offset="1" stop-color="#070b0c"/></linearGradient>')


def glow(cx, cy, r, color, op=0.6):
    """Like scenekit.glow but with a filter region big enough not to clip into squares."""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="{op}" filter="url(#soft)"/>'


def stalactites(color, n=34, ymax=260, x0=0, x1=W):
    out = []
    for _ in range(n):
        x = rnd.randint(x0, x1); w = rnd.randint(18, 60); h = rnd.randint(60, ymax)
        out.append(f'<path d="M{x - w} 0 Q{x - w * .3} {h * .5} {x} {h} Q{x + w * .3} {h * .5} {x + w} 0Z" fill="{color}"/>')
    return "".join(out)


def stalagmites(base, color, n=14, hmax=220, x0=0, x1=W):
    out = []
    for _ in range(n):
        x = rnd.randint(x0, x1); w = rnd.randint(22, 70); h = rnd.randint(50, hmax)
        out.append(f'<path d="M{x - w} {base} Q{x - w * .3} {base - h * .5} {x} {base - h} Q{x + w * .3} {base - h * .5} {x + w} {base}Z" fill="{color}"/>')
    return "".join(out)


def bulbs(pts, on=True):
    """A sagging cable with work-light bulbs."""
    o = []
    d = f"M{pts[0][0]} {pts[0][1]}" + "".join(f" Q{(a[0] + b[0]) / 2} {max(a[1], b[1]) + 40} {b[0]} {b[1]}" for a, b in zip(pts, pts[1:]))
    o.append(f'<path d="{d}" stroke="#050404" stroke-width="4" fill="none"/>')
    for x, y in pts:
        if on:
            o.append(glow(x, y + 14, 70, "#ffb54a", 0.55))
            o.append(f'<circle cx="{x}" cy="{y + 14}" r="10" fill="#ffe2a0"/>')
        else:
            o.append(f'<circle cx="{x}" cy="{y + 14}" r="9" fill="#2a1a10"/><path d="M{x - 4} {y + 14} q4 -6 8 0" stroke="#c24a1a" stroke-width="2" fill="none" opacity="0.7"/>')
    return "".join(o)


def person(cx, base, h=300, color="#070505", face=None, eyes_=False, lamp=False):
    """A plain tourist silhouette: head, shoulders, coat."""
    hr = h * .085
    o = [f'<g fill="{color}">',
         f'<circle cx="{cx}" cy="{base - h + hr:.0f}" r="{hr:.0f}"/>',
         f'<path d="M{cx - h * .17:.0f} {base} L{cx - h * .2:.0f} {base - h * .55:.0f} Q{cx - h * .2:.0f} {base - h * .78:.0f} {cx:.0f} {base - h * .79:.0f} '
         f'Q{cx + h * .2:.0f} {base - h * .78:.0f} {cx + h * .2:.0f} {base - h * .55:.0f} L{cx + h * .17:.0f} {base}Z"/>',
         f'<rect x="{cx - hr * .45:.0f}" y="{base - h + hr * 1.8:.0f}" width="{hr * .9:.0f}" height="{hr * .8:.0f}"/>',
         '</g>']
    if face:
        o.append(f'<circle cx="{cx}" cy="{base - h + hr:.0f}" r="{hr * .92:.0f}" fill="{face}" opacity="0.55"/>')
    if eyes_:
        ey = base - h + hr * 1.05
        for dx in (-hr * .38, hr * .38):
            o.append(f'<ellipse cx="{cx + dx:.0f}" cy="{ey:.0f}" rx="{hr * .2:.1f}" ry="{hr * .15:.1f}" fill="#f3ece0"/>'
                     f'<circle cx="{cx + dx:.0f}" cy="{ey + hr * .06:.0f}" r="{hr * .08:.1f}" fill="#050303"/>')
    if lamp:
        lx, ly = cx + h * .2, base - h * .5
        o.append(f'<rect x="{lx - 8:.0f}" y="{ly:.0f}" width="16" height="26" rx="3" fill="#1a120c"/>')
        o.append(glow(lx, ly + 10, 40, "#ffcc7a", 0.6))
        o.append(f'<circle cx="{lx:.0f}" cy="{ly + 10:.0f}" r="6" fill="#ffe6a8"/>')
    return "".join(o)


def cave_room(mode="lit"):
    """The Cathedral Room: arched rock, stalactites, a still pool, a wooden walkway."""
    lit = mode == "lit"
    rock = "#2a211b" if lit else "#0a0909"
    rock2 = "#1a1411" if lit else "#060505"
    rock3 = "#100c0a" if lit else "#030303"
    o = [f'<rect width="{W}" height="{H}" fill="url(#{"rockg" if lit else "rockdark"})"/>']
    # back arch of the chamber
    o.append(f'<path d="M0 0 L1920 0 L1920 1080 L0 1080Z M240 820 C220 420 520 170 960 150 C1400 170 1700 420 1680 820Z" fill="{rock2}" fill-rule="evenodd"/>')
    if lit:
        o.append('<ellipse cx="960" cy="520" rx="640" ry="330" fill="url(#warm)"/>')
    # rock texture strokes
    o.append("".join(f'<path d="M{rnd.randint(200, 1700)} {rnd.randint(160, 760)} q{rnd.randint(-60, 60)} {rnd.randint(20, 70)} {rnd.randint(-30, 30)} {rnd.randint(60, 140)}" '
                     f'stroke="{rock3}" stroke-width="{rnd.randint(3, 9)}" fill="none" opacity="0.7"/>' for _ in range(70)))
    o.append(stalactites(rock3, 40, 300))
    o.append(stalactites(rock2, 18, 160, 300, 1600))
    # flowstone columns
    for x in (420, 1500):
        o.append(f'<path d="M{x - 60} 1080 C{x - 30} 800 {x - 70} 500 {x - 20} 0 L{x + 40} 0 C{x + 70} 500 {x + 40} 800 {x + 70} 1080Z" fill="{rock3}"/>')
    # still pool
    o.append('<ellipse cx="960" cy="905" rx="560" ry="70" fill="url(#pool)"/>')
    if lit:
        o.append('<ellipse cx="960" cy="895" rx="420" ry="30" fill="#ffcf7a" opacity="0.10" filter="url(#blur8)"/>')
        o.append("".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .3:.0f}" fill="none" stroke="#e7c58a" stroke-width="2" opacity="0.35"/>'
                         for x, y, r in ((820, 900, 30), (820, 900, 60), (1130, 915, 24))))
    o.append(stalagmites(1000, rock3, 16, 240))
    # walkway rail
    o.append(f'<rect x="0" y="960" width="{W}" height="12" fill="#0a0605"/>')
    o.append("".join(f'<rect x="{x}" y="960" width="12" height="120" fill="#0a0605"/>' for x in range(40, 1920, 200)))
    o.append(f'<rect x="0" y="1010" width="{W}" height="70" fill="#0d0907"/>')
    return "".join(o)


def drip(x, y, s=1.0, color="#bfe3ff", op=0.8):
    return (f'<path d="M{x} {y} q{-7 * s} {12 * s} 0 {18 * s} q{7 * s} {-6 * s} 0 {-18 * s}Z" fill="{color}" opacity="{op}"/>'
            f'<circle cx="{x}" cy="{y + 10 * s}" r="{8 * s}" fill="{color}" opacity="{op * .3:.2f}" filter="url(#blur8)"/>')


def big_hand(x, y, s=1.0, rot=0, fill="url(#skin)", sleeve="#14100e", open_=False, rim="#ffb54a", rimop=0.0):
    """An adult hand hanging down from a coat sleeve, palm toward viewer. Origin = wrist."""
    spread = 1.0 if not open_ else 1.9
    fingers = ""
    for i, (dx, ln) in enumerate(((-38, 120), (-13, 138), (12, 132), (36, 110))):
        a = (i - 1.5) * 4 * spread
        fingers += (f'<rect x="{dx - 12}" y="100" width="24" height="{ln}" rx="12" fill="{fill}" transform="rotate({a} {dx} 110)"/>'
                    f'<line x1="{dx}" y1="{150 + i % 2 * 8}" x2="{dx}" y2="{158 + i % 2 * 8}" stroke="#000" stroke-width="2" opacity="0.25" transform="rotate({a} {dx} 110)"/>')
    thumb_rot = -35 if not open_ else -70
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-62 -260 L62 -260 L58 10 L-58 10Z" fill="{sleeve}"/>'
            f'<rect x="-64" y="-30" width="128" height="30" rx="6" fill="{sleeve}" opacity="0.9"/>'
            f'<path d="M-46 0 L46 0 Q56 60 52 115 L-52 115 Q-58 60 -46 0Z" fill="{fill}"/>'
            f'{fingers}'
            f'<rect x="-14" y="0" width="26" height="100" rx="13" fill="{fill}" transform="rotate({thumb_rot} -40 30) translate(-40 30)"/>'
            f'<path d="M-30 60 Q0 80 30 55" stroke="#000" stroke-width="2.5" fill="none" opacity="0.3"/>'
            f'<path d="M50 10 Q60 80 50 200" stroke="{rim}" stroke-width="5" fill="none" opacity="{rimop}"/>'
            f'</g>')


def small_hand(x, y, s=1.0, rot=0, op=1.0, arm=160):
    """A small, too-thin, wet, grey-pale hand. Origin = wrist, fingers point +x."""
    fingers = "".join(
        f'<rect x="40" y="{dy - 7}" width="{ln}" height="14" rx="7" fill="url(#pale)" transform="rotate({a} 40 {dy})"/>'
        f'<circle cx="{40 + ln - 10}" cy="{dy}" r="3" fill="#e9f4f8" opacity="0.6" transform="rotate({a} 40 {dy})"/>'
        for dy, ln, a in ((-30, 118, -6), (-11, 132, -2), (8, 126, 2), (26, 104, 7)))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" opacity="{op}">'
            f'<path d="M-{arm} -14 Q-60 -22 0 -26 L0 26 Q-60 22 -{arm} 14Z" fill="url(#pale)"/>'
            f'<ellipse cx="22" cy="0" rx="40" ry="38" fill="url(#pale)"/>'
            f'{fingers}'
            f'<rect x="0" y="-8" width="70" height="16" rx="8" fill="url(#pale)" transform="rotate(-62 10 -10) translate(0 -20)"/>'
            f'<path d="M-140 -8 q40 -4 80 -6" stroke="#5c6f78" stroke-width="2" fill="none" opacity="0.6"/>'
            f'</g>')


# S1 — the tour descends into the cavern
room = cave_room("lit")
group = "".join(person(x, 960 - (i % 2) * 6, 150 - (i % 3) * 8, "#090605", lamp=(i % 3 == 0)) for i, x in enumerate(range(700, 1240, 50)))
save("s1", svg(f'''{room}
{bulbs([(300, 210), (620, 250), (960, 230), (1300, 250), (1620, 210)])}
<path d="M560 1080 L860 740 L1060 740 L1360 1080Z" fill="#120c09" opacity="0.6"/>
{group}
{person(960, 1080, 380, "#050303", lamp=True)}
<polygon points="1036,890 1300,640 1480,760" fill="#ffd590" opacity="0.10"/>
{fog(880, "#d9b98a", 0.10, 80)}
{drip(1180, 330)}{drip(760, 420, 0.8)}
''', DEFS))

# S2 — the lamp switch and the old guide's rule
save("s2", svg(f'''<rect width="{W}" height="{H}" fill="url(#rockg)"/>
{"".join(f'<path d="M{rnd.randint(0, 1920)} {rnd.randint(0, 1080)} q{rnd.randint(-80, 80)} {rnd.randint(30, 90)} {rnd.randint(-40, 40)} {rnd.randint(80, 200)}" stroke="#0d0907" stroke-width="{rnd.randint(4, 12)}" fill="none" opacity="0.8"/>' for _ in range(90))}
{glow(960, 420, 360, "#ffb54a", 0.22)}
{stalactites("#0d0907", 18, 200)}
<path d="M960 0 L960 260" stroke="#050404" stroke-width="6"/>
{glow(960, 290, 90, "#ffb54a", 0.7)}<circle cx="960" cy="290" r="16" fill="#ffe2a0"/>
<rect x="760" y="380" width="260" height="380" rx="10" fill="#3b3a36"/>
<rect x="760" y="380" width="260" height="380" rx="10" fill="none" stroke="#151412" stroke-width="10"/>
<rect x="785" y="405" width="210" height="330" fill="#2c2b28"/>
<circle cx="800" cy="420" r="6" fill="#151412"/><circle cx="980" cy="420" r="6" fill="#151412"/>
<rect x="840" y="560" width="100" height="40" fill="#151412"/>
<rect x="878" y="440" width="24" height="140" rx="8" fill="#8c1c1c" transform="rotate(-10 890 580)"/>
<rect x="846" y="430" width="90" height="26" rx="10" fill="#1d1b18" transform="rotate(-10 890 580)"/>
<path d="M1020 700 C1100 720 1120 820 1180 1080" stroke="#050404" stroke-width="10" fill="none"/>
<g transform="translate(-70 0) rotate(4 1220 560)">
<rect x="1080" y="470" width="300" height="190" fill="#d6c7a2"/>
<rect x="1080" y="470" width="300" height="190" fill="#000" opacity="0.18"/>
<circle cx="1230" cy="485" r="7" fill="#5a4a32"/>
<text x="1230" y="540" text-anchor="middle" font-family="{SERIF}" font-size="25" fill="#2a1d12">IN THE DARK MINUTE</text>
<line x1="1120" y1="560" x2="1340" y2="560" stroke="#2a1d12" stroke-width="2"/>
<text x="1230" y="625" text-anchor="middle" font-family="{SERIF}" font-size="58" font-weight="bold" fill="#7a1414">LET GO.</text>
</g>
<g transform="translate(560 560)">
<path d="M-110 40 Q-110 -70 0 -80 Q110 -70 110 40Z" fill="#6b5a2a"/>
<rect x="-130" y="30" width="260" height="22" rx="10" fill="#4f421f"/>
<rect x="-26" y="-60" width="52" height="40" rx="8" fill="#1a1510"/><circle cx="0" cy="-40" r="14" fill="#3a3326"/>
</g>
<path d="M560 480 Q520 380 600 300" stroke="#050404" stroke-width="4" fill="none"/>
{drip(1380, 300, 1.1)}
''', DEFS))

# S3 — the Cathedral Room, eleven tourists
room = cave_room("lit")
tour = "".join(person(x, 990 - (i % 2) * 40, 210 - (i % 2) * 30 - (i % 3) * 8, "#080504", lamp=(i % 4 == 1))
               for i, x in enumerate((585, 650, 725, 790, 865, 960, 1050, 1125, 1195, 1270, 1340)))
save("s3", svg(f'''{room}
{bulbs([(260, 230), (600, 200), (960, 180), (1320, 200), (1660, 230)])}
{tour}
{fog(1000, "#d9b98a", 0.10, 90)}
{drip(960, 300)}{drip(1250, 360, 0.8)}{drip(700, 340, 0.7)}
''', DEFS))

# S4 — lights out: lever thrown, bulbs dying
save("s4", svg(f'''<rect width="{W}" height="{H}" fill="#030202"/>
{stalactites("#0b0807", 18, 200)}
<path d="M960 0 L960 260" stroke="#0b0807" stroke-width="6"/>
<circle cx="960" cy="290" r="15" fill="#2a1a10"/><path d="M953 290 q7 -10 14 0" stroke="#e0601e" stroke-width="3" fill="none"/>
{glow(960, 290, 40, "#c24a1a", 0.35)}
<rect x="760" y="380" width="260" height="380" rx="10" fill="#141310"/>
<rect x="760" y="380" width="260" height="380" rx="10" fill="none" stroke="#2a2925" stroke-width="6"/>
<rect x="840" y="560" width="100" height="40" fill="#070706"/>
<rect x="878" y="570" width="24" height="140" rx="8" fill="#4a1010" transform="rotate(10 890 580)"/>
<rect x="846" y="694" width="90" height="26" rx="10" fill="#0d0c0a" transform="rotate(10 890 580)"/>
{big_hand(815, 470, 0.95, rot=-20, fill="#160f0b", sleeve="#070505", rim="#c24a1a", rimop=0.5)}
<g opacity="0.5">{person(420, 1080, 300, "#070505")}{person(1500, 1080, 320, "#070505")}{person(250, 1080, 260, "#050404")}</g>
{fog(900, "#6b4a3a", 0.08, 100)}
''', DEFS))

# S5 — total dark; a small, cold, wet hand slides into mine
save("s5", svg(f'''<rect width="{W}" height="{H}" fill="#020203"/>
{glow(900, 640, 260, "#5d8fa8", 0.16)}
{big_hand(1010, 380, 1.25, rot=8, fill="#2a201a", sleeve="#09070a", rim="#7fb0c8", rimop=0.4)}
{small_hand(820, 600, 1.15, rot=-14)}
{drip(1000, 760, 1.2)}{drip(900, 800, 0.9)}{drip(1060, 830, 0.7)}
<g fill="#bfe3ff" opacity="0.6">{"".join(f'<circle cx="{960 + rnd.randint(-160, 160)}" cy="{rnd.randint(860, 1000)}" r="{rnd.choice([2, 3, 4])}"/>' for _ in range(12))}</g>
{fog(900, "#40606e", 0.08, 120)}
''', DEFS))

# S6 — I let go: my open, empty, wet hand
save("s6", svg(f'''<rect width="{W}" height="{H}" fill="#020203"/>
{glow(960, 600, 240, "#5d8fa8", 0.10)}
{big_hand(960, 330, 1.3, rot=0, fill="#2a201a", sleeve="#09070a", open_=True, rim="#7fb0c8", rimop=0.35)}
{drip(930, 560, 1.0)}{drip(990, 700, 1.2)}{drip(960, 860, 1.4, op=0.6)}
<g fill="#bfe3ff" opacity="0.5">{"".join(f'<circle cx="{960 + rnd.randint(-80, 80)}" cy="{rnd.randint(500, 620)}" r="{rnd.choice([2, 3])}"/>' for _ in range(10))}</g>
''', DEFS))

# S7 — lamps back on: all eleven staring
room = cave_room("lit")
stare = "".join(person(x, 1060 - abs(x - 960) * 0.18, 330 - abs(x - 960) * 0.12, "#0a0605", face="#6a4a3a", eyes_=True)
                for x in (540, 640, 740, 850, 960, 1070, 1180, 1280, 1380))
back = "".join(person(x, 900, 200, "#070403", face="#5a3e30", eyes_=True) for x in (690, 1230))
save("s7", svg(f'''{room}
{bulbs([(260, 230), (600, 200), (960, 180), (1320, 200), (1660, 230)])}
{back}{stare}
{fog(1040, "#d9b98a", 0.08, 80)}
''', DEFS))

# S8 — something is still holding it
save("s8", svg(f'''<rect width="{W}" height="{H}" fill="url(#rockg)"/>
{glow(960, 380, 420, "#ffb54a", 0.18)}
{stalactites("#0d0907", 22, 240)}
<path d="M380 1080 C440 940 540 900 640 910 C760 920 840 1000 900 1080Z" fill="#000"/>
{glow(640, 1010, 120, "#8c1c1c", 0.45)}
<g fill="#ff3b2f"><circle cx="623" cy="1005" r="8"/><circle cx="657" cy="1005" r="8"/></g>{glow(640, 1005, 40, "#ff3b2f", 0.5)}
{big_hand(1060, 300, 1.25, rot=-12, fill="url(#skin)", sleeve="#120d0b", rim="#ffb54a", rimop=0.5)}
{small_hand(985, 520, 1.15, rot=-50, arm=560)}
{drip(990, 560, 1.0)}{drip(1040, 640, 0.8)}
{fog(1040, "#6b4a3a", 0.12, 90)}
''', DEFS))
