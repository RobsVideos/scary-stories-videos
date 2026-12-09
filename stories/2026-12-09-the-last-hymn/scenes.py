"""Scenes for The Last Hymn."""
import sys, random, math
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(21)
WARM = "#ffb54a"
RED = "#c3222c"

DEFS = (sky("night", "#04050c", "#0e1426", "#222a42")
        + sky("nightred", "#06040a", "#1a0e18", "#3a1420")
        + '<linearGradient id="brass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a2016"/>'
          '<stop offset="0.35" stop-color="#6e5a3a"/><stop offset="0.55" stop-color="#8a7350"/><stop offset="1" stop-color="#1c150e"/></linearGradient>'
        + '<linearGradient id="brassnew" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6a4a1c"/>'
          '<stop offset="0.35" stop-color="#e8c27a"/><stop offset="0.55" stop-color="#fff0c4"/><stop offset="1" stop-color="#5a3c14"/></linearGradient>'
        + '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#24160e"/><stop offset="1" stop-color="#0e0806"/></linearGradient>'
        + '<linearGradient id="nave" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07070c"/><stop offset="1" stop-color="#16121a"/></linearGradient>')


def snow(n, ymax=1080, op=0.7, rr=(1.5, 4)):
    return "".join(f'<circle cx="{R.randint(0, W)}" cy="{R.randint(0, ymax)}" r="{R.uniform(*rr):.1f}" fill="#e8ecf5" opacity="{R.uniform(0.25, op):.2f}"/>' for _ in range(n))


def snow_ground(y, color="#2a3146", hi="#4a5470"):
    return (f'<path d="M0 {y} C400 {y - 30} 800 {y + 10} 1200 {y - 15} C1500 {y - 30} 1700 {y} 1920 {y - 10} L1920 1080 L0 1080Z" fill="{color}"/>'
            f'<path d="M0 {y} C400 {y - 30} 800 {y + 10} 1200 {y - 15} C1500 {y - 30} 1700 {y} 1920 {y - 10}" stroke="{hi}" stroke-width="5" fill="none" opacity="0.6"/>')


def church(cx, base, win=WARM, door_glow=0.0, s=1.0):
    """Small country church: nave, steeple with bell opening, rose window, arched doors."""
    def X(v): return cx + v * s
    def Y(v): return base - v * s
    body = (f'<g fill="#07070d">'
            f'<polygon points="{X(-260)},{Y(0)} {X(-260)},{Y(300)} {X(0)},{Y(470)} {X(260)},{Y(300)} {X(260)},{Y(0)}"/>'
            f'<rect x="{X(-70)}" y="{Y(640)}" width="{140 * s}" height="{340 * s}"/>'
            f'<polygon points="{X(-85)},{Y(640)} {X(0)},{Y(900)} {X(85)},{Y(640)}"/>'
            f'<rect x="{X(-4)}" y="{Y(980)}" width="{8 * s}" height="{90 * s}"/><rect x="{X(-28)}" y="{Y(950)}" width="{56 * s}" height="{8 * s}"/>'
            f'</g>'
            # snow on roofs
            f'<path d="M{X(-268)} {Y(296)} L{X(0)} {Y(472)} L{X(268)} {Y(296)} L{X(250)} {Y(290)} L{X(0)} {Y(455)} L{X(-250)} {Y(290)}Z" fill="#c9d0e0" opacity="0.55"/>'
            f'<path d="M{X(-90)} {Y(636)} L{X(0)} {Y(902)} L{X(90)} {Y(636)} L{X(78)} {Y(636)} L{X(0)} {Y(880)} L{X(-78)} {Y(636)}Z" fill="#c9d0e0" opacity="0.5"/>'
            # bell opening
            f'<path d="M{X(-30)} {Y(520)} v{-50 * s} a{30 * s} {30 * s} 0 0 1 {60 * s} 0 v{50 * s}Z" fill="#1a1d2c"/>'
            f'<path d="M{X(-14)} {Y(525)} q{14 * s} {-40 * s} {28 * s} 0Z" fill="#05050a"/>')
    rose = (f'<circle cx="{X(0)}" cy="{Y(330)}" r="{46 * s}" fill="{win}"/>'
            f'<circle cx="{X(0)}" cy="{Y(330)}" r="{80 * s}" fill="{win}" opacity="0.45" filter="url(#blur30)"/>'
            + "".join(f'<line x1="{X(0)}" y1="{Y(330)}" x2="{X(0) + 46 * s * math.cos(a * math.pi / 4):.0f}" y2="{Y(330) + 46 * s * math.sin(a * math.pi / 4):.0f}" stroke="#07070d" stroke-width="{4 * s:.1f}"/>' for a in range(8))
            + f'<circle cx="{X(0)}" cy="{Y(330)}" r="{12 * s}" fill="#07070d"/>')
    side = "".join(f'<path d="M{X(x)} {Y(110)} v{-90 * s} a{18 * s} {18 * s} 0 0 1 {36 * s} 0 v{90 * s}Z" fill="{win}" opacity="0.85"/>'
                   f'<rect x="{X(x)}" y="{Y(218)}" width="{36 * s}" height="{110 * s}" fill="{win}" opacity="0.35" filter="url(#blur8)"/>' for x in (-210, -140, 104, 174))
    door = (f'<path d="M{X(-50)} {Y(0)} v{-130 * s} a{50 * s} {50 * s} 0 0 1 {100 * s} 0 v{130 * s}Z" fill="#1d120c"/>'
            f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(0)}" y2="{Y(178)}" stroke="#07070d" stroke-width="{4 * s:.1f}"/>')
    if door_glow:
        door += f'<path d="M{X(-50)} {Y(0)} v{-130 * s} a{50 * s} {50 * s} 0 0 1 {100 * s} 0 v{130 * s}Z" fill="{win}" opacity="{door_glow}"/>'
    steps = f'<rect x="{X(-80)}" y="{Y(0)}" width="{160 * s}" height="{14 * s}" fill="#0b0b12"/><rect x="{X(-100)}" y="{Y(-14)}" width="{200 * s}" height="{14 * s}" fill="#0e0e16"/>'
    return body + rose + side + door + steps


