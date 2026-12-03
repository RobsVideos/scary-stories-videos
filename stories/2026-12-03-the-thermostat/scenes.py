"""Scenes for The Thermostat."""
import sys, math; sys.path.insert(0, "../../toolkit")
from scenekit import *

DEFS = (sky("nsky", "#03050c", "#101833", "#2a3352")
        + sky("storm", "#020306", "#0a0e1a", "#1a2030")
        + '<linearGradient id="wallW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1210"/><stop offset="1" stop-color="#2c1d17"/></linearGradient>'
        + '<linearGradient id="wallD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07080d"/><stop offset="1" stop-color="#11131b"/></linearGradient>'
        + '<linearGradient id="wallBlue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0f1c"/><stop offset="1" stop-color="#18203a"/></linearGradient>'
        + '<radialGradient id="brass" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stop-color="#e8c77a"/><stop offset="0.6" stop-color="#a7803a"/><stop offset="1" stop-color="#5a3f18"/></radialGradient>'
        + '<radialGradient id="face" cx="0.5" cy="0.45" r="0.6"><stop offset="0" stop-color="#efe6cf"/><stop offset="1" stop-color="#b9ab8a"/></radialGradient>'
        + '<radialGradient id="heat" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ff5a2a" stop-opacity="0.55"/><stop offset="1" stop-color="#ff5a2a" stop-opacity="0"/></radialGradient>'
        + '<linearGradient id="beam" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#fff6d8" stop-opacity="0.05"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0.45"/></linearGradient>'
        + '<filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter><filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>')


def snowfall(n, ymax=H, op=0.7, x0=0, x1=W):
    return "".join(f'<circle cx="{rnd.randint(x0, x1)}" cy="{rnd.randint(0, ymax)}" r="{rnd.choice([2, 2.5, 3, 4])}" '
                   f'fill="#eef2ff" opacity="{rnd.uniform(0.25, op):.2f}"/>' for _ in range(n))


def pine(x, base, h, color="#060910"):
    w = h * 0.34; out = [f'<rect x="{x - h*.025:.0f}" y="{base - h*.12:.0f}" width="{h*.05:.0f}" height="{h*.12:.0f}" fill="{color}"/>']
    for k in range(4):
        t = base - h * (0.12 + k * 0.21); ww = w * (1 - k * 0.22)
        out.append(f'<polygon points="{x - ww:.0f},{t:.0f} {x + ww:.0f},{t:.0f} {x:.0f},{t - h*.34:.0f}" fill="{color}"/>')
        out.append(f'<path d="M{x - ww*.8:.0f} {t - 4:.0f} Q{x:.0f} {t - 22:.0f} {x + ww*.5:.0f} {t - 6:.0f}" stroke="#c9d2ea" stroke-width="5" fill="none" opacity="0.3"/>')
    return "".join(out)


def winsnow(x, y, w, h, n=30):
    return "".join(f'<circle cx="{rnd.randint(x+6, x+w-6)}" cy="{rnd.randint(y+6, y+h-6)}" r="{rnd.choice([2, 2.5, 3])}" fill="#eef2ff" opacity="{rnd.uniform(0.25, 0.6):.2f}"/>' for _ in range(n))


