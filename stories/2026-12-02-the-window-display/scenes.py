"""Scenes for The Window Display."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

DEFS = (sky("nsky", "#03050c", "#10162b", "#222a44")
        + '<linearGradient id="inwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a2a18"/><stop offset="0.6" stop-color="#8a4a22"/><stop offset="1" stop-color="#b26a32"/></linearGradient>'
        + '<linearGradient id="inwallDim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c0a14"/><stop offset="1" stop-color="#1a1424"/></linearGradient>'
        + '<linearGradient id="brick" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#170b0c"/><stop offset="1" stop-color="#26120f"/></linearGradient>'
        + '<linearGradient id="mirror" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b3346"/><stop offset="0.5" stop-color="#151a26"/><stop offset="1" stop-color="#2a3142"/></linearGradient>'
        + '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e3c37a"/><stop offset="0.5" stop-color="#a7853f"/><stop offset="1" stop-color="#5e4318"/></linearGradient>'
        + '<linearGradient id="streetIn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1222"/><stop offset="1" stop-color="#2a3a5c"/></linearGradient>'
        + '<clipPath id="mclipS"><rect x="1160" y="290" width="190" height="360" rx="10"/></clipPath>'
        + '<filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter><filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>')


def snowfall(n, ymax=H, op=0.7, x0=0, x1=W):
    return "".join(f'<circle cx="{rnd.randint(x0, x1)}" cy="{rnd.randint(0, ymax)}" r="{rnd.choice([2, 2.5, 3, 4])}" '
                   f'fill="#eef2ff" opacity="{rnd.uniform(0.25, op):.2f}"/>' for _ in range(n))


def mannequin(cx, base, h, coat, facing="out", wave=0, skin="#e9e0d2", hair=None, apron=False,
              face="smile", shoe="#0b0809", hat=None):
    """A display mannequin. facing 'out' shows a painted face, 'back' shows the back of the head."""
    r = h * 0.075; hy = base - h * 0.9
    sw = h * 0.12; hw = h * 0.17; sy = base - h * 0.79; hem = base - h * 0.3
    o = [f'<ellipse cx="{cx}" cy="{base + 4}" rx="{h * .2:.0f}" ry="{h * .025:.0f}" fill="#000" opacity="0.35" filter="url(#blur8)"/>']
    # legs
    for dx in (-h * .055, h * .055):
        o.append(f'<rect x="{cx + dx - h * .022:.0f}" y="{hem - 4:.0f}" width="{h * .044:.0f}" height="{base - hem - h * .03:.0f}" fill="{skin}"/>')
        o.append(f'<ellipse cx="{cx + dx:.0f}" cy="{base - h * .02:.0f}" rx="{h * .04:.0f}" ry="{h * .022:.0f}" fill="{shoe}"/>')
    # arms (behind coat for the down arm)
    la = (cx - sw - h * .03, base - h * .44)
    ra = (cx + sw + h * .14, base - h * 1.0) if wave else (cx + sw + h * .03, base - h * .44)
    for (sx, (ex, ey)) in ((cx - sw * .8, la), (cx + sw * .8, ra)):
        o.append(f'<path d="M{sx:.0f} {sy + h * .03:.0f} L{ex:.0f} {ey:.0f}" stroke="{coat}" stroke-width="{h * .055:.0f}" stroke-linecap="round"/>')
        o.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="{h * .028:.0f}" fill="{skin}"/>')
    # coat
    o.append(f'<path d="M{cx - sw:.0f} {sy:.0f} Q{cx:.0f} {sy - h * .03:.0f} {cx + sw:.0f} {sy:.0f} L{cx + hw:.0f} {hem:.0f} '
             f'Q{cx:.0f} {hem + h * .02:.0f} {cx - hw:.0f} {hem:.0f}Z" fill="{coat}"/>')
    o.append(f'<path d="M{cx + sw * .2:.0f} {sy:.0f} L{cx + hw:.0f} {hem:.0f} Q{cx + hw * .5:.0f} {hem + h * .01:.0f} {cx + hw * .3:.0f} {hem:.0f}Z" fill="#000" opacity="0.22"/>')
    if apron:
        o.append(f'<path d="M{cx - sw * .7:.0f} {sy + h * .06:.0f} L{cx + sw * .7:.0f} {sy + h * .06:.0f} L{cx + hw * .8:.0f} {hem + h * .01:.0f} L{cx - hw * .8:.0f} {hem + h * .01:.0f}Z" fill="#8f9299"/>')
    if facing == "out":
        for k in range(3):
            o.append(f'<circle cx="{cx}" cy="{sy + h * (.08 + k * .1):.0f}" r="{h * .01:.0f}" fill="#000" opacity="0.5"/>')
    # neck + head
    o.append(f'<rect x="{cx - h * .025:.0f}" y="{hy + r * .6:.0f}" width="{h * .05:.0f}" height="{sy - hy - r * .4:.0f}" fill="{skin}"/>')
    o.append(f'<ellipse cx="{cx}" cy="{hy:.0f}" rx="{r:.0f}" ry="{r * 1.15:.0f}" fill="{skin}"/>')
    o.append(f'<ellipse cx="{cx + r * .35:.0f}" cy="{hy:.0f}" rx="{r * .6:.0f}" ry="{r * 1.05:.0f}" fill="#000" opacity="0.12"/>')
    if facing == "back":
        if hair:
            o.append(f'<ellipse cx="{cx}" cy="{hy - r * .1:.0f}" rx="{r * 1.05:.0f}" ry="{r * 1.1:.0f}" fill="{hair}"/>')
            o.append(f'<circle cx="{cx}" cy="{hy - r * .9:.0f}" r="{r * .45:.0f}" fill="{hair}"/>')
    else:
        if hair:
            o.append(f'<path d="M{cx - r * 1.05:.0f} {hy:.0f} Q{cx - r:.0f} {hy - r * 1.4:.0f} {cx:.0f} {hy - r * 1.2:.0f} Q{cx + r:.0f} {hy - r * 1.4:.0f} {cx + r * 1.05:.0f} {hy:.0f} Q{cx:.0f} {hy - r * .7:.0f} {cx - r * 1.05:.0f} {hy:.0f}Z" fill="{hair}"/>')
        ex = r * .38; ey = hy - r * .1
        if face == "smile":
            o.append(f'<g fill="#1a1416"><ellipse cx="{cx - ex:.0f}" cy="{ey:.0f}" rx="{r * .12:.1f}" ry="{r * .16:.1f}"/><ellipse cx="{cx + ex:.0f}" cy="{ey:.0f}" rx="{r * .12:.1f}" ry="{r * .16:.1f}"/></g>')
            o.append(f'<path d="M{cx - r * .4:.0f} {hy + r * .4:.0f} Q{cx:.0f} {hy + r * .75:.0f} {cx + r * .4:.0f} {hy + r * .4:.0f}" stroke="#9c2b2b" stroke-width="{max(2, r * .1):.0f}" fill="none" stroke-linecap="round"/>')
            o.append(f'<g fill="#d98a8a" opacity="0.5"><circle cx="{cx - r * .55:.0f}" cy="{hy + r * .25:.0f}" r="{r * .15:.0f}"/><circle cx="{cx + r * .55:.0f}" cy="{hy + r * .25:.0f}" r="{r * .15:.0f}"/></g>')
        elif face == "stare":
            o.append(f'<g fill="#0a0708"><ellipse cx="{cx - ex:.0f}" cy="{ey:.0f}" rx="{r * .17:.1f}" ry="{r * .22:.1f}"/><ellipse cx="{cx + ex:.0f}" cy="{ey:.0f}" rx="{r * .17:.1f}" ry="{r * .22:.1f}"/></g>')
            o.append(f'<path d="M{cx - r * .4:.0f} {hy + r * .4:.0f} Q{cx:.0f} {hy + r * .75:.0f} {cx + r * .4:.0f} {hy + r * .4:.0f}" stroke="#9c2b2b" stroke-width="{max(2, r * .1):.0f}" fill="none" stroke-linecap="round"/>')
    if hat:
        o.append(f'<path d="M{cx - r * 1.1:.0f} {hy - r * .55:.0f} Q{cx:.0f} {hy - r * 2.0:.0f} {cx + r * 1.1:.0f} {hy - r * .55:.0f}Z" fill="{hat}"/>'
                 f'<circle cx="{cx}" cy="{hy - r * 1.5:.0f}" r="{r * .3:.0f}" fill="#efe9dc"/>')
    return "".join(o)


def lights_string(x0, x1, y, sag=30, n=18, dim=False):
    cols = ["#ff5a4a", "#ffd25a", "#5ad1ff", "#7dff8a"]
    out = [f'<path d="M{x0} {y} Q{(x0 + x1) / 2} {y + sag * 2} {x1} {y}" stroke="#1d3a22" stroke-width="10" fill="none"/>']
    for i in range(n):
        t = (i + .5) / n; x = x0 + (x1 - x0) * t; yy = y + sag * 2 * 2 * t * (1 - t) * 1.0 + 6
        c = cols[i % 4]; op = 0.25 if dim else 0.95
        out.append(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="6" fill="{c}" opacity="{op}"/>')
        if not dim:
            out.append(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="16" fill="{c}" opacity="0.35" filter="url(#blur8)"/>')
    return "".join(out)


def rooftop(x, base, w=230):
    """Cardboard rooftop scene with snowy roof and a lit attic window."""
    return (f'<rect x="{x}" y="{base - 170}" width="{w}" height="170" fill="#5b2e26"/>'
            f'<g stroke="#3e1d18" stroke-width="3">{"".join(f"<line x1=\'{x}\' y1=\'{base - 170 + k * 22}\' x2=\'{x + w}\' y2=\'{base - 170 + k * 22}\'/>" for k in range(1, 8))}</g>'
            f'<polygon points="{x - 25},{base - 170} {x + w / 2},{base - 290} {x + w + 25},{base - 170}" fill="#2b1a17"/>'
            f'<path d="M{x - 30} {base - 166} L{x + w / 2} {base - 296} L{x + w + 30} {base - 166} Q{x + w / 2} {base - 150} {x - 30} {base - 166}Z" fill="#f2f0ea"/>'
            f'<rect x="{x + w / 2 - 28}" y="{base - 250}" width="56" height="50" fill="#ffcf6a"/>'
            f'<rect x="{x + 40}" y="{base - 120}" width="56" height="62" fill="#ffcf6a"/>'
            f'<rect x="{x + w - 90}" y="{base - 120}" width="46" height="120" fill="#2b1612"/>')


def tree(cx, base, h, lit=True):
    o = [f'<rect x="{cx - 10}" y="{base - 30}" width="20" height="30" fill="#3a2414"/>']
    for k in range(4):
        y1 = base - 30 - k * h * .22; w = h * (.42 - k * .09)
        o.append(f'<polygon points="{cx - w},{y1} {cx},{y1 - h * .34} {cx + w},{y1}" fill="#123020"/>')
    if lit:
        for _ in range(14):
            yy = rnd.uniform(base - h * .95, base - 40); spread = (yy - (base - h)) / h * h * .38
            xx = cx + rnd.uniform(-spread, spread) * .8
            c = rnd.choice(["#ffd25a", "#ff5a4a", "#fff3d0"])
            o.append(f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="4" fill="{c}"/>')
    o.append(f'<polygon points="{cx},{base - h - 22} {cx + 8},{base - h - 4} {cx - 8},{base - h - 4}" fill="#ffd25a"/>')
    return "".join(o)


def display(girl="out", dim=False, june_face=False, X=520, Y=180, WW=880, HH=620):
    """Shop window seen from the street: back wall, mirror, June at the back, front-row figures, fake snow."""
    base = Y + HH - 40
    o = [f'<rect x="{X}" y="{Y}" width="{WW}" height="{HH}" fill="url(#{"inwallDim" if dim else "inwall"})"/>']
    if not dim:
        o.append(f'<g stroke="#000" opacity="0.1" stroke-width="2">{"".join(f"<line x1=\'{x}\' y1=\'{Y}\' x2=\'{x}\' y2=\'{Y + HH}\'/>" for x in range(X + 40, X + WW, 60))}</g>')
    # mirror at back right
    mx, my, mw, mh = X + 640, Y + 110, 190, 360
    o.append(f'<rect x="{mx - 14}" y="{my - 14}" width="{mw + 28}" height="{mh + 28}" rx="20" fill="url(#gold)"/>')
    o.append(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10" fill="url(#mirror)"/>')
    # June's reflection in the mirror (faint pale face)
    jx = mx + 20; rx_ = mx + 135; fy = base - 70 - 288
    o.append(f'<g clip-path="url(#mclipS)" opacity="{0.75 if june_face else 0.4}">'
             f'<path d="M{rx_ - 40} {my + mh} L{rx_ - 34} {fy + 50} Q{rx_} {fy + 40} {rx_ + 34} {fy + 50} L{rx_ + 40} {my + mh}Z" fill="#3a3c44"/>'
             f'<path d="M{rx_ - 24} {my + mh} L{rx_ - 22} {fy + 62} L{rx_ + 22} {fy + 62} L{rx_ + 24} {my + mh}Z" fill="#6f727a"/>'
             f'<ellipse cx="{rx_}" cy="{fy}" rx="24" ry="28" fill="#e2d8c8"/>'
             f'<path d="M{rx_ - 25} {fy} Q{rx_ - 24} {fy - 34} {rx_} {fy - 32} Q{rx_ + 24} {fy - 34} {rx_ + 25} {fy} Q{rx_} {fy - 18} {rx_ - 25} {fy}Z" fill="#3a2a20"/>'
             f'<circle cx="{rx_}" cy="{fy - 34}" r="10" fill="#3a2a20"/></g>')
    if june_face:
        o.append(f'<g fill="#100808"><ellipse cx="{rx_ - 9}" cy="{fy - 2}" rx="4" ry="5.5"/><ellipse cx="{rx_ + 9}" cy="{fy - 2}" rx="4" ry="5.5"/><ellipse cx="{rx_}" cy="{fy + 14}" rx="6" ry="9"/></g>')
    # rooftop + tree
    o.append(rooftop(X + 30, base - 10, 210))
    o.append(tree(X + 560, base - 5, 250, lit=not dim))
    # June at the back, facing the mirror
    o.append(mannequin(jx, base - 70, 320, "#4a4c55", facing="back", hair="#3a2a20", apron=True, skin="#d9cfbf"))
    # front row
    o.append(mannequin(X + 130, base + 20, 400, "#1f3b5a", facing="out", hair="#2a1d16", hat=None))
    o.append(mannequin(X + 270, base + 22, 390, "#2f5a34", facing="out", wave=1, hair="#6b3a1e"))
    if girl == "out":
        o.append(mannequin(X + 420, base + 28, 230, "#c0262b", facing="out", wave=1, hair="#e2b356", hat="#c0262b"))
    else:
        o.append(mannequin(X + 420, base + 28, 230, "#c0262b", facing="back", hair="#e2b356", hat="#c0262b"))
    o.append(mannequin(X + 540, base + 26, 240, "#284a8a", facing="out", wave=0, hair="#2a1d16", hat="#2d6a3a"))
    # fake snow floor
    o.append(f'<path d="M{X} {base + 10} ' + " ".join(f"Q{X + i * 80 + 40} {base - 18 + (i % 3) * 6} {X + (i + 1) * 80} {base + 8}" for i in range(11)) + f' L{X + WW} {Y + HH} L{X} {Y + HH}Z" fill="#f4f2ec"/>')
    o.append(f'<rect x="{X}" y="{base + 18}" width="{WW}" height="{Y + HH - base - 18}" fill="#c9c7c0" opacity="0.4"/>')
    o.append(lights_string(X, X + WW, Y + 10, 28, 20, dim))
    if not dim:
        o.append(f'<rect x="{X}" y="{Y}" width="{WW}" height="{HH}" fill="#ffb060" opacity="0.08"/>')
    else:
        o.append(f'<rect x="{X}" y="{Y}" width="{WW}" height="{HH}" fill="#0a1030" opacity="0.45"/>')
    # glass reflections
    o.append(f'<g fill="#fff" opacity="0.05"><polygon points="{X + 60},{Y} {X + 160},{Y} {X + 20},{Y + HH} {X - 80},{Y + HH}"/><polygon points="{X + 520},{Y} {X + 560},{Y} {X + 430},{Y + HH} {X + 390},{Y + HH}"/></g>')
    return "".join(o)


def storefront(inner, X=520, Y=180, WW=880, HH=620, sign=True):
    o = [f'<rect width="{W}" height="{H}" fill="url(#brick)"/>',
         f'<g stroke="#0c0606" stroke-width="3" opacity="0.7">{"".join(f"<line x1=\'0\' y1=\'{y}\' x2=\'{W}\' y2=\'{y}\'/>" for y in range(20, 1080, 34))}</g>']
    o.append(inner)
    o.append(f'<rect x="{X - 26}" y="{Y - 26}" width="{WW + 52}" height="{HH + 52}" fill="none" stroke="#0e1a14" stroke-width="30"/>')
    o.append(f'<rect x="{X - 40}" y="{Y + HH + 10}" width="{WW + 80}" height="60" fill="#101b16"/>')
    if sign:
        o.append(f'<rect x="{X + 180}" y="{Y - 140}" width="{WW - 360}" height="84" fill="#0b0809" stroke="#a7853f" stroke-width="4"/>')
        o.append(f'<text x="{X + WW / 2}" y="{Y - 82}" text-anchor="middle" font-family="{SERIF}" font-size="50" fill="#e9d8a8" letter-spacing="8">HALBROOK\'S</text>')
    # window glow spilling onto sidewalk
    o.append(f'<path d="M0 {Y + HH + 70} L{W} {Y + HH + 70} L{W} {H} L0 {H}Z" fill="#1a1c26"/>')
    o.append(f'<path d="M0 {Y + HH + 70} C400 {Y + HH + 60} 1400 {Y + HH + 80} {W} {Y + HH + 66} L{W} {Y + HH + 96} L0 {Y + HH + 96}Z" fill="#e8ecf5" opacity="0.8"/>')
    return "".join(o)


scenes = {}

# S1 - department store at night in the snow, wide
inner = display()
s1_body = (f'<rect width="{W}" height="{H}" fill="url(#nsky)"/>{stars(40, 300, 0.4)}'
           f'<g transform="translate(960 470) scale(0.62) translate(-960 -490)">{storefront(inner)}</g>'
           # neighbouring dark buildings
           f'<rect x="0" y="120" width="340" height="760" fill="#0b0a10"/><rect x="1580" y="150" width="340" height="730" fill="#0b0a10"/>'
           f'{lit_window(140, 260, 70, 90, "#5a6a9a")}{lit_window(1700, 300, 70, 90, "#ffb54a")}'
           f'<path d="M0 860 L{W} 860 L{W} {H} L0 {H}Z" fill="#20232e"/>'
           f'<path d="M0 860 C500 850 1400 870 {W} 855 L{W} 900 L0 900Z" fill="#e8ecf5" opacity="0.85"/>'
           f'<polygon points="700,860 1220,860 1420,1080 500,1080" fill="#ffb060" opacity="0.10"/>'
           # streetlamp
           f'<rect x="1300" y="380" width="14" height="490" fill="#07070b"/><path d="M1307 390 q0 -40 60 -40" stroke="#07070b" stroke-width="10" fill="none"/>'
           f'<rect x="1350" y="348" width="40" height="22" fill="#07070b"/>{glow(1370, 380, 70, "#ffe2a8", 0.5)}'
           f'{snowfall(260, 1080, 0.8)}{fog(860, "#aab3c8", 0.12)}')
scenes["s1"] = svg(s1_body, DEFS)

# S2 - the price tag rule on the work table
tag = ('<g transform="translate(960 520) rotate(-8)">'
       '<path d="M-330 -170 L260 -170 L360 0 L260 170 L-330 170 Z" fill="#efe6cf"/>'
       '<path d="M-330 -170 L260 -170 L360 0 L260 170 L-330 170 Z" fill="none" stroke="#b9a77c" stroke-width="4"/>'
       '<circle cx="270" cy="0" r="22" fill="#2a1c14"/><circle cx="270" cy="0" r="14" fill="#c9b98f"/>'
       f'<text x="-290" y="-80" font-family="Gelasio, {SERIF}" font-style="italic" font-size="52" fill="#2a2440">They always face</text>'
       f'<text x="-290" y="-10" font-family="Gelasio, {SERIF}" font-style="italic" font-size="52" fill="#2a2440">the street.</text>'
       f'<text x="-290" y="70" font-family="Gelasio, {SERIF}" font-style="italic" font-size="44" fill="#8c1c1c">If one turns... walk</text>'
       f'<text x="-290" y="125" font-family="Gelasio, {SERIF}" font-style="italic" font-size="44" fill="#8c1c1c">out the back.  - June</text>'
       '</g>')
string = '<path d="M1230 520 C1360 470 1420 380 1560 360 C1660 345 1720 420 1800 400" stroke="#c03030" stroke-width="5" fill="none"/>'
pins = "".join(f'<g transform="translate({x} {y})"><line x1="0" y1="0" x2="{dx}" y2="{dy}" stroke="#bfc4cc" stroke-width="4"/><circle cx="0" cy="0" r="11" fill="{c}"/></g>'
               for x, y, dx, dy, c in ((420, 780, 40, 30, "#c0262b"), (470, 820, 36, -12, "#2f5a34"), (1480, 820, -40, 20, "#ffd25a"), (380, 300, 30, 40, "#284a8a")))
scenes["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="#1c120c"/>
<g stroke="#120b07" stroke-width="4" opacity="0.7">{''.join(f'<path d="M0 {y} C600 {y + 14} 1300 {y - 10} {W} {y + 6}" fill="none"/>' for y in range(60, 1080, 110))}</g>
{glow(960, 480, 420, "#ffb060", 0.22)}
<g opacity="0.6" filter="url(#blur8)"><path d="M-330 -170 L260 -170 L360 0 L260 170 L-330 170 Z" transform="translate(985 555) rotate(-8)" fill="#000"/></g>
{tag}{string}{pins}
<g transform="translate(1420 760) rotate(25)"><rect x="0" y="-8" width="200" height="16" rx="6" fill="#9aa0aa"/><circle cx="-30" cy="-20" r="30" fill="none" stroke="#151515" stroke-width="12"/><circle cx="-30" cy="22" r="30" fill="none" stroke="#151515" stroke-width="12"/></g>
<g fill="#f4f2ec" opacity="0.8">{''.join(f'<circle cx="{rnd.randint(300, 700)}" cy="{rnd.randint(860, 1000)}" r="{rnd.choice([3, 4, 6])}"/>' for _ in range(40))}</g>
''', DEFS)

# S3 - the window from the street, close
scenes["s3"] = svg(storefront(display()) + snowfall(120, 1080, 0.6) + glow(960, 500, 380, "#ffb060", 0.12) + fog(900, "#aab3c8", 0.1), DEFS)


# S4 - from inside, behind the display: backs to us, the girl facing us
def backs_view(girl_turned=True):
    o = [f'<rect width="{W}" height="{H}" fill="#07060b"/>']
    # the glass and the street beyond
    o.append('<rect x="300" y="120" width="1320" height="700" fill="url(#streetIn)"/>')
    o.append('<g fill="#0a0d18"><rect x="300" y="300" width="300" height="520"/><rect x="620" y="360" width="200" height="460"/><rect x="1320" y="280" width="300" height="540"/><rect x="1100" y="380" width="200" height="440"/></g>')
    o.append(lit_window(380, 380, 50, 70, "#ffb54a") + lit_window(1400, 360, 50, 70, "#6a7ab0"))
    o.append('<rect x="980" y="330" width="12" height="490" fill="#05060a"/>' + glow(1010, 330, 80, "#ffe2a8", 0.45))
    o.append(snowfall(120, 820, 0.6, 300, 1620))
    o.append('<rect x="300" y="760" width="1320" height="60" fill="#c8d0e0" opacity="0.6"/>')
    o.append('<rect x="290" y="110" width="1340" height="720" fill="none" stroke="#05040a" stroke-width="24"/>')
    # backs of the figures (silhouettes, rim-lit)
    o.append(mannequin(520, 900, 560, "#0b0d16", facing="back", hair="#0b0d16", skin="#121524", shoe="#050508"))
    o.append(mannequin(1400, 900, 560, "#0b0d16", facing="back", hair="#0b0d16", skin="#121524", shoe="#050508"))
    o.append(mannequin(1180, 900, 340, "#0b0d16", facing="back", hair="#0b0d16", skin="#121524", shoe="#050508", hat="#0b0d16"))
    if girl_turned:
        o.append(glow(860, 640, 220, "#c0262b", 0.25))
        o.append(mannequin(860, 930, 400, "#b02227", facing="out", face="stare", hair="#d6a84e", hat="#b02227", skin="#e6ddcf"))
    else:
        o.append(mannequin(860, 930, 400, "#3a0d10", facing="back", hair="#3a2a14", hat="#3a0d10", skin="#1a1424"))
    o.append('<path d="M0 900 ' + " ".join(f"Q{i * 120 + 60} {880 + (i % 3) * 8} {(i + 1) * 120} {898}" for i in range(16)) + ' L1920 1080 L0 1080Z" fill="#9aa2b6"/>')
    o.append('<rect x="0" y="920" width="1920" height="160" fill="#05060c" opacity="0.6"/>')
    o.append('<rect width="1920" height="1080" fill="#0a1030" opacity="0.25"/>')
    return "".join(o)


scenes["s4"] = svg(backs_view(True), DEFS)

# S5 - walking to the back door through the dark store
racks = ""
for i, (x, s) in enumerate(((380, 1.0), (1540, 1.0), (620, .7), (1300, .7), (760, .5), (1160, .5))):
    yb = 860 - (1 - s) * 400
    racks += f'<g transform="translate({x} {yb}) scale({s})"><rect x="-150" y="-300" width="300" height="8" fill="#0c0b12"/><rect x="-140" y="-300" width="8" height="300" fill="#0c0b12"/><rect x="132" y="-300" width="8" height="300" fill="#0c0b12"/>'
    racks += "".join(f'<path d="M{xx} -292 l-22 20 l0 160 l44 0 l0 -160z" fill="#151320"/>' for xx in range(-110, 130, 38)) + '</g>'
scenes["s5"] = svg(f'''
<rect width="{W}" height="{H}" fill="#08070d"/>
<polygon points="0,1080 760,560 1160,560 1920,1080" fill="#1a1622"/>
<g stroke="#0c0a12" stroke-width="3">{''.join(f'<line x1="960" y1="560" x2="{x}" y2="1080"/>' for x in range(-800, 2800, 200))}{''.join(f'<line x1="0" y1="{y}" x2="1920" y2="{y}"/>' for y in (620, 700, 820, 980))}</g>
<polygon points="0,0 760,320 760,560 0,1080" fill="#0e0c14"/><polygon points="1920,0 1160,320 1160,560 1920,1080" fill="#0e0c14"/>
<rect x="760" y="320" width="400" height="240" fill="#100e16"/>
<rect x="900" y="390" width="120" height="170" fill="#1d1a24" stroke="#060508" stroke-width="6"/>
<rect x="1000" y="470" width="12" height="8" fill="#888"/>
<rect x="905" y="342" width="110" height="36" fill="#2a0606"/>
<text x="960" y="370" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="28" fill="#ff3b2f">EXIT</text>
{glow(960, 380, 130, "#ff2a1a", 0.45)}
<polygon points="900,560 1020,560 1150,1080 770,1080" fill="#ff3b2f" opacity="0.06"/>
{racks}
{mannequin(300, 820, 360, "#121018", facing="out", face="none", skin="#1c1a24", shoe="#08070c")}
{mannequin(1650, 820, 360, "#121018", facing="out", face="none", skin="#1c1a24", shoe="#08070c")}
<polygon points="0,0 1920,0 1160,320 760,320" fill="#060509"/>
<rect x="0" y="960" width="1920" height="120" fill="#ffb060" opacity="0.05"/>
''', DEFS)

# S6 - tiny footprints crossing the fake snow behind me
prints = ""
for k in range(9):
    t = k / 8; x = 960 + (1 if k % 2 else -1) * (14 + 30 * t) + (t * 60); y = 560 + t * 480; s = 0.4 + t * 1.2
    prints += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{14 * s:.0f}" ry="{26 * s:.0f}" fill="#8a8fa0" opacity="0.8"/>'
scenes["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#05050a"/>
<rect x="0" y="0" width="{W}" height="520" fill="#0b0a12"/>
<path d="M0 540 C300 500 600 530 960 515 C1300 500 1600 535 1920 510 L1920 1080 L0 1080Z" fill="#c9ccd6"/>
<path d="M0 540 C300 500 600 530 960 515 C1300 500 1600 535 1920 510 L1920 600 L0 600Z" fill="#e8ebf2" opacity="0.7"/>
{prints}
<g transform="translate(960 545)">
<rect x="-36" y="-190" width="72" height="120" rx="14" fill="#8a1a1f"/>
<path d="M-60 -120 L60 -120 L72 -60 L-72 -60Z" fill="#a51f25"/>
<rect x="-28" y="-62" width="14" height="50" fill="#d8cfbf"/><rect x="14" y="-62" width="14" height="50" fill="#d8cfbf"/>
<ellipse cx="-21" cy="-10" rx="18" ry="10" fill="#070506"/><ellipse cx="21" cy="-10" rx="18" ry="10" fill="#070506"/>
<ellipse cx="-16" cy="-14" rx="5" ry="3" fill="#fff" opacity="0.5"/><ellipse cx="26" cy="-14" rx="5" ry="3" fill="#fff" opacity="0.5"/>
</g>
{glow(960, 470, 180, "#c0262b", 0.25)}
<rect x="0" y="0" width="{W}" height="380" fill="#000" opacity="0.6"/>
<rect width="{W}" height="{H}" fill="#0a1030" opacity="0.2"/>
''', DEFS)

# S7 - back out front: the girl faces the street again, smiling; my shadow on the sidewalk
scenes["s7"] = svg(storefront(display(girl="out")) + snowfall(120, 1080, 0.6)
                   + '<g fill="#030306"><ellipse cx="1500" cy="1000" rx="170" ry="40" opacity="0.6"/>'
                     '<path d="M1360 1080 C1370 960 1410 900 1480 880 C1550 900 1600 960 1610 1080Z"/>'
                     '<ellipse cx="1485" cy="840" rx="52" ry="62"/></g>' + fog(900, "#aab3c8", 0.1), DEFS)

# S8 - the figure at the back, in the apron, facing the mirror
s8_inner = display(june_face=True)
scenes["s8"] = svg(f'<g transform="translate(1155 470) scale(1.55) translate(-1255 -460)">{storefront(s8_inner, sign=False)}</g>'
                   + glow(1180, 420, 160, "#c0262b", 0.12) + snowfall(80, 1080, 0.5), DEFS)

# S8b - in the mirror: June's face, mouth frozen open
scenes["s8b"] = svg(f'''
<rect width="{W}" height="{H}" fill="#120a08"/>
<rect x="560" y="40" width="800" height="1000" rx="40" fill="url(#gold)"/>
<rect x="600" y="80" width="720" height="920" rx="24" fill="url(#mirror)"/>
<g clip-path="url(#mclip)">
<rect x="600" y="80" width="720" height="920" fill="#1a2030"/>
<rect x="620" y="100" width="680" height="560" fill="#24314e" opacity="0.8"/>
<rect x="620" y="560" width="680" height="100" fill="#c8d0e0" opacity="0.35"/>
<g fill="#06070c"><ellipse cx="780" cy="470" rx="14" ry="17"/><path d="M766 560 C766 510 772 490 780 486 C788 490 794 510 794 560Z"/></g>
{snowfall(40, 640, 0.5, 620, 1300)}
<path d="M760 1000 C780 820 840 760 960 740 C1080 760 1140 820 1160 1000Z" fill="#4a4c55"/>
<path d="M860 1000 L870 790 L1050 790 L1060 1000Z" fill="#8f9299"/>
<rect x="930" y="640" width="60" height="120" fill="#d9cfbf"/>
<ellipse cx="960" cy="520" rx="150" ry="180" fill="#e2d8c8"/>
<ellipse cx="1010" cy="520" rx="90" ry="170" fill="#000" opacity="0.12"/>
<path d="M808 500 Q800 330 960 320 Q1120 330 1112 500 Q1080 400 960 395 Q840 400 808 500Z" fill="#3a2a20"/>
<circle cx="960" cy="320" r="55" fill="#3a2a20"/>
<ellipse cx="905" cy="505" rx="24" ry="32" fill="#0a0607"/><ellipse cx="1015" cy="505" rx="24" ry="32" fill="#0a0607"/>
<circle cx="912" cy="496" r="6" fill="#fff" opacity="0.6"/><circle cx="1022" cy="496" r="6" fill="#fff" opacity="0.6"/>
<path d="M880 470 Q905 455 930 468" stroke="#2a1a14" stroke-width="6" fill="none"/><path d="M990 468 Q1015 455 1040 470" stroke="#2a1a14" stroke-width="6" fill="none"/>
<ellipse cx="960" cy="610" rx="38" ry="52" fill="#1a0608"/>
<path d="M922 605 Q960 552 998 605" stroke="#9c2b2b" stroke-width="7" fill="none"/>
<path d="M922 615 Q960 672 998 615" stroke="#9c2b2b" stroke-width="7" fill="none"/>
<path d="M600 260 L1320 60" stroke="#fff" stroke-width="40" opacity="0.05"/>
</g>
{glow(960, 560, 300, "#c0262b", 0.18)}
''', DEFS + '<clipPath id="mclip"><rect x="600" y="80" width="720" height="920" rx="24"/></clipPath>')

for name, s in scenes.items():
    save(name, s)
print("drew", ", ".join(scenes))