def human(cx, base, h=300, color="#050407", hunch=0.0, face=1):
    """Ordinary person silhouette (coat, head), optional hunch."""
    hw = h * 0.13
    hx = cx + hunch * h * 0.12 * face
    return (f'<g fill="{color}"><circle cx="{hx:.0f}" cy="{base - h * .88:.0f}" r="{h * .075:.0f}"/>'
            f'<path d="M{cx - hw:.0f} {base} L{cx - hw * 1.05:.0f} {base - h * .55:.0f} C{cx - hw:.0f} {base - h * .74:.0f} {hx - hw * .6:.0f} {base - h * .8:.0f} {hx:.0f} {base - h * .8:.0f} '
            f'C{hx + hw * .6:.0f} {base - h * .8:.0f} {cx + hw:.0f} {base - h * .74:.0f} {cx + hw * 1.05:.0f} {base - h * .55:.0f} L{cx + hw:.0f} {base} Z"/></g>')


PIPE_H = [160, 190, 230, 270, 240, 300, 350, 410, 350, 300, 240, 270, 230, 190, 160]


def pipe(x, bottom, h, w=30, fill="url(#brass)", op=1.0):
    foot = 50
    return (f'<g opacity="{op}"><polygon points="{x},{bottom - foot} {x + w},{bottom - foot} {x + w / 2 + 4},{bottom} {x + w / 2 - 4},{bottom}" fill="{fill}"/>'
            f'<rect x="{x}" y="{bottom - h}" width="{w}" height="{h - foot}" fill="{fill}"/>'
            f'<ellipse cx="{x + w / 2}" cy="{bottom - h}" rx="{w / 2}" ry="4" fill="#0c0906"/>'
            f'<path d="M{x + 6} {bottom - foot - 30} h{w - 12} l-3 -14 h{-(w - 18)}Z" fill="#050403"/></g>')


