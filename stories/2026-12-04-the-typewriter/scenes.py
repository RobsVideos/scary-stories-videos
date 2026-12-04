"""Scenes for The Typewriter."""
import sys, math, random; sys.path.insert(0, "../../toolkit")
from scenekit import *

DEFS = (sky("nsky", "#03050c", "#101833", "#2a3352")
        + sky("dawn", "#1c2236", "#4a4e66", "#8a7f86")
        + '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a110d"/><stop offset="1" stop-color="#2a1a12"/></linearGradient>'
        + '<linearGradient id="woodDark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#08070b"/><stop offset="1" stop-color="#13111a"/></linearGradient>'
        + '<linearGradient id="woodBlue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#090c18"/><stop offset="1" stop-color="#141a2c"/></linearGradient>'
        + '<linearGradient id="desk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2416"/><stop offset="1" stop-color="#1c110b"/></linearGradient>'
        + '<linearGradient id="tw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a30"/><stop offset="1" stop-color="#0c0c10"/></linearGradient>'
        + '<linearGradient id="platen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a40"/><stop offset="0.45" stop-color="#121216"/><stop offset="1" stop-color="#050507"/></linearGradient>'
        + '<linearGradient id="paper" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1e8d0"/><stop offset="1" stop-color="#cfc3a4"/></linearGradient>'
        + '<linearGradient id="beam" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9e2ff" stop-opacity="0.35"/><stop offset="1" stop-color="#d9e2ff" stop-opacity="0"/></linearGradient>'
        + '<filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter><filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>')