def thermostat(cx, cy, r, temp, lit=1.0, glowc=None):
    """Round brass dial thermostat, scale 50..100 over 270 degrees, needle at temp."""
    out = []
    if glowc:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*1.9:.0f}" fill="{glowc}" opacity="0.35" filter="url(#blur60)"/>')
    out.append(f'<circle cx="{cx+10}" cy="{cy+14}" r="{r*1.08:.0f}" fill="#000" opacity="0.5" filter="url(#blur14)"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*1.08:.0f}" fill="url(#brass)"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.92:.0f}" fill="url(#face)"/>')
    for t in range(50, 101, 5):
        a = math.radians(135 + (t - 50) / 50 * 270)
        r1 = r * 0.84; r2 = r * (0.70 if t % 10 == 0 else 0.76)
        out.append(f'<line x1="{cx + r1*math.cos(a):.1f}" y1="{cy + r1*math.sin(a):.1f}" x2="{cx + r2*math.cos(a):.1f}" y2="{cy + r2*math.sin(a):.1f}" stroke="#2a2018" stroke-width="{r*0.025:.1f}"/>')
        if t % 10 == 0:
            rt = r * 0.56
            out.append(f'<text x="{cx + rt*math.cos(a):.1f}" y="{cy + rt*math.sin(a) + r*0.06:.1f}" text-anchor="middle" font-family="{SERIF}" font-size="{r*0.17:.0f}" fill="#2a2018">{t}</text>')
    # red zone above 90
    a0 = math.radians(135 + 40 / 50 * 270); a1 = math.radians(135 + 270)
    rr = r * 0.88
    out.append(f'<path d="M{cx + rr*math.cos(a0):.1f} {cy + rr*math.sin(a0):.1f} A{rr:.0f} {rr:.0f} 0 0 1 {cx + rr*math.cos(a1):.1f} {cy + rr*math.sin(a1):.1f}" stroke="#a31d1d" stroke-width="{r*0.05:.1f}" fill="none"/>')
    a = math.radians(135 + (temp - 50) / 50 * 270)
    out.append(f'<line x1="{cx - r*0.15*math.cos(a):.1f}" y1="{cy - r*0.15*math.sin(a):.1f}" x2="{cx + r*0.80*math.cos(a):.1f}" y2="{cy + r*0.80*math.sin(a):.1f}" stroke="#b01a1a" stroke-width="{r*0.045:.1f}" stroke-linecap="round"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.08:.0f}" fill="#3a2a18"/>')
    if lit < 1:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*1.1:.0f}" fill="#000" opacity="{1-lit:.2f}"/>')
    return "".join(out)


def note(x, y, w, h, lines, rot=-3, op=1.0):
    t = "".join(f'<text x="{x + 22}" y="{y + 52 + i*44}" font-family="{SERIF}" font-style="italic" font-size="32" fill="#2b2620">{s}</text>' for i, s in enumerate(lines))
    return (f'<g transform="rotate({rot} {x + w/2} {y + h/2})" opacity="{op}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e6dcc0"/>'
            f'<rect x="{x + w/2 - 40}" y="{y - 14}" width="80" height="30" fill="#d8d0b8" opacity="0.7"/>{t}</g>')


def house(cx, base, lit=True, s=1.0):
    win = "#ffb54a"
    out = [f'<g fill="#07080d">',
           f'<polygon points="{cx-300*s},{base} {cx-300*s},{base-300*s} {cx},{base-500*s} {cx+300*s},{base-300*s} {cx+300*s},{base}"/>',
           f'<rect x="{cx+150*s}" y="{base-520*s}" width="{50*s}" height="{140*s}"/>',
           f'<polygon points="{cx-340*s},{base-170*s} {cx+340*s},{base-170*s} {cx+300*s},{base-210*s} {cx-300*s},{base-210*s}"/>',
           '</g>',
           f'<path d="M{cx-320*s} {base-300*s} L{cx} {base-505*s} L{cx+320*s} {base-300*s}" stroke="#d6def2" stroke-width="{14*s}" fill="none" opacity="0.55" stroke-linejoin="round"/>']
    if lit:
        out.append(lit_window(cx - 200*s, base - 140*s, 110*s, 100*s, win))
        out.append(lit_window(cx + 90*s, base - 140*s, 110*s, 100*s, win))
        out.append(lit_window(cx - 45*s, base - 400*s, 90*s, 90*s, "#ff9a3a"))
    else:
        for (x, y, w) in ((cx-200*s, base-140*s, 110*s), (cx+90*s, base-140*s, 110*s), (cx-45*s, base-400*s, 90*s)):
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{w*0.9 if w < 100*s else 100*s}" fill="#0e1220" stroke="#151a28" stroke-width="5"/>')
    out.append(f'<rect x="{cx-30*s}" y="{base-150*s}" width="{60*s}" height="{150*s}" fill="#0f0a0a"/>')
    return "".join(out)