def organ(cx, base, missing=(), lit=0.0, new=None, glow_col=WARM):
    """Pipe organ: wooden case, a rank of pipes (some missing), two manuals, bench."""
    out = []
    top = base - 330
    # case
    out.append(f'<rect x="{cx - 360}" y="{top - 460}" width="720" height="460" fill="#120b07"/>')
    out.append(f'<path d="M{cx - 380} {top - 460} L{cx} {top - 530} L{cx + 380} {top - 460}Z" fill="#170e09"/>')
    out.append(f'<rect x="{cx - 380}" y="{top - 20}" width="760" height="22" fill="#1e130c"/>')
    if lit:
        out.append(glow(cx, top - 300, 380, glow_col, 0.28 * lit))
    n = len(PIPE_H)
    x0 = cx - n * 42 / 2 + 6
    for i, h in enumerate(PIPE_H):
        x = x0 + i * 42
        if i in missing:
            out.append(f'<rect x="{x}" y="{top - 70}" width="30" height="50" fill="#070504"/>'
                       f'<ellipse cx="{x + 15}" cy="{top - 24}" rx="9" ry="4" fill="#020101"/>')
            continue
        if new == i:
            out.append(pipe(x, top - 20, h, fill="url(#brassnew)"))
            out.append(glow(x + 15, top - 20 - h / 2, 70, "#ffe2a0", 0.35))
        else:
            out.append(pipe(x, top - 20, h))
    # console
    out.append(f'<rect x="{cx - 300}" y="{top}" width="600" height="330" fill="url(#wood)"/>')
    out.append(f'<rect x="{cx - 300}" y="{top}" width="600" height="330" fill="none" stroke="#2a1a10" stroke-width="4"/>')
    out.append(f'<rect x="{cx - 260}" y="{top + 30}" width="520" height="90" fill="#0b0705"/>')
    # stops (knobs)
    for k in range(6):
        out.append(f'<circle cx="{cx - 240 + k * 22}" cy="{top + 55}" r="7" fill="#d8ccb0" opacity="0.6"/>'
                   f'<circle cx="{cx + 130 + k * 22}" cy="{top + 55}" r="7" fill="#d8ccb0" opacity="0.6"/>')
    for row, yy in enumerate((top + 130, top + 165)):
        out.append(f'<rect x="{cx - 270}" y="{yy}" width="540" height="28" fill="#c9bea4" opacity="{0.55 + 0.4 * lit:.2f}"/>')
        out.append("".join(f'<line x1="{cx - 270 + k * 18}" y1="{yy}" x2="{cx - 270 + k * 18}" y2="{yy + 28}" stroke="#3a3024" stroke-width="2"/>' for k in range(31)))
        out.append("".join(f'<rect x="{cx - 262 + k * 18}" y="{yy}" width="9" height="16" fill="#0c0806"/>' for k in range(30) if k % 7 not in (2, 6)))
        out.append(f'<rect x="{cx - 270}" y="{yy + 28}" width="540" height="6" fill="#1a110b"/>')
    if lit:
        out.append(f'<rect x="{cx - 280}" y="{top + 120}" width="560" height="90" fill="{glow_col}" opacity="{0.3 * lit:.2f}" filter="url(#blur30)"/>')
    # pedals + bench
    out.append("".join(f'<rect x="{cx - 220 + k * 30}" y="{base - 40}" width="20" height="30" fill="#2a1d12"/>' for k in range(15)))
    out.append(f'<rect x="{cx - 240}" y="{base - 130}" width="480" height="26" fill="#1c110a"/>'
               f'<rect x="{cx - 220}" y="{base - 104}" width="18" height="104" fill="#120b07"/><rect x="{cx + 202}" y="{base - 104}" width="18" height="104" fill="#120b07"/>')
    return "".join(out)


def interior_back(extra_light=""):
    """Dark chancel wall with stone arches and floor."""
    arches = "".join(f'<path d="M{x} 900 V420 a110 110 0 0 1 220 0 V900" fill="none" stroke="#1a1820" stroke-width="10"/>' for x in (180, 1520))
    return (f'<rect width="{W}" height="{H}" fill="url(#nave)"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="118" height="58" fill="none" stroke="#141219" stroke-width="2"/>' for x in range(0, W, 120) for y in range(0, 900, 60))
            + arches + extra_light
            + '<rect x="0" y="900" width="1920" height="180" fill="#0c0a0d"/>'
            + "".join(f'<line x1="{x}" y1="900" x2="{960 + (x - 960) * 1.8:.0f}" y2="1080" stroke="#17131a" stroke-width="2"/>' for x in range(0, W + 1, 160)))