def typewriter(cx, base, s=1.0, paper_h=0, lines=0, bars_up=0, keys_down=(), ink="#2b2620", paper_tint="url(#paper)", dim=0.0, last=None):
    """Front-ish view of an old black typewriter sitting on a surface at y=base."""
    o = []
    o.append(f'<ellipse cx="{cx}" cy="{base + 6*s:.0f}" rx="{330*s:.0f}" ry="{26*s:.0f}" fill="#000" opacity="0.55" filter="url(#blur14)"/>')
    # paper behind carriage
    py = base - 250*s
    if paper_h:
        o.append(f'<rect x="{cx - 160*s:.0f}" y="{py - paper_h*s:.0f}" width="{320*s:.0f}" height="{paper_h*s + 20*s:.0f}" fill="{paper_tint}"/>')
        for i in range(lines):
            yy = py - paper_h*s + 34*s + i*20*s
            if yy > py - 14*s: break
            ln = 280 - (37 * i) % 90 if i != lines - 1 else 140
            o.append(f'<rect x="{cx - 138*s:.0f}" y="{yy:.0f}" width="{ln*s:.0f}" height="{6*s:.0f}" fill="{ink}" opacity="0.75"/>')
        if last:
            o.append(f'<text x="{cx}" y="{py - 30*s:.0f}" text-anchor="middle" font-family="{MONO}" font-size="{19*s:.0f}" fill="#7a1010">{last}</text>')
    # body
    o.append(f'<path d="M{cx-270*s:.0f} {base} L{cx-235*s:.0f} {base-120*s:.0f} L{cx-200*s:.0f} {base-200*s:.0f} L{cx+200*s:.0f} {base-200*s:.0f} L{cx+235*s:.0f} {base-120*s:.0f} L{cx+270*s:.0f} {base} Z" fill="url(#tw)"/>')
    o.append(f'<path d="M{cx-200*s:.0f} {base-200*s:.0f} L{cx+200*s:.0f} {base-200*s:.0f}" stroke="#6a6a72" stroke-width="{3*s:.1f}" opacity="0.6"/>')
    # type basket (fan of bars)
    for k in range(25):
        a = math.radians(200 + k * 140 / 24)
        r0 = 70*s; r1 = 150*s
        bx, by = cx, base - 150*s
        up = (k in (12, 13, 11)) and bars_up
        if up:
            o.append(f'<line x1="{bx + r1*math.cos(a):.0f}" y1="{by + r1*0.35*math.sin(a) + 10*s:.0f}" x2="{cx:.0f}" y2="{base-238*s:.0f}" stroke="#9a9aa4" stroke-width="{4*s:.1f}"/>')
        else:
            o.append(f'<line x1="{bx + r0*math.cos(a):.0f}" y1="{by + r0*0.35*math.sin(a):.0f}" x2="{bx + r1*math.cos(a):.0f}" y2="{by + r1*0.35*math.sin(a) + 10*s:.0f}" stroke="#55555e" stroke-width="{3*s:.1f}"/>')
    o.append(f'<ellipse cx="{cx}" cy="{base-150*s:.0f}" rx="{62*s:.0f}" ry="{18*s:.0f}" fill="#060608"/>')
    # carriage + platen
    o.append(f'<rect x="{cx-300*s:.0f}" y="{base-262*s:.0f}" width="{600*s:.0f}" height="{46*s:.0f}" rx="{22*s:.0f}" fill="url(#platen)"/>')
    o.append(f'<rect x="{cx-240*s:.0f}" y="{base-222*s:.0f}" width="{480*s:.0f}" height="{14*s:.0f}" fill="#1a1a20"/>')
    o.append(f'<rect x="{cx-210*s:.0f}" y="{base-224*s:.0f}" width="{420*s:.0f}" height="{4*s:.0f}" fill="#8a8a94" opacity="0.6"/>')
    for sx in (-1, 1):
        o.append(f'<ellipse cx="{cx + sx*318*s:.0f}" cy="{base-239*s:.0f}" rx="{22*s:.0f}" ry="{30*s:.0f}" fill="#16161a" stroke="#5a5a64" stroke-width="{2*s:.1f}"/>')
    o.append(f'<path d="M{cx-300*s:.0f} {base-250*s:.0f} q{-40*s:.0f} {-10*s:.0f} {-70*s:.0f} {-50*s:.0f}" stroke="#8a8a94" stroke-width="{7*s:.1f}" fill="none" stroke-linecap="round"/>')
    # keys
    for r in range(4):
        n = 11 - (r % 2)
        y = base - 40*s - r*30*s
        span = (230 - r*14) * s
        for i in range(n):
            x = cx - span + i * (2*span/(n-1))
            down = (r, i) in keys_down
            yy = y + (6*s if down else 0)
            o.append(f'<line x1="{x:.0f}" y1="{yy:.0f}" x2="{x:.0f}" y2="{yy + 18*s:.0f}" stroke="#222" stroke-width="{3*s:.1f}"/>')
            fill = "#e8dcc0" if down and bars_up else "#151318"
            o.append(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="{12*s:.0f}" fill="{fill}" stroke="#c8bfa8" stroke-width="{2.2*s:.1f}"/>')
            if down and bars_up:
                o.append(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="{22*s:.0f}" fill="#9fc0ff" opacity="0.5" filter="url(#blur8)"/>')
    o.append(f'<rect x="{cx-120*s:.0f}" y="{base-22*s:.0f}" width="{240*s:.0f}" height="{14*s:.0f}" rx="{6*s:.0f}" fill="#151318" stroke="#c8bfa8" stroke-width="{2*s:.1f}"/>')
    if dim:
        o.append(f'<path d="M{cx-340*s:.0f} {base} L{cx-340*s:.0f} {base-280*s:.0f} L{cx+340*s:.0f} {base-280*s:.0f} L{cx+340*s:.0f} {base}Z" fill="#000" opacity="{dim}"/>')
    return "".join(o)


def lamp(x, base, on=True, s=1.0, color="#ffb54a"):
    o = []
    if on:
        o.append(glow(x, base - 200*s, 260*s, color, 0.35))
        o.append(f'<polygon points="{x-90*s},{base-200*s} {x+90*s},{base-200*s} {x+190*s},{base} {x-190*s},{base}" fill="{color}" opacity="0.08"/>')
    o.append(f'<rect x="{x-6*s}" y="{base-190*s}" width="{12*s}" height="{190*s}" fill="#0c0a08"/>')
    o.append(f'<ellipse cx="{x}" cy="{base}" rx="{55*s}" ry="{12*s}" fill="#0c0a08"/>')
    o.append(f'<path d="M{x-95*s} {base-190*s} L{x-55*s} {base-260*s} L{x+55*s} {base-260*s} L{x+95*s} {base-190*s} Z" fill="{"#2e5a3a" if on else "#16221a"}"/>')
    if on:
        o.append(f'<ellipse cx="{x}" cy="{base-190*s}" rx="{90*s}" ry="{10*s}" fill="#ffe3a0"/>')
    return "".join(o)


def bookshelf(x, y, w, h, seed=3, dark=1.0):
    r = random.Random(seed)
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#120b08"/>']
    rows = 5; rh = h / rows
    cols = ["#3a1f18", "#2a2a3a", "#4a3418", "#1f2e24", "#3d1414", "#2c2218", "#423828"]
    for k in range(rows):
        by = y + (k + 1) * rh - 12
        xx = x + 14
        while xx < x + w - 30:
            bw = r.randint(16, 30); bh = r.randint(int(rh * .55), int(rh * .82))
            o.append(f'<rect x="{xx}" y="{by - bh:.0f}" width="{bw}" height="{bh}" fill="{r.choice(cols)}" opacity="{dark}"/>')
            o.append(f'<rect x="{xx+3}" y="{by - bh + 12:.0f}" width="{bw-6}" height="3" fill="#a88a4a" opacity="{0.35*dark:.2f}"/>')
            xx += bw + r.randint(1, 4)
        o.append(f'<rect x="{x}" y="{by:.0f}" width="{w}" height="12" fill="#0a0605"/>')
    return "".join(o)


def window(x, y, w, h, inner, extra=""):
    return (f'<rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+28}" fill="#0a0706"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{inner}"/>{extra}'
            f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="#0a0706" stroke-width="10"/>'
            f'<line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" stroke="#0a0706" stroke-width="10"/>')


def desk(y, x0=300, x1=1620):
    return (f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="40" fill="url(#desk)"/>'
            f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="5" fill="#6a4426" opacity="0.6"/>'
            f'<rect x="{x0+40}" y="{y+40}" width="{x1-x0-80}" height="{H-y-40}" fill="#120a07"/>'
            f'<rect x="{x0+80}" y="{y+70}" width="300" height="90" fill="none" stroke="#2a1a10" stroke-width="4"/>'
            f'<rect x="{x1-380}" y="{y+70}" width="300" height="90" fill="none" stroke="#2a1a10" stroke-width="4"/>'
            f'<circle cx="{x0+230}" cy="{y+115}" r="7" fill="#7a5a2a"/><circle cx="{x1-230}" cy="{y+115}" r="7" fill="#7a5a2a"/>')


def sleeper(cx, y, color="#050407"):
    """Woman asleep at the desk, head resting on folded arms, rim-lit from the right."""
    return (f'<g fill="{color}">'
            f'<path d="M{cx-200} {H} L{cx-180} {y+40} C{cx-150} {y-30} {cx+150} {y-30} {cx+180} {y+40} L{cx+200} {H}Z"/>'
            f'<path d="M{cx-230} {y+8} C{cx-230} {y-40} {cx+230} {y-40} {cx+230} {y+8} Z"/>'
            f'<ellipse cx="{cx+10}" cy="{y-48}" rx="78" ry="58"/>'
            f'<path d="M{cx-60} {y-70} C{cx-120} {y-60} {cx-150} {y-20} {cx-160} {y+6} L{cx-40} {y-10}Z"/>'
            f'<path d="M{cx+70} {y-80} C{cx+120} {y-60} {cx+150} {y-20} {cx+160} {y+6} L{cx+60} {y-10}Z"/>'
            f'</g>'
            f'<path d="M{cx+70} {y-100} C{cx+110} {y-80} {cx+150} {y-40} {cx+165} {y}" stroke="#ff9a3a" stroke-width="4" fill="none" opacity="0.55"/>'
            f'<path d="M{cx+150} {y-26} C{cx+200} {y-26} {cx+226} {y-14} {cx+230} {y+6}" stroke="#ff9a3a" stroke-width="4" fill="none" opacity="0.5"/>'
            f'<path d="M{cx+182} {y+50} L{cx+200} {H}" stroke="#ff9a3a" stroke-width="3" fill="none" opacity="0.35"/>')


S = {}

# S1 — grandfather's study at night
moonwin = f'<rect x="1320" y="180" width="300" height="380" fill="url(#nsky)"/>' + moon(1500, 270, 50) + stars(0, 0)
S["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#wood)"/>
{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="700" stroke="#120b08" stroke-width="4"/>' for x in range(0, W, 110))}
{bookshelf(420, 120, 380, 580, seed=4)}
{window(1320, 180, 300, 380, "url(#nsky)", moon(1490, 280, 46) + '<path d="M1320 520 C1400 480 1500 500 1620 470 L1620 560 L1320 560Z" fill="#05060c"/>')}
<polygon points="1320,560 1620,560 1500,980 1060,980" fill="url(#beam)" opacity="0.4"/>
<g transform="translate(1180 230)"><rect x="-70" y="-90" width="140" height="180" fill="#0c0806" stroke="#5a4020" stroke-width="6"/><rect x="-55" y="-75" width="110" height="150" fill="#2a2420"/><ellipse cx="0" cy="-15" rx="32" ry="40" fill="#120e0c"/><path d="M-45 75 C-40 30 40 30 45 75Z" fill="#120e0c"/></g>
{desk(700)}
{lamp(560, 700, True, 1.1)}
{typewriter(960, 700, 1.0)}
<g><rect x="1180" y="640" width="160" height="60" fill="#d8ccb0" transform="rotate(-6 1260 670)"/><rect x="1190" y="625" width="160" height="60" fill="#e6dcc0" transform="rotate(4 1270 655)"/></g>
<g fill="#000"><rect x="1235" y="610" width="8" height="40" fill="#14100c"/><path d="M1225 650 h30 l-6 40 h-18z" fill="#1d1610"/></g>
{fog(1000, "#6a5a4a", 0.08)}
''', DEFS)

# S2 — close-up of the typewriter, note under the carriage
note = ('<g transform="rotate(-4 960 560)"><rect x="770" y="520" width="380" height="96" fill="#e6dcc0"/>'
        '<rect x="920" y="506" width="80" height="28" fill="#d8d0b8" opacity="0.75"/>'
        f'<text x="960" y="584" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="38" fill="#2b2620">No paper overnight.</text></g>')
S["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0b0807"/>
{glow(560, 200, 420, "#ffb54a", 0.22)}
<rect x="0" y="900" width="{W}" height="180" fill="url(#desk)"/>
<rect x="0" y="900" width="{W}" height="6" fill="#6a4426" opacity="0.6"/>
{typewriter(960, 960, 2.0)}
{note}
<ellipse cx="560" cy="300" rx="300" ry="200" fill="#ffb54a" opacity="0.05" filter="url(#blur60)"/>
''', DEFS)

# S3 — asleep at the desk, blank page rolled in
S["s3"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#wood)"/>
{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="700" stroke="#120b08" stroke-width="4"/>' for x in range(0, W, 110))}
{bookshelf(1320, 120, 380, 580, seed=9, dark=0.7)}
{window(260, 180, 300, 380, "url(#nsky)", moon(420, 280, 40))}
<g transform="translate(1180 200)"><circle r="70" fill="#d8ccb0" stroke="#5a4020" stroke-width="8"/>
<line x1="0" y1="0" x2="0" y2="-50" stroke="#1a100d" stroke-width="6"/><line x1="0" y1="0" x2="28" y2="-28" stroke="#1a100d" stroke-width="5"/></g>
{desk(700)}
{lamp(1500, 700, True, 1.0, "#ff9a3a")}
{typewriter(800, 700, 0.95, paper_h=170)}
{sleeper(1120, 690)}
<rect x="0" y="0" width="{W}" height="{H}" fill="#000" opacity="0.18"/>
''', DEFS)

# S4 — 3 a.m., keys moving on their own
S["s4"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#woodBlue)"/>
{glow(960, 500, 420, "#6f8fe0", 0.25)}
<rect x="0" y="880" width="{W}" height="200" fill="#0a0810"/>
<rect x="0" y="880" width="{W}" height="5" fill="#3a3a5a" opacity="0.5"/>
{typewriter(960, 940, 1.9, paper_h=150, lines=4, bars_up=1, keys_down=((1, 4), (2, 6), (0, 3)), ink="#222")}
<g opacity="0.55">{''.join(f'<text x="{x}" y="{y}" font-family="{SERIF}" font-style="italic" font-size="44" fill="#bcd0ff" transform="rotate({rot} {x} {y})">clack</text>' for x, y, rot in ((470, 300, -10), (1300, 260, 8)))}</g>
''', DEFS)

# S5 — morning, the page is full
S["s5"] = svg(f'''
<rect width="{W}" height="{H}" fill="#2a221e"/>
{window(1250, 140, 380, 460, "url(#dawn)", '<path d="M1250 520 C1350 480 1500 500 1630 470 L1630 600 L1250 600Z" fill="#2a2a38"/>')}
<polygon points="1250,600 1630,600 1500,1000 900,1000" fill="#f4e6c8" opacity="0.10" filter="url(#blur14)"/>
{glow(1440, 360, 300, "#f6dcb0", 0.25)}
{desk(760, 200, 1720)}
{typewriter(860, 760, 1.15, paper_h=330, lines=15, ink="#1c1814")}
<g transform="rotate(-5 1350 730)"><rect x="1240" y="700" width="220" height="56" fill="#cfc3a4"/><rect x="1250" y="690" width="220" height="56" fill="#e6dcc0"/>
{''.join(f'<rect x="1270" y="{700+i*9}" width="{170 - (i*23)%60}" height="3" fill="#3a3028" opacity="0.6"/>' for i in range(5))}</g>
<g transform="rotate(8 520 735)"><rect x="430" y="712" width="190" height="46" fill="#c8b89a"/><path d="M430 712 L525 744 L620 712" stroke="#8a7a5a" stroke-width="3" fill="none"/></g>
''', DEFS)

# S6 — bedroom: she stands over her own bed
bed = ('<g><rect x="560" y="690" width="900" height="150" fill="#14141f"/><rect x="540" y="560" width="40" height="320" fill="#0a0a12"/>'
       '<rect x="1440" y="640" width="36" height="240" fill="#0a0a12"/>'
       '<rect x="600" y="650" width="190" height="60" rx="26" fill="#3a3e58"/>'
       '<path d="M780 700 C900 640 1100 660 1440 680 L1440 760 L700 760Z" fill="#2a2e48"/>'
       '<ellipse cx="760" cy="672" rx="58" ry="40" fill="#151622"/>'
       '<path d="M780 700 C880 670 1100 690 1300 700" stroke="#4a4e6e" stroke-width="5" fill="none" opacity="0.6"/></g>')
stander = ('<g fill="#030305"><ellipse cx="1120" cy="330" rx="40" ry="50"/>'
           '<path d="M1078 330 C1070 400 1060 440 1062 470 L1180 470 C1182 440 1170 400 1162 330Z"/>'
           '<path d="M1062 400 L1030 900 L1210 900 L1180 400Z"/>'
           '<path d="M1068 420 C1040 520 1040 600 1050 660" stroke="#030305" stroke-width="22" stroke-linecap="round" fill="none"/>'
           '<path d="M1172 420 C1190 520 1190 600 1180 660" stroke="#030305" stroke-width="22" stroke-linecap="round" fill="none"/></g>')
S["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#woodBlue)"/>
{window(260, 200, 260, 340, "url(#nsky)", moon(400, 290, 36))}
<polygon points="260,540 520,540 760,900 380,900" fill="url(#beam)" opacity="0.5"/>
<rect x="1560" y="220" width="220" height="660" fill="#05060b"/>
<rect x="1580" y="240" width="180" height="640" fill="#0d0f1c"/>
{glow(1670, 700, 90, "#6f8fe0", 0.5)}
{typewriter(1670, 760, 0.28, paper_h=120)}
<rect x="0" y="880" width="{W}" height="200" fill="#0b0c16"/>
{bed}
{stander}
{eyes(1120, 330, 22, 4, "#ff3b2f")}
{fog(900, "#8a95c8", 0.1)}
''', DEFS)

# S7 — attic, the trunk and grandfather's last manuscript
beams = "".join(f'<path d="M{x} 0 L960 120" stroke="#0a0706" stroke-width="22"/>' for x in range(-400, 2400, 260))
S["s7"] = svg(f'''
<rect width="{W}" height="{H}" fill="#0f0a08"/>
<polygon points="0,0 960,120 1920,0 1920,1080 0,1080" fill="#1a110c"/>
{beams}
<line x1="960" y1="120" x2="960" y2="330" stroke="#0a0706" stroke-width="4"/>
{glow(960, 370, 380, "#ffb54a", 0.35)}
<circle cx="960" cy="360" r="26" fill="#ffe3a0"/><rect x="948" y="320" width="24" height="22" fill="#3a3028"/>
<rect x="0" y="820" width="{W}" height="260" fill="#160e0a"/>
{''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#0c0706" stroke-width="3"/>' for y in range(850, 1080, 45))}
<g fill="#0a0706"><rect x="240" y="560" width="220" height="280"/><rect x="1480" y="620" width="260" height="220"/><rect x="1520" y="520" width="160" height="100"/>
<path d="M300 560 L320 470 L400 470 L420 560Z"/></g>
<g><rect x="700" y="640" width="520" height="220" fill="#2a1a10"/><rect x="700" y="640" width="520" height="16" fill="#4a3018"/>
<rect x="700" y="760" width="520" height="14" fill="#5a4020"/><rect x="940" y="700" width="40" height="50" fill="#a7853f"/>
<path d="M700 640 L740 470 L1260 470 L1220 640Z" fill="#1d120a"/><path d="M740 470 L1260 470" stroke="#5a4020" stroke-width="10"/></g>
<g transform="rotate(-3 960 620)"><rect x="830" y="590" width="260" height="60" fill="#cfc3a4"/><rect x="840" y="578" width="260" height="60" fill="#e6dcc0"/>
<rect x="870" y="596" width="200" height="6" fill="#3a3028" opacity="0.6"/><rect x="900" y="612" width="140" height="5" fill="#3a3028" opacity="0.5"/></g>
{fog(820, "#a08060", 0.10)}
''', DEFS)

# S8 — the final page
S["s8"] = svg(f'''
<rect width="{W}" height="{H}" fill="#070505"/>
{glow(960, 520, 420, "#ffb54a", 0.18)}
<g transform="rotate(-2 960 540)"><rect x="620" y="60" width="680" height="960" fill="url(#paper)"/>
{''.join(f'<rect x="680" y="{140+i*34}" width="{560 - (i*53)%170}" height="9" fill="#2b2620" opacity="0.55"/>' for i in range(9))}
<text x="960" y="620" text-anchor="middle" font-family="{MONO}" font-size="52" fill="#1c1814">Thank you for</text>
<text x="960" y="690" text-anchor="middle" font-family="{MONO}" font-size="52" fill="#1c1814">taking my place.</text>
<rect x="740" y="730" width="400" height="4" fill="#7a1010" opacity="0.8"/>
<rect x="620" y="60" width="680" height="960" fill="#000" opacity="0.08"/></g>
<rect width="{W}" height="{H}" fill="#3a0d12" opacity="0.15"/>
''', DEFS)

for k, v in S.items():
    save(k, v)