# S1 — little house at the edge of town, winter night, warm windows
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>{stars(140, 520)}{moon(1240, 210, 70)}
{pine(380, 820, 520)}{pine(1560, 830, 560)}{pine(620, 800, 380, "#0a0e18")}{pine(1340, 800, 360, "#0a0e18")}
<path d="M0 790 C400 760 1500 770 1920 790 L1920 1080 L0 1080Z" fill="#b9c3dc" opacity="0.22"/>
{house(960, 860)}
<path d="M0 850 C500 830 1400 840 1920 860 L1920 1080 L0 1080Z" fill="#cfd8ee"/>
<path d="M0 850 C500 830 1400 840 1920 860 L1920 1080 L0 1080Z" fill="#1a2240" opacity="0.6"/>
<polygon points="760,860 870,860 920,1080 700,1080" fill="#ffb54a" opacity="0.12" filter="url(#blur8)"/>
<polygon points="1050,860 1160,860 1240,1080 1010,1080" fill="#ffb54a" opacity="0.12" filter="url(#blur8)"/>
{snowfall(220)}{fog(860, "#c8d2ea", 0.12)}
''', DEFS))

# S2 — the hallway thermostat with the taped rule
panel = "".join(f'<rect x="{x}" y="0" width="118" height="{H}" fill="{"#24170f" if (x//120)%2 else "#2a1b12"}"/><line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#120b07" stroke-width="4"/>' for x in range(0, W, 120))
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="url(#wallW)"/>{panel}
<rect width="{W}" height="{H}" fill="#000" opacity="0.35"/>
<rect x="0" y="930" width="{W}" height="150" fill="#120b08"/><rect x="0" y="920" width="{W}" height="14" fill="#3a271a"/>
{glow(960, 200, 300, "#ffb050", 0.12)}
{thermostat(900, 420, 160, 65)}
{note(1010, 560, 330, 250, ["Keep it at 65.", "Never warmer.", "Don't go looking."], rot=4)}
<ellipse cx="960" cy="420" rx="500" ry="400" fill="#ffb050" opacity="0.07" filter="url(#blur60)"/>
''', DEFS))

# S3 — close-up dial creeping up (70), cold morning light
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="url(#wallW)"/>{panel}
<rect width="{W}" height="{H}" fill="#0a1020" opacity="0.45"/>
{thermostat(960, 520, 330, 71)}
<path d="M520 150 L760 150 L760 400 L520 400Z" fill="#9fb4e8" opacity="0.06" filter="url(#blur30)"/>
{glow(960, 520, 420, "#ff7a3a", 0.08)}
''', DEFS))

# S4 — storm, power out, house dark, line down
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="url(#storm)"/>
{pine(360, 830, 540, "#03050a")}{pine(1580, 840, 580, "#03050a")}
{house(960, 860, lit=False)}
<g stroke="#03050a" stroke-width="16"><line x1="1450" y1="860" x2="1470" y2="330"/><line x1="1400" y1="360" x2="1540" y2="360" stroke-width="10"/></g>
<path d="M1460 370 C1330 470 1250 520 1160 560" stroke="#03050a" stroke-width="4" fill="none"/>
<path d="M1490 370 C1500 560 1520 700 1560 860" stroke="#03050a" stroke-width="4" fill="none"/>
<circle cx="1560" cy="860" r="10" fill="#9fd0ff"/>{glow(1560, 860, 40, "#9fd0ff", 0.7)}
<path d="M0 840 C500 820 1400 830 1920 850 L1920 1080 L0 1080Z" fill="#8994b0"/>
<path d="M0 840 C500 820 1400 830 1920 850 L1920 1080 L0 1080Z" fill="#0c1222" opacity="0.7"/>
<path d="M650 860 C700 780 760 770 790 860Z M1130 860 C1160 770 1230 760 1270 860Z" fill="#8994b0" opacity="0.55"/>
{snowfall(500, op=0.8)}
<g opacity="0.25">{"".join(f'<line x1="{x}" y1="0" x2="{x-260}" y2="{H}" stroke="#dfe6ff" stroke-width="2"/>' for x in range(0, 2400, 70))}</g>
{fog(800, "#b9c3dc", 0.15)}
''', DEFS))

# S5 — dark kitchen: my breath; the hallway beyond holds a faint warm haze
breath = "".join(f'<ellipse cx="{620 + i*55}" cy="{470 - i*18}" rx="{40 + i*22}" ry="{22 + i*10}" fill="#dfe6ff" opacity="{0.22 - i*0.035:.2f}" filter="url(#blur14)"/>' for i in range(6))
save("s5", svg(f'''
<rect width="{W}" height="{H}" fill="url(#wallBlue)"/>
<rect x="1000" y="180" width="300" height="640" fill="#050608"/>
<rect x="1000" y="180" width="300" height="640" fill="url(#heat)"/>
<ellipse cx="1150" cy="560" rx="120" ry="300" fill="#ff6a2a" opacity="0.18" filter="url(#blur60)"/>
<rect x="985" y="170" width="330" height="660" fill="none" stroke="#1d2338" stroke-width="22"/>
<rect x="0" y="820" width="{W}" height="260" fill="#0a0d18"/>
<rect x="1300" y="560" width="620" height="270" fill="#0d1120"/><rect x="1300" y="545" width="620" height="22" fill="#1a2036"/>
<rect x="1340" y="200" width="520" height="200" fill="#0d1120"/>
<rect x="1520" y="230" width="200" height="140" fill="#1c2848"/>{winsnow(1520, 230, 200, 140)}
<g fill="#020305">
<ellipse cx="560" cy="430" rx="62" ry="76"/>
<path d="M430 1080 C430 760 470 560 560 540 C650 560 700 760 700 1080Z"/>
<path d="M500 560 C470 600 520 640 560 610" />
</g>
<path d="M600 640 C640 600 610 540 590 500" stroke="#020305" stroke-width="40" stroke-linecap="round" fill="none"/>
{breath}
<ellipse cx="560" cy="430" rx="64" ry="78" fill="none" stroke="#8fa2d0" stroke-width="3" opacity="0.35"/>
''', DEFS))