MISSING = (1, 4, 6, 9, 12)

# S1 — country church in snow, old caretaker with lantern by the door
s1 = (f'<rect width="{W}" height="{H}" fill="url(#night)"/>{stars(120, 500, 0.6)}{moon(1340, 210, 70)}'
      f'<path d="M0 760 C300 720 700 740 960 750 C1300 760 1600 720 1920 740 L1920 1080 L0 1080Z" fill="#141a2a"/>'
      + dead_tree(560, 830, 360, "#090a12", 0.9) + dead_tree(1420, 840, 300, "#090a12", 0.8)
      + church(960, 830)
      + snow_ground(830)
      + glow(1280, 700, 160, WARM, 0.18)
      + human(1290, 850, 250, hunch=1.0, face=-1)
      + f'<path d="M1262 700 l-30 50" stroke="#050407" stroke-width="10" stroke-linecap="round"/>'
      + glow(1226, 778, 60, WARM, 0.8) + f'<rect x="1214" y="760" width="24" height="34" rx="5" fill="#ffd27a"/><path d="M1226 760 v-14" stroke="#050407" stroke-width="3"/>'
      + "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="5" fill="#141a2a"/>' for x, y in ((1300, 890), (1320, 935), (1335, 980), (1360, 1025), (1375, 1065)))
      + fog(860, op=0.14) + snow(220))
save("s1", svg(s1, DEFS))

# S2 — the old organ inside, dark, half its pipes missing, moonlight shaft
shaft = ('<polygon points="1500,120 1640,120 1180,1080 760,1080" fill="#9fb4e8" opacity="0.07"/>'
         '<path d="M1500 120 v-60 a70 70 0 0 1 140 0 v60Z" fill="#7f95c8" opacity="0.5"/>')
s2 = (interior_back(shaft) + organ(960, 900, MISSING)
      + "".join(f'<circle cx="{R.randint(900, 1500)}" cy="{R.randint(150, 900)}" r="{R.uniform(1, 2.5):.1f}" fill="#cfd8ef" opacity="{R.uniform(.15, .5):.2f}"/>' for _ in range(60))
      + '<path d="M620 140 q40 60 10 120 M1310 160 q-30 50 0 110" stroke="#2a2830" stroke-width="2" fill="none" opacity="0.6"/>'
      + fog(950, "#8a8fa8", 0.08, 60))
save("s2", svg(s2, DEFS))

# S3 — the big front doors, key in the lock, warm light leaking out
planks = "".join(f'<line x1="{x}" y1="230" x2="{x}" y2="900" stroke="#140c08" stroke-width="5"/>' for x in range(700, 1240, 60))
s3 = (f'<rect width="{W}" height="{H}" fill="#0b0c14"/>'
      + "".join(f'<rect x="{x}" y="{y}" width="148" height="78" fill="#14151e" stroke="#0a0a10" stroke-width="4"/>' for x in range(0, W, 150) for y in range(0, 900, 80))
      + '<path d="M600 900 V420 a360 360 0 0 1 720 0 V900Z" fill="#0a0708"/>'
      + '<path d="M640 900 V430 a320 320 0 0 1 640 0 V900Z" fill="#2a1a10"/>'
      + f'<clipPath id="dclip"><path d="M640 900 V430 a320 320 0 0 1 640 0 V900Z"/></clipPath><g clip-path="url(#dclip)">{planks}</g>'
      + '<line x1="960" y1="110" x2="960" y2="900" stroke="#0a0606" stroke-width="10"/>'
      + "".join(f'<rect x="{x}" y="{y}" width="230" height="16" fill="#100b09"/>' + "".join(f'<circle cx="{x + k * 56 + 18}" cy="{y + 8}" r="6" fill="#2a2420"/>' for k in range(4)) for x in (680, 1010) for y in (420, 700))
      + '<rect x="1000" y="520" width="70" height="120" rx="8" fill="#16100c"/>'
      + glow(1035, 595, 40, WARM, 0.8) + '<path d="M1028 580 a8 8 0 1 1 14 0 l4 26 h-22Z" fill="#ffc46a"/>'
      + '<g fill="#9a9078"><circle cx="1110" cy="585" r="22" fill="none" stroke="#9a9078" stroke-width="9"/><rect x="1040" y="580" width="52" height="10"/><rect x="1046" y="590" width="8" height="12"/></g>'
      + f'<rect x="640" y="893" width="640" height="10" fill="{WARM}" opacity="0.9"/>' + f'<rect x="600" y="880" width="720" height="40" fill="{WARM}" opacity="0.35" filter="url(#blur30)"/>'
      + '<rect x="0" y="900" width="1920" height="180" fill="#262c3e"/><rect x="0" y="900" width="1920" height="8" fill="#4a5470" opacity="0.6"/>'
      + '<path d="M600 1080 L700 900 H1220 L1320 1080Z" fill="#ffb54a" opacity="0.06"/>'
      + "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="6" fill="#151a28"/>' for x, y in ((930, 960), (990, 1000), (920, 1040)))
      + snow(160))
