"""Scenes for The Hearth Fire."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

DEFS = (sky("nsky", "#03050c", "#0f1630", "#25304e")
        + sky("dawn", "#1a2140", "#5a4a6a", "#c98a6a")
        + '<linearGradient id="wallW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140c0a"/><stop offset="1" stop-color="#2a1712"/></linearGradient>'
        + '<linearGradient id="wallHot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a130b"/><stop offset="1" stop-color="#6a3216"/></linearGradient>'
        + '<linearGradient id="flue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset="0.8" stop-color="#070404"/><stop offset="1" stop-color="#0c0706"/></linearGradient>'
        + '<linearGradient id="dawnwall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1c1820"/><stop offset="1" stop-color="#3a2a2c"/></linearGradient>'
        + '<radialGradient id="flame" cx="0.5" cy="0.8" r="0.7"><stop offset="0" stop-color="#fff2b0"/><stop offset="0.35" stop-color="#ffb030"/><stop offset="0.75" stop-color="#e2501a"/><stop offset="1" stop-color="#a0200c" stop-opacity="0"/></radialGradient>'
        + '<filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter><filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>')


def snowfall(n, ymax=H, op=0.7, x0=0, x1=W):
    return "".join(f'<circle cx="{rnd.randint(x0, x1)}" cy="{rnd.randint(0, ymax)}" r="{rnd.choice([2, 2.5, 3, 4])}" '
                   f'fill="#eef2ff" opacity="{rnd.uniform(0.25, op):.2f}"/>' for _ in range(n))


def pine(x, base, h, color="#060910", snow=True):
    w = h * 0.36
    out = [f'<rect x="{x - h*.025:.0f}" y="{base - h*.12:.0f}" width="{h*.05:.0f}" height="{h*.12:.0f}" fill="{color}"/>']
    for k in range(4):
        t = base - h * (0.12 + k * 0.21); ww = w * (1 - k * 0.22)
        out.append(f'<polygon points="{x - ww:.0f},{t:.0f} {x + ww:.0f},{t:.0f} {x:.0f},{t - h*.34:.0f}" fill="{color}"/>')
        if snow:
            out.append(f'<path d="M{x - ww*.8:.0f} {t - 4:.0f} Q{x:.0f} {t - 22:.0f} {x + ww*.5:.0f} {t - 6:.0f}" stroke="#c9d2ea" stroke-width="5" fill="none" opacity="0.35"/>')
    return "".join(out)


def stones(x0, y0, x1, y1, base="#3a2c28", step=(70, 46), seed=3):
    r = random.Random(seed); out = []
    y = y0; row = 0
    while y < y1:
        x = x0 - (row % 2) * step[0] / 2
        while x < x1:
            w = step[0] * r.uniform(0.75, 1.15)
            c = r.choice(["#2a201d", "#33261f", "#3d2e27", "#2e2422", "#42322a"])
            out.append(f'<rect x="{max(x, x0):.0f}" y="{y:.0f}" width="{min(w - 6, x1 - max(x, x0)):.0f}" height="{step[1] - 6}" rx="9" fill="{c}"/>')
            x += w
        y += step[1]; row += 1
    return "".join(out)


def flames(cx, base, w, h, op=1.0):
    out = [f'<ellipse cx="{cx}" cy="{base - h*.4:.0f}" rx="{w*.9:.0f}" ry="{h*.7:.0f}" fill="#ff8a2a" opacity="{.35*op:.2f}" filter="url(#blur30)"/>']
    for dx, sh, sw in ((-0.35, .7, .3), (0.3, .8, .3), (0, 1, .38), (-0.15, .6, .22), (0.18, .55, .2)):
        x = cx + dx * w; hh = h * sh; ww = w * sw
        out.append(f'<path d="M{x - ww:.0f} {base} C{x - ww:.0f} {base - hh*.5:.0f} {x - ww*.2:.0f} {base - hh*.6:.0f} {x:.0f} {base - hh:.0f} '
                   f'C{x + ww*.3:.0f} {base - hh*.6:.0f} {x + ww:.0f} {base - hh*.5:.0f} {x + ww:.0f} {base}Z" fill="url(#flame)" opacity="{op}"/>')
    return "".join(out)


def logs(cx, base, w, glow_c="#ff5a1a", hot=0.8):
    return (f'<g><rect x="{cx - w/2:.0f}" y="{base - 30}" width="{w:.0f}" height="30" rx="15" fill="#1a0f0a" transform="rotate(-6 {cx} {base})"/>'
            f'<rect x="{cx - w/2 + 20:.0f}" y="{base - 34}" width="{w - 30:.0f}" height="28" rx="14" fill="#140b08" transform="rotate(8 {cx} {base})"/>'
            f'<path d="M{cx - w/2 + 10:.0f} {base - 8} L{cx + w/2 - 10:.0f} {base - 12}" stroke="{glow_c}" stroke-width="4" opacity="{hot}"/>'
            f'<path d="M{cx - w/3:.0f} {base - 22} l40 -4 m30 2 l50 -6" stroke="{glow_c}" stroke-width="3" opacity="{hot*.8:.2f}"/></g>')


def embers(cx, base, w, n=26, op=1.0, seed=5):
    r = random.Random(seed)
    out = [f'<ellipse cx="{cx}" cy="{base}" rx="{w*.6:.0f}" ry="26" fill="#ff4a12" opacity="{.35*op:.2f}" filter="url(#blur14)"/>']
    for _ in range(n):
        out.append(f'<circle cx="{cx + r.uniform(-w/2, w/2):.0f}" cy="{base - r.uniform(0, 16):.0f}" r="{r.uniform(3, 8):.1f}" '
                   f'fill="{r.choice(["#ff6a1a", "#ff3a10", "#ffae3a", "#c2280c"])}" opacity="{r.uniform(.5, 1)*op:.2f}"/>')
    return "".join(out)


def couch(x, base, w, color="#120b0c", hi="#2a1a18"):
    return (f'<g><rect x="{x}" y="{base - 230}" width="{w}" height="140" rx="30" fill="{color}"/>'
            f'<rect x="{x - 30}" y="{base - 150}" width="70" height="150" rx="26" fill="{color}"/>'
            f'<rect x="{x + w - 40}" y="{base - 150}" width="70" height="150" rx="26" fill="{color}"/>'
            f'<rect x="{x + 20}" y="{base - 120}" width="{w - 40}" height="70" rx="18" fill="{color}"/>'
            f'<path d="M{x + 30} {base - 120} H{x + w - 30}" stroke="{hi}" stroke-width="5"/>'
            f'<rect x="{x + 10}" y="{base - 52}" width="{w - 20}" height="18" fill="#050304"/>'
            f'<rect x="{x}" y="{base - 30}" width="14" height="30" fill="{color}"/><rect x="{x + w - 14}" y="{base - 30}" width="14" height="30" fill="{color}"/></g>')


def foot(x, y, s=1.0, rot=0, color="#0a0808", op=0.9):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="{color}" opacity="{op}">'
            f'<ellipse cx="0" cy="-8" rx="15" ry="20"/><ellipse cx="2" cy="18" rx="10" ry="12"/>'
            f'<circle cx="-12" cy="-36" r="6"/><circle cx="-1" cy="-40" r="5"/><circle cx="9" cy="-38" r="4.5"/><circle cx="17" cy="-32" r="4"/><circle cx="22" cy="-24" r="3.5"/></g>')


# S1 — snowy cabin, smoke rising from the chimney
smoke = "".join(f'<circle cx="{1102 + k*14 + (k%2)*16}" cy="{330 - k*46}" r="{26 + k*7}" fill="#9aa3bd" opacity="{0.22 - k*0.025:.2f}" filter="url(#blur14)"/>' for k in range(8))
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>
{stars(150, 560)}
{moon(560, 210, 80)}
<path d="M0 700 C400 650 900 680 1300 660 C1600 650 1800 680 1920 670 L1920 1080 L0 1080Z" fill="#1b2238"/>
{''.join(pine(x, 720, h, "#080c18") for x, h in ((80, 360), (230, 300), (380, 420), (1550, 380), (1700, 320), (1860, 440)))}
{smoke}
<g fill="#07070c">
<rect x="1080" y="330" width="56" height="140"/>
<polygon points="680,560 960,360 1240,560"/>
<rect x="720" y="550" width="480" height="250"/>
</g>
<path d="M660 566 L960 352 L1260 566 L1240 572 L960 376 L680 572Z" fill="#dfe6f6" opacity="0.85"/>
<rect x="1076" y="322" width="64" height="14" rx="5" fill="#dfe6f6" opacity="0.85"/>
<g stroke="#12121c" stroke-width="4">{''.join(f'<line x1="720" y1="{y}" x2="1200" y2="{y}"/>' for y in range(580, 800, 28))}</g>
{lit_window(790, 610, 110, 96)}
{lit_window(1030, 610, 110, 96, color="#ff9a3a")}
<rect x="930" y="640" width="70" height="160" fill="#1a0e08"/>
<circle cx="990" cy="724" r="5" fill="#a7853f"/>
<ellipse cx="960" cy="790" rx="420" ry="60" fill="#ffae4a" opacity="0.10" filter="url(#blur30)"/>
<path d="M0 800 C500 770 1300 790 1920 780 L1920 1080 L0 1080Z" fill="#7e88a6"/>
<path d="M0 860 C600 830 1300 860 1920 840 L1920 1080 L0 1080Z" fill="#68728f"/>
<path d="M880 1080 C920 940 950 860 965 800 L985 800 C1000 860 1040 940 1100 1080Z" fill="#58617c" opacity="0.6"/>
<ellipse cx="960" cy="880" rx="420" ry="70" fill="#ff9a3a" opacity="0.08" filter="url(#blur30)"/>
{fog(760, op=0.12)}
{snowfall(220, op=0.8)}
''', DEFS))

# S2 — inside: fire burning low, the couch beside it
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="url(#wallW)"/>
<g stroke="#0e0807" stroke-width="5">{''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(40, 820, 60))}</g>
<rect x="0" y="820" width="{W}" height="260" fill="#160d0a"/>
<g stroke="#0a0605" stroke-width="3">{''.join(f'<line x1="{x}" y1="820" x2="{x*1.4 - 380:.0f}" y2="1080"/>' for x in range(0, 2000, 120))}</g>
<rect x="560" y="230" width="460" height="600" fill="#20171a"/>
{stones(560, 230, 1020, 830, seed=4)}
<rect x="530" y="400" width="520" height="34" fill="#1a100b"/>
<rect x="640" y="520" width="300" height="300" rx="10" fill="#060404"/>
<path d="M640 600 Q790 500 940 600 L940 820 L640 820Z" fill="#050303"/>
{embers(790, 810, 240, n=30, op=0.8)}
{logs(790, 808, 200, hot=0.6)}
{flames(790, 808, 110, 70, op=0.55)}
<ellipse cx="790" cy="900" rx="420" ry="90" fill="#ff5a1a" opacity="0.12" filter="url(#blur30)"/>
<rect x="600" y="820" width="380" height="40" fill="#2a1d18"/>
<g fill="#0e0807"><rect x="590" y="330" width="30" height="70"/><rect x="960" y="345" width="40" height="55"/><path d="M700 400 L720 340 L760 340 L780 400Z"/></g>
{couch(1110, 930, 300)}
<path d="M1160 700 Q1250 670 1330 700" stroke="#3a2a26" stroke-width="16" fill="none" stroke-linecap="round" opacity="0.6"/>
<g transform="translate(1290 260)"><rect x="0" y="0" width="150" height="190" fill="#0a1020"/>
<rect x="0" y="0" width="150" height="190" fill="#9fb4e8" opacity="0.12"/>{snowfall(25, 0, 0.5, 0, 0).replace('cx="','cx="').replace('cy="0"','cy="40"')}
<line x1="75" y1="0" x2="75" y2="190" stroke="#140c0a" stroke-width="8"/><line x1="0" y1="95" x2="150" y2="95" stroke="#140c0a" stroke-width="8"/>
<rect x="-10" y="-10" width="170" height="210" fill="none" stroke="#140c0a" stroke-width="14"/></g>
<g transform="translate(470 690)"><rect x="0" y="0" width="70" height="110" fill="#1a100b"/><rect x="-6" y="-6" width="82" height="10" fill="#120a07"/></g>
{fog(900, color="#3a1a10", op=0.25)}
''', DEFS))


# S3 / S3b — close on the fireplace, the black flue above
def fireplace_close(hands=False):
    soot = "".join(f'<circle cx="{rnd.randint(860, 1060)}" cy="{rnd.randint(330, 760)}" r="{rnd.choice([2, 3, 4])}" fill="#2a2522" opacity="{rnd.uniform(.4, .9):.2f}"/>' for _ in range(70))
    h = ""
    if hands:
        for x, flip in ((880, -1), (1040, 1)):
            arm = f'<path d="M{x - 26} 0 L{x + 26} 0 L{x + 22} 200 L{x - 22} 200Z" fill="#8f877d"/>'
            palm = f'<path d="M{x - 38} 190 Q{x} 175 {x + 38} 190 L{x + 34} 262 Q{x} 272 {x - 34} 262Z" fill="#c9c2b6"/>'
            fingers = "".join(
                f'<path d="M{x - 27 + k*18} 258 Q{x - 30 + k*18 + flip*6} {330 + (k in (1, 2))*24} {x - 24 + k*18 + flip*14} {372 + (k in (1, 2))*34}" '
                f'stroke="#c9c2b6" stroke-width="13" fill="none" stroke-linecap="round"/>' for k in range(4))
            thumb = f'<path d="M{x - flip*34} 215 Q{x - flip*62} 250 {x - flip*56} 300" stroke="#c9c2b6" stroke-width="14" fill="none" stroke-linecap="round"/>'
            nails = "".join(f'<circle cx="{x - 24 + k*18 + flip*14}" cy="{372 + (k in (1, 2))*34}" r="5" fill="#2a2420"/>' for k in range(4))
            h += f'<g>{arm}{thumb}{palm}{fingers}{nails}<path d="M{x - 30} 200 Q{x} 230 {x + 30} 200" stroke="#7a7268" stroke-width="3" fill="none"/></g>'
        h += '<rect x="800" y="0" width="320" height="140" fill="#000" opacity="0.55" filter="url(#blur14)"/>'
        h += eyes(960, 110, gap=70, r=9, color="#ff3b2f")
    return svg(f'''
<rect width="{W}" height="{H}" fill="#120906"/>
{stones(300, 0, 1620, 1080, step=(110, 70), seed=9)}
<rect x="300" y="0" width="1320" height="1080" fill="#000" opacity="0.35"/>
<path d="M760 1000 L760 420 Q960 300 1160 420 L1160 1000Z" fill="#050303"/>
<rect x="800" y="0" width="320" height="440" fill="url(#flue)"/>
<path d="M800 0 L800 440 L760 420 L760 0Z" fill="#0c0706"/><path d="M1120 0 L1120 440 L1160 420 L1160 0Z" fill="#0c0706"/>
{h}
{soot}
<path d="M880 0 Q900 200 920 420" stroke="#2c2622" stroke-width="3" fill="none" opacity="0.5"/>
<path d="M1040 0 Q1030 220 1010 430" stroke="#2c2622" stroke-width="2" fill="none" opacity="0.4"/>
{embers(960, 960, 330, n=46, op=0.9, seed=11)}
{logs(960, 958, 260, hot=0.7)}
<ellipse cx="960" cy="990" rx="520" ry="120" fill="#ff4a12" opacity="0.16" filter="url(#blur60)"/>
<rect x="640" y="1000" width="640" height="80" fill="#2a1d18"/>
''', DEFS)

save("s3", fireplace_close(False))
save("s3b", fireplace_close(True))

# S4 — running out to the woodpile in the snow
woodpile = "".join(f'<circle cx="{x}" cy="{y}" r="26" fill="#3a2616" stroke="#1a0f08" stroke-width="5"/><circle cx="{x}" cy="{y}" r="10" fill="none" stroke="#5a3c22" stroke-width="3"/>'
                   for row, y in enumerate(range(800, 600, -50)) for x in range(1100 + row*25, 1420 - row*25, 54))
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>
{stars(120, 450)}
{''.join(pine(x, 700, h, "#070b16") for x, h in ((120, 380), (300, 300), (1600, 420), (1780, 330)))}
<rect x="0" y="180" width="720" height="700" fill="#07070c"/>
<rect x="470" y="460" width="170" height="340" fill="#ffb54a"/>
<rect x="470" y="460" width="170" height="340" fill="#ffb54a" filter="url(#blur30)" opacity="0.9"/>
<polygon points="470,800 640,800 1000,1080 200,1080" fill="#ffb54a" opacity="0.18"/>
<rect x="1060" y="560" width="400" height="12" fill="#1a0f08"/>
<polygon points="1040,570 1250,500 1480,570" fill="#0c0a10"/>
<path d="M1050 566 L1250 496 L1470 566" stroke="#dfe6f6" stroke-width="10" fill="none" opacity="0.7"/>
{woodpile}
<rect x="1075" y="570" width="16" height="250" fill="#120a06"/><rect x="1430" y="570" width="16" height="250" fill="#120a06"/>
<path d="M0 820 C500 800 1300 820 1920 800 L1920 1080 L0 1080Z" fill="#b7c0d8"/>
<g fill="#8f99b6" opacity="0.8">{''.join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="8"/>' for x, y in ((700, 900), (760, 880), (820, 905), (880, 885), (940, 910)))}</g>
<g transform="translate(1000 0)" fill="#050407">
<circle cx="0" cy="610" r="34"/>
<path d="M-40 650 Q0 640 40 650 L60 790 L30 800 L10 700 L-10 700 L-30 800 L-60 790Z"/>
<path d="M-30 800 L-70 900 L-50 906 L0 800 M20 800 L70 890 L90 880 L40 790" stroke="#050407" stroke-width="30" stroke-linecap="round"/>
<path d="M-36 670 L-80 720 M36 670 L90 640" stroke="#050407" stroke-width="22" stroke-linecap="round"/>
</g>
<rect x="1060" y="620" width="70" height="26" rx="12" fill="#3a2616" transform="rotate(-20 1090 630)"/>
{fog(830, op=0.12)}
{snowfall(240, op=0.8)}
''', DEFS))

# S5 — the fire roaring, a small figure sitting before it
save("s5", svg(f'''
<rect width="{W}" height="{H}" fill="url(#wallHot)"/>
<g stroke="#1c0c06" stroke-width="5">{''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(40, 820, 60))}</g>
<rect x="0" y="820" width="{W}" height="260" fill="#3a1a0c"/>
<rect x="600" y="140" width="720" height="700" fill="#3a2620"/>
{stones(600, 140, 1320, 840, step=(80, 52), seed=6)}
<rect x="600" y="140" width="720" height="700" fill="#ff7a2a" opacity="0.12"/>
<rect x="720" y="440" width="480" height="380" rx="12" fill="#100604"/>
<ellipse cx="960" cy="640" rx="320" ry="260" fill="#ff8a2a" opacity="0.5" filter="url(#blur60)"/>
{embers(960, 810, 380, n=40, seed=8)}
{logs(960, 808, 320, hot=1)}
{flames(960, 808, 200, 330)}
<rect x="680" y="820" width="560" height="44" fill="#4a2e22"/>
<ellipse cx="960" cy="980" rx="700" ry="140" fill="#ff7a2a" opacity="0.22" filter="url(#blur60)"/>
<g fill="#050203">
<ellipse cx="1080" cy="1080" rx="160" ry="60"/>
<path d="M990 1080 Q980 920 1040 880 Q1080 860 1120 880 Q1180 920 1170 1080Z"/>
<circle cx="1080" cy="840" r="46"/>
</g>
<path d="M1040 880 Q1080 860 1120 880" stroke="#ff8a2a" stroke-width="4" fill="none" opacity="0.6"/>
''', DEFS))

# S6 — dawn, the old phone by the window
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="url(#dawnwall)"/>
<rect x="640" y="160" width="560" height="460" fill="url(#dawn)"/>
{''.join(pine(x, 620, h, "#1a1626", snow=True) for x, h in ((700, 200), (820, 260), (1000, 180), (1120, 240)))}
<path d="M640 560 C800 540 1000 560 1200 545 L1200 620 L640 620Z" fill="#d9c8cc"/>
<rect x="640" y="160" width="560" height="460" fill="#ffd0a0" opacity="0.10"/>
<line x1="920" y1="160" x2="920" y2="620" stroke="#120e14" stroke-width="16"/>
<line x1="640" y1="390" x2="1200" y2="390" stroke="#120e14" stroke-width="16"/>
<rect x="628" y="148" width="584" height="484" fill="none" stroke="#120e14" stroke-width="26"/>
<rect x="600" y="632" width="640" height="26" fill="#1a1216"/>
<polygon points="640,620 1200,620 1500,1080 300,1080" fill="#ffc69a" opacity="0.07"/>
<rect x="560" y="740" width="720" height="40" fill="#1e1416"/>
<rect x="600" y="780" width="26" height="300" fill="#150e10"/><rect x="1214" y="780" width="26" height="300" fill="#150e10"/>
<g transform="translate(920 600)">
<path d="M-120 140 L-90 60 L90 60 L120 140Z" fill="#0c0809"/>
<circle cx="0" cy="104" r="44" fill="#1a1214"/>
{''.join(f'<circle cx="{30*__import__("math").cos(a*0.6):.0f}" cy="{104 + 30*__import__("math").sin(a*0.6):.0f}" r="6" fill="#3a2a2c"/>' for a in range(10))}
<circle cx="0" cy="104" r="12" fill="#6a1a1a"/>
<path d="M-140 40 Q-150 0 -110 -6 L110 -6 Q150 0 140 40 L110 46 Q100 20 80 20 L-80 20 Q-100 20 -110 46Z" fill="#0c0809"/>
</g>
<path d="M1040 700 Q1120 760 1080 840 Q1040 920 1140 960" stroke="#0c0809" stroke-width="6" fill="none"/>
<ellipse cx="920" cy="400" rx="400" ry="260" fill="#ffb080" opacity="0.10" filter="url(#blur60)"/>
''', DEFS))


# S7 / S8 — footprints in the ash, leading to the couch
def prints_scene(eyes_on=False):
    path = [(640, 735 + (i % 2) * 34 + i * 18, 0) for i in range(0)]
    path = [(620 + i * 72, 728 + i * 20 + (i % 2) * 36, 0) for i in range(9)]
    fp = "".join(foot(x, y, s=1.0 + i * 0.04, rot=70, op=0.92) for i, (x, y, r) in enumerate(path))
    e = eyes(1390, 958, gap=46, r=8) if eyes_on else ""
    return svg(f'''
<rect width="{W}" height="{H}" fill="#2a2228"/>
<rect x="0" y="0" width="{W}" height="560" fill="#3a2c30"/>
<g stroke="#2a1e22" stroke-width="5">{''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(40, 560, 56))}</g>
<rect x="160" y="120" width="420" height="440" fill="#30262a"/>
{stones(160, 120, 580, 560, base="#4a3c38", seed=2)}
<rect x="240" y="300" width="260" height="260" rx="8" fill="#0d0a0a"/>
{logs(370, 548, 180, glow_c="#3a2a24", hot=0.4)}
<ellipse cx="370" cy="550" rx="120" ry="16" fill="#6a6260" opacity="0.6"/>
<polygon points="0,560 {W},560 {W},1080 0,1080" fill="#3a2e2a"/>
<g stroke="#2a201c" stroke-width="3">{''.join(f'<line x1="{x}" y1="560" x2="{(x-960)*2.2+960:.0f}" y2="1080"/>' for x in range(-200, 2200, 110))}</g>
<polygon points="200,560 560,560 640,660 120,660" fill="#8a8480"/>
<path d="M260 580 Q380 600 520 590 Q560 620 600 650 L200 650 Q190 610 260 580Z" fill="#b2aca6" opacity="0.6"/>
<ellipse cx="900" cy="870" rx="520" ry="150" fill="#4a1c1c"/>
<ellipse cx="900" cy="870" rx="470" ry="122" fill="none" stroke="#6a2a24" stroke-width="10" stroke-dasharray="26 14"/>
<g transform="translate(1180 1000)">{couch(0, 0, 420, color="#1a1214", hi="#3a2a28")}</g>
<rect x="1190" y="948" width="400" height="20" fill="#000"/>
{e}
<g opacity="0.95">{foot(520, 630, s=0.85, rot=110, op=0.9)}{foot(565, 690, s=0.9, rot=95, op=0.9)}{fp}</g>
<g fill="#8a8480" opacity="0.5">{''.join(f'<circle cx="{x + 18}" cy="{y + 6}" r="3"/>' for x, y, _ in path[:5])}</g>
<polygon points="1000,0 1500,0 1300,560 1100,560" fill="#ffd0a0" opacity="0.06"/>
<ellipse cx="900" cy="760" rx="700" ry="300" fill="#ffc69a" opacity="0.06" filter="url(#blur60)"/>
''', DEFS)

save("s7", prints_scene(False))
save("s8", prints_scene(True))