# S6 — flashlight beam on the thermostat: needle at 98.6, red heat
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="#050405"/>
{panel.replace('#24170f', '#140c08').replace('#2a1b12', '#170e09')}
<rect width="{W}" height="{H}" fill="#000" opacity="0.55"/>
<polygon points="260,1080 520,1080 900,560 760,420" fill="url(#beam)" filter="url(#blur8)"/>
<circle cx="960" cy="480" r="420" fill="#fff6d8" opacity="0.10" filter="url(#blur60)"/>
{thermostat(960, 480, 300, 98.6, glowc="#ff3a1a")}
<g fill="#020203"><path d="M180 1080 L330 880 Q360 850 395 870 L470 920 Q500 945 480 975 L390 1080Z"/></g>
<circle cx="440" cy="900" r="44" fill="#fff6d8" opacity="0.18"/><circle cx="440" cy="900" r="30" fill="#fff6d8" opacity="0.3"/><circle cx="440" cy="900" r="18" fill="#fff6d8"/>
''', DEFS))

# S7 — bedroom in the dark, blankets pulled up
def bedroom(warm=False):
    lump = ""
    if warm:
        lump = (f'<path d="M1020 640 C1040 600 1090 585 1130 600 C1170 560 1260 555 1330 580 C1380 595 1400 620 1400 650 L1400 700 L1020 700Z" fill="#2e2c3e"/>'
                f'<ellipse cx="1200" cy="625" rx="230" ry="90" fill="#ff4a1a" opacity="0.38" filter="url(#blur30)"/>'
                f'<ellipse cx="1080" cy="605" rx="70" ry="55" fill="#ff8a3a" opacity="0.45" filter="url(#blur30)"/>'
                f'<ellipse cx="1250" cy="600" rx="120" ry="55" fill="#ff6a2a" opacity="0.35" filter="url(#blur30)"/>')
    return f'''
<rect width="{W}" height="{H}" fill="#06070c"/>
<rect x="600" y="140" width="300" height="300" fill="#121a30"/>{winsnow(600, 140, 300, 300)}
<line x1="750" y1="140" x2="750" y2="440" stroke="#06070c" stroke-width="10"/><line x1="600" y1="290" x2="900" y2="290" stroke="#06070c" stroke-width="10"/>
<polygon points="600,440 900,440 1060,900 420,900" fill="#6f86c0" opacity="0.06"/>
<rect x="420" y="380" width="1140" height="170" rx="14" fill="#0b0c12"/>
<rect x="420" y="620" width="1140" height="320" rx="20" fill="#14151f"/>
<path d="M440 620 C700 590 1300 600 1560 620 L1560 820 C1300 860 700 860 440 820Z" fill="#1d2030"/>
<ellipse cx="640" cy="590" rx="150" ry="50" fill="#2a2d3c"/><ellipse cx="1300" cy="590" rx="130" ry="50" fill="#2a2d3c"/>
<g fill="#06060a"><ellipse cx="660" cy="560" rx="58" ry="44"/><path d="M560 650 C620 600 820 600 980 640 L980 700 L560 700Z" fill="#232636"/></g>
{lump}
<path d="M440 680 C800 640 1200 650 1560 680 L1560 760 C1200 740 800 740 440 760Z" fill="#2b2f44"/>
{fog(980, "#6f86c0", 0.06)}
'''

save("s7", svg(bedroom(False), DEFS))
save("s8", svg(bedroom(True), DEFS))

# hi-res checks
for n in ["s1","s2","s3","s4","s5","s6","s7","s8"]:
    subprocess.run(["rsvg-convert","-w","960","-h","540",f"{n}.svg","-o",f"_check_{n}.png"],check=True)