save("s3", svg(s3, DEFS))

# S4 — the organ playing itself: keys and pipes glowing, bench empty, candles lit
candles = "".join(f'<rect x="{x - 8}" y="{y}" width="16" height="70" fill="#e8dcc0"/><path d="M{x} {y - 4} q-6 -12 0 -24 q6 12 0 24" fill="#ffcf70"/>' + glow(x, y - 14, 30, WARM, 0.8)
                  for x, y in ((470, 760), (520, 780), (1400, 770), (1450, 750)))
rays = "".join(f'<path d="M{x} 260 q{R.randint(-30, 30)} -120 {R.randint(-60, 60)} -240" stroke="{WARM}" stroke-width="3" fill="none" opacity="0.25" filter="url(#blur8)"/>' for x in range(720, 1220, 50))
s4 = (interior_back() + organ(960, 900, MISSING, lit=1.0) + rays + candles
      + '<rect x="420" y="830" width="80" height="12" fill="#1a110b"/><rect x="1350" y="820" width="140" height="12" fill="#1a110b"/>'
      + fog(950, "#c99a60", 0.07, 60))
save("s4", svg(s4, DEFS))

# S5 — narrator on the snowy steps, from behind, keys in fist, church glowing
s5 = (f'<rect width="{W}" height="{H}" fill="url(#night)"/>{stars(80, 300, 0.5)}'
      + church(960, 720, win="#ffb54a", door_glow=0.25, s=0.85)
      + glow(960, 440, 260, WARM, 0.12)
      + snow_ground(735, "#222839", "#3e4660")
      + '<path d="M780 1080 L860 735 H1060 L1140 1080Z" fill="#2c3346" opacity="0.7"/>'
      + "".join(f'<rect x="{860 - k * 22}" y="{735 + k * 40}" width="{200 + k * 44}" height="12" fill="#151a28"/>' for k in range(1, 4))
      + human(960, 1080, 420)
      + '<path d="M1010 840 l40 60" stroke="#050407" stroke-width="16" stroke-linecap="round"/><circle cx="1054" cy="905" r="16" fill="#050407"/>'
      + '<path d="M1060 910 l14 26 m-6 -30 l20 18" stroke="#9a9078" stroke-width="5"/>'
      + '<ellipse cx="1000" cy="660" rx="40" ry="18" fill="#dfe6f2" opacity="0.18" filter="url(#blur8)"/>'
      + fog(760, op=0.12) + snow(240))
save("s5", svg(s5, DEFS))

# S6 — the dark nave, quiet; pale heads sit in the pews, all facing the organ
pews = []
for row in range(6):
    y = 600 + row * 80
    sc = 0.6 + row * 0.12
    for side in (-1, 1):
        x0 = 960 + side * 70
        x1 = 960 + side * (70 + 560 * sc)
        xa, xb = min(x0, x1), max(x0, x1)
        pews.append(f'<rect x="{xa:.0f}" y="{y}" width="{xb - xa:.0f}" height="{60 * sc:.0f}" fill="#120c09"/>'
                    f'<rect x="{xa:.0f}" y="{y - 6}" width="{xb - xa:.0f}" height="10" fill="#22160e"/>')
        if row < 4:
            for k in range(R.randint(2, 4)):
                hx = R.uniform(xa + 30, xb - 30)
                hr = 16 * sc + 4
                pews.append(f'<ellipse cx="{hx:.0f}" cy="{y - 12 - hr:.0f}" rx="{hr:.0f}" ry="{hr * 1.15:.0f}" fill="#8e94a8" opacity="{0.10 + 0.05 * row:.2f}"/>'
                            f'<path d="M{hx - hr * 1.6:.0f} {y - 4} q{hr * 1.6:.0f} {-hr * 1.6:.0f} {hr * 3.2:.0f} 0Z" fill="#8e94a8" opacity="{0.08 + 0.04 * row:.2f}"/>')
s6 = (interior_back('<polygon points="900,0 1020,0 1100,1080 820,1080" fill="#9fb4e8" opacity="0.04"/>')
      + '<g transform="translate(960 560) scale(0.6) translate(-960 -900)">' + organ(960, 900, MISSING, lit=0.15, glow_col="#6a7cb0") + '</g>'
      + '<rect width="1920" height="1080" fill="#05050a" opacity="0.35"/>'
      + "".join(pews)
      + fog(700, "#8a8fa8", 0.10, 90))
save("s6", svg(s6, DEFS))

# S7 — running away down the snowy road; church behind, its window gone red
s7 = (f'<rect width="{W}" height="{H}" fill="url(#nightred)"/>{stars(90, 400, 0.5)}'
      + '<path d="M0 560 C400 520 800 540 1100 545 C1400 550 1700 520 1920 540 L1920 1080 L0 1080Z" fill="#141624"/>'
      + church(1180, 560, win="#e0313c", s=0.42)
      + glow(1180, 420, 120, RED, 0.25)
      + snow_ground(620, "#1c2030", "#323a52")
      + '<path d="M1130 620 C1050 700 900 780 860 1080 L1260 1080 C1160 820 1180 700 1180 620Z" fill="#2c3246"/>'
      + "".join(f'<ellipse cx="{1100 - (y - 640) * 0.18 + (12 if k % 2 else -12):.0f}" cy="{y}" rx="{6 + (y - 620) * 0.02:.0f}" ry="{3 + (y - 620) * 0.008:.0f}" fill="#141824"/>' for k, y in enumerate(range(660, 860, 30)))
      + '<g fill="#050407"><circle cx="1010" cy="760" r="26"/>'
        '<path d="M985 790 C960 820 960 880 975 905 L1040 900 C1050 860 1045 820 1030 790Z"/>'
        '<path d="M980 900 L940 980 L905 990" stroke="#050407" stroke-width="22" fill="none" stroke-linecap="round"/>'
        '<path d="M1030 895 L1065 960 L1050 1030" stroke="#050407" stroke-width="22" fill="none" stroke-linecap="round"/>'
        '<path d="M995 810 L940 860" stroke="#050407" stroke-width="16" stroke-linecap="round"/>'
        '<path d="M1030 810 L1080 840 L1100 800" stroke="#050407" stroke-width="16" fill="none" stroke-linecap="round"/></g>'
      + dead_tree(640, 700, 380, "#08080e") + dead_tree(1460, 690, 320, "#08080e", 0.85)
      + fog(650, "#a08890", 0.12) + snow(200))
save("s7", svg(s7, DEFS))

# S8 — morning-dark kitchen table: phone ringing, caller "CARETAKER"
s8 = ('<rect width="1920" height="1080" fill="#0b0d14"/>'
      + lit_window(1380, 160, 260, 300, "#3d4a6a")
      + '<rect x="0" y="640" width="1920" height="440" fill="#1c130d"/>'
      + "".join(f'<line x1="0" y1="{y}" x2="1920" y2="{y}" stroke="#140d09" stroke-width="3"/>' for y in range(690, 1080, 70))
      + glow(960, 700, 260, "#8fb0ff", 0.25)
      + '<g transform="rotate(-8 960 760)"><rect x="830" y="520" width="260" height="480" rx="34" fill="#050507"/>'
        '<rect x="846" y="540" width="228" height="440" rx="22" fill="#1d2a44"/>'
        f'<text x="960" y="650" text-anchor="middle" font-family="{SANS}" font-size="26" fill="#cfd8ef" letter-spacing="2">CARETAKER</text>'
        f'<text x="960" y="690" text-anchor="middle" font-family="{SANS}" font-size="18" fill="#8fa0c4">incoming call</text>'
        '<circle cx="905" cy="900" r="30" fill="#c3222c"/><circle cx="1015" cy="900" r="30" fill="#2fae5a"/></g>'
      + '<path d="M800 760 q-30 -20 -40 0 M790 780 q-40 -10 -55 20" stroke="#8fb0ff" stroke-width="4" fill="none" opacity="0.5"/>'
      + '<path d="M1125 730 q30 -20 40 0 M1135 750 q40 -10 55 20" stroke="#8fb0ff" stroke-width="4" fill="none" opacity="0.5"/>'
      + '<g fill="#0a0706"><rect x="520" y="700" width="120" height="140" rx="10"/><path d="M640 730 q50 0 50 40 q0 40 -50 40" stroke="#0a0706" stroke-width="14" fill="none"/></g>'
      + '<path d="M560 690 q-15 -30 0 -60 q15 -30 0 -60" stroke="#6a7084" stroke-width="4" fill="none" opacity="0.3"/>')
save("s8", svg(s8, DEFS))

# S9 — close on the organ pipes: the gap is filled, one pipe new and bright
def pipes_close(red=0.0):
    out = [interior_back()]
    out.append('<rect x="300" y="0" width="1320" height="1080" fill="#100a07"/>')
    if red:
        out.append(glow(960, 520, 420, RED, 0.3 * red))
    hs = [780, 860, 940, 1000, 940, 860, 780]
    for i, h in enumerate(hs):
        x = 960 - 3.5 * 140 + i * 140 + 25
        bottom = 1060
        fill = "url(#brassnew)" if i == 3 else "url(#brass)"
        out.append(f'<polygon points="{x},{bottom - 160} {x + 90},{bottom - 160} {x + 55},{bottom} {x + 35},{bottom}" fill="{fill}"/>'
                   f'<rect x="{x}" y="{bottom - h}" width="90" height="{h - 160}" fill="{fill}"/>'
                   f'<path d="M{x + 14} {bottom - 250} h62 l-8 -40 h-46Z" fill="#050403"/>'
                   f'<rect x="{x}" y="{bottom - h}" width="90" height="10" fill="#0c0906"/>')
        if i == 3:
            out.append(glow(x + 45, 500, 160, "#ffe2a0", 0.25))
            sc = RED if red else "#5a3c14"
            marks = ('M{a} 420 l10 60 l10 -60 '  # V-ish strokes standing in for a scratched name
                     'M{b} 420 v60 M{b} 420 q20 15 0 30 '
                     'M{c} 425 l14 55 M{c} 452 h14 '
                     'M{d} 420 v60 l16 -60 v60')
            xs = dict(a=x + 8, b=x + 32, c=x + 50, d=x + 66)
            out.append(f'<path d="{marks.format(**xs)}" stroke="{sc}" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.95"/>')
            out.append(f'<path d="M{x + 6} 500 l78 6 M{x + 10} 512 l60 4" stroke="{sc}" stroke-width="2" opacity="0.7"/>')
            if red:
                out.append(f'<path d="{marks.format(**xs)}" stroke="{RED}" stroke-width="12" fill="none" opacity="0.6" filter="url(#blur8)"/>')
    out.append('<polygon points="0,0 420,0 300,1080 0,1080" fill="#05050a" opacity="0.6"/><polygon points="1920,0 1500,0 1620,1080 1920,1080" fill="#05050a" opacity="0.6"/>')
    out.append(fog(1000, "#8a8fa8", 0.08, 60))
    return "".join(out)

save("s9", svg(pipes_close(), DEFS))
save("s9b", svg(pipes_close(1.0), DEFS))
